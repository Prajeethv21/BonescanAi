import os
import uuid
import numpy as np
from PIL import Image
from flask import Flask, render_template, request, redirect, url_for, jsonify, send_file, session
import torch
import torch.nn as nn
from torchvision import transforms, models, datasets
import cv2
from datetime import datetime
import json

# Import utility modules
from utils.risk_analyzer import RiskAnalyzer
from utils.doctor_recommender import DoctorRecommender
from utils.hospital_recommender import HospitalRecommender
from utils.location_hospital_finder import LocationBasedHospitalFinder
from utils.history_manager import HistoryManager
from utils.report_generator import MedicalReportGenerator
from utils.dicom_processor import DICOMProcessor
from utils.translations import translation_manager
from utils.statistics_manager import StatisticsManager
from utils.timeline_manager import TimelineManager
from utils.email_manager import EmailManager
from utils.auth_manager import AuthManager
from utils.appointment_scheduler import AppointmentScheduler
from utils.education_hub import education_hub

# ------------ CONFIG ------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_ROOT = r"C:\Users\praje\Documents\Majorproject\prepared_dataset"
MODEL_PATH = r"C:\Users\praje\Documents\Majorproject\project_codes\densenet_best.pt"

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
IMG_SIZE = 224
CONFIDENCE_THRESHOLD = 0.75  # Minimum confidence to trust prediction (75%)

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
REPORTS_FOLDER = os.path.join(BASE_DIR, "static", "reports")
RESULTS_FOLDER = os.path.join(BASE_DIR, "static", "results")
HISTORY_FOLDER = os.path.join(BASE_DIR, "history")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORTS_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)
os.makedirs(HISTORY_FOLDER, exist_ok=True)

# ------------ FLASK APP ------------
app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16MB max file size
app.secret_key = os.getenv('SECRET_KEY', 'bonescan-ai-secret-key-2026')  # Set SECRET_KEY env var in production

# Initialize utility modules
risk_analyzer = RiskAnalyzer()
doctor_recommender = DoctorRecommender()
hospital_recommender = HospitalRecommender()
location_hospital_finder = LocationBasedHospitalFinder()
history_manager = HistoryManager(HISTORY_FOLDER)
report_generator = MedicalReportGenerator(REPORTS_FOLDER)
dicom_processor = DICOMProcessor()
statistics_manager = StatisticsManager(HISTORY_FOLDER)
timeline_manager = TimelineManager(BASE_DIR)
email_manager = EmailManager()
auth_manager = AuthManager(BASE_DIR)
appointment_scheduler = AppointmentScheduler(BASE_DIR)

# ------------ LOAD CLASSES & MODEL ------------

def load_classes():
    train_dir = os.path.join(DATA_ROOT, "train")
    ds = datasets.ImageFolder(
        train_dir,
        transform=transforms.Compose([
            transforms.Resize((IMG_SIZE, IMG_SIZE)),
            transforms.ToTensor()
        ])
    )
    return ds.classes

classes = load_classes()

def load_model(num_classes):
    densenet = models.densenet121(weights=None)
    in_features = densenet.classifier.in_features
    
    # Match the classifier architecture from train_densenet.py
    densenet.classifier = nn.Sequential(
        nn.Dropout(0.4),
        nn.Linear(in_features, num_classes)
    )
    
    # Check if model file exists
    if not os.path.exists(MODEL_PATH):
        print(f"WARNING: Model file not found at {MODEL_PATH}")
        print("Using untrained model. Please train the model first using train_densenet.py")
        densenet.to(DEVICE)
        densenet.eval()
        return densenet
    
    try:
        # Load checkpoint (not just state_dict)
        checkpoint = torch.load(MODEL_PATH, map_location=DEVICE)
        
        # Extract model state dict from checkpoint
        if isinstance(checkpoint, dict) and 'model_state_dict' in checkpoint:
            densenet.load_state_dict(checkpoint['model_state_dict'])
            print(f"✓ Loaded trained model from epoch {checkpoint.get('epoch', '?')}")
            print(f"  Training accuracy: {checkpoint.get('train_acc', '?'):.2f}%")
            print(f"  Validation accuracy: {checkpoint.get('val_acc', '?'):.2f}%")
        else:
            # Fallback for old model format
            densenet.load_state_dict(checkpoint)
            print("✓ Loaded model (old format)")
    except Exception as e:
        print(f"ERROR loading model: {e}")
        print("Using untrained model. Please retrain using train_densenet.py")
    
    densenet.to(DEVICE)
    densenet.eval()
    return densenet

model = load_model(len(classes))

# ------------ PREPROCESSING ------------

preprocess = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize([0.5]*3, [0.5]*3)
])

def prepare_image(pil_img):
    img_rgb = pil_img.convert("RGB")
    tensor = preprocess(img_rgb).unsqueeze(0).to(DEVICE)
    np_bgr = np.array(img_rgb)[:, :, ::-1]  # RGB -> BGR for OpenCV
    return tensor, np_bgr

# ------------ GRAD-CAM ------------

def compute_gradcam(model, input_tensor, target_layer, class_idx=None):
    activations = []
    gradients = []

    def forward_hook(module, inp, out):
        activations.append(out.detach())

    def backward_hook(module, grad_in, grad_out):
        gradients.append(grad_out[0].detach())

    h_fwd = target_layer.register_forward_hook(forward_hook)
    h_bwd = target_layer.register_backward_hook(backward_hook)

    model.zero_grad()
    out = model(input_tensor)

    if class_idx is None:
        class_idx = int(out.argmax(dim=1)[0].cpu().numpy())

    loss = out[0, class_idx]
    loss.backward()

    h_fwd.remove()
    h_bwd.remove()

    if not activations or not gradients:
        return None

    act = activations[0].squeeze(0)   # C x H x W
    grad = gradients[0].squeeze(0)    # C x H x W
    weights = grad.mean(dim=(1, 2))   # C

    cam = torch.zeros(act.shape[1:], dtype=torch.float32, device=act.device)
    for i, w in enumerate(weights):
        cam += w * act[i]

    cam = torch.relu(cam)
    cam = cam - cam.min()
    cam = cam / (cam.max() + 1e-9)
    return cam.cpu().numpy()

def overlay_heatmap_on_image(bgr_img, cam, alpha=0.5):
    cam_resized = cv2.resize(cam, (bgr_img.shape[1], bgr_img.shape[0]))
    heatmap = np.uint8(255 * cam_resized)
    heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
    overlay = cv2.addWeighted(bgr_img, 1.0 - alpha, heatmap, alpha, 0)
    return overlay

def predict_with_cam(pil_img):
    input_tensor, bgr_np = prepare_image(pil_img)

    with torch.no_grad():
        out = model(input_tensor)
        probs = torch.softmax(out, dim=1)[0].cpu().numpy()

    idxs = probs.argsort()[::-1]
    results = [(classes[i], float(probs[i])) for i in idxs]
    top_idx = idxs[0]

    cam = compute_gradcam(model, input_tensor, model.features, class_idx=int(top_idx))
    overlay_rgb = None
    if cam is not None:
        overlay_bgr = overlay_heatmap_on_image(bgr_np, cam, alpha=0.55)
        overlay_rgb = overlay_bgr[:, :, ::-1]  # BGR -> RGB

    return results, overlay_rgb

# ------------ ROUTES ------------

@app.route("/")
def loading():
    """Loading page with animations"""
    return render_template("loading.html")

@app.route("/home")
def home():
    """Homepage with hero section and features"""
    return render_template("home.html")

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    """Main analysis dashboard"""
    if request.method == "POST":
        try:
            result_data = process_upload(request)
            return render_template("dashboard.html", 
                                 classes=classes,
                                 result=result_data)
        except Exception as e:
            return render_template("dashboard.html", 
                                 classes=classes,
                                 error=str(e))
    
    return render_template("dashboard.html", classes=classes)

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    """API endpoint for image analysis"""
    try:
        result_data = process_upload(request)
        return jsonify(result_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/history")
def history():
    """Scan history page"""
    history_data = history_manager.get_history(limit=50)
    return render_template("index.html", history=history_data)

@app.route("/compare", methods=["GET", "POST"])
def compare():
    """Image comparison page"""
    if request.method == "POST":
        try:
            # Process two images
            results = []
            
            for file_key in ["image1", "image2"]:
                if file_key in request.files:
                    file = request.files[file_key]
                    if file and file.filename:
                        result = process_single_image(file)
                        results.append(result)
            
            if len(results) == 2:
                return render_template("compare.html", 
                                     result1=results[0], 
                                     result2=results[1])
            else:
                return render_template("compare.html", 
                                     error="Please upload two images to compare")
        except Exception as e:
            return render_template("compare.html", error=str(e))
    
    return render_template("compare.html")

@app.route("/download_report/<scan_id>")
def download_report(scan_id):
    """Download PDF report"""
    try:
        # Get scan from history
        history_data = history_manager.get_history()
        scan = next((s for s in history_data if s.get('id') == scan_id), None)
        
        if not scan:
            return "Report not found", 404
        
        # Generate PDF report
        report_path = report_generator.generate_report(
            image_path=scan.get('image_path', ''),
            result_data=scan
        )
        
        return send_file(report_path, as_attachment=True)
    except Exception as e:
        return str(e), 500

# ------------ HELPER FUNCTIONS ------------

def process_upload(request):
    """Process uploaded image and return analysis results"""
    if "xray" not in request.files:
        raise ValueError("No file uploaded")
    
    file = request.files["xray"]
    if file.filename == "":
        raise ValueError("Empty filename")
    
    # Save uploaded file
    ext = os.path.splitext(file.filename)[1].lower()
    
    # Support multiple formats
    supported_formats = [".jpg", ".jpeg", ".png", ".dcm", ".dicom"]
    if ext not in supported_formats:
        raise ValueError(f"Unsupported format. Please upload: {', '.join(supported_formats)}")
    
    filename = f"{uuid.uuid4().hex}{ext}"
    save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(save_path)
    
    # Handle DICOM files
    if dicom_processor.is_dicom(filename):
        try:
            pil_image = dicom_processor.convert_to_pil(save_path)
            # Save as PNG for web display
            png_filename = f"{uuid.uuid4().hex}.png"
            png_path = os.path.join(app.config["UPLOAD_FOLDER"], png_filename)
            pil_image.save(png_path)
            filename = png_filename
        except Exception as e:
            raise ValueError(f"Error processing DICOM file: {str(e)}")
    else:
        pil_image = Image.open(save_path)
    
    # Predict + Grad-CAM
    results, overlay_rgb = predict_with_cam(pil_image)
    
    # Build result data
    top_label, top_prob = results[0]
    top_prob_percent = top_prob * 100
    
    # Check if it's a normal/healthy bone
    is_normal = 'normal' in top_label.lower() or 'healthy' in top_label.lower()
    
    # Save Grad-CAM overlay (skip for normal scans)
    cam_filename = None
    if overlay_rgb is not None and not is_normal:
        cam_filename = f"{uuid.uuid4().hex}_cam.png"
        cam_path = os.path.join(app.config["UPLOAD_FOLDER"], cam_filename)
        Image.fromarray(overlay_rgb).save(cam_path)
    
    # Check if prediction is confident enough
    is_confident = top_prob_percent >= (CONFIDENCE_THRESHOLD * 100)
    needs_consultation = not is_confident
    
    # Determine consultation message
    consultation_message = None
    urgent_referral = False
    
    if not is_confident:
        consultation_message = (
            f"⚠️ LOW CONFIDENCE DETECTION ({top_prob_percent:.1f}%)\n\n"
            "The AI model is uncertain about this diagnosis. "
            "This X-ray requires professional evaluation by a specialist. "
            "Please consult with an experienced radiologist or orthopedic oncologist "
            "for accurate diagnosis and treatment planning."
        )
        urgent_referral = True
    elif is_normal and top_prob_percent < 90:
        consultation_message = (
            f"✓ Likely Normal Bone Structure ({top_prob_percent:.1f}% confidence)\n\n"
            "While the scan appears normal, if you have persistent pain, "
            "discomfort, or other symptoms, we recommend consulting with a "
            "specialist for a comprehensive examination."
        )
    
    # Analyze risk
    risk_data = risk_analyzer.analyze_risk(top_label, top_prob_percent)
    
    # Override risk level for low confidence predictions
    if urgent_referral:
        risk_data['level'] = 'UNCERTAIN'
        risk_data['color'] = '#FFA500'  # Orange
        risk_data['urgency'] = 'Immediate Specialist Consultation Required'
        risk_data['description'] = 'AI model confidence is below threshold. Manual expert review needed.'
    
    # Get doctor recommendations based on result type
    if is_normal:
        # For normal scans, recommend general practitioners for confirmation
        doctors = doctor_recommender.get_normal_scan_doctors(top_prob_percent)
    elif urgent_referral or needs_consultation:
        # Get radiologists and diagnostic specialists for uncertain cases
        doctors = doctor_recommender.get_specialized_consultation_doctors(
            is_urgent=urgent_referral
        )
    else:
        doctors = doctor_recommender.get_recommendations(
            top_label, risk_data['level'], top_prob_percent
        )
    
    # Get hospital recommendations
    hospitals = hospital_recommender.get_recommendations(
        top_label, risk_data['level']
    )
    
    # Get consultation steps based on scan type
    if is_normal:
        consultation_steps = doctor_recommender.get_consultation_steps('HEALTHY')
    elif urgent_referral:
        consultation_steps = [
            "1. Schedule an appointment with a board-certified radiologist immediately",
            "2. Bring all previous medical records and imaging studies",
            "3. Request a comprehensive diagnostic evaluation",
            "4. Consider getting a second opinion from another specialist",
            "5. Follow up with recommended additional imaging or biopsy if needed"
        ]
    else:
        consultation_steps = doctor_recommender.get_consultation_steps(risk_data['level'])
    
    # Prepare result data
    result_data = {
        'id': f"SCAN_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'uploaded_image': url_for("static", filename=f"uploads/{filename}"),
        'cam_image': url_for("static", filename=f"uploads/{cam_filename}") if cam_filename else None,
        'image_path': os.path.join(app.config["UPLOAD_FOLDER"], filename),
        'tumor_type': top_label,
        'confidence': round(top_prob_percent, 2),
        'is_confident': is_confident,
        'needs_consultation': needs_consultation or urgent_referral,
        'consultation_message': consultation_message,
        'is_normal': is_normal,
        'urgent_referral': urgent_referral,
        'risk_level': risk_data['level'],
        'risk_color': risk_data['color'],
        'risk_urgency': risk_data['urgency'],
        'risk_description': risk_data['description'],
        'all_predictions': [{"label": lbl, "prob": round(p * 100,  2)} for (lbl, p) in results[:5]],
        'doctors': doctors,
        'hospitals': hospitals,
        'consultation_steps': consultation_steps,
        'confidence_threshold': CONFIDENCE_THRESHOLD * 100
    }
    
    # Save to history
    history_manager.add_entry(result_data)
    
    return result_data

def process_single_image(file):
    """Process a single image for comparison"""
    ext = os.path.splitext(file.filename)[1].lower()
    filename = f"{uuid.uuid4().hex}{ext}"
    save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(save_path)
    
    pil_image = Image.open(save_path)
    results, overlay_rgb = predict_with_cam(pil_image)
    
    cam_filename = None
    if overlay_rgb is not None:
        cam_filename = f"{uuid.uuid4().hex}_cam.png"
        cam_path = os.path.join(app.config["UPLOAD_FOLDER"], cam_filename)
        Image.fromarray(overlay_rgb).save(cam_path)
    
    top_label, top_prob = results[0]
    top_prob_percent = top_prob * 100
    risk_data = risk_analyzer.analyze_risk(top_label, top_prob_percent)
    
    return {
        'uploaded_image': url_for("static", filename=f"uploads/{filename}"),
        'cam_image': url_for("static", filename=f"uploads/{cam_filename}") if cam_filename else None,
        'tumor_type': top_label,
        'confidence': round(top_prob_percent, 2),
        'risk_level': risk_data['level'],
        'risk_color': risk_data['color']
    }

# ==================== NEW FEATURE ROUTES ====================

# ----- AUTHENTICATION ROUTES -----

@app.route("/login", methods=["GET", "POST"])
def login():
    """User login page"""
    if request.method == "POST":
        email = request.form.get('email')
        password = request.form.get('password')
        
        result = auth_manager.login_user(email, password)
        
        if result['success']:
            session['user'] = result['user']
            session['session_token'] = result['session_token']
            return redirect(url_for('dashboard'))
        else:
            return render_template("login.html", error=result['message'])
    
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    """User registration page"""
    if request.method == "POST":
        email = request.form.get('email')
        password = request.form.get('password')
        name = request.form.get('name')
        phone = request.form.get('phone', '')
        dob = request.form.get('dob', '')
        
        result = auth_manager.register_user(email, password, name, phone, dob)
        
        if result['success']:
            return redirect(url_for('login'))
        else:
            return render_template("register.html", error=result['message'])
    
    return render_template("register.html")

@app.route("/logout")
def logout():
    """Logout user"""
    if 'session_token' in session:
        auth_manager.logout_user(session['session_token'])
    session.clear()
    return redirect(url_for('home'))

@app.route("/profile")
def profile():
    """User profile page"""
    if 'session_token' not in session:
        return redirect(url_for('login'))
    
    user = auth_manager.validate_session(session['session_token'])
    if not user:
        return redirect(url_for('login'))
    
    # Get user stats
    user_scans = history_manager.get_history(limit=100)
    user_appointments = appointment_scheduler.get_user_appointments(user['user_id'])
    
    return render_template("profile.html", user=user, scans=user_scans, appointments=user_appointments)

# ----- STATISTICS DASHBOARD -----

@app.route("/statistics")
def statistics():
    """Statistics dashboard page"""
    stats = statistics_manager.get_all_statistics()
    recent_activity = statistics_manager.get_recent_activity(limit=10)
    
    # Get language
    lang = session.get('language', 'en')
    translations = translation_manager.get_all_for_language(lang)
    
    return render_template("statistics.html", stats=stats, recent=recent_activity, translations=translations)

# ----- TREATMENT TIMELINE -----

@app.route("/timeline", methods=["GET", "POST"])
def timeline():
    """Treatment timeline tracker"""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user']['user_id']
    
    if request.method == "POST":
        # Add new event
        event_data = {
            'type': request.form.get('type'),
            'title': request.form.get('title'),
            'description': request.form.get('description'),
            'date': request.form.get('date'),
            'time': request.form.get('time', '12:00')
        }
        timeline_manager.add_event(user_id, event_data)
        return redirect(url_for('timeline'))
    
    user_timeline = timeline_manager.get_timeline(user_id)
    upcoming = timeline_manager.get_upcoming_events(user_id, days=30)
    
    # Get language
    lang = session.get('language', 'en')
    translations = translation_manager.get_all_for_language(lang)
    
    return render_template("timeline.html", timeline=user_timeline, upcoming=upcoming, translations=translations)

# ----- PATIENT EDUCATION HUB -----

@app.route("/education")
def education():
    """Patient education hub"""
    tumor_type = request.args.get('tumor', None)
    
    # Get language
    lang = session.get('language', 'en')
    translations = translation_manager.get_all_for_language(lang)
    
    if tumor_type:
        tumor_info = education_hub.get_tumor_info(tumor_type)
        return render_template("education_detail.html", tumor=tumor_info, key=tumor_type, translations=translations)
    
    all_tumors = education_hub.get_all_tumors()
    health_tips = education_hub.get_general_bone_health_tips()
    faqs = education_hub.get_faq()
    
    return render_template("education.html", tumors=all_tumors, tips=health_tips, faqs=faqs, translations=translations)

# ----- APPOINTMENT SCHEDULER -----

@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    """Appointment booking page"""
    if 'user' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user']['user_id']
    
    if request.method == "POST":
        # Book appointment
        result = appointment_scheduler.book_appointment(
            user_id=user_id,
            doctor_id=request.form.get('doctor_id'),
            date=request.form.get('date'),
            time=request.form.get('time'),
            patient_name=request.form.get('patient_name'),
            phone=request.form.get('phone'),
            reason=request.form.get('reason', '')
        )
        
        if result['success']:
            # Send confirmation email if email configured
            if session['user'].get('email'):
                email_manager.send_appointment_confirmation(
                    session['user']['email'],
                    result['appointment']
                )
            return render_template("appointment_success.html", appointment=result['appointment'])
        else:
            doctors = appointment_scheduler.get_available_doctors()
            return render_template("appointments.html", doctors=doctors, error=result['message'])
    
    doctors = appointment_scheduler.get_available_doctors()
    user_appointments = appointment_scheduler.get_user_appointments(user_id)
    
    # Get language and today's date
    lang = session.get('language', 'en')
    translations = translation_manager.get_all_for_language(lang)
    today = datetime.now().strftime('%Y-%m-%d')
    
    return render_template("appointments.html", doctors=doctors, appointments=user_appointments, translations=translations, today=today)

@app.route("/api/available_slots", methods=["POST"])
def get_available_slots():
    """API to get available time slots"""
    data = request.json
    doctor_id = data.get('doctor_id')
    date = data.get('date')
    
    slots = appointment_scheduler.get_available_slots(doctor_id, date)
    return jsonify({'success': True, 'slots': slots})

# ----- EMAIL FUNCTIONALITY -----

@app.route("/api/email_report", methods=["POST"])
def email_report():
    """Send report via email"""
    data = request.json
    recipient_email = data.get('email')
    scan_id = data.get('scan_id')
    
    # Get scan data
    history = history_manager.get_history()
    scan_data = next((s for s in history if s['scan_id'] == scan_id), None)
    
    if not scan_data:
        return jsonify({'success': False, 'message': 'Scan not found'})
    
    # Find report file
    report_path = os.path.join(REPORTS_FOLDER, f"report_{scan_id}.pdf")
    
    if not os.path.exists(report_path):
        return jsonify({'success': False, 'message': 'Report not found'})
    
    # Send email
    success = email_manager.send_report(
        recipient_email=recipient_email,
        report_path=report_path,
        patient_name=data.get('patient_name', 'Patient'),
        scan_data=scan_data
    )
    
    if success:
        return jsonify({'success': True, 'message': 'Email sent successfully'})
    else:
        return jsonify({'success': False, 'message': 'Failed to send email. Check email configuration.'})

# ----- LANGUAGE SWITCHING -----

@app.route("/api/set_language", methods=["POST"])
def set_language():
    """Set user language preference"""
    data = request.json
    language = data.get('language', 'en')
    
    supported_languages = translation_manager.get_supported_languages()
    if language in supported_languages:
        session['language'] = language
        return jsonify({'success': True, 'message': 'Language updated'})
    else:
        return jsonify({'success': False, 'message': 'Unsupported language'})

@app.route("/api/languages")
def get_languages():
    """Get available languages"""
    languages = translation_manager.get_supported_languages()
    return jsonify({'success': True, 'languages': languages})

# ----- HELPER: Add language to existing routes -----

@app.context_processor
def inject_globals():
    """Inject global variables into all templates"""
    lang = session.get('language', 'en')
    return {
        'current_language': lang,
        'translations': translation_manager.get_all_for_language(lang),
        'supported_languages': translation_manager.get_supported_languages(),
        'current_user': session.get('user', None)
    }

# ----- LOCATION-BASED HOSPITAL FINDER -----

@app.route("/api/find_nearby_hospitals", methods=["POST"])
def find_nearby_hospitals():
    """Find nearest hospitals based on user location"""
    data = request.json
    user_lat = data.get('latitude')
    user_lon = data.get('longitude')
    max_results = data.get('max_results', 5)
    
    if not user_lat or not user_lon:
        return jsonify({'success': False, 'message': 'Location coordinates required'})
    
    try:
        hospitals = location_hospital_finder.find_nearest_hospitals(
            float(user_lat), float(user_lon), max_results
        )
        return jsonify({'success': True, 'hospitals': hospitals})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route("/api/cancel_appointment", methods=["POST"])
def api_cancel_appointment():
    """Cancel an appointment"""
    if 'user' not in session:
        return jsonify({'success': False, 'message': 'Please login to cancel appointments'})
    
    data = request.json
    appointment_id = data.get('appointment_id')
    user_id = session['user']['user_id']
    
    if not appointment_id:
        return jsonify({'success': False, 'message': 'Appointment ID required'})
    
    result = appointment_scheduler.cancel_appointment(appointment_id, user_id)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)

