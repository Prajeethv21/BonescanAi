import os
import json
from datetime import datetime

class HistoryManager:
    def __init__(self, history_folder):
        self.history_folder = history_folder
        self.history_file = os.path.join(history_folder, 'analysis_history.json')
        os.makedirs(history_folder, exist_ok=True)
        
        # Initialize history file if it doesn't exist
        if not os.path.exists(self.history_file):
            self._save_history([])
    
    def add_entry(self, result_data):
        """Add a new analysis entry to history"""
        history = self._load_history()
        
        # Add timestamp if not present
        if 'timestamp' not in result_data:
            result_data['timestamp'] = datetime.now().isoformat()
        
        # Add to beginning of list (most recent first)
        history.insert(0, result_data)
        
        # Keep only last 100 entries
        history = history[:100]
        
        self._save_history(history)
    
    def get_history(self, limit=50):
        """Get analysis history"""
        history = self._load_history()
        return history[:limit]
    
    def clear_history(self):
        """Clear all history"""
        self._save_history([])
    
    def _load_history(self):
        """Load history from file"""
        try:
            with open(self.history_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def _save_history(self, history):
        """Save history to file"""
        with open(self.history_file, 'w') as f:
            json.dump(history, f, indent=2)