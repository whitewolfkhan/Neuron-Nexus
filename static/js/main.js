// Theme Toggle Functionality
document.addEventListener('DOMContentLoaded', function() {
    // Check for saved theme preference or default to light
    const currentTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', currentTheme);
    
    // Update theme toggle button   
    updateThemeToggle(currentTheme);
    
    // Add event listener to theme toggle button
    const themeToggle = document.getElementById('theme-toggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            
            // Update theme
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            
            // Update theme toggle button
            updateThemeToggle(newTheme);
        });
    }
    
    function updateThemeToggle(theme) {
        const themeToggle = document.getElementById('theme-toggle');
        if (themeToggle) {
            themeToggle.innerHTML = theme === 'dark' ? '☀️' : '🌙';
            themeToggle.setAttribute('aria-label', `Switch to ${theme === 'dark' ? 'light' : 'dark'} mode`);
        }
    }
    
    // Dynamic step generation for custom workflow
    const numStepsInput = document.getElementById('num_steps');
    const stepsContainer = document.getElementById('steps-container');
    
    if (numStepsInput && stepsContainer) {
        function updateSteps() {
            const numSteps = parseInt(numStepsInput.value);
            stepsContainer.innerHTML = '';
            
            for (let i = 0; i < numSteps; i++) {
                const stepDiv = document.createElement('div');
                stepDiv.className = 'step-container';
                stepDiv.innerHTML = `
                    <h5>Step ${i + 1}</h5>
                    <div class="mb-3">
                        <label for="step_${i}_model" class="form-label">Model</label>
                        <select class="form-select" id="step_${i}_model" name="step_${i}_model" required>
                            <option value="" selected disabled>Choose a model...</option>
                            <option value="text_classifier">Text Classifier</option>
                            <option value="summarizer">Summarizer</option>
                            <option value="text_generator">Text Generator</option>
                            <option value="image_recognizer">Image Recognizer</option>
                            <option value="reasoning_model">Reasoning Model</option>
                        </select>
                    </div>
                    <div class="mb-3">
                        <label for="step_${i}_params" class="form-label">Parameters (JSON)</label>
                        <textarea class="form-control" id="step_${i}_params" name="step_${i}_params" rows="2" placeholder='{"task": "sentiment"}'></textarea>
                        <div class="form-text">Enter parameters in JSON format. Leave empty for default parameters.</div>
                    </div>
                `;
                stepsContainer.appendChild(stepDiv);
            }
        }
        
        numStepsInput.addEventListener('change', updateSteps);
        updateSteps(); // Initialize with default value
    }
    
    // Toggle result visibility in history
    const viewButtons = document.querySelectorAll('.view-result');
    
    viewButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            const taskId = this.getAttribute('data-task-id');
            const resultContainer = document.getElementById(`result-${taskId}`);
            
            if (resultContainer.style.display === 'none') {
                resultContainer.style.display = 'block';
                this.textContent = 'Hide Result';
            } else {
                resultContainer.style.display = 'none';
                this.textContent = 'View Result';
            }
        });
    });
    
    // Mobile menu handling
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (navbarToggler && navbarCollapse) {
        // Close mobile menu when clicking on a link
        const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                if (window.innerWidth <= 992) {
                    navbarCollapse.classList.remove('show');
                }
            });
        });
    }
    
    // Add smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});