"""
Patient Portal Authentication System
Simple user management for patients
"""

import os
import json
import hashlib
from datetime import datetime, timedelta

class AuthManager:
    """Manages user authentication and sessions"""
    
    def __init__(self, base_folder):
        self.users_folder = os.path.join(base_folder, "users")
        self.sessions_folder = os.path.join(base_folder, "sessions")
        os.makedirs(self.users_folder, exist_ok=True)
        os.makedirs(self.sessions_folder, exist_ok=True)
        self.users_file = os.path.join(self.users_folder, "users.json")
        self._init_users_file()
    
    def _init_users_file(self):
        """Initialize users file if it doesn't exist"""
        if not os.path.exists(self.users_file):
            with open(self.users_file, 'w') as f:
                json.dump({}, f)
    
    def _hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, email, password, name, phone='', date_of_birth=''):
        """
        Register a new user
        
        Args:
            email: User's email
            password: User's password
            name: User's full name
            phone: User's phone number
            date_of_birth: User's date of birth
        
        Returns:
            dict: Success status and message
        """
        users = self._load_users()
        
        # Check if user already exists
        if email in users:
            return {'success': False, 'message': 'Email already registered'}
        
        # Validate email
        if '@' not in email or '.' not in email:
            return {'success': False, 'message': 'Invalid email format'}
        
        # Validate password
        if len(password) < 6:
            return {'success': False, 'message': 'Password must be at least 6 characters'}
        
        # Create user
        user_id = f"user_{len(users) + 1}_{int(datetime.now().timestamp())}"
        users[email] = {
            'user_id': user_id,
            'email': email,
            'password_hash': self._hash_password(password),
            'name': name,
            'phone': phone,
            'date_of_birth': date_of_birth,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'role': 'patient',
            'profile': {
                'gender': '',
                'address': '',
                'emergency_contact': ''
            }
        }
        
        self._save_users(users)
        return {'success': True, 'message': 'Registration successful', 'user_id': user_id}
    
    def login_user(self, email, password):
        """
        Authenticate user and create session
        
        Args:
            email: User's email
            password: User's password
        
        Returns:
            dict: Success status, message, and session token
        """
        users = self._load_users()
        
        if email not in users:
            return {'success': False, 'message': 'Invalid email or password'}
        
        user = users[email]
        password_hash = self._hash_password(password)
        
        if password_hash != user['password_hash']:
            return {'success': False, 'message': 'Invalid email or password'}
        
        # Create session
        session_token = self._create_session(user)
        
        return {
            'success': True,
            'message': 'Login successful',
            'session_token': session_token,
            'user': {
                'user_id': user['user_id'],
                'email': user['email'],
                'name': user['name'],
                'role': user['role']
            }
        }
    
    def _create_session(self, user):
        """Create a session token for user"""
        session_token = hashlib.sha256(
            f"{user['user_id']}_{datetime.now().timestamp()}".encode()
        ).hexdigest()
        
        session_data = {
            'token': session_token,
            'user_id': user['user_id'],
            'email': user['email'],
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'expires_at': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d %H:%M:%S')
        }
        
        session_file = os.path.join(self.sessions_folder, f"{session_token}.json")
        with open(session_file, 'w') as f:
            json.dump(session_data, f, indent=2)
        
        return session_token
    
    def validate_session(self, session_token):
        """
        Validate session token
        
        Returns:
            dict: User data if valid, None if invalid
        """
        if not session_token:
            return None
        
        session_file = os.path.join(self.sessions_folder, f"{session_token}.json")
        
        if not os.path.exists(session_file):
            return None
        
        try:
            with open(session_file, 'r') as f:
                session_data = json.load(f)
            
            # Check if session expired
            expires_at = datetime.strptime(session_data['expires_at'], '%Y-%m-%d %H:%M:%S')
            if datetime.now() > expires_at:
                os.remove(session_file)
                return None
            
            # Get user data
            users = self._load_users()
            user_email = session_data['email']
            
            if user_email in users:
                user = users[user_email].copy()
                del user['password_hash']  # Don't send password hash
                return user
            
            return None
            
        except Exception as e:
            print(f"Error validating session: {e}")
            return None
    
    def logout_user(self, session_token):
        """Logout user by deleting session"""
        if not session_token:
            return False
        
        session_file = os.path.join(self.sessions_folder, f"{session_token}.json")
        
        if os.path.exists(session_file):
            os.remove(session_file)
            return True
        
        return False
    
    def get_user_by_id(self, user_id):
        """Get user data by user ID"""
        users = self._load_users()
        
        for email, user in users.items():
            if user['user_id'] == user_id:
                user_copy = user.copy()
                del user_copy['password_hash']
                return user_copy
        
        return None
    
    def update_user_profile(self, user_id, profile_data):
        """Update user profile"""
        users = self._load_users()
        
        for email, user in users.items():
            if user['user_id'] == user_id:
                # Update allowed fields
                if 'name' in profile_data:
                    user['name'] = profile_data['name']
                if 'phone' in profile_data:
                    user['phone'] = profile_data['phone']
                if 'date_of_birth' in profile_data:
                    user['date_of_birth'] = profile_data['date_of_birth']
                if 'profile' in profile_data:
                    user['profile'].update(profile_data['profile'])
                
                user['updated_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                self._save_users(users)
                return {'success': True, 'message': 'Profile updated successfully'}
        
        return {'success': False, 'message': 'User not found'}
    
    def change_password(self, user_id, old_password, new_password):
        """Change user password"""
        users = self._load_users()
        
        for email, user in users.items():
            if user['user_id'] == user_id:
                old_hash = self._hash_password(old_password)
                
                if old_hash != user['password_hash']:
                    return {'success': False, 'message': 'Current password is incorrect'}
                
                if len(new_password) < 6:
                    return {'success': False, 'message': 'New password must be at least 6 characters'}
                
                user['password_hash'] = self._hash_password(new_password)
                user['password_changed_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                self._save_users(users)
                return {'success': True, 'message': 'Password changed successfully'}
        
        return {'success': False, 'message': 'User not found'}
    
    def _load_users(self):
        """Load users from file"""
        try:
            with open(self.users_file, 'r') as f:
                return json.load(f)
        except:
            return {}
    
    def _save_users(self, users):
        """Save users to file"""
        try:
            with open(self.users_file, 'w') as f:
                json.dump(users, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving users: {e}")
            return False
