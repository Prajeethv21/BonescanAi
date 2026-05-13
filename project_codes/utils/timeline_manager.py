"""
Treatment Timeline Tracker
Tracks patient treatment history and progress
"""

import os
import json
from datetime import datetime

class TimelineManager:
    """Manages patient treatment timelines"""
    
    def __init__(self, base_folder):
        self.timeline_folder = os.path.join(base_folder, "timelines")
        os.makedirs(self.timeline_folder, exist_ok=True)
    
    def create_timeline(self, patient_id, initial_scan_data=None):
        """Create a new treatment timeline for a patient"""
        timeline = {
            'patient_id': patient_id,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'events': []
        }
        
        if initial_scan_data:
            self.add_event(patient_id, {
                'type': 'diagnosis',
                'title': 'Initial Diagnosis',
                'description': f"Detected: {initial_scan_data.get('tumor_type', 'Unknown')}",
                'date': datetime.now().strftime('%Y-%m-%d'),
                'data': initial_scan_data
            })
        
        self._save_timeline(patient_id, timeline)
        return timeline
    
    def add_event(self, patient_id, event_data):
        """
        Add an event to patient timeline
        
        Event types: diagnosis, scan, consultation, treatment, surgery, followup, medication, test
        """
        timeline = self.get_timeline(patient_id)
        
        if not timeline:
            timeline = self.create_timeline(patient_id)
        
        event = {
            'id': len(timeline['events']) + 1,
            'type': event_data.get('type', 'general'),
            'title': event_data.get('title', 'Event'),
            'description': event_data.get('description', ''),
            'date': event_data.get('date', datetime.now().strftime('%Y-%m-%d')),
            'time': event_data.get('time', datetime.now().strftime('%H:%M')),
            'data': event_data.get('data', {}),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        timeline['events'].append(event)
        self._save_timeline(patient_id, timeline)
        return event
    
    def get_timeline(self, patient_id):
        """Get patient's treatment timeline"""
        timeline_file = os.path.join(self.timeline_folder, f"{patient_id}_timeline.json")
        
        if os.path.exists(timeline_file):
            try:
                with open(timeline_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return None
        return None
    
    def get_all_timelines(self):
        """Get all patient timelines"""
        timelines = []
        for filename in os.listdir(self.timeline_folder):
            if filename.endswith('_timeline.json'):
                patient_id = filename.replace('_timeline.json', '')
                timeline = self.get_timeline(patient_id)
                if timeline:
                    timelines.append(timeline)
        return timelines
    
    def update_event(self, patient_id, event_id, updated_data):
        """Update an existing event"""
        timeline = self.get_timeline(patient_id)
        
        if not timeline:
            return False
        
        for event in timeline['events']:
            if event['id'] == event_id:
                event.update(updated_data)
                event['updated_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                self._save_timeline(patient_id, timeline)
                return True
        
        return False
    
    def delete_event(self, patient_id, event_id):
        """Delete an event from timeline"""
        timeline = self.get_timeline(patient_id)
        
        if not timeline:
            return False
        
        timeline['events'] = [e for e in timeline['events'] if e['id'] != event_id]
        self._save_timeline(patient_id, timeline)
        return True
    
    def get_upcoming_events(self, patient_id, days=30):
        """Get upcoming events for a patient"""
        timeline = self.get_timeline(patient_id)
        
        if not timeline:
            return []
        
        now = datetime.now()
        upcoming = []
        
        for event in timeline['events']:
            try:
                event_date = datetime.strptime(event['date'], '%Y-%m-%d')
                days_until = (event_date - now).days
                
                if 0 <= days_until <= days:
                    event_copy = event.copy()
                    event_copy['days_until'] = days_until
                    upcoming.append(event_copy)
            except:
                continue
        
        return sorted(upcoming, key=lambda x: x['days_until'])
    
    def get_timeline_summary(self, patient_id):
        """Get summary statistics for a timeline"""
        timeline = self.get_timeline(patient_id)
        
        if not timeline:
            return None
        
        events = timeline['events']
        event_types = {}
        
        for event in events:
            event_type = event.get('type', 'general')
            event_types[event_type] = event_types.get(event_type, 0) + 1
        
        return {
            'total_events': len(events),
            'event_types': event_types,
            'first_event': events[0]['date'] if events else None,
            'last_event': events[-1]['date'] if events else None,
            'created_at': timeline.get('created_at')
        }
    
    def _save_timeline(self, patient_id, timeline):
        """Save timeline to file"""
        timeline_file = os.path.join(self.timeline_folder, f"{patient_id}_timeline.json")
        
        try:
            with open(timeline_file, 'w', encoding='utf-8') as f:
                json.dump(timeline, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving timeline: {e}")
            return False
    
    def get_event_icon(self, event_type):
        """Get icon for event type"""
        icons = {
            'diagnosis': '🔬',
            'scan': '📷',
            'consultation': '👨‍⚕️',
            'treatment': '💊',
            'surgery': '🏥',
            'followup': '📋',
            'medication': '💉',
            'test': '🧪',
            'general': '📌'
        }
        return icons.get(event_type, '📌')
