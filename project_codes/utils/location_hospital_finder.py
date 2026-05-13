"""
Location-Based Hospital Finder
Finds nearest hospitals based on user location
"""

import math
import json

class LocationBasedHospitalFinder:
    """Find hospitals based on user location"""
    
    def __init__(self):
        self.hospitals_with_location = self._initialize_hospitals()
    
    def _initialize_hospitals(self):
        """Initialize hospital database with location coordinates and detailed doctor information"""
        return [
            {
                'id': 'hosp001',
                'name': 'Tata Memorial Hospital',
                'city': 'Mumbai',
                'location': 'Parel, Mumbai, Maharashtra',
                'latitude': 19.0176,
                'longitude': 72.8561,
                'icon': '🏥',
                'specialties': ['Cancer Treatment', 'Orthopedic Oncology', 'Radiation Therapy'],
                'rating': 4.8,
                'description': 'Premier cancer treatment and research center in India',
                'contact': {
                    'phone': '+91-22-2417-7000',
                    'email': 'contact@tmc.gov.in',
                    'website': 'www.tmc.gov.in'
                },
                'facilities': [
                    'Advanced MRI & CT Scan',
                    'PET Scan',
                    'Radiation Therapy',
                    'Surgical Oncology',
                    'Chemotherapy Unit',
                    'ICU & Critical Care'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 8:00 PM',
                'doctors': [
                    {
                        'id': 'doc001',
                        'name': 'Dr. Rajesh Kumar',
                        'specialization': 'Orthopedic Oncologist',
                        'qualification': 'MBBS, MD, DNB',
                        'experience': '15 years',
                        'rating': 4.9,
                        'available_days': ['Monday', 'Wednesday', 'Friday'],
                        'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00', '16:00'],
                        'consultation_fee': 1500,
                        'languages': ['English', 'Hindi', 'Marathi']
                    },
                    {
                        'id': 'doc002',
                        'name': 'Dr. Anjali Mehta',
                        'specialization': 'Medical Oncologist',
                        'qualification': 'MBBS, MD (Oncology)',
                        'experience': '12 years',
                        'rating': 4.7,
                        'available_days': ['Tuesday', 'Thursday', 'Saturday'],
                        'timeslots': ['09:00', '10:00', '11:00', '15:00', '16:00'],
                        'consultation_fee': 1200,
                        'languages': ['English', 'Hindi']
                    }
                ]
            },
            {
                'id': 'hosp002',
                'name': 'AIIMS (All India Institute of Medical Sciences)',
                'city': 'Delhi',
                'location': 'Ansari Nagar, New Delhi',
                'latitude': 28.5672,
                'longitude': 77.2100,
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Advanced Diagnostics'],
                'rating': 4.9,
                'description': 'Leading multi-specialty medical institution',
                'contact': {
                    'phone': '+91-11-2658-8500',
                    'email': 'director@aiims.edu',
                    'website': 'www.aiims.edu'
                },
                'facilities': [
                    '3T MRI Scanner',
                    'Digital X-Ray',
                    'Advanced CT Scan',
                    'Nuclear Medicine',
                    '24/7 Emergency',
                    'Blood Bank'
                ],
                'emergency_available': True,
                'visiting_hours': '9:00 AM - 7:00 PM',
                'doctors': [
                    {
                        'id': 'doc003',
                        'name': 'Dr. Priya Sharma',
                        'specialization': 'Orthopedic Surgeon',
                        'qualification': 'MBBS, MS (Ortho)',
                        'experience': '18 years',
                        'rating': 4.9,
                        'available_days': ['Monday', 'Tuesday', 'Thursday', 'Friday'],
                        'timeslots': ['09:30', '10:30', '11:30', '14:30', '15:30'],
                        'consultation_fee': 800,
                        'languages': ['English', 'Hindi', 'Punjabi']
                    },
                    {
                        'id': 'doc004',
                        'name': 'Dr. Vikram Singh',
                        'specialization': 'Radiologist',
                        'qualification': 'MBBS, MD (Radiology)',
                        'experience': '10 years',
                        'rating': 4.6,
                        'available_days': ['Monday', 'Wednesday', 'Friday'],
                        'timeslots': ['10:00', '11:00', '12:00', '15:00', '16:00'],
                        'consultation_fee': 700,
                        'languages': ['English', 'Hindi']
                    }
                ]
            },
            {
                'id': 'hosp003',
                'name': 'Apollo Hospitals',
                'city': 'Chennai',
                'location': 'Greams Road, Chennai, Tamil Nadu',
                'latitude': 13.0569,
                'longitude': 80.2497,
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Bone Surgery'],
                'rating': 4.7,
                'description': 'Leading private healthcare network',
                'contact': {
                    'phone': '+91-44-2829-3333',
                    'email': 'chennai@apollohospitals.com',
                    'website': 'www.apollohospitals.com'
                },
                'facilities': [
                    'Robotic Surgery',
                    'Advanced Imaging',
                    'Bone Density Scan',
                    'Minimally Invasive Surgery',
                    'Rehabilitation Center',
                    'Pharmacy'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 8:00 PM',
                'doctors': [
                    {
                        'id': 'doc005',
                        'name': 'Dr. Arun Patel',
                        'specialization': 'Oncologist',
                        'qualification': 'MBBS, DM (Oncology)',
                        'experience': '14 years',
                        'rating': 4.8,
                        'available_days': ['Monday', 'Tuesday', 'Thursday', 'Friday'],
                        'timeslots': ['10:00', '11:00', '12:00', '15:00', '16:00'],
                        'consultation_fee': 1000,
                        'languages': ['English', 'Tamil', 'Hindi']
                    },
                    {
                        'id': 'doc006',
                        'name': 'Dr. Lakshmi Krishnan',
                        'specialization': 'Orthopedic Surgeon',
                        'qualification': 'MBBS, MS, MCh (Ortho)',
                        'experience': '16 years',
                        'rating': 4.7,
                        'available_days': ['Tuesday', 'Wednesday', 'Saturday'],
                        'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00'],
                        'consultation_fee': 1200,
                        'languages': ['English', 'Tamil']
                    }
                ]
            },
            {
                'id': 'hosp004',
                'name': 'Manipal Hospitals',
                'city': 'Bangalore',
                'location': 'HAL Airport Road, Bangalore, Karnataka',
                'latitude': 12.9716,
                'longitude': 77.5946,
                'icon': '🏥',
                'specialties': ['Orthopedic Surgery', 'Cancer Care', 'Bone Health'],
                'rating': 4.6,
                'description': 'Multi-specialty healthcare provider',
                'contact': {
                    'phone': '+91-80-2502-4444',
                    'email': 'bangalore@manipalhospitals.com',
                    'website': 'www.manipalhospitals.com'
                },
                'facilities': [
                    'Digital Imaging',
                    'Bone Biopsy',
                    'Physiotherapy',
                    'Pain Management',
                    'Oncology Ward',
                    'Laboratory'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 7:00 PM',
                'doctors': [
                    {
                        'id': 'doc007',
                        'name': 'Dr. Sunita Reddy',
                        'specialization': 'Radiologist',
                        'qualification': 'MBBS, MD (Radiology), DMRD',
                        'experience': '11 years',
                        'rating': 4.5,
                        'available_days': ['Monday', 'Wednesday', 'Thursday', 'Saturday'],
                        'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00'],
                        'consultation_fee': 900,
                        'languages': ['English', 'Kannada', 'Hindi']
                    },
                    {
                        'id': 'doc008',
                        'name': 'Dr. Ramesh Kumar',
                        'specialization': 'Orthopedic Oncologist',
                        'qualification': 'MBBS, MS, MCh (Ortho Oncology)',
                        'experience': '13 years',
                        'rating': 4.7,
                        'available_days': ['Tuesday', 'Thursday', 'Friday'],
                        'timeslots': ['10:00', '11:00', '12:00', '15:00', '16:00'],
                        'consultation_fee': 1100,
                        'languages': ['English', 'Kannada', 'Tamil']
                    }
                ]
            },
            {
                'id': 'hosp005',
                'name': 'Fortis Memorial Research Institute',
                'city': 'Gurugram',
                'location': 'Sector 44, Gurugram, Haryana',
                'latitude': 28.4501,
                'longitude': 77.0669,
                'icon': '🏥',
                'specialties': ['Bone Oncology', 'Advanced Surgery', 'Cancer Treatment'],
                'rating': 4.7,
                'description': 'Premium multi-super-specialty hospital',
                'contact': {
                    'phone': '+91-124-496-2200',
                    'email': 'gurugram@fortishealthcare.com',
                    'website': 'www.fortishealthcare.com'
                },
                'facilities': [
                    'Robotic Surgery',
                    'PET CT Scan',
                    'Bone Marrow Transplant',
                    'Immunotherapy',
                    'Precision Medicine',
                    'Intensive Care'
                ],
                'emergency_available': True,
                'visiting_hours': '9:30 AM - 8:30 PM',
                'doctors': [
                    {
                        'id': 'doc009',
                        'name': 'Dr. Mohammed Ali',
                        'specialization': 'Pathologist',
                        'qualification': 'MBBS, MD (Pathology)',
                        'experience': '9 years',
                        'rating': 4.6,
                        'available_days': ['Tuesday', 'Wednesday', 'Friday'],
                        'timeslots': ['09:30', '10:30', '11:30', '14:30', '15:30', '16:30'],
                        'consultation_fee': 850,
                        'languages': ['English', 'Hindi', 'Urdu']
                    },
                    {
                        'id': 'doc010',
                        'name': 'Dr. Kavita Gupta',
                        'specialization': 'Medical Oncologist',
                        'qualification': 'MBBS, MD, DM (Medical Oncology)',
                        'experience': '14 years',
                        'rating': 4.8,
                        'available_days': ['Monday', 'Wednesday', 'Thursday', 'Saturday'],
                        'timeslots': ['10:00', '11:00', '12:00', '15:00', '16:00'],
                        'consultation_fee': 1300,
                        'languages': ['English', 'Hindi']
                    }
                ]
            },
            {
                'id': 'hosp006',
                'name': 'Christian Medical College (CMC)',
                'city': 'Vellore',
                'location': 'Ida Scudder Road, Vellore, Tamil Nadu',
                'latitude': 12.9252,
                'longitude': 79.1325,
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Bone Pathology'],
                'rating': 4.8,
                'description': 'Renowned medical college and hospital',
                'contact': {
                    'phone': '+91-416-228-2052',
                    'email': 'cmc@cmcvellore.ac.in',
                    'website': 'www.cmch-vellore.edu'
                },
                'facilities': [
                    'Advanced Diagnostics',
                    'Bone Bank',
                    'Research Laboratory',
                    'Cancer Center',
                    'Rehabilitation',
                    'Ambulance Service'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 6:00 PM',
                'doctors': [
                    {
                        'id': 'doc011',
                        'name': 'Dr. Samuel Thomas',
                        'specialization': 'Orthopedic Surgeon',
                        'qualification': 'MBBS, MS, MCh (Ortho)',
                        'experience': '20 years',
                        'rating': 4.9,
                        'available_days': ['Monday', 'Tuesday', 'Friday'],
                        'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00'],
                        'consultation_fee': 600,
                        'languages': ['English', 'Tamil', 'Malayalam']
                    },
                    {
                        'id': 'doc012',
                        'name': 'Dr. Mary Joseph',
                        'specialization': 'Oncologist',
                        'qualification': 'MBBS, MD, DM (Oncology)',
                        'experience': '17 years',
                        'rating': 4.8,
                        'available_days': ['Wednesday', 'Thursday', 'Saturday'],
                        'timeslots': ['09:30', '10:30', '11:30', '14:30', '15:30'],
                        'consultation_fee': 700,
                        'languages': ['English', 'Tamil']
                    }
                ]
            },
            {
                'id': 'hosp007',
                'name': 'Apollo Hospitals Bangalore',
                'city': 'Bangalore',
                'location': 'Bannerghatta Road, Bangalore, Karnataka',
                'latitude': 12.8996,
                'longitude': 77.5977,
                'icon': '🏥',
                'specialties': ['Orthopedic Oncology', 'Cancer Treatment', 'Bone Surgery'],
                'rating': 4.7,
                'description': 'Leading multi-specialty hospital in Bangalore',
                'contact': {
                    'phone': '+91-80-2630-0100',
                    'email': 'bangalore@apollohospitals.com',
                    'website': 'www.apollohospitals.com'
                },
                'facilities': [
                    'Advanced MRI & CT Scan',
                    'PET Scan',
                    'Radiation Therapy',
                    'Surgical Oncology',
                    'Bone Marrow Transplant',
                    '24/7 Emergency'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 8:00 PM',
                'doctors': [
                    {
                        'id': 'doc013',
                        'name': 'Dr. Arun Kumar',
                        'specialization': 'Orthopedic Oncologist',
                        'qualification': 'MBBS, MS, MCh (Ortho Oncology)',
                        'experience': '16 years',
                        'rating': 4.8,
                        'available_days': ['Monday', 'Wednesday', 'Friday', 'Saturday'],
                        'timeslots': ['09:00', '10:00', '11:00', '15:00', '16:00'],
                        'consultation_fee': 1200,
                        'languages': ['English', 'Kannada', 'Hindi']
                    }
                ]
            },
            {
                'id': 'hosp008',
                'name': 'Fortis Hospital Bangalore',
                'city': 'Bangalore',
                'location': 'Cunningham Road, Bangalore, Karnataka',
                'latitude': 12.9897,
                'longitude': 77.5980,
                'icon': '🏥',
                'specialties': ['Bone Oncology', 'Orthopedics', 'Surgical Oncology'],
                'rating': 4.6,
                'description': 'Advanced bone and cancer care facility',
                'contact': {
                    'phone': '+91-80-6621-4444',
                    'email': 'bangalore@fortishealthcare.com',
                    'website': 'www.fortishealthcare.com'
                },
                'facilities': [
                    'Robotic Surgery',
                    'Advanced CT & MRI',
                    'Nuclear Medicine',
                    'Chemotherapy Unit',
                    'ICU & Critical Care',
                    'Blood Bank'
                ],
                'emergency_available': True,
                'visiting_hours': '9:00 AM - 8:00 PM',
                'doctors': [
                    {
                        'id': 'doc014',
                        'name': 'Dr. Pradeep Sharma',
                        'specialization': 'Surgical Oncologist',
                        'qualification': 'MBBS, MS, MCh (Surgical Oncology)',
                        'experience': '14 years',
                        'rating': 4.7,
                        'available_days': ['Tuesday', 'Thursday', 'Saturday'],
                        'timeslots': ['10:00', '11:00', '14:00', '15:00', '16:00'],
                        'consultation_fee': 1100,
                        'languages': ['English', 'Kannada', 'Hindi']
                    }
                ]
            },
            {
                'id': 'hosp009',
                'name': 'Narayana Health City',
                'city': 'Bangalore',
                'location': 'Bommasandra, Bangalore, Karnataka',
                'latitude': 12.8458,
                'longitude': 77.7226,
                'icon': '🏥',
                'specialties': ['Comprehensive Cancer Care', 'Orthopedics', 'Bone Surgery'],
                'rating': 4.8,
                'description': 'Largest multi-specialty hospital in Bangalore',
                'contact': {
                    'phone': '+91-80-7122-2222',
                    'email': 'info@narayanahealth.org',
                    'website': 'www.narayanahealth.org'
                },
                'facilities': [
                    'Proton Therapy',
                    'Advanced Imaging',
                    'Bone Marrow Transplant',
                    'Radiation Oncology',
                    'Rehabilitation Center',
                    '24/7 Accident & Emergency'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 7:00 PM',
                'doctors': [
                    {
                        'id': 'doc015',
                        'name': 'Dr. Vishwanath Shetty',
                        'specialization': 'Medical Oncologist',
                        'qualification': 'MBBS, MD, DM (Medical Oncology)',
                        'experience': '15 years',
                        'rating': 4.8,
                        'available_days': ['Monday', 'Wednesday', 'Thursday', 'Friday'],
                        'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00'],
                        'consultation_fee': 1000,
                        'languages': ['English', 'Kannada', 'Hindi', 'Tulu']
                    }
                ]
            },
            {
                'id': 'hosp010',
                'name': 'St. John\'s Medical College Hospital',
                'city': 'Bangalore',
                'location': 'Koramangala, Bangalore, Karnataka',
                'latitude': 12.9279,
                'longitude': 77.6271,
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Cancer Treatment', 'Diagnostics'],
                'rating': 4.7,
                'description': 'Trusted medical college hospital with excellent cancer care',
                'contact': {
                    'phone': '+91-80-4966-6666',
                    'email': 'info@stjohns.in',
                    'website': 'www.stjohnshospital.in'
                },
                'facilities': [
                    'Digital X-Ray & MRI',
                    'CT Scan',
                    'Pathology Lab',
                    'Oncology Department',
                    'Surgical Ward',
                    'Emergency Services'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 6:00 PM',
                'doctors': [
                    {
                        'id': 'doc016',
                        'name': 'Dr. Francis D\'Souza',
                        'specialization': 'Orthopedic Surgeon',
                        'qualification': 'MBBS, MS (Ortho)',
                        'experience': '18 years',
                        'rating': 4.7,
                        'available_days': ['Monday', 'Tuesday', 'Friday', 'Saturday'],
                        'timeslots': ['09:00', '10:00', '11:00', '15:00', '16:00'],
                        'consultation_fee': 800,
                        'languages': ['English', 'Kannada', 'Hindi']
                    }
                ]
            },
            {
                'id': 'hosp011',
                'name': 'Columbia Asia Hospital',
                'city': 'Bangalore',
                'location': 'Whitefield, Bangalore, Karnataka',
                'latitude': 12.9698,
                'longitude': 77.7499,
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Radiology'],
                'rating': 4.5,
                'description': 'Modern multi-specialty hospital in East Bangalore',
                'contact': {
                    'phone': '+91-80-6614-5555',
                    'email': 'info@columbiaasia.com',
                    'website': 'www.columbiaasia.com'
                },
                'facilities': [
                    'Advanced Diagnostics',
                    'MRI & CT Scan',
                    'Bone Density Scan',
                    'Chemotherapy',
                    'Pain Management',
                    'Physiotherapy'
                ],
                'emergency_available': True,
                'visiting_hours': '9:00 AM - 7:00 PM',
                'doctors': [
                    {
                        'id': 'doc017',
                        'name': 'Dr. Lakshmi Narayan',
                        'specialization': 'Radiologist',
                        'qualification': 'MBBS, MD (Radiology)',
                        'experience': '12 years',
                        'rating': 4.6,
                        'available_days': ['Monday', 'Wednesday', 'Thursday', 'Saturday'],
                        'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00'],
                        'consultation_fee': 900,
                        'languages': ['English', 'Kannada', 'Telugu']
                    }
                ]
            },
            {
                'id': 'hosp012',
                'name': 'HCG Cancer Centre',
                'city': 'Bangalore',
                'location': 'Sampangiram Nagar, Bangalore, Karnataka',
                'latitude': 12.9866,
                'longitude': 77.5993,
                'icon': '🏥',
                'specialties': ['Cancer Treatment', 'Bone Oncology', 'Radiation Therapy'],
                'rating': 4.9,
                'description': 'Specialized cancer treatment center with bone oncology expertise',
                'contact': {
                    'phone': '+91-80-3324-6666',
                    'email': 'info@hcgoncology.com',
                    'website': 'www.hcgoncology.com'
                },
                'facilities': [
                    'Proton Therapy',
                    'PET-CT Scan',
                    'Bone Marrow Transplant',
                    'Chemotherapy',
                    'Radiation Therapy',
                    'Cancer Research Lab'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 8:00 PM',
                'doctors': [
                    {
                        'id': 'doc018',
                        'name': 'Dr. B.S. Ajaikumar',
                        'specialization': 'Oncologist',
                        'qualification': 'MBBS, MD, DM (Medical Oncology)',
                        'experience': '25 years',
                        'rating': 4.9,
                        'available_days': ['Tuesday', 'Wednesday', 'Friday'],
                        'timeslots': ['10:00', '11:00', '14:00', '15:00', '16:00'],
                        'consultation_fee': 1500,
                        'languages': ['English', 'Kannada', 'Hindi']
                    }
                ]
            },
            {
                'id': 'hosp013',
                'name': 'BGS Gleneagles Global Hospitals',
                'city': 'Bangalore',
                'location': 'Kengeri, Bangalore, Karnataka',
                'latitude': 12.9081,
                'longitude': 77.4852,
                'icon': '🏥',
                'specialties': ['Orthopedics', 'Oncology', 'Surgical Services'],
                'rating': 4.6,
                'description': 'Comprehensive healthcare with advanced bone care',
                'contact': {
                    'phone': '+91-80-4696-9696',
                    'email': 'info@bgshospitals.in',
                    'website': 'www.bgshospitals.in'
                },
                'facilities': [
                    'Digital Radiology',
                    'MRI & CT Scan',
                    'Bone Biopsy',
                    'Oncology Unit',
                    'Surgical Suites',
                    'Emergency Care'
                ],
                'emergency_available': True,
                'visiting_hours': '10:00 AM - 7:00 PM',
                'doctors': [
                    {
                        'id': 'doc019',
                        'name': 'Dr. Sanjay Rao',
                        'specialization': 'Orthopedic Surgeon',
                        'qualification': 'MBBS, MS, MCh (Ortho)',
                        'experience': '13 years',
                        'rating': 4.5,
                        'available_days': ['Monday', 'Tuesday', 'Thursday', 'Saturday'],
                        'timeslots': ['09:00', '10:00', '11:00', '15:00', '16:00'],
                        'consultation_fee': 950,
                        'languages': ['English', 'Kannada', 'Hindi']
                    }
                ]
            }
        ]
    
    def calculate_distance(self, lat1, lon1, lat2, lon2):
        """
        Calculate distance between two points using Haversine formula
        Returns distance in kilometers
        """
        R = 6371  # Earth's radius in kilometers
        
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        a = (math.sin(delta_lat / 2) ** 2 +
             math.cos(lat1_rad) * math.cos(lat2_rad) *
             math.sin(delta_lon / 2) ** 2)
        
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        distance = R * c
        
        return round(distance, 2)
    
    def find_nearest_hospitals(self, user_lat, user_lon, max_results=5):
        """
        Find nearest hospitals based on user location
        
        Args:
            user_lat: User's latitude
            user_lon: User's longitude
            max_results: Maximum number of hospitals to return
            
        Returns:
            List of hospitals sorted by distance
        """
        hospitals_with_distance = []
        
        for hospital in self.hospitals_with_location:
            distance = self.calculate_distance(
                user_lat, user_lon,
                hospital['latitude'], hospital['longitude']
            )
            
            hospital_info = hospital.copy()
            hospital_info['distance_km'] = distance
            hospitals_with_distance.append(hospital_info)
        
        # Sort by distance
        hospitals_with_distance.sort(key=lambda x: x['distance_km'])
        
        return hospitals_with_distance[:max_results]
    
    def get_hospital_by_id(self, hospital_id):
        """Get detailed hospital information by ID"""
        for hospital in self.hospitals_with_location:
            if hospital['id'] == hospital_id:
                return hospital
        return None
    
    def get_hospital_doctors(self, hospital_id):
        """Get all doctors from a specific hospital"""
        hospital = self.get_hospital_by_id(hospital_id)
        if hospital:
            return hospital.get('doctors', [])
        return []
    
    def get_doctor_by_id(self, hospital_id, doctor_id):
        """Get specific doctor information"""
        hospital = self.get_hospital_by_id(hospital_id)
        if hospital and 'doctors' in hospital:
            for doctor in hospital['doctors']:
                if doctor['id'] == doctor_id:
                    doctor_info = doctor.copy()
                    doctor_info['hospital_name'] = hospital['name']
                    doctor_info['hospital_location'] = hospital['location']
                    return doctor_info
        return None
    
    def search_doctors_by_specialization(self, specialization, user_lat=None, user_lon=None):
        """Search doctors by specialization, optionally sorted by distance"""
        matching_doctors = []
        
        for hospital in self.hospitals_with_location:
            distance = None
            if user_lat and user_lon:
                distance = self.calculate_distance(
                    user_lat, user_lon,
                    hospital['latitude'], hospital['longitude']
                )
            
            if 'doctors' in hospital:
                for doctor in hospital['doctors']:
                    if specialization.lower() in doctor['specialization'].lower():
                        doctor_info = doctor.copy()
                        doctor_info['hospital_id'] = hospital['id']
                        doctor_info['hospital_name'] = hospital['name']
                        doctor_info['hospital_location'] = hospital['location']
                        doctor_info['hospital_rating'] = hospital['rating']
                        if distance:
                            doctor_info['distance_km'] = distance
                        matching_doctors.append(doctor_info)
        
        # Sort by distance if location provided
        if user_lat and user_lon:
            matching_doctors.sort(key=lambda x: x.get('distance_km', float('inf')))
        
        return matching_doctors
