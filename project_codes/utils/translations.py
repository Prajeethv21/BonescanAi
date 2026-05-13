"""
Multi-Language Translation Support
Supports: English, Hindi, Tamil, Telugu, Bengali
"""

class TranslationManager:
    """Manages translations for multiple languages"""
    
    def __init__(self):
        self.translations = {
            'en': {
                # Navigation
                'home': 'Home',
                'dashboard': 'Dashboard',
                'compare': 'Compare',
                'history': 'History',
                'education': 'Education',
                'timeline': 'Timeline',
                'statistics': 'Statistics',
                'appointments': 'Appointments',
                
                # Home Page
                'hero_title': 'AI-Powered Bone Tumor Detection',
                'hero_subtitle': 'Advanced deep learning technology for accurate bone tumor diagnosis',
                'get_started': 'Get Started',
                'learn_more': 'Learn More',
                
                # Upload Section
                'upload_title': 'Upload Medical Image',
                'upload_subtitle': 'Upload bone medical image for AI-powered tumor detection',
                'drop_image': 'Drop your medical image here',
                'or_click': 'or click to browse',
                'supported_formats': 'Supports: JPG, PNG, DICOM',
                'analyze_button': 'Analyze with AI',
                
                # Results
                'analysis_results': 'Analysis Results',
                'tumor_type': 'Tumor Type',
                'confidence': 'Confidence',
                'risk_level': 'Risk Level',
                'low_risk': 'LOW RISK',
                'medium_risk': 'MEDIUM RISK',
                'high_risk': 'HIGH RISK',
                
                # Doctor Recommendations
                'doctor_recommendations': 'Doctor Recommendations',
                'consult_specialists': 'Recommended Specialists',
                'hospital_recommendations': 'Hospital Recommendations',
                
                # Reports
                'download_report': 'Download PDF Report',
                'email_report': 'Email Report',
                'medical_report': 'Medical Report',
                
                # Patient Portal
                'login': 'Login',
                'register': 'Register',
                'logout': 'Logout',
                'welcome': 'Welcome',
                'my_scans': 'My Scans',
                'profile': 'Profile',
                
                # Education
                'learn_about_tumors': 'Learn About Bone Tumors',
                'tumor_types': 'Tumor Types',
                'symptoms': 'Symptoms',
                'treatment': 'Treatment Options',
                
                # Timeline
                'treatment_timeline': 'Treatment Timeline',
                'track_progress': 'Track Your Progress',
                'add_event': 'Add Event',
                
                # Statistics
                'statistics_dashboard': 'Statistics Dashboard',
                'total_scans': 'Total Scans',
                'accuracy': 'Accuracy',
                'avg_confidence': 'Average Confidence',
                'tumor_distribution': 'Tumor Distribution',
                
                # Appointments
                'book_appointment': 'Book Appointment',
                'select_doctor': 'Select Doctor',
                'select_date': 'Select Date',
                'select_time': 'Select Time',
                'confirm_booking': 'Confirm Booking',
                'appointment_booked': 'Appointment Booked Successfully',
                
                # Common
                'submit': 'Submit',
                'cancel': 'Cancel',
                'save': 'Save',
                'delete': 'Delete',
                'edit': 'Edit',
                'view': 'View',
                'loading': 'Loading...',
                'analyzing': 'Analyzing medical image with AI...',
                'success': 'Success',
                'error': 'Error',
                
                # Tumor Names
                'osteosarcoma': 'Osteosarcoma',
                'osteochondroma': 'Osteochondroma',
                'giant_cell_tumor': 'Giant Cell Tumor',
                'simple_bone_cyst': 'Simple Bone Cyst',
            },
            
            'hi': {  # Hindi
                # Navigation
                'home': 'होम',
                'dashboard': 'डैशबोर्ड',
                'compare': 'तुलना करें',
                'history': 'इतिहास',
                'education': 'शिक्षा',
                'timeline': 'समयरेखा',
                'statistics': 'आंकड़े',
                'appointments': 'अपॉइंटमेंट',
                
                # Home Page
                'hero_title': 'एआई-संचालित अस्थि ट्यूमर पहचान',
                'hero_subtitle': 'सटीक हड्डी ट्यूमर निदान के लिए उन्नत गहन शिक्षण तकनीक',
                'get_started': 'शुरू करें',
                'learn_more': 'और जानें',
                
                # Upload Section
                'upload_title': 'चिकित्सा छवि अपलोड करें',
                'upload_subtitle': 'एआई-संचालित ट्यूमर पहचान के लिए हड्डी की चिकित्सा छवि अपलोड करें',
                'drop_image': 'अपनी चिकित्सा छवि यहाँ छोड़ें',
                'or_click': 'या ब्राउज़ करने के लिए क्लिक करें',
                'supported_formats': 'समर्थित: JPG, PNG, DICOM',
                'analyze_button': 'एआई से विश्लेषण करें',
                
                # Results
                'analysis_results': 'विश्लेषण परिणाम',
                'tumor_type': 'ट्यूमर प्रकार',
                'confidence': 'विश्वास',
                'risk_level': 'जोखिम स्तर',
                'low_risk': 'कम जोखिम',
                'medium_risk': 'मध्यम जोखिम',
                'high_risk': 'उच्च जोखिम',
                
                # Doctor Recommendations
                'doctor_recommendations': 'डॉक्टर की सिफारिशें',
                'consult_specialists': 'अनुशंसित विशेषज्ञ',
                'hospital_recommendations': 'अस्पताल की सिफारिशें',
                
                # Reports
                'download_report': 'पीडीएफ रिपोर्ट डाउनलोड करें',
                'email_report': 'ईमेल रिपोर्ट',
                'medical_report': 'चिकित्सा रिपोर्ट',
                
                # Patient Portal
                'login': 'लॉगिन',
                'register': 'पंजीकरण करें',
                'logout': 'लॉगआउट',
                'welcome': 'स्वागत है',
                'my_scans': 'मेरे स्कैन',
                'profile': 'प्रोफ़ाइल',
                
                # Education
                'learn_about_tumors': 'हड्डी ट्यूमर के बारे में जानें',
                'tumor_types': 'ट्यूमर के प्रकार',
                'symptoms': 'लक्षण',
                'treatment': 'उपचार विकल्प',
                
                # Timeline
                'treatment_timeline': 'उपचार समयरेखा',
                'track_progress': 'अपनी प्रगति ट्रैक करें',
                'add_event': 'घटना जोड़ें',
                
                # Statistics
                'statistics_dashboard': 'आंकड़े डैशबोर्ड',
                'total_scans': 'कुल स्कैन',
                'accuracy': 'सटीकता',
                'avg_confidence': 'औसत विश्वास',
                'tumor_distribution': 'ट्यूमर वितरण',
                
                # Appointments
                'book_appointment': 'अपॉइंटमेंट बुक करें',
                'select_doctor': 'डॉक्टर चुनें',
                'select_date': 'तारीख चुनें',
                'select_time': 'समय चुनें',
                'confirm_booking': 'बुकिंग की पुष्टि करें',
                'appointment_booked': 'अपॉइंटमेंट सफलतापूर्वक बुक किया गया',
                
                # Common
                'submit': 'जमा करें',
                'cancel': 'रद्द करें',
                'save': 'सहेजें',
                'delete': 'हटाएं',
                'edit': 'संपादित करें',
                'view': 'देखें',
                'loading': 'लोड हो रहा है...',
                'analyzing': 'एआई से चिकित्सा छवि का विश्लेषण...',
                'success': 'सफलता',
                'error': 'त्रुटि',
                
                # Tumor Names
                'osteosarcoma': 'ओस्टियोसारकोमा',
                'osteochondroma': 'ओस्टियोकोंड्रोमा',
                'giant_cell_tumor': 'विशाल कोशिका ट्यूमर',
                'simple_bone_cyst': 'सरल हड्डी पुटी',
            },
            
            'ta': {  # Tamil
                # Navigation
                'home': 'முகப்பு',
                'dashboard': 'டாஷ்போர்டு',
                'compare': 'ஒப்பிடு',
                'history': 'வரலாறு',
                'education': 'கல்வி',
                'timeline': 'காலப்பதிவு',
                'statistics': 'புள்ளிவிவரங்கள்',
                'appointments': 'சந்திப்புகள்',
                
                # Home Page
                'hero_title': 'AI-இயக்கப்படும் எலும்பு கட்டி கண்டறிதல்',
                'hero_subtitle': 'துல்லியமான எலும்பு கட்டி நோயறிதலுக்கான மேம்பட்ட ஆழ்ந்த கற்றல் தொழில்நுட்பம்',
                'get_started': 'தொடங்கு',
                'learn_more': 'மேலும் அறிய',
                
                # Upload Section
                'upload_title': 'மருத்துவ படத்தை பதிவேற்று',
                'upload_subtitle': 'AI-இயக்கப்படும் கட்டி கண்டறிதலுக்கான எலும்பு மருத்துவ படத்தை பதிவேற்று',
                'drop_image': 'உங்கள் மருத்துவ படத்தை இங்கே இடவும்',
                'or_click': 'அல்லது உலாவ கிளிக் செய்க',
                'supported_formats': 'ஆதரவு: JPG, PNG, DICOM',
                'analyze_button': 'AI உடன் பகுப்பாய்வு செய்',
                
                # Results
                'analysis_results': 'பகுப்பாய்வு முடிவுகள்',
                'tumor_type': 'கட்டி வகை',
                'confidence': 'நம்பிக்கை',
                'risk_level': 'ஆபத்து நிலை',
                'low_risk': 'குறைந்த ஆபத்து',
                'medium_risk': 'நடுத்தர ஆபத்து',
                'high_risk': 'அதிக ஆபத்து',
                
                # Doctor Recommendations
                'doctor_recommendations': 'மருத்துவர் பரிந்துரைகள்',
                'consult_specialists': 'பரிந்துரைக்கப்பட்ட நிபுணர்கள்',
                'hospital_recommendations': 'மருத்துவமனை பரிந்துரைகள்',
                
                # Reports
                'download_report': 'PDF அறிக்கையை பதிவிறக்கு',
                'email_report': 'மின்னஞ்சல் அறிக்கை',
                'medical_report': 'மருத்துவ அறிக்கை',
                
                # Patient Portal
                'login': 'உள்நுழை',
                'register': 'பதிவு செய்',
                'logout': 'வெளியேறு',
                'welcome': 'வரவேற்பு',
                'my_scans': 'எனது ஸ்கேன்கள்',
                'profile': 'சுயவிவரம்',
                
                # Education
                'learn_about_tumors': 'எலும்பு கட்டிகள் பற்றி அறிக',
                'tumor_types': 'கட்டி வகைகள்',
                'symptoms': 'அறிகுறிகள்',
                'treatment': 'சிகிச்சை விருப்பங்கள்',
                
                # Timeline
                'treatment_timeline': 'சிகிச்சை காலப்பதிவு',
                'track_progress': 'உங்கள் முன்னேற்றத்தை கண்காணிக்கவும்',
                'add_event': 'நிகழ்வை சேர்',
                
                # Statistics
                'statistics_dashboard': 'புள்ளிவிவர டாஷ்போர்டு',
                'total_scans': 'மொத்த ஸ்கேன்கள்',
                'accuracy': 'துல்லியம்',
                'avg_confidence': 'சராசரி நம்பிக்கை',
                'tumor_distribution': 'கட்டி விநியோகம்',
                
                # Appointments
                'book_appointment': 'சந்திப்பு பதிவு செய்',
                'select_doctor': 'மருத்துவரை தேர்ந்தெடு',
                'select_date': 'தேதியை தேர்ந்தெடு',
                'select_time': 'நேரத்தை தேர்ந்தெடு',
                'confirm_booking': 'பதிவை உறுதிப்படுத்து',
                'appointment_booked': 'சந்திப்பு வெற்றிகரமாக பதிவு செய்யப்பட்டது',
                
                # Common
                'submit': 'சமர்ப்பி',
                'cancel': 'ரத்து செய்',
                'save': 'சேமி',
                'delete': 'நீக்கு',
                'edit': 'திருத்து',
                'view': 'பார்',
                'loading': 'ஏற்றுகிறது...',
                'analyzing': 'AI உடன் மருத்துவ படத்தை பகுப்பாய்வு செய்கிறது...',
                'success': 'வெற்றி',
                'error': 'பிழை',
                
                # Tumor Names
                'osteosarcoma': 'ஆஸ்டியோசார்கோமா',
                'osteochondroma': 'ஆஸ்டியோகான்ட்ரோமா',
                'giant_cell_tumor': 'ராட்சத செல் கட்டி',
                'simple_bone_cyst': 'எளிய எலும்பு நீர்க்கட்டி',
            },
            
            'te': {  # Telugu
                # Navigation
                'home': 'హోమ్',
                'dashboard': 'డాష్‌బోర్డ్',
                'compare': 'పోల్చండి',
                'history': 'చరిత్ర',
                'education': 'విద్య',
                'timeline': 'కాలక్రమం',
                'statistics': 'గణాంకాలు',
                'appointments': 'అపాయింట్‌మెంట్లు',
                
                # Home Page
                'hero_title': 'AI-శక్తితో కూడిన ఎముక కణితి గుర్తింపు',
                'hero_subtitle': 'ఖచ్చితమైన ఎముక కణితి నిర్ధారణ కోసం అధునాతన డీప్ లెర్నింగ్ సాంకేతికత',
                'get_started': 'ప్రారంభించండి',
                'learn_more': 'మరింత తెలుసుకోండి',
                
                # Upload Section
                'upload_title': 'వైద్య చిత్రాన్ని అప్‌లోడ్ చేయండి',
                'upload_subtitle': 'AI-శక్తితో కూడిన కణితి గుర్తింపు కోసం ఎముక వైద్య చిత్రాన్ని అప్‌లోడ్ చేయండి',
                'drop_image': 'మీ వైద్య చిత్రాన్ని ఇక్కడ వదలండి',
                'or_click': 'లేదా బ్రౌజ్ చేయడానికి క్లిక్ చేయండి',
                'supported_formats': 'మద్దతు: JPG, PNG, DICOM',
                'analyze_button': 'AI తో విశ్లేషించండి',
                
                # Results
                'analysis_results': 'విశ్లేషణ ఫలితాలు',
                'tumor_type': 'కణితి రకం',
                'confidence': 'విశ్వాసం',
                'risk_level': 'ప్రమాద స్థాయి',
                'low_risk': 'తక్కువ ప్రమాదం',
                'medium_risk': 'మధ్యస్థ ప్రమాదం',
                'high_risk': 'అధిక ప్రమాదం',
                
                # Doctor Recommendations
                'doctor_recommendations': 'వైద్యుడి సిఫారసులు',
                'consult_specialists': 'సిఫారసు చేయబడిన నిపుణులు',
                'hospital_recommendations': 'ఆసుపత్రి సిఫారసులు',
                
                # Reports
                'download_report': 'PDF నివేదికను డౌన్‌లోడ్ చేయండి',
                'email_report': 'ఇమెయిల్ నివేదిక',
                'medical_report': 'వైద్య నివేదిక',
                
                # Patient Portal
                'login': 'లాగిన్',
                'register': 'నమోదు చేసుకోండి',
                'logout': 'లాగౌట్',
                'welcome': 'స్వాగతం',
                'my_scans': 'నా స్కాన్లు',
                'profile': 'ప్రొఫైల్',
                
                # Education
                'learn_about_tumors': 'ఎముక కణితుల గురించి తెలుసుకోండి',
                'tumor_types': 'కణితి రకాలు',
                'symptoms': 'లక్షణాలు',
                'treatment': 'చికిత్స ఎంపికలు',
                
                # Timeline
                'treatment_timeline': 'చికిత్స కాలక్రమం',
                'track_progress': 'మీ పురోగతిని ట్రాక్ చేయండి',
                'add_event': 'ఈవెంట్ జోడించండి',
                
                # Statistics
                'statistics_dashboard': 'గణాంకాల డాష్‌బోర్డ్',
                'total_scans': 'మొత్తం స్కాన్లు',
                'accuracy': 'ఖచ్చితత్వం',
                'avg_confidence': 'సగటు విశ్వాసం',
                'tumor_distribution': 'కణితి పంపిణీ',
                
                # Appointments
                'book_appointment': 'అపాయింట్‌మెంట్ బుక్ చేయండి',
                'select_doctor': 'వైద్యుడిని ఎంచుకోండి',
                'select_date': 'తేదీని ఎంచుకోండి',
                'select_time': 'సమయాన్ని ఎంచుకోండి',
                'confirm_booking': 'బుకింగ్‌ని నిర్ధారించండి',
                'appointment_booked': 'అపాయింట్‌మెంట్ విజయవంతంగా బుక్ చేయబడింది',
                
                # Common
                'submit': 'సమర్పించండి',
                'cancel': 'రద్దు చేయండి',
                'save': 'సేవ్ చేయండి',
                'delete': 'తొలగించండి',
                'edit': 'సవరించండి',
                'view': 'వీక్షించండి',
                'loading': 'లోడ్ అవుతోంది...',
                'analyzing': 'AI తో వైద్య చిత్రాన్ని విశ్లేషిస్తోంది...',
                'success': 'విజయం',
                'error': 'దోషం',
                
                # Tumor Names
                'osteosarcoma': 'ఆస్టియోసార్కోమా',
                'osteochondroma': 'ఆస్టియోకాండ్రోమా',
                'giant_cell_tumor': 'జెయింట్ సెల్ ట్యూమర్',
                'simple_bone_cyst': 'సింపుల్ బోన్ సిస్ట్',
            },
            
            'bn': {  # Bengali
                # Navigation
                'home': 'হোম',
                'dashboard': 'ড্যাশবোর্ড',
                'compare': 'তুলনা করুন',
                'history': 'ইতিহাস',
                'education': 'শিক্ষা',
                'timeline': 'সময়রেখা',
                'statistics': 'পরিসংখ্যান',
                'appointments': 'অ্যাপয়েন্টমেন্ট',
                
                # Home Page
                'hero_title': 'AI-চালিত হাড়ের টিউমার সনাক্তকরণ',
                'hero_subtitle': 'সঠিক হাড়ের টিউমার নির্ণয়ের জন্য উন্নত ডিপ লার্নিং প্রযুক্তি',
                'get_started': 'শুরু করুন',
                'learn_more': 'আরও জানুন',
                
                # Upload Section
                'upload_title': 'চিকিৎসা ছবি আপলোড করুন',
                'upload_subtitle': 'AI-চালিত টিউমার সনাক্তকরণের জন্য হাড়ের চিকিৎসা ছবি আপলোড করুন',
                'drop_image': 'আপনার চিকিৎসা ছবি এখানে ড্রপ করুন',
                'or_click': 'অথবা ব্রাউজ করতে ক্লিক করুন',
                'supported_formats': 'সমর্থিত: JPG, PNG, DICOM',
                'analyze_button': 'AI দিয়ে বিশ্লেষণ করুন',
                
                # Results
                'analysis_results': 'বিশ্লেষণ ফলাফল',
                'tumor_type': 'টিউমারের ধরন',
                'confidence': 'আত্মবিশ্বাস',
                'risk_level': 'ঝুঁকির মাত্রা',
                'low_risk': 'কম ঝুঁকি',
                'medium_risk': 'মাঝারি ঝুঁকি',
                'high_risk': 'উচ্চ ঝুঁকি',
                
                # Doctor Recommendations
                'doctor_recommendations': 'ডাক্তারের সুপারিশ',
                'consult_specialists': 'প্রস্তাবিত বিশেষজ্ঞ',
                'hospital_recommendations': 'হাসপাতালের সুপারিশ',
                
                # Reports
                'download_report': 'PDF রিপোর্ট ডাউনলোড করুন',
                'email_report': 'ইমেইল রিপোর্ট',
                'medical_report': 'চিকিৎসা রিপোর্ট',
                
                # Patient Portal
                'login': 'লগইন',
                'register': 'নিবন্ধন',
                'logout': 'লগআউট',
                'welcome': 'স্বাগতম',
                'my_scans': 'আমার স্ক্যান',
                'profile': 'প্রোফাইল',
                
                # Education
                'learn_about_tumors': 'হাড়ের টিউমার সম্পর্কে জানুন',
                'tumor_types': 'টিউমারের ধরন',
                'symptoms': 'লক্ষণ',
                'treatment': 'চিকিৎসার বিকল্প',
                
                # Timeline
                'treatment_timeline': 'চিকিৎসার সময়রেখা',
                'track_progress': 'আপনার অগ্রগতি ট্র্যাক করুন',
                'add_event': 'ইভেন্ট যোগ করুন',
                
                # Statistics
                'statistics_dashboard': 'পরিসংখ্যান ড্যাশবোর্ড',
                'total_scans': 'মোট স্ক্যান',
                'accuracy': 'নির্ভুলতা',
                'avg_confidence': 'গড় আত্মবিশ্বাস',
                'tumor_distribution': 'টিউমার বিতরণ',
                
                # Appointments
                'book_appointment': 'অ্যাপয়েন্টমেন্ট বুক করুন',
                'select_doctor': 'ডাক্তার নির্বাচন করুন',
                'select_date': 'তারিখ নির্বাচন করুন',
                'select_time': 'সময় নির্বাচন করুন',
                'confirm_booking': 'বুকিং নিশ্চিত করুন',
                'appointment_booked': 'অ্যাপয়েন্টমেন্ট সফলভাবে বুক করা হয়েছে',
                
                # Common
                'submit': 'জমা দিন',
                'cancel': 'বাতিল করুন',
                'save': 'সংরক্ষণ করুন',
                'delete': 'মুছে ফেলুন',
                'edit': 'সম্পাদনা করুন',
                'view': 'দেখুন',
                'loading': 'লোড হচ্ছে...',
                'analyzing': 'AI দিয়ে চিকিৎসা ছবি বিশ্লেষণ করছে...',
                'success': 'সফল',
                'error': 'ত্রুটি',
                
                # Tumor Names
                'osteosarcoma': 'অস্টিওসারকোমা',
                'osteochondroma': 'অস্টিওকন্ড্রোমা',
                'giant_cell_tumor': 'জায়ান্ট সেল টিউমার',
                'simple_bone_cyst': 'সিম্পল বোন সিস্ট',
            }
        }
    
    def get_translation(self, key, language='en'):
        """
        Get translated text for a key
        
        Args:
            key: Translation key
            language: Language code (en, hi, ta, te, bn)
        
        Returns:
            Translated text or key if not found
        """
        if language not in self.translations:
            language = 'en'
        
        return self.translations[language].get(key, self.translations['en'].get(key, key))
    
    def get_all_for_language(self, language='en'):
        """Get all translations for a specific language"""
        if language not in self.translations:
            language = 'en'
        return self.translations[language]
    
    def get_supported_languages(self):
        """Get list of supported languages with names"""
        return {
            'en': 'English',
            'hi': 'हिन्दी (Hindi)',
            'ta': 'தமிழ் (Tamil)',
            'te': 'తెలుగు (Telugu)',
            'bn': 'বাংলা (Bengali)'
        }

# Global instance
translation_manager = TranslationManager()
