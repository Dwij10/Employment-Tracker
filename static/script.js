document.addEventListener('DOMContentLoaded', () => {
    // Dark mode toggle
    const html = document.documentElement;
    const toggleButton = document.getElementById('dark-mode-toggle');
    const currentTheme = localStorage.getItem('theme') || 'light';
    
    if (currentTheme === 'dark') {
        html.classList.add('dark');
        if (toggleButton) toggleButton.textContent = 'Light Mode';
    }

    if (toggleButton) {
        toggleButton.addEventListener('click', () => {
            html.classList.toggle('dark');
            const theme = html.classList.contains('dark') ? 'dark' : 'light';
            localStorage.setItem('theme', theme);
            toggleButton.textContent = theme === 'dark' ? 'Light Mode' : 'Dark Mode';
        });
    }

    // Handle form submissions
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', (e) => {
            const submitButton = form.querySelector('button[type="submit"]');
            if (submitButton) {
                submitButton.disabled = true;
                submitButton.classList.add('opacity-50', 'cursor-not-allowed');
                submitButton.textContent = 'Processing...';
                setTimeout(() => {
                    submitButton.disabled = false;
                    submitButton.classList.remove('opacity-50', 'cursor-not-allowed');
                    submitButton.textContent = submitButton.dataset.originalText || 'Submit';
                }, 3000);
            }
        });
    });

    // Add hover animation to buttons
    const buttons = document.querySelectorAll('button, a.btn');
    buttons.forEach(button => {
        button.addEventListener('mouseover', () => {
            button.classList.add('transform', 'scale-105', 'transition', 'duration-200');
        });
        button.addEventListener('mouseout', () => {
            button.classList.remove('transform', 'scale-105');
        });
    });
});