import torch
import numpy as np
import cv2

class GradCAM:
    def __init__(self, model, target_layer):
        self.model = model
        self.target_layer = target_layer
        self.activations = []
        self.gradients = []
        
    def forward_hook(self, module, inp, out):
        self.activations.append(out.detach())
    
    def backward_hook(self, module, grad_in, grad_out):
        self.gradients.append(grad_out[0].detach())
    
    def generate_cam(self, input_tensor, class_idx=None):
        """Generate Grad-CAM heatmap"""
        self.activations = []
        self.gradients = []
        
        # Register hooks
        h_fwd = self.target_layer.register_forward_hook(self.forward_hook)
        h_bwd = self.target_layer.register_backward_hook(self.backward_hook)
        
        # Forward pass
        self.model.zero_grad()
        output = self.model(input_tensor)
        
        if class_idx is None:
            class_idx = int(output.argmax(dim=1)[0].cpu().numpy())
        
        # Backward pass
        loss = output[0, class_idx]
        loss.backward()
        
        # Remove hooks
        h_fwd.remove()
        h_bwd.remove()
        
        if not self.activations or not self.gradients:
            return None
        
        # Calculate CAM
        act = self.activations[0].squeeze(0)
        grad = self.gradients[0].squeeze(0)
        weights = grad.mean(dim=(1, 2))
        
        cam = torch.zeros(act.shape[1:], dtype=torch.float32)
        for i, w in enumerate(weights):
            cam += w * act[i]
        
        cam = torch.relu(cam)
        cam = cam - cam.min()
        cam = cam / (cam.max() + 1e-9)
        
        return cam.cpu().numpy()
    
    def overlay_heatmap(self, bgr_img, cam, alpha=0.5):
        """Overlay heatmap on original image"""
        cam_resized = cv2.resize(cam, (bgr_img.shape[1], bgr_img.shape[0]))
        heatmap = np.uint8(255 * cam_resized)
        heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
        overlay = cv2.addWeighted(bgr_img, 1.0 - alpha, heatmap, alpha, 0)
        return overlay