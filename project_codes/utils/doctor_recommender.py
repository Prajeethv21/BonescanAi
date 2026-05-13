"""
Doctor Recommendation Module
Provides intelligent doctor recommendations based on diagnosis results
"""

class DoctorRecommender:
    def __init__(self):
        self.doctor_database = self._initialize_doctors()
    
    def _initialize_doctors(self):
        """Initialize doctor specialties and their relevance"""
        return {
            'orthopedic_oncologist': {
                'name': 'Orthopedic Oncologist',
                'icon': '🩺',
                'specialization': 'Bone Tumor Specialist',
                'description': 'Expert in diagnosis and treatment of bone tumors and cancers',
                'priority': 1,
                'conditions': ['osteosarcoma', 'other_mt', 'giant_cell_tumor', 'high_risk']
            },
            'orthopedic_surgeon': {
                'name': 'Orthopedic Surgeon',
                'icon': '⚕️',
                'specialization': 'Bone & Joint Specialist',
                'description': 'Specialist in surgical treatment of bone conditions',
                'priority': 2,
                'conditions': ['all_tumors', 'medium_risk']
            },
            'oncologist': {
                'name': 'Medical Oncologist',
                'icon': '💊',
                'specialization': 'Cancer Treatment Specialist',
                'description': 'Expert in chemotherapy and systemic cancer treatment',
                'priority': 2,
                'conditions': ['osteosarcoma', 'other_mt', 'high_risk']
            },
            'radiologist': {
                'name': 'Radiologist',
                'icon': '📡',
                'specialization': 'Medical Imaging Expert',
                'description': 'Specialist in interpreting medical imaging including CT and X-ray',
                'priority': 3,
                'conditions': ['all_tumors', 'confirmation_needed']
            },
            'pathologist': {
                'name': 'Pathologist',
                'icon': '🔬',
                'specialization': 'Tissue Analysis Expert',
                'description': 'Expert in analyzing tissue biopsies for accurate diagnosis',
                'priority': 3,
                'conditions': ['high_risk', 'biopsy_needed']
            }
        }
    
    def get_recommendations(self, tumor_type, risk_level, confidence):
        """
        Get doctor recommendations based on diagnosis
        
        Args:
            tumor_type: Detected tumor type
            risk_level: Risk level (LOW, MEDIUM, HIGH)
            confidence: Confidence percentage
        
        Returns:
            list: Recommended doctors with details
        """
        recommendations = []
        tumor_key = tumor_type.lower().replace(' ', '_')
        
        # Always recommend orthopedic oncologist for malignant tumors
        if any(keyword in tumor_key for keyword in ['osteosarcoma', 'malignant', 'other_mt']) or risk_level == 'HIGH':
            recommendations.append(self._format_doctor('orthopedic_oncologist', 
                'Primary specialist for malignant bone tumors. Immediate consultation recommended.'))
        
        # Recommend orthopedic surgeon for all bone tumors
        recommendations.append(self._format_doctor('orthopedic_surgeon',
            'Essential for surgical evaluation and treatment planning.'))
        
        # Recommend oncologist for malignant cases
        if any(keyword in tumor_key for keyword in ['osteosarcoma', 'malignant', 'other_mt']):
            recommendations.append(self._format_doctor('oncologist',
                'Required for chemotherapy planning and systemic treatment.'))
        
        # Always recommend radiologist for imaging review
        recommendations.append(self._format_doctor('radiologist',
            'For detailed analysis of medical imaging findings and additional imaging if needed.'))
        
        # Recommend pathologist for high-risk cases
        if risk_level in ['HIGH', 'MEDIUM'] and confidence > 70:
            recommendations.append(self._format_doctor('pathologist',
                'May be needed for biopsy analysis to confirm diagnosis.'))
        
        # Sort by priority
        recommendations.sort(key=lambda x: x['priority'])
        
        return recommendations
    
    def get_normal_scan_doctors(self, confidence):
        """
        Get doctor recommendations for normal/healthy bone scans
        
        Args:
            confidence: Confidence percentage of normal diagnosis
            
        Returns:
            list: General practitioners and confirmation doctors
        """
        recommendations = []
        
        # Add general practitioner
        recommendations.append({
            'name': 'General Practitioner (GP)',
            'icon': '👨‍⚕️',
            'specialization': 'Primary Care Physician',
            'description': 'Your primary care doctor for routine health monitoring',
            'priority': 1,
            'reason': 'Can confirm AI results and provide routine bone health advice. Ideal for follow-up if you have any symptoms.'
        })
        
        # Add radiologist for confirmation if confidence is not very high
        if confidence < 95:
            recommendations.append({
                'name': 'Radiologist',
                'icon': '📡',
                'specialization': 'Medical Imaging Expert',
                'description': 'Specialist in interpreting medical imaging',
                'priority': 2,
                'reason': 'Can provide expert confirmation of the normal bone structure and review imaging quality.'
            })
        
        # Add orthopedic consultant for symptoms
        recommendations.append({
            'name': 'Orthopedic Consultant',
            'icon': '⚕️',
            'specialization': 'Bone & Joint Specialist',
            'description': 'Specialist in bone and joint health',
            'priority': 3,
            'reason': 'Consult only if you experience persistent pain, swelling, or other bone-related symptoms.'
        })
        
        return recommendations
    
    def _format_doctor(self, doctor_key, reason):
        """Format doctor information"""
        doctor = self.doctor_database[doctor_key].copy()
        doctor['reason'] = reason
        return doctor
    
    def get_consultation_steps(self, risk_level):
        """Get recommended consultation steps"""
        steps = {
            'HIGH': [
                'Schedule immediate appointment with orthopedic oncologist',
                'Bring all medical records and imaging results',
                'Request urgent biopsy if recommended',
                'Discuss treatment options and timeline',
                'Consider getting a second opinion'
            ],
            'MEDIUM': [
                'Schedule appointment with orthopedic specialist within 1-2 weeks',
                'Prepare list of symptoms and medical history',
                'Discuss need for additional imaging or tests',
                'Ask about treatment options',
                'Follow up as recommended'
            ],
            'LOW': [
                'Schedule routine consultation with orthopedic doctor',
                'Monitor for any changes in symptoms',
                'Discuss imaging findings',
                'Follow preventive care recommendations',
                'Schedule regular follow-up imaging'
            ],
            'HEALTHY': [
                'Maintain regular health checkups with your GP',
                'Continue healthy lifestyle and bone health practices',
                'Consult doctor if you develop any symptoms (pain, swelling, etc.)',
                'Keep this scan for future reference',
                'No immediate medical action required'
            ]
        }
        return steps.get(risk_level, steps['MEDIUM'])    
    def get_specialized_consultation_doctors(self, is_urgent=False):
        """
        Get specialized diagnostic doctors for uncertain/low-confidence cases
        
        Args:
            is_urgent: Whether this is an urgent referral
        
        Returns:
            list: Specialized doctors for diagnostic consultation
        """
        recommendations = []
        
        # Prioritize radiologist for uncertain imaging
        recommendations.append(self._format_doctor('radiologist',
            '⚠️ URGENT: Expert radiologist review required for accurate diagnosis. ' +
            'The AI detection confidence is below threshold - professional interpretation is essential.'))
        
        # Add orthopedic surgeon for clinical correlation
        recommendations.append(self._format_doctor('orthopedic_surgeon',
            'Clinical examination needed to correlate with imaging findings and symptoms.'))
        
        # Add orthopedic oncologist if potentially serious
        if is_urgent:
            recommendations.append(self._format_doctor('orthopedic_oncologist',
                'Specialized evaluation recommended to rule out malignant conditions.'))
        
        # Add pathologist for potential biopsy
        recommendations.append(self._format_doctor('pathologist',
            'May be required if biopsy is recommended for definitive diagnosis.'))
        
        return recommendations