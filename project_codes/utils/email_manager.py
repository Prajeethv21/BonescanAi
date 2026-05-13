"""
Email Report Functionality
Sends PDF reports via email
"""

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

class EmailManager:
    """Manages email notifications and report sending"""
    
    def __init__(self, smtp_server='smtp.gmail.com', smtp_port=587):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        
        # Email credentials (should be set via environment variables in production)
        self.sender_email = os.getenv('EMAIL_USER', 'bonescan.ai@gmail.com')
        self.sender_password = os.getenv('EMAIL_PASSWORD', '')  # Set this in production
    
    def send_report(self, recipient_email, report_path, patient_name='Patient', scan_data=None):
        """
        Send PDF report via email
        
        Args:
            recipient_email: Recipient's email address
            report_path: Path to PDF report
            patient_name: Patient's name
            scan_data: Optional scan data for email content
        
        Returns:
            bool: Success status
        """
        if not os.path.exists(report_path):
            print(f"Report file not found: {report_path}")
            return False
        
        if not self.sender_password:
            print("Email password not configured. Set EMAIL_PASSWORD environment variable.")
            return False
        
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient_email
            msg['Subject'] = f'BoneScan AI - Medical Analysis Report for {patient_name}'
            
            # Email body
            body = self._create_email_body(patient_name, scan_data)
            msg.attach(MIMEText(body, 'html'))
            
            # Attach PDF
            with open(report_path, 'rb') as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
            
            encoders.encode_base64(part)
            part.add_header(
                'Content-Disposition',
                f'attachment; filename= {os.path.basename(report_path)}'
            )
            msg.attach(part)
            
            # Send email
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            server.send_message(msg)
            server.quit()
            
            print(f"Email sent successfully to {recipient_email}")
            return True
            
        except Exception as e:
            print(f"Error sending email: {e}")
            return False
    
    def _create_email_body(self, patient_name, scan_data):
        """Create HTML email body"""
        tumor_type = scan_data.get('tumor_type', 'N/A') if scan_data else 'N/A'
        confidence = scan_data.get('confidence', 'N/A') if scan_data else 'N/A'
        risk_level = scan_data.get('risk_level', 'N/A') if scan_data else 'N/A'
        
        html = f"""
        <html>
          <head>
            <style>
              body {{
                font-family: 'Arial', sans-serif;
                background-color: #f4f7fa;
                margin: 0;
                padding: 20px;
              }}
              .container {{
                max-width: 600px;
                margin: 0 auto;
                background-color: white;
                border-radius: 10px;
                overflow: hidden;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
              }}
              .header {{
                background: linear-gradient(135deg, #0a1628 0%, #112442 100%);
                color: white;
                padding: 30px;
                text-align: center;
              }}
              .header h1 {{
                margin: 0;
                font-size: 28px;
              }}
              .content {{
                padding: 30px;
              }}
              .result-box {{
                background-color: #f8f9fa;
                border-left: 4px solid #4d7cff;
                padding: 15px;
                margin: 20px 0;
                border-radius: 5px;
              }}
              .result-item {{
                margin: 10px 0;
              }}
              .result-label {{
                font-weight: bold;
                color: #333;
              }}
              .result-value {{
                color: #666;
              }}
              .warning {{
                background-color: #fff3cd;
                border-left: 4px solid #ffc107;
                padding: 15px;
                margin: 20px 0;
                border-radius: 5px;
              }}
              .footer {{
                background-color: #f8f9fa;
                padding: 20px;
                text-align: center;
                color: #666;
                font-size: 14px;
              }}
              .button {{
                display: inline-block;
                background-color: #4d7cff;
                color: white;
                padding: 12px 24px;
                text-decoration: none;
                border-radius: 5px;
                margin: 20px 0;
              }}
            </style>
          </head>
          <body>
            <div class="container">
              <div class="header">
                <h1>🩺 BoneScan AI</h1>
                <p>Medical Analysis Report</p>
              </div>
              
              <div class="content">
                <h2>Dear {patient_name},</h2>
                <p>Your medical image analysis has been completed. Please find the detailed PDF report attached to this email.</p>
                
                <div class="result-box">
                  <h3>Analysis Summary</h3>
                  <div class="result-item">
                    <span class="result-label">Tumor Type:</span>
                    <span class="result-value">{tumor_type}</span>
                  </div>
                  <div class="result-item">
                    <span class="result-label">Confidence:</span>
                    <span class="result-value">{confidence}%</span>
                  </div>
                  <div class="result-item">
                    <span class="result-label">Risk Level:</span>
                    <span class="result-value">{risk_level}</span>
                  </div>
                </div>
                
                <div class="warning">
                  <strong>⚠️ Important Notice:</strong>
                  <p>This AI analysis is designed to assist medical professionals and should not replace professional medical advice. Please consult with qualified healthcare providers for proper diagnosis and treatment planning.</p>
                </div>
                
                <p><strong>Next Steps:</strong></p>
                <ul>
                  <li>Review the attached PDF report carefully</li>
                  <li>Schedule a consultation with recommended specialists</li>
                  <li>Share this report with your healthcare provider</li>
                  <li>Follow up as recommended by your doctor</li>
                </ul>
                
                <center>
                  <a href="http://localhost:5000/dashboard" class="button">View Dashboard</a>
                </center>
              </div>
              
              <div class="footer">
                <p>This email was sent by BoneScan AI - Bone Tumor Detection System</p>
                <p>For questions or support, please contact your healthcare provider.</p>
                <p>&copy; 2026 BoneScan AI. All rights reserved.</p>
              </div>
            </div>
          </body>
        </html>
        """
        
        return html
    
    def send_appointment_confirmation(self, recipient_email, appointment_data):
        """Send appointment confirmation email"""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient_email
            msg['Subject'] = 'BoneScan AI - Appointment Confirmation'
            
            body = self._create_appointment_email(appointment_data)
            msg.attach(MIMEText(body, 'html'))
            
            if self.sender_password:
                server = smtplib.SMTP(self.smtp_server, self.smtp_port)
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
                server.quit()
                return True
            else:
                print("Email password not configured")
                return False
                
        except Exception as e:
            print(f"Error sending appointment email: {e}")
            return False
    
    def _create_appointment_email(self, appointment_data):
        """Create appointment confirmation email"""
        doctor_name = appointment_data.get('doctor_name', 'Doctor')
        date = appointment_data.get('date', 'N/A')
        time = appointment_data.get('time', 'N/A')
        
        html = f"""
        <html>
          <body style="font-family: Arial, sans-serif; padding: 20px;">
            <h2 style="color: #4d7cff;">Appointment Confirmed ✅</h2>
            <p>Your appointment has been successfully scheduled.</p>
            <div style="background-color: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0;">
              <p><strong>Doctor:</strong> {doctor_name}</p>
              <p><strong>Date:</strong> {date}</p>
              <p><strong>Time:</strong> {time}</p>
            </div>
            <p>Please arrive 15 minutes early for registration.</p>
            <p>Bring your medical reports and ID.</p>
          </body>
        </html>
        """
        return html
