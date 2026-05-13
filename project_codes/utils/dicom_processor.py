"""
DICOM Image Processor
Handles DICOM medical image format processing
"""

from PIL import Image
import numpy as np

class DICOMProcessor:
    def __init__(self):
        self.supported_formats = ['.dcm', '.dicom']
    
    def is_dicom(self, filename):
        """Check if file is DICOM format"""
        return any(filename.lower().endswith(ext) for ext in self.supported_formats)
    
    def convert_to_pil(self, dicom_path):
        """
        Convert DICOM to PIL Image
        
        Args:
            dicom_path: Path to DICOM file
        
        Returns:
            PIL Image object
        """
        try:
            import pydicom
            
            # Read DICOM file
            dicom_data = pydicom.dcmread(dicom_path)
            
            # Get pixel array
            pixel_array = dicom_data.pixel_array
            
            # Normalize to 0-255 range
            pixel_array = self._normalize_pixels(pixel_array)
            
            # Convert to uint8
            pixel_array = pixel_array.astype(np.uint8)
            
            # Convert to PIL Image
            if len(pixel_array.shape) == 2:
                # Grayscale image
                pil_image = Image.fromarray(pixel_array, mode='L')
                # Convert to RGB
                pil_image = pil_image.convert('RGB')
            else:
                pil_image = Image.fromarray(pixel_array)
            
            return pil_image
            
        except ImportError:
            raise ImportError("pydicom package not installed. Install with: pip install pydicom")
        except Exception as e:
            raise Exception(f"Error processing DICOM file: {str(e)}")
    
    def _normalize_pixels(self, pixel_array):
        """Normalize pixel values to 0-255 range"""
        pixel_array = pixel_array.astype(float)
        
        # Remove any invalid values
        pixel_array = np.nan_to_num(pixel_array)
        
        # Normalize to 0-255
        min_val = pixel_array.min()
        max_val = pixel_array.max()
        
        if max_val > min_val:
            pixel_array = ((pixel_array - min_val) / (max_val - min_val)) * 255.0
        
        return pixel_array
    
    def get_dicom_metadata(self, dicom_path):
        """Extract metadata from DICOM file"""
        try:
            import pydicom
            
            dicom_data = pydicom.dcmread(dicom_path)
            
            metadata = {
                'patient_name': str(getattr(dicom_data, 'PatientName', 'Unknown')),
                'patient_id': str(getattr(dicom_data, 'PatientID', 'Unknown')),
                'study_date': str(getattr(dicom_data, 'StudyDate', 'Unknown')),
                'modality': str(getattr(dicom_data, 'Modality', 'Unknown')),
                'institution': str(getattr(dicom_data, 'InstitutionName', 'Unknown')),
                'body_part': str(getattr(dicom_data, 'BodyPartExamined', 'Unknown'))
            }
            
            return metadata
            
        except Exception as e:
            return {'error': str(e)}
