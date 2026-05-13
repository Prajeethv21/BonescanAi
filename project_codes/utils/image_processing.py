from PIL import Image
import numpy as np
from torchvision import transforms
import torch

class ImageProcessor:
    def __init__(self, img_size=224, device='cpu'):
        self.img_size = img_size
        self.device = device
        
        self.preprocess = transforms.Compose([
            transforms.Resize((img_size, img_size)),
            transforms.ToTensor(),
            transforms.Normalize([0.5]*3, [0.5]*3)
        ])
    
    def prepare_image(self, pil_img):
        """Prepare PIL image for model input"""
        img_rgb = pil_img.convert("RGB")
        tensor = self.preprocess(img_rgb).unsqueeze(0).to(self.device)
        np_bgr = np.array(img_rgb)[:, :, ::-1]  # RGB -> BGR for OpenCV
        return tensor, np_bgr
    
    def load_image(self, image_path):
        """Load image from path"""
        return Image.open(image_path)