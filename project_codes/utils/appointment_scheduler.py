"""
Appointment Scheduler
Manages doctor appointments
"""

import os
import json
from datetime import datetime, timedelta

class AppointmentScheduler:
    """Manages patient appointments with doctors"""
    
    def __init__(self, base_folder):
        self.appointments_folder = os.path.join(base_folder, "appointments")
        os.makedirs(self.appointments_folder, exist_ok=True)
        self.appointments_file = os.path.join(self.appointments_folder, "appointments.json")
        self._init_appointments_file()
    
    def _init_appointments_file(self):
        """Initialize appointments file"""
        if not os.path.exists(self.appointments_file):
            with open(self.appointments_file, 'w') as f:
                json.dump([], f)
    
    def get_available_doctors(self):
        """Get list of available doctors"""
        return [
            {
                'id': 'doc1',
                'name': 'Dr. Rajesh Kumar',
                'specialization': 'Orthopedic Oncologist',
                'hospital': 'Tata Memorial Hospital, Mumbai',
                'available_days': ['Monday', 'Wednesday', 'Friday'],
                'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00', '16:00']
            },
            {
                'id': 'doc2',
                'name': 'Dr. Priya Sharma',
                'specialization': 'Orthopedic Surgeon',
                'hospital': 'AIIMS, Delhi',
                'available_days': ['Tuesday', 'Thursday', 'Saturday'],
                'timeslots': ['09:30', '10:30', '11:30', '14:30', '15:30']
            },
            {
                'id': 'doc3',
                'name': 'Dr. Arun Patel',
                'specialization': 'Oncologist',
                'hospital': 'Apollo Hospitals, Chennai',
                'available_days': ['Monday', 'Tuesday', 'Thursday', 'Friday'],
                'timeslots': ['10:00', '11:00', '12:00', '15:00', '16:00']
            },
            {
                'id': 'doc4',
                'name': 'Dr. Sunita Reddy',
                'specialization': 'Radiologist',
                'hospital': 'Manipal Hospitals, Bangalore',
                'available_days': ['Monday', 'Wednesday', 'Thursday', 'Saturday'],
                'timeslots': ['09:00', '10:00', '11:00', '14:00', '15:00']
            },
            {
                'id': 'doc5',
                'name': 'Dr. Mohammed Ali',
                'specialization': 'Pathologist',
                'hospital': 'Fortis Memorial, Gurugram',
                'available_days': ['Tuesday', 'Wednesday', 'Friday'],
                'timeslots': ['09:30', '10:30', '11:30', '14:30', '15:30', '16:30']
            }
        ]
    
    def book_appointment(self, user_id, doctor_id, date, time, patient_name, phone, reason=''):
        """
        Book a new appointment
        
        Args:
            user_id: Patient user ID
            doctor_id: Doctor ID
            date: Appointment date (YYYY-MM-DD)
            time: Appointment time (HH:MM)
            patient_name: Patient's name
            phone: Contact phone
            reason: Reason for appointment
        
        Returns:
            dict: Booking result
        """
        appointments = self._load_appointments()
        
        # Validate date (not in past)
        try:
            appointment_date = datetime.strptime(date, '%Y-%m-%d')
            if appointment_date.date() < datetime.now().date():
                return {'success': False, 'message': 'Cannot book appointments in the past'}
        except:
            return {'success': False, 'message': 'Invalid date format'}
        
        # Check if slot is already booked
        if self._is_slot_booked(doctor_id, date, time):
            return {'success': False, 'message': 'This time slot is already booked'}
        
        # Get doctor info
        doctor = self._get_doctor_by_id(doctor_id)
        if not doctor:
            return {'success': False, 'message': 'Doctor not found'}
        
        # Create appointment
        appointment_id = f"APT{len(appointments) + 1:04d}{int(datetime.now().timestamp())}"
        
        appointment = {
            'appointment_id': appointment_id,
            'user_id': user_id,
            'doctor_id': doctor_id,
            'doctor_name': doctor['name'],
            'doctor_specialization': doctor['specialization'],
            'hospital': doctor['hospital'],
            'date': date,
            'time': time,
            'patient_name': patient_name,
            'phone': phone,
            'reason': reason,
            'status': 'scheduled',  # scheduled, completed, cancelled
            'booked_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        appointments.append(appointment)
        self._save_appointments(appointments)
        
        return {
            'success': True,
            'message': 'Appointment booked successfully',
            'appointment': appointment
        }
    
    def get_user_appointments(self, user_id, include_past=False):
        """Get all appointments for a user"""
        appointments = self._load_appointments()
        user_appointments = [apt for apt in appointments if apt['user_id'] == user_id]
        
        if not include_past:
            # Filter out past appointments
            today = datetime.now().date()
            user_appointments = [
                apt for apt in user_appointments
                if datetime.strptime(apt['date'], '%Y-%m-%d').date() >= today
            ]
        
        # Sort by date and time
        user_appointments.sort(key=lambda x: (x['date'], x['time']))
        return user_appointments
    
    def get_appointment_by_id(self, appointment_id):
        """Get specific appointment by ID"""
        appointments = self._load_appointments()
        
        for apt in appointments:
            if apt['appointment_id'] == appointment_id:
                return apt
        
        return None
    
    def cancel_appointment(self, appointment_id, user_id):
        """Cancel an appointment"""
        appointments = self._load_appointments()
        
        for apt in appointments:
            if apt['appointment_id'] == appointment_id and apt['user_id'] == user_id:
                apt['status'] = 'cancelled'
                apt['cancelled_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                self._save_appointments(appointments)
                return {'success': True, 'message': 'Appointment cancelled successfully'}
        
        return {'success': False, 'message': 'Appointment not found'}
    
    def reschedule_appointment(self, appointment_id, user_id, new_date, new_time):
        """Reschedule an appointment"""
        appointments = self._load_appointments()
        
        for apt in appointments:
            if apt['appointment_id'] == appointment_id and apt['user_id'] == user_id:
                # Check if new slot is available
                if self._is_slot_booked(apt['doctor_id'], new_date, new_time, exclude_id=appointment_id):
                    return {'success': False, 'message': 'New time slot is already booked'}
                
                apt['date'] = new_date
                apt['time'] = new_time
                apt['rescheduled_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                self._save_appointments(appointments)
                
                return {'success': True, 'message': 'Appointment rescheduled successfully'}
        
        return {'success': False, 'message': 'Appointment not found'}
    
    def get_available_slots(self, doctor_id, date):
        """Get available time slots for a doctor on a specific date"""
        doctor = self._get_doctor_by_id(doctor_id)
        if not doctor:
            return []
        
        # Get all booked slots for this doctor on this date
        appointments = self._load_appointments()
        booked_times = [
            apt['time'] for apt in appointments
            if apt['doctor_id'] == doctor_id and apt['date'] == date and apt['status'] == 'scheduled'
        ]
        
        # Return available slots
        available_slots = [
            slot for slot in doctor['timeslots']
            if slot not in booked_times
        ]
        
        return available_slots
    
    def get_upcoming_appointments(self, user_id, days=7):
        """Get upcoming appointments for a user"""
        appointments = self.get_user_appointments(user_id, include_past=False)
        
        cutoff_date = (datetime.now() + timedelta(days=days)).date()
        upcoming = [
            apt for apt in appointments
            if datetime.strptime(apt['date'], '%Y-%m-%d').date() <= cutoff_date
        ]
        
        return upcoming
    
    def _is_slot_booked(self, doctor_id, date, time, exclude_id=None):
        """Check if a time slot is already booked"""
        appointments = self._load_appointments()
        
        for apt in appointments:
            if (apt['doctor_id'] == doctor_id and 
                apt['date'] == date and 
                apt['time'] == time and 
                apt['status'] == 'scheduled' and
                apt['appointment_id'] != exclude_id):
                return True
        
        return False
    
    def _get_doctor_by_id(self, doctor_id):
        """Get doctor information by ID"""
        doctors = self.get_available_doctors()
        
        for doctor in doctors:
            if doctor['id'] == doctor_id:
                return doctor
        
        return None
    
    def _load_appointments(self):
        """Load appointments from file"""
        try:
            with open(self.appointments_file, 'r') as f:
                return json.load(f)
        except:
            return []
    
    def _save_appointments(self, appointments):
        """Save appointments to file"""
        try:
            with open(self.appointments_file, 'w') as f:
                json.dump(appointments, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving appointments: {e}")
            return False
