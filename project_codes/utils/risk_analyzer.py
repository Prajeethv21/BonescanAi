"""
Risk Analyzer Module
Analyzes prediction results and determines risk levels for bone tumors
"""

class RiskAnalyzer:
    def __init__(self):
        self.risk_thresholds = {
            'low': 50.0,
            'medium': 80.0,
            'high': 80.0
        }
        
        self.tumor_severity = {
            'osteosarcoma': 'high',
            'giant_cell_tumor': 'medium',
            'osteochondroma': 'low',
            'osteofibroma': 'low',
            'simple_bone_cyst': 'low',
            'multiple_osteochondromas': 'medium',
            'synovial_osteochondroma': 'low',
            'other_mt': 'high',  # malignant
            'other_bt': 'low',   # benign
        }
    
    def analyze_risk(self, tumor_type, confidence):
        """
        Analyze risk level based on tumor type and confidence
        
        Args:
            tumor_type: Detected tumor type
            confidence: Confidence percentage (0-100)
        
        Returns:
            dict: Risk analysis with level, color, and recommendations
        """
        # Normalize tumor type
        tumor_key = tumor_type.lower().replace(' ', '_')
        
        # Check if it's a normal/healthy scan
        is_normal = 'normal' in tumor_key or 'healthy' in tumor_key
        
        if is_normal:
            # Normal bone - no risk!
            return {
                'level': 'HEALTHY',
                'color': '#28a745',  # Green
                'urgency': 'No immediate action required',
                'confidence': round(confidence, 2),
                'tumor_severity': 'none',
                'description': f"Bone structure appears normal with {confidence:.1f}% confidence. If you experience any symptoms, consult a general practitioner for confirmation."
            }
        
        # Get base severity from tumor type
        base_severity = self.tumor_severity.get(tumor_key, 'medium')
        
        # Determine risk level
        if confidence < self.risk_thresholds['low']:
            level = 'LOW'
            color = '#28a745'  # Green
            urgency = 'Monitor regularly'
        elif confidence < self.risk_thresholds['medium']:
            level = 'MEDIUM'
            color = '#ffc107'  # Yellow
            urgency = 'Consult specialist soon'
        else:
            level = 'HIGH'
            color = '#dc3545'  # Red
            urgency = 'Immediate medical attention required'
        
        # Adjust based on tumor severity
        if base_severity == 'high' and level == 'MEDIUM':
            level = 'HIGH'
            color = '#dc3545'
            urgency = 'Immediate medical attention required'
        
        return {
            'level': level,
            'color': color,
            'urgency': urgency,
            'confidence': round(confidence, 2),
            'tumor_severity': base_severity,
            'description': self._get_risk_description(level, tumor_type)
        }
    
    def _get_risk_description(self, level, tumor_type):
        """Get detailed risk description"""
        descriptions = {
            'HEALTHY': f"Bone structure appears normal and healthy. No signs of tumor detected. Maintain good bone health through proper nutrition and exercise.",
            'LOW': f"Low confidence detection of {tumor_type}. Further imaging or follow-up recommended to confirm diagnosis.",
            'MEDIUM': f"Moderate confidence detection of {tumor_type}. Consultation with an orthopedic specialist is recommended for proper evaluation.",
            'HIGH': f"High confidence detection of {tumor_type}. Immediate consultation with an orthopedic oncologist is strongly recommended for treatment planning."
        }
        return descriptions.get(level, "Risk assessment in progress.")
