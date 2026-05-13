// Dashboard JavaScript - BoneScan AI

document.addEventListener('DOMContentLoaded', function() {
    console.log('Dashboard initialized');

    // File upload handling
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    const filePreview = document.getElementById('filePreview');
    const previewImage = document.getElementById('previewImage');
    const removeFileBtn = document.getElementById('removeFile');
    const uploadForm = document.getElementById('uploadForm');
    const loadingOverlay = document.getElementById('loadingOverlay');

    // Click upload area to select file
    if (uploadArea && fileInput) {
        uploadArea.addEventListener('click', function(e) {
            if (e.target !== fileInput) {
                fileInput.click();
            }
        });

        // Handle file selection
        fileInput.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                handleFileSelect(file);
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
                handleFileSelect(file);
            }
        });
    }

    function handleFileSelect(file) {
        // Validate file type
        const validTypes = ['image/jpeg', 'image/jpg', 'image/png'];
        if (!validTypes.includes(file.type) && !file.name.endsWith('.dcm') && !file.name.endsWith('.dicom')) {
            alert('Please upload a valid image file (JPG, PNG, or DICOM)');
            return;
        }

        // Show preview
        const reader = new FileReader();
        reader.onload = function(e) {
            previewImage.src = e.target.result;
            filePreview.style.display = 'block';
            uploadArea.style.display = 'none';
        };
        reader.readAsDataURL(file);
    }

    // Remove file
    if (removeFileBtn) {
        removeFileBtn.addEventListener('click', function() {
            fileInput.value = '';
            filePreview.style.display = 'none';
            uploadArea.style.display = 'block';
        });
    }

    // Form submission
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            if (!fileInput.files.length) {
                e.preventDefault();
                alert('Please select an image to analyze');
                return;
            }
            
            // Show loading overlay
            if (loadingOverlay) {
                loadingOverlay.style.display = 'flex';
            }
        });
    }

    // Mode toggle (Doctor/Patient)
    const modeBtns = document.querySelectorAll('.mode-btn');
    modeBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const mode = this.getAttribute('data-mode');
            
            // Update active button
            modeBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            
            // Toggle doctor mode elements
            const doctorElements = document.querySelectorAll('.doctor-mode');
            doctorElements.forEach(el => {
                el.style.display = mode === 'doctor' ? 'block' : 'none';
            });
            
            // Toggle patient mode elements
            const patientElements = document.querySelectorAll('.patient-mode');
            patientElements.forEach(el => {
                el.style.display = mode === 'patient' ? 'block' : 'none';
            });
        });
    });

    // Heatmap view toggle
    const viewBtns = document.querySelectorAll('.view-btn');
    viewBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const view = this.getAttribute('data-view');
            
            // Update active button
            viewBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            
            // Show selected view
            const originalView = document.getElementById('originalView');
            const heatmapView = document.getElementById('heatmapView');
            const sideBySideView = document.getElementById('sideBySideView');
            
            if (originalView) originalView.style.display = 'none';
            if (heatmapView) heatmapView.style.display = 'none';
            if (sideBySideView) sideBySideView.style.display = 'none';
            
            if (view === 'original' && originalView) {
                originalView.style.display = 'block';
            } else if (view === 'heatmap' && heatmapView) {
                heatmapView.style.display = 'block';
            } else if (view === 'side-by-side' && sideBySideView) {
                sideBySideView.style.display = 'grid';
            }
        });
    });

    // Animate prediction bars
    const predBars = document.querySelectorAll('.pred-bar');
    predBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0';
        setTimeout(() => {
            bar.style.width = width;
        }, 100);
    });

    // Animate circular progress
    const circles = document.querySelectorAll('.circle');
    circles.forEach(circle => {
        const dashArray = circle.getAttribute('stroke-dasharray');
        circle.setAttribute('stroke-dasharray', '0, 100');
        setTimeout(() => {
            circle.setAttribute('stroke-dasharray', dashArray);
        }, 100);
    });

    // Smooth scroll to results
    if (document.querySelector('.result-section')) {
        setTimeout(() => {
            document.querySelector('.result-section').scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }, 500);
    }
});
