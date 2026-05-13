"""
Hospital Recommendation Module
Provides hospital recommendations for bone tumor treatment
"""

class HospitalRecommender:
    def __init__(self):
        self.hospitals = self._initialize_hospitals()
    
    def _initialize_hospitals(self):
        """Initialize hospital database"""
        return [
            {
                'name': 'Tata Memorial Hospital',
                'location': 'Mumbai, India',
                'icon': '🏥',
                'specialties': ['Cancer Treatment', 'Orthopedic Oncology', 'Radiation Therapy'],
                'rating': 4.8,
                'description': 'Premier cancer treatment and research center in India',
                'strengths': [
                    'Specialized orthopedic oncology department',
                    'Advanced radiation therapy facilities',
                    'Comprehensive cancer care',
                    'Experienced tumor surgeons'
                ],
                'contact': 'www.tmc.gov.in',
                'best_for': ['osteosarcoma', 'malignant', 'high_risk']
            },
            {
                'name': 'AIIMS (All India Institute of Medical Sciences)',
                'location': 'New Delhi, India',
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Advanced Diagnostics'],
                'rating': 4.9,
                'description': 'Leading multi-specialty medical institution',
                'strengths': [
                    'State-of-the-art diagnostic facilities',
                    'Expert orthopedic surgeons',
                    'Comprehensive cancer treatment',
                    'Research and clinical trials'
                ],
                'contact': 'www.aiims.edu',
                'best_for': ['all_tumors', 'complex_cases']
            },
            {
                'name': 'Apollo Hospitals',
                'location': 'Multiple Locations (Chennai, Delhi, Bangalore)',
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Bone Surgery'],
                'rating': 4.7,
                'description': 'Leading private healthcare network',
                'strengths': [
                    'Advanced medical imaging and CT',
                    'Experienced orthopedic team',
                    'Modern surgical facilities',
                    'Comprehensive post-operative care'
                ],
                'contact': 'www.apollohospitals.com',
                'best_for': ['benign_tumors', 'surgery', 'medium_risk']
            },
            {
                'name': 'Manipal Hospitals',
                'location': 'Bangalore, India',
                'icon': '🏥',
                'specialties': ['Orthopedic Surgery', 'Cancer Care', 'Bone Health'],
                'rating': 4.6,
                'description': 'Multi-specialty healthcare provider',
                'strengths': [
                    'Advanced bone imaging',
                    'Expert orthopedic oncologists',
                    'Minimally invasive surgery',
                    'Rehabilitation services'
                ],
                'contact': 'www.manipalhospitals.com',
                'best_for': ['benign_tumors', 'surgery', 'low_risk']
            },
            {
                'name': 'Fortis Memorial Research Institute',
                'location': 'Gurugram, India',
                'icon': '🏥',
                'specialties': ['Bone Oncology', 'Advanced Surgery', 'Cancer Treatment'],
                'rating': 4.7,
                'description': 'Premium multi-super-specialty hospital',
                'strengths': [
                    'Advanced medical imaging technology',
                    'Robotic-assisted surgeries',
                    'International quality standards',
                    'Personalized cancer care'
                ],
                'contact': 'www.fortishealthcare.com',
                'best_for': ['all_tumors', 'advanced_care']
            },
            {
                'name': 'Christian Medical College (CMC)',
                'location': 'Vellore, India',
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Bone Pathology'],
                'rating': 4.8,
                'description': 'Renowned medical college and hospital',
                'strengths': [
                    'Expert diagnostic pathology',
                    'Affordable quality care',
                    'Research-oriented approach',
                    'Experienced medical team'
                ],
                'contact': 'www.cmch-vellore.edu',
                'best_for': ['all_tumors', 'second_opinion']
            }
        ]
    
    def get_recommendations(self, tumor_type, risk_level):
        """
        Get hospital recommendations based on diagnosis
        
        Args:
            tumor_type: Detected tumor type
            risk_level: Risk level (LOW, MEDIUM, HIGH)
        
        Returns:
            list: Recommended hospitals with details
        """
        tumor_key = tumor_type.lower().replace(' ', '_')
        recommendations = []
        
        for hospital in self.hospitals:
            score = self._calculate_relevance_score(hospital, tumor_key, risk_level)
            if score > 0:
                hospital_copy = hospital.copy()
                hospital_copy['relevance_score'] = score
                hospital_copy['recommendation_reason'] = self._get_recommendation_reason(
                    hospital, tumor_key, risk_level
                )
                recommendations.append(hospital_copy)
        
        # Sort by relevance score
        recommendations.sort(key=lambda x: x['relevance_score'], reverse=True)
        
        # Return top 5 recommendations
        return recommendations[:5]
    
    def _calculate_relevance_score(self, hospital, tumor_key, risk_level):
        """Calculate how relevant a hospital is for the case"""
        score = 50  # Base score
        
        # Check if hospital specializes in the tumor type
        for best_for in hospital['best_for']:
            if best_for in tumor_key or best_for == 'all_tumors':
                score += 30
                break
        
        # Adjust for risk level
        if risk_level == 'HIGH':
            if any(keyword in hospital['best_for'] for keyword in ['osteosarcoma', 'malignant', 'high_risk']):
                score += 20
        
        # Add rating bonus
        score += hospital['rating'] * 5
        
        return score
    
    def _get_recommendation_reason(self, hospital, tumor_key, risk_level):
        """Generate recommendation reason"""
        reasons = []
        
        if risk_level == 'HIGH':
            reasons.append('Excellent for high-risk cases')
        
        if 'osteosarcoma' in tumor_key or 'malignant' in tumor_key:
            if any(spec in ['Cancer Treatment', 'Oncology'] for spec in hospital['specialties']):
                reasons.append('Specialized cancer treatment facilities')
        
        if hospital['rating'] >= 4.7:
            reasons.append('Highly rated by patients')
        
        if not reasons:
            reasons.append('Comprehensive bone tumor care')
        
        return ' | '.join(reasons)
    
    def get_insurance_info(self):
        """Get general insurance information"""
        return {
            'message': 'Most major hospitals accept cashless treatment through insurance',
            'tips': [
                'Verify your insurance coverage before admission',
                'Keep all medical documents for claim processing',
                'Check for cashless facility availability',
                'Understand co-payment requirements'
            ]
        }
