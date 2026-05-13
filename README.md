# BoneScan AI
**AI-powered bone tumor X-ray analysis web app with Grad-CAM visualizations, risk insights, and report generation**

![AI](https://img.shields.io/badge/AI-Powered-blue) ![Flask](https://img.shields.io/badge/Backend-Flask-green) ![PyTorch](https://img.shields.io/badge/Model-PyTorch-red) ![Medical](https://img.shields.io/badge/Domain-Medical-orange)

---

## Overview
BoneScan AI is a Flask-based medical imaging application that analyzes bone X-rays using a trained DenseNet model. It generates Grad-CAM heatmaps for visual explanations, provides risk analysis, and produces medical reports. The system includes user authentication, appointment scheduling, and patient timeline tracking.

---

## Architecture
The project is organized into three main layers:

### 1. Web Application (Flask)
**Server-rendered web app with multiple patient-facing workflows.**

**Key Features:**
- Upload and analyze X-ray images
- Grad-CAM heatmap overlays
- Risk level assessment and recommendations
- Report generation and download
- User registration and login
- Appointment scheduling and history
- Statistics dashboard and timelines

**Technology Stack:**
- Python 3.9+
- Flask
- Jinja2 templates
- HTML/CSS/JavaScript

### 2. Model Inference Engine
**DenseNet-121 model for bone tumor classification.**

**Core Capabilities:**
- Image preprocessing and normalization
- Multi-class prediction with confidence
- Grad-CAM activation mapping

**Technology Stack:**
- PyTorch
- torchvision
- OpenCV
- Pillow

### 3. Data and Report Layer
**Storage for history, sessions, and generated reports.**

**Features:**
- JSON-backed history and sessions
- PDF medical report generation
- Timeline tracking for patients

**Technology Stack:**
- ReportLab
- JSON storage

---

## System Requirements

### Application
- **Python** 3.9 or higher
- **RAM:** 2GB minimum (4GB recommended)
- **Storage:** 2GB+ for datasets/models

### Optional (Training)
- **CUDA-capable GPU** (recommended)

---

## Installation

### Backend Setup
**1. Install dependencies:**
```bash
pip install flask torch torchvision opencv-python pillow numpy pandas openpyxl reportlab scikit-learn
```

**2. Start the app:**
```bash
cd project_codes
python app_flask.py
```

**3. Open in browser:**
```
http://localhost:5000/
```

---

## Configuration

### App Settings (project_codes/app_flask.py)
```python
DATA_ROOT = r"C:\Users\praje\Documents\Majorproject\prepared_dataset"
MODEL_PATH = r"C:\Users\praje\Documents\Majorproject\project_codes\densenet_best.pt"
CONFIDENCE_THRESHOLD = 0.75
```

### Model Training (project_codes/train_densenet.py)
```python
DATA_ROOT = r"C:\Users\praje\Documents\Majorproject\prepared_dataset"
MODEL_SAVE_PATH = r"C:\Users\praje\Documents\Majorproject\project_codes\densenet_best.pt"
```

---

## API Endpoints (Flask Routes)

### POST /api/analyze
**Analyze uploaded X-ray image and return predictions.**

**Request:**
```
Content-Type: multipart/form-data
xray: [image file]
```

**Response:**
```json
{
  "label": "tumor",
  "confidence": 98.3,
  "risk_level": "HIGH",
  "recommendations": ["Consult orthopedic oncologist"],
  "cam_image": "/static/uploads/xxxx_cam.png"
}
```

### GET /history
**View recent scan history.**

### GET /download_report/<scan_id>
**Download PDF report for a scan.**

---

## Project Structure
```
Majorproject/
├── project_codes/                 # Main Flask app
│   ├── app_flask.py               # Flask entry point
│   ├── templates/                 # HTML templates
│   ├── static/                    # CSS/JS and assets
│   ├── utils/                     # Business logic modules
│   ├── models/                    # Model utilities
│   ├── history/                   # Scan history JSON
│   ├── users/                     # User data JSON
│   ├── sessions/                  # Session files
│   ├── appointments/              # Appointment storage
│   └── densenet_best.pt            # Trained model weights
├── prepared_dataset/              # Processed dataset
├── btxrd-v2.1/                     # Raw dataset
├── BTXRD/                          # Dataset source
├── bt_densenet_data/               # Additional dataset
└── README.md                       # This file
```

---

## Current Status

### App Features
- [x] Image upload and classification
- [x] Grad-CAM visualization
- [x] Risk analysis and recommendations
- [x] PDF report generation
- [x] History and statistics
- [x] Appointment scheduling
- [x] User authentication

### Model
- [x] DenseNet-121 model trained and stored
- [x] Dataset preparation scripts

---

## Notes
- The app expects a trained model at [project_codes/densenet_best.pt](project_codes/densenet_best.pt).
- Generated uploads and reports are ignored by git: [project_codes/static/uploads](project_codes/static/uploads), [project_codes/static/reports](project_codes/static/reports).
- Dataset folders are included in the repo for deployment readiness.

---

## Contact
- **GitHub:** https://github.com/Prajeethv21/BonescanAi

---

**Copyright (c) 2026 BoneScan AI.**
