"""
Patient Education Hub
Educational content about bone tumors
"""

class EducationHub:
    """Provides educational content about bone tumors"""
    
    def __init__(self):
        self.tumor_info = {
            'osteosarcoma': {
                'name': 'Osteosarcoma',
                'type': 'Malignant (Cancerous)',
                'description': 'Osteosarcoma is the most common type of bone cancer, typically occurring in children and young adults. It usually develops in the long bones of the arms and legs.',
                'symptoms': [
                    'Bone pain that worsens at night',
                    'Swelling near the affected bone',
                    'Fractures with minimal trauma',
                    'Limping (if leg is affected)',
                    'Limited range of motion',
                    'Fatigue and unexplained weight loss'
                ],
                'causes': [
                    'Rapid bone growth during adolescence',
                    'Previous radiation therapy',
                    'Certain genetic conditions (e.g., Li-Fraumeni syndrome)',
                    'Paget\'s disease of bone'
                ],
                'treatment': [
                    'Chemotherapy (before and after surgery)',
                    'Surgery to remove tumor',
                    'Limb-salvage surgery or amputation',
                    'Radiation therapy (in some cases)',
                    'Targeted therapy',
                    'Rehabilitation and physical therapy'
                ],
                'prognosis': 'With early detection and aggressive treatment, 5-year survival rate is approximately 60-70% for localized osteosarcoma.',
                'prevention': 'Most cases cannot be prevented. Regular check-ups and early detection are crucial.',
                'icon': '🦴',
                'severity': 'high'
            },
            'osteochondroma': {
                'name': 'Osteochondroma',
                'type': 'Benign (Non-cancerous)',
                'description': 'Osteochondroma is the most common benign bone tumor, usually appearing during childhood or adolescence. It consists of bone and cartilage.',
                'symptoms': [
                    'Hard, painless lump near a joint',
                    'Pain if the tumor presses on nerves',
                    'Limited joint movement',
                    'May be asymptomatic and discovered incidentally'
                ],
                'causes': [
                    'Abnormal bone and cartilage growth',
                    'May be hereditary (hereditary multiple exostoses)',
                    'Develops during skeletal growth'
                ],
                'treatment': [
                    'Observation (if asymptomatic)',
                    'Surgical removal if causing symptoms',
                    'Surgery if rapid growth occurs',
                    'Regular monitoring'
                ],
                'prognosis': 'Excellent prognosis. Less than 1% chance of malignant transformation.',
                'prevention': 'Cannot be prevented, but regular monitoring helps detect any changes early.',
                'icon': '🔵',
                'severity': 'low'
            },
            'giant_cell_tumor': {
                'name': 'Giant Cell Tumor',
                'type': 'Benign but Aggressive',
                'description': 'Giant cell tumors are usually benign but can be locally aggressive. They commonly occur in the ends of long bones near joints in young adults.',
                'symptoms': [
                    'Joint pain and swelling',
                    'Limited joint mobility',
                    'Bone fractures',
                    'Tenderness over the tumor',
                    'Gradual onset of symptoms'
                ],
                'causes': [
                    'Unknown exact cause',
                    'More common in women than men',
                    'Typically occurs after skeletal maturity',
                    'Peak incidence in 20-40 years'
                ],
                'treatment': [
                    'Surgery (curettage and bone grafting)',
                    'Denosumab (targeted therapy)',
                    'Wide surgical excision',
                    'Cryotherapy during surgery',
                    'Joint replacement (if extensive)',
                    'Regular follow-up for recurrence'
                ],
                'prognosis': 'Good prognosis with proper treatment. Recurrence rate 10-20%. Rarely metastasizes to lungs.',
                'prevention': 'No known prevention methods. Early detection and treatment reduce complications.',
                'icon': '🟡',
                'severity': 'medium'
            },
            'simple_bone_cyst': {
                'name': 'Simple Bone Cyst',
                'type': 'Benign (Non-cancerous)',
                'description': 'Simple bone cysts are fluid-filled cavities in bones, most common in children and adolescents. They typically occur in the upper arm or thighbone.',
                'symptoms': [
                    'Often asymptomatic',
                    'Discovered after fracture through cyst',
                    'Pain if fracture occurs',
                    'Mild swelling',
                    'Weakening of bone'
                ],
                'causes': [
                    'Exact cause unknown',
                    'May be due to abnormal bone growth',
                    'Vascular obstruction theories',
                    'More common in growing children'
                ],
                'treatment': [
                    'Observation (if small and stable)',
                    'Steroid injections',
                    'Curettage and bone grafting',
                    'Bone marrow injection',
                    'Decompression and drainage',
                    'Surgery for large or unstable cysts'
                ],
                'prognosis': 'Excellent prognosis. Many cysts resolve spontaneously after skeletal maturity.',
                'prevention': 'Cannot be prevented. Regular monitoring during growth years is helpful.',
                'icon': '🔷',
                'severity': 'low'
            },
            'osteofibroma': {
                'name': 'Osteofibroma',
                'type': 'Benign (Non-cancerous)',
                'description': 'Osteofibroma is a rare benign bone tumor composed of fibrous tissue and bone. It typically occurs in long bones.',
                'symptoms': [
                    'Bone pain',
                    'Swelling',
                    'Tenderness',
                    'Possible deformity',
                    'May be asymptomatic'
                ],
                'causes': [
                    'Unknown exact cause',
                    'Related to abnormal bone development',
                    'More common in young adults'
                ],
                'treatment': [
                    'Surgical removal',
                    'Observation if small',
                    'Regular monitoring',
                    'Pain management'
                ],
                'prognosis': 'Excellent with surgical treatment. Recurrence is rare.',
                'prevention': 'No known prevention. Early detection important.',
                'icon': '🟢',
                'severity': 'low'
            },
            'multiple_osteochondromas': {
                'name': 'Multiple Osteochondromas',
                'type': 'Benign but Multiple',
                'description': 'A hereditary condition causing multiple osteochondromas throughout the skeleton. Also called hereditary multiple exostoses (HME).',
                'symptoms': [
                    'Multiple bony bumps',
                    'Short stature',
                    'Limb deformities',
                    'Joint pain and stiffness',
                    'Nerve compression symptoms',
                    'Unequal limb lengths'
                ],
                'causes': [
                    'Genetic mutations (EXT1 or EXT2 genes)',
                    'Autosomal dominant inheritance',
                    'Abnormal cartilage development'
                ],
                'treatment': [
                    'Regular monitoring',
                    'Surgical removal of symptomatic tumors',
                    'Corrective surgery for deformities',
                    'Physical therapy',
                    'Genetic counseling',
                    'Screening for malignant transformation'
                ],
                'prognosis': 'Generally good. 1-5% risk of malignant transformation. Regular monitoring essential.',
                'prevention': 'Genetic condition cannot be prevented. Genetic counseling for family planning.',
                'icon': '🔴',
                'severity': 'medium'
            },
            'synovial_osteochondroma': {
                'name': 'Synovial Osteochondroma',
                'type': 'Benign (Non-cancerous)',
                'description': 'A rare benign condition where cartilaginous or bony bodies develop in joints or tendon sheaths.',
                'symptoms': [
                    'Joint pain',
                    'Swelling',
                    'Joint stiffness',
                    'Clicking or locking sensation',
                    'Limited range of motion'
                ],
                'causes': [
                    'Chronic joint irritation',
                    'Previous joint trauma',
                    'Osteoarthritis',
                    'Metaplasia of synovial tissue'
                ],
                'treatment': [
                    'Arthroscopic removal',
                    'Open surgery for large lesions',
                    'Physical therapy',
                    'Pain management',
                    'Synovectomy if extensive'
                ],
                'prognosis': 'Good prognosis with surgical removal. Recurrence possible.',
                'prevention': 'Joint protection and injury prevention may help reduce risk.',
                'icon': '🟣',
                'severity': 'low'
            },
            'other_bt': {
                'name': 'Other Benign Tumors',
                'type': 'Various Benign Types',
                'description': 'Category includes various rare benign bone tumors such as enchondroma, chondromyxoid fibroma, and others.',
                'symptoms': [
                    'Variable depending on specific type',
                    'Pain or swelling',
                    'May be asymptomatic',
                    'Discovered incidentally'
                ],
                'causes': [
                    'Various causes depending on type',
                    'Often unknown'
                ],
                'treatment': [
                    'Observation or surgical removal',
                    'Treatment varies by specific diagnosis',
                    'Regular monitoring'
                ],
                'prognosis': 'Generally excellent for benign tumors.',
                'prevention': 'No specific prevention methods.',
                'icon': '⚪',
                'severity': 'low'
            },
            'other_mt': {
                'name': 'Other Malignant Tumors',
                'type': 'Various Malignant Types',
                'description': 'Category includes rare malignant bone tumors such as Ewing sarcoma, chondrosarcoma, and others.',
                'symptoms': [
                    'Persistent bone pain',
                    'Swelling and tenderness',
                    'Fractures',
                    'Weight loss and fatigue',
                    'Fever (in some types)'
                ],
                'causes': [
                    'Varies by specific cancer type',
                    'Genetic factors',
                    'Previous radiation exposure'
                ],
                'treatment': [
                    'Chemotherapy',
                    'Surgery',
                    'Radiation therapy',
                    'Targeted therapy',
                    'Multidisciplinary approach'
                ],
                'prognosis': 'Varies significantly by specific tumor type and stage.',
                'prevention': 'Limited prevention options. Early detection crucial.',
                'icon': '🔴',
                'severity': 'high'
            }
        }
    
    def get_tumor_info(self, tumor_type):
        """Get detailed information about a specific tumor type"""
        tumor_key = tumor_type.lower().replace(' ', '_')
        return self.tumor_info.get(tumor_key, None)
    
    def get_all_tumors(self):
        """Get information about all tumor types"""
        return self.tumor_info
    
    def get_tumors_by_severity(self, severity):
        """Get tumors filtered by severity (low, medium, high)"""
        return {
            key: info for key, info in self.tumor_info.items()
            if info['severity'] == severity
        }
    
    def get_general_bone_health_tips(self):
        """Get general bone health tips"""
        return {
            'diet': [
                'Consume calcium-rich foods (dairy, leafy greens)',
                'Get adequate Vitamin D (sunlight, fortified foods)',
                'Eat protein for bone strength',
                'Limit caffeine and alcohol',
                'Stay hydrated'
            ],
            'lifestyle': [
                'Regular weight-bearing exercise',
                'Maintain healthy body weight',
                'Avoid smoking',
                'Practice fall prevention',
                'Get regular check-ups'
            ],
            'warning_signs': [
                'Persistent bone pain',
                'Unexplained swelling',
                'Fractures from minor trauma',
                'Limited joint mobility',
                'Visible lumps or bumps',
                'Unexplained weight loss'
            ],
            'when_to_see_doctor': [
                'Persistent pain lasting more than 2 weeks',
                'Pain that worsens at night',
                'Swelling that doesn\'t improve',
                'New lumps or bumps on bones',
                'Fracture from minor injury',
                'Family history of bone tumors'
            ]
        }
    
    def get_faq(self):
        """Get frequently asked questions"""
        return [
            {
                'question': 'Are all bone tumors cancerous?',
                'answer': 'No. Most bone tumors are benign (non-cancerous). However, some can be malignant and require aggressive treatment.'
            },
            {
                'question': 'What age group is most affected by bone tumors?',
                'answer': 'Many benign bone tumors occur in children and adolescents during growth spurts. Malignant bone cancers like osteosarcoma are also more common in young people.'
            },
            {
                'question': 'Can bone tumors spread to other parts of the body?',
                'answer': 'Benign tumors do not spread. Malignant bone cancers can metastasize, most commonly to the lungs.'
            },
            {
                'question': 'How are bone tumors diagnosed?',
                'answer': 'Diagnosis involves medical imaging (X-rays, CT, MRI), blood tests, and often a biopsy to determine if the tumor is benign or malignant.'
            },
            {
                'question': 'Can bone tumors be prevented?',
                'answer': 'Most bone tumors cannot be prevented as their causes are often unknown. However, avoiding radiation exposure and maintaining bone health can help reduce risks.'
            },
            {
                'question': 'Is surgery always necessary for bone tumors?',
                'answer': 'Not always. Small, asymptomatic benign tumors may only require observation. Treatment depends on the type, size, location, and symptoms.'
            },
            {
                'question': 'What is the recovery time after bone tumor surgery?',
                'answer': 'Recovery varies widely depending on the procedure. Simple removals may take weeks, while major surgeries with reconstruction can take months of rehabilitation.'
            },
            {
                'question': 'Can bone tumors recur after treatment?',
                'answer': 'Some tumors, especially giant cell tumors, can recur. Regular follow-up monitoring is essential to detect recurrence early.'
            }
        ]

# Global instance
education_hub = EducationHub()
