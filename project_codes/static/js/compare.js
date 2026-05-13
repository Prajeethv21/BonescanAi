// Compare JavaScript - BoneScan AI

document.addEventListener('DOMContentLoaded', function() {
    console.log('Compare page initialized');

    // File upload handling
    setupFileUpload('fileInput1', 'uploadArea1', 'preview1', 'previewImage1');
    setupFileUpload('fileInput2', 'uploadArea2', 'preview2', 'previewImage2');

    // Form submission
    const compareForm = document.getElementById('compareForm');
    const loadingOverlay = document.getElementById('loadingOverlay');
    
    if (compareForm) {
        compareForm.addEventListener('submit', function(e) {
            const file1 = document.getElementById('fileInput1').files.length;
            const file2 = document.getElementById('fileInput2').files.length;
            
            if (!file1 || !file2) {
                e.preventDefault();
                alert('Please upload both images to compare');
                return;
            }
            
            // Show loading
            if (loadingOverlay) {
                loadingOverlay.style.display = 'flex';
            }
        });
    }

    // Toggle view mode (Original/Heatmap)
    const toggleViewBtn = document.getElementById('toggleViewBtn');
    if (toggleViewBtn) {
        let showingOriginal = true;
        
        toggleViewBtn.addEventListener('click', function() {
            const originalImages = document.querySelectorAll('.original-image');
            const heatmapImages = document.querySelectorAll('.heatmap-image');
            
            showingOriginal = !showingOriginal;
            
            originalImages.forEach(img => {
                img.style.display = showingOriginal ? 'block' : 'none';
            });
            
            heatmapImages.forEach(img => {
                img.style.display = showingOriginal ? 'none' : 'block';
            });
            
            this.textContent = showingOriginal ? '👁️ Toggle View Mode' : '👁️ Show Original';
        });
    }

    // Remove file buttons
    document.querySelectorAll('.btn-remove').forEach(btn => {
        btn.addEventListener('click', function() {
            const target = this.getAttribute('data-target');
            const fileInput = document.getElementById(`fileInput${target}`);
            const preview = document.getElementById(`preview${target}`);
            const uploadArea = document.getElementById(`uploadArea${target}`);
            
            if (fileInput) fileInput.value = '';
            if (preview) preview.style.display = 'none';
            if (uploadArea) uploadArea.style.display = 'flex';
        });
    });
});

function setupFileUpload(inputId, areaId, previewId, imageId) {
    const fileInput = document.getElementById(inputId);
    const uploadArea = document.getElementById(areaId);
    const filePreview = document.getElementById(previewId);
    const previewImage = document.getElementById(imageId);

    if (!fileInput || !uploadArea) return;

    // Click to upload
    uploadArea.addEventListener('click', function(e) {
        if (e.target !== fileInput) {
            fileInput.click();
        }
    });

    // File selection
    fileInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            handleFileSelect(file, filePreview, previewImage, uploadArea);
        }
    });

    // Drag and drop
    uploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        uploadArea.style.borderColor = '#4d7cff';
        uploadArea.style.background = 'rgba(77, 124, 255, 0.15)';
    });

    uploadArea.addEventListener('dragleave', function(e) {
        e.preventDefault();
        uploadArea.style.borderColor = 'rgba(77, 124, 255, 0.2)';
        uploadArea.style.background = 'rgba(77, 124, 255, 0.03)';
    });

    uploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        uploadArea.style.borderColor = 'rgba(77, 124, 255, 0.2)';
        uploadArea.style.background = 'rgba(77, 124, 255, 0.03)';
        
        const file = e.dataTransfer.files[0];
        if (file) {
            fileInput.files = e.dataTransfer.files;
            handleFileSelect(file, filePreview, previewImage, uploadArea);
        }
    });
}

function handleFileSelect(file, preview, image, uploadArea) {
    // Validate file type
    const validTypes = ['image/jpeg', 'image/jpg', 'image/png'];
    if (!validTypes.includes(file.type) && !file.name.endsWith('.dcm') && !file.name.endsWith('.dicom')) {
        alert('Please upload a valid image file (JPG, PNG, or DICOM)');
        return;
    }

    // Show preview
    const reader = new FileReader();
    reader.onload = function(e) {
        image.src = e.target.result;
        preview.style.display = 'block';
        uploadArea.style.display = 'none';
    };
    reader.readAsDataURL(file);
}
