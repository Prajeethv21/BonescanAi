# BoneScan AI

Bone tumor X-ray analysis web app built with Flask and PyTorch. It runs a DenseNet model, generates Grad-CAM visualizations, and provides risk analysis, recommendations, and reports.

## Tech Stack
- Backend: Python, Flask, PyTorch, torchvision
- Frontend: HTML, CSS, JavaScript
- Model: DenseNet-121
- Reports: ReportLab
- Storage: JSON files in project_codes/history, project_codes/users, project_codes/sessions

## Key Features
- X-ray image analysis with confidence scores
- Grad-CAM heatmap overlay
- Risk level and recommendations
- PDF report generation
- History, comparison, and appointment scheduling

## Project Structure
- project_codes/app_flask.py: Flask app
- project_codes/templates: HTML templates
- project_codes/static: CSS, JS, uploads, reports
- project_codes/utils: business logic modules
- project_codes/models: model utilities

## Setup
1) Install dependencies:

   pip install flask torch torchvision opencv-python pillow numpy pandas openpyxl reportlab scikit-learn

2) Start the app:

   cd project_codes
   python app_flask.py

3) Open:
- http://localhost:5000/

## Notes
- The app expects a trained model file at project_codes/densenet_best.pt.
- Dataset preparation scripts reference the dataset folders ignored by git in this repo.
