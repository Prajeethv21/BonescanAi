from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os

class MedicalReportGenerator:
    def __init__(self, output_folder):
        self.output_folder = output_folder
        os.makedirs(output_folder, exist_ok=True)
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles for medical reports"""
        
        # Custom Title Style
        if 'CustomTitle' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='CustomTitle',
                parent=self.styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#0d47a1'),
                spaceAfter=30,
                alignment=TA_CENTER,
                fontName='Helvetica-Bold'
            ))
        
        # Custom Heading Style
        if 'CustomHeading' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='CustomHeading',
                parent=self.styles['Heading2'],
                fontSize=16,
                textColor=colors.HexColor('#1565c0'),
                spaceAfter=12,
                spaceBefore=12,
                fontName='Helvetica-Bold'
            ))
        
        # Custom Body Text Style
        if 'CustomBody' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='CustomBody',
                parent=self.styles['BodyText'],
                fontSize=11,
                textColor=colors.HexColor('#263238'),
                alignment=TA_JUSTIFY,
                spaceAfter=12,
                leading=14
            ))
        
        # Diagnosis Result Style
        if 'DiagnosisResult' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='DiagnosisResult',
                parent=self.styles['Normal'],
                fontSize=18,
                textColor=colors.HexColor('#0d47a1'),
                alignment=TA_CENTER,
                spaceAfter=20,
                fontName='Helvetica-Bold'
            ))
        
        # Warning/Disclaimer Style
        if 'Warning' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='Warning',
                parent=self.styles['BodyText'],
                fontSize=10,
                textColor=colors.HexColor('#f44336'),
                alignment=TA_CENTER,
                spaceAfter=12,
                fontName='Helvetica-Bold'
            ))
        
        # Footer Style
        if 'Footer' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='Footer',
                parent=self.styles['Normal'],
                fontSize=9,
                textColor=colors.grey,
                alignment=TA_CENTER
            ))

    def generate_report(self, image_path, result_data, patient_info=None):
        """
        Generate a comprehensive medical report
        
        Args:
            image_path: Path to the medical image
            result_data: Dictionary containing diagnosis results
            patient_info: Optional dictionary with patient information
        
        Returns:
            Path to generated PDF report
        """
        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"medical_report_{timestamp}.pdf"
        report_path = os.path.join(self.output_folder, report_filename)
        
        # Create PDF document
        doc = SimpleDocTemplate(
            report_path,
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=72
        )
        
        # Container for report elements
        story = []
        
        # Add header
        story.extend(self._create_header())
        
        # Add patient info if provided
        if patient_info:
            story.extend(self._create_patient_info(patient_info))
        
        # Add diagnosis section
        story.extend(self._create_diagnosis_section(result_data))
        
        # Add medical image
        if os.path.exists(image_path):
            story.extend(self._add_medical_image(image_path))
        
        # Add detailed analysis
        story.extend(self._create_detailed_analysis(result_data))
        
        # Add recommendations
        story.extend(self._create_recommendations(result_data))
        
        # Add disclaimer
        story.extend(self._create_disclaimer())
        
        # Build PDF
        doc.build(story)
        
        return report_path
    
    def _create_header(self):
        """Create report header"""
        elements = []
        
        # Title
        title = Paragraph(
            "BONE TUMOR DETECTION REPORT",
            self.styles['CustomTitle']
        )
        elements.append(title)
        elements.append(Spacer(1, 0.2*inch))
        
        # Report metadata
        report_date = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        metadata = Paragraph(
            f"<b>Report Generated:</b> {report_date}",
            self.styles['CustomBody']
        )
        elements.append(metadata)
        elements.append(Spacer(1, 0.3*inch))
        
        return elements
    
    def _create_patient_info(self, patient_info):
        """Create patient information section"""
        elements = []
        
        # Section heading
        heading = Paragraph("Patient Information", self.styles['CustomHeading'])
        elements.append(heading)
        
        # Patient details table
        patient_data = [
            ["Patient ID:", patient_info.get('id', 'N/A')],
            ["Name:", patient_info.get('name', 'N/A')],
            ["Age:", str(patient_info.get('age', 'N/A'))],
            ["Gender:", patient_info.get('gender', 'N/A')],
            ["Date of Scan:", patient_info.get('scan_date', 'N/A')]
        ]
        
        table = Table(patient_data, colWidths=[2*inch, 4*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e3f2fd')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#263238')),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cfd8dc'))
        ]))
        
        elements.append(table)
        elements.append(Spacer(1, 0.3*inch))
        
        return elements
    
    def _create_diagnosis_section(self, result_data):
        """Create diagnosis results section"""
        elements = []
        
        # Section heading
        heading = Paragraph("Diagnosis Results", self.styles['CustomHeading'])
        elements.append(heading)
        elements.append(Spacer(1, 0.1*inch))
        
        # Main diagnosis
        diagnosis = result_data.get('prediction', 'Unknown')
        confidence = result_data.get('confidence', 0)
        
        # Color code based on diagnosis
        if 'Tumor' in diagnosis or 'Cancer' in diagnosis:
            diagnosis_color = '#f44336'  # Red
        else:
            diagnosis_color = '#4caf50'  # Green
        
        diagnosis_text = f"""
        <para alignment="center" fontSize="20" textColor="{diagnosis_color}">
            <b>{diagnosis}</b>
        </para>
        """
        elements.append(Paragraph(diagnosis_text, self.styles['Normal']))
        elements.append(Spacer(1, 0.1*inch))
        
        # Confidence level
        confidence_text = f"""
        <para alignment="center" fontSize="14">
            Confidence Level: <b>{confidence:.1f}%</b>
        </para>
        """
        elements.append(Paragraph(confidence_text, self.styles['CustomBody']))
        elements.append(Spacer(1, 0.2*inch))
        
        # Risk assessment
        risk_level = self._determine_risk_level(result_data)
        risk_color = self._get_risk_color(risk_level)
        
        risk_text = f"""
        <para alignment="center" fontSize="12" textColor="{risk_color}">
            Risk Level: <b>{risk_level}</b>
        </para>
        """
        elements.append(Paragraph(risk_text, self.styles['Normal']))
        elements.append(Spacer(1, 0.3*inch))
        
        return elements
    
    def _add_medical_image(self, image_path):
        """Add medical image to report"""
        elements = []
        
        # Section heading
        heading = Paragraph("Medical Image Analysis", self.styles['CustomHeading'])
        elements.append(heading)
        elements.append(Spacer(1, 0.1*inch))
        
        # Add image
        try:
            img = Image(image_path, width=4*inch, height=4*inch)
            img.hAlign = 'CENTER'
            elements.append(img)
        except Exception as e:
            error_text = Paragraph(
                f"<i>Image could not be loaded: {str(e)}</i>",
                self.styles['CustomBody']
            )
            elements.append(error_text)
        
        elements.append(Spacer(1, 0.2*inch))
        
        return elements
    
    def _create_detailed_analysis(self, result_data):
        """Create detailed analysis section"""
        elements = []
        
        # Section heading
        heading = Paragraph("Detailed Analysis", self.styles['CustomHeading'])
        elements.append(heading)
        
        # Probability breakdown
        probabilities = result_data.get('probabilities', {})
        
        prob_data = [
            ['Classification', 'Probability'],
            ['No Tumor', f"{probabilities.get('no_tumor', 0):.2f}%"],
            ['Tumor Present', f"{probabilities.get('tumor', 0):.2f}%"]
        ]
        
        prob_table = Table(prob_data, colWidths=[3*inch, 2*inch])
        prob_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0d47a1')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 11),
            ('TOPPADDING', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ]))
        
        elements.append(prob_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Analysis notes
        notes = self._generate_analysis_notes(result_data)
        notes_para = Paragraph(notes, self.styles['CustomBody'])
        elements.append(notes_para)
        elements.append(Spacer(1, 0.3*inch))
        
        return elements
    
    def _create_recommendations(self, result_data):
        """Create recommendations section"""
        elements = []
        
        # Section heading
        heading = Paragraph("Medical Recommendations", self.styles['CustomHeading'])
        elements.append(heading)
        
        # Get recommendations based on diagnosis
        recommendations = self._generate_recommendations(result_data)
        
        for i, recommendation in enumerate(recommendations, 1):
            rec_text = f"<b>{i}.</b> {recommendation}"
            rec_para = Paragraph(rec_text, self.styles['CustomBody'])
            elements.append(rec_para)
            elements.append(Spacer(1, 0.1*inch))
        
        elements.append(Spacer(1, 0.2*inch))
        
        return elements
    
    def _create_disclaimer(self):
        """Create medical disclaimer section"""
        elements = []
        
        elements.append(Spacer(1, 0.5*inch))
        
        # Disclaimer heading
        heading = Paragraph("IMPORTANT MEDICAL DISCLAIMER", self.styles['Warning'])
        elements.append(heading)
        
        # Disclaimer text
        disclaimer_text = """
        This report is generated by an AI-powered diagnostic assistance system 
        for educational and research purposes only. The results should NOT be 
        used as the sole basis for medical diagnosis or treatment decisions. 
        Always consult with qualified healthcare professionals and medical 
        specialists for proper diagnosis, treatment planning, and medical advice.
        """
        
        disclaimer_para = Paragraph(disclaimer_text, self.styles['CustomBody'])
        elements.append(disclaimer_para)
        
        elements.append(Spacer(1, 0.3*inch))
        
        # Footer
        footer_text = f"""
        Report generated by Bone Tumor Detection System | 
        Date: {datetime.now().strftime("%Y-%m-%d")} | 
        This is a computer-generated report
        """
        footer_para = Paragraph(footer_text, self.styles['Footer'])
        elements.append(footer_para)
        
        return elements
    
    def _determine_risk_level(self, result_data):
        """Determine risk level based on results"""
        prediction = result_data.get('prediction', '')
        confidence = result_data.get('confidence', 0)
        
        if 'No Tumor' in prediction or 'Normal' in prediction:
            return 'LOW'
        elif confidence >= 90:
            return 'HIGH'
        elif confidence >= 70:
            return 'MEDIUM'
        else:
            return 'UNCERTAIN'
    
    def _get_risk_color(self, risk_level):
        """Get color code for risk level"""
        risk_colors = {
            'HIGH': '#f44336',      # Red
            'MEDIUM': '#ff9800',    # Orange
            'LOW': '#4caf50',       # Green
            'UNCERTAIN': '#2196f3'  # Blue
        }
        return risk_colors.get(risk_level, '#607d8b')
    
    def _generate_analysis_notes(self, result_data):
        """Generate analysis notes based on results"""
        prediction = result_data.get('prediction', '')
        confidence = result_data.get('confidence', 0)
        
        if 'Tumor' in prediction or 'Cancer' in prediction:
            return f"""
            The AI analysis has detected potential abnormalities consistent with tumor 
            characteristics in the provided medical image with {confidence:.1f}% confidence. 
            This finding requires immediate attention from a qualified oncologist or 
            orthopedic surgeon. Further diagnostic tests including biopsy, additional 
            imaging studies, and comprehensive clinical evaluation are strongly recommended 
            to confirm the diagnosis and determine the appropriate treatment plan.
            """
        else:
            return f"""
            The AI analysis indicates no significant abnormalities or tumor characteristics 
            detected in the provided medical image with {confidence:.1f}% confidence. However, 
            this does not rule out the presence of early-stage conditions that may not be 
            visible in current imaging. Regular monitoring and follow-up scans are recommended 
            as per standard medical protocols. Consult with your healthcare provider for 
            personalized advice and screening schedules.
            """
    
    def _generate_recommendations(self, result_data):
        """Generate medical recommendations based on diagnosis"""
        prediction = result_data.get('prediction', '')
        
        if 'Tumor' in prediction or 'Cancer' in prediction:
            return [
                "Immediate consultation with an oncologist or orthopedic surgeon specializing in bone tumors",
                "Schedule comprehensive diagnostic tests including biopsy and advanced imaging (CT, PET scan)",
                "Obtain a second opinion from a specialized cancer center or teaching hospital",
                "Discuss treatment options including surgery, chemotherapy, radiation therapy, or combination approaches",
                "Consider genetic counseling if there is a family history of cancer",
                "Maintain detailed medical records and imaging studies for treatment planning",
                "Seek support from cancer support groups and patient advocacy organizations"
            ]
        else:
            return [
                "Continue regular medical check-ups and screening as recommended by your healthcare provider",
                "Maintain a healthy lifestyle including proper nutrition and regular exercise",
                "Schedule follow-up medical imaging according to your doctor's recommendations",
                "Report any new symptoms such as unexplained pain, swelling, or limited mobility immediately",
                "Keep detailed records of all medical imaging and test results",
                "Discuss your family medical history with your healthcare provider",
                "Consider preventive measures and risk factor assessment with your doctor"
            ]
    
    def generate_comparison_report(self, image1_path, image2_path, result1_data, result2_data):
        """Generate comparison report for two medical images"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"comparison_report_{timestamp}.pdf"
        report_path = os.path.join(self.output_folder, report_filename)
        
        doc = SimpleDocTemplate(report_path, pagesize=letter)
        story = []
        
        # Header
        title = Paragraph("MEDICAL IMAGE COMPARISON REPORT", self.styles['CustomTitle'])
        story.append(title)
        story.append(Spacer(1, 0.3*inch))
        
        # First scan
        story.append(Paragraph("First Medical Image", self.styles['CustomHeading']))
        story.extend(self._create_diagnosis_section(result1_data))
        if os.path.exists(image1_path):
            story.extend(self._add_medical_image(image1_path))
        
        story.append(PageBreak())
        
        # Second scan
        story.append(Paragraph("Second Medical Image", self.styles['CustomHeading']))
        story.extend(self._create_diagnosis_section(result2_data))
        if os.path.exists(image2_path):
            story.extend(self._add_medical_image(image2_path))
        
        # Comparison summary
        story.append(PageBreak())
        story.append(Paragraph("Comparison Summary", self.styles['CustomHeading']))
        
        summary_text = f"""
        <b>Scan 1:</b> {result1_data.get('prediction', 'N/A')} 
        (Confidence: {result1_data.get('confidence', 0):.1f}%)<br/>
        <b>Scan 2:</b> {result2_data.get('prediction', 'N/A')} 
        (Confidence: {result2_data.get('confidence', 0):.1f}%)<br/><br/>
        Both scans have been analyzed independently. Consult with your healthcare 
        provider to discuss the clinical significance of these findings in the context 
        of your complete medical history.
        """
        story.append(Paragraph(summary_text, self.styles['CustomBody']))
        
        # Disclaimer
        story.extend(self._create_disclaimer())
        
        doc.build(story)
        return report_path