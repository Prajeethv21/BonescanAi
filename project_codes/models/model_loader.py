import torch
import torch.nn as nn
from torchvision import models
import os

class BoneTumorModel:
    def __init__(self, model_path, device, num_classes=2):
        self.model_path = model_path
        self.device = device
        self.num_classes = num_classes
        self.model = None
        
    def load_model(self):
        """Load the trained DenseNet model"""
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model not found at {self.model_path}")
        
        # Create DenseNet121 architecture
        self.model = models.densenet121(weights=None)
        in_features = self.model.classifier.in_features
        self.model.classifier = nn.Linear(in_features, self.num_classes)
        
        # Load trained weights
        state = torch.load(self.model_path, map_location=self.device)
        self.model.load_state_dict(state)
        self.model.to(self.device)
        self.model.eval()
        
        return self.model
    
    def predict(self, input_tensor):
        """Perform prediction on input tensor"""
        if self.model is None:
            raise ValueError("Model not loaded. Call load_model() first.")
        
        with torch.no_grad():
            output = self.model(input_tensor)
            probs = torch.softmax(output, dim=1)[0].cpu().numpy()
        
        pred_class = int(probs.argmax())
        confidence = float(probs[pred_class]) * 100
        
        # Determine risk level
        if pred_class == 1:  # Tumor detected
            if confidence >= 90:
                risk_level = "High"
            elif confidence >= 70:
                risk_level = "Medium"
            else:
                risk_level = "Low"
        else:
            risk_level = "None"
        
        result = {
            "class_index": pred_class,
            "label": "Tumor Detected" if pred_class == 1 else "No Tumor Detected",
            "confidence": round(confidence, 2),
            "risk_level": risk_level,
            "probabilities": {
                "no_tumor": round(float(probs[0]) * 100, 2),
                "tumor": round(float(probs[1]) * 100, 2)
            }
        }
        
        return result