// Skill tag management
document.addEventListener('DOMContentLoaded', function () {
    // Add smooth scroll
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // Auto-hide messages after 5 seconds
    const messages = document.querySelectorAll('.message');
    messages.forEach(message => {
        setTimeout(() => {
            message.style.animation = 'slideOut 0.3s ease';
            setTimeout(() => message.remove(), 300);
        }, 5000);
    });

    // File input preview
    const fileInputs = document.querySelectorAll('input[type="file"]');
    fileInputs.forEach(input => {
        input.addEventListener('change', function (e) {
            const fileName = e.target.files[0]?.name;
            if (fileName) {
                const label = document.createElement('small');
                label.textContent = `Selected: ${fileName}`;
                label.className = 'text-gray';
                const existing = this.parentElement.querySelector('small');
                if (existing) existing.remove();
                this.parentElement.appendChild(label);
            }
        });
    });

    // Match score color coding
    const matchScores = document.querySelectorAll('.match-score');
    matchScores.forEach(score => {
        const value = parseFloat(score.textContent);
        if (value >= 70) {
            score.classList.add('match-score-high');
        } else if (value >= 40) {
            score.classList.add('match-score-medium');
        } else {
            score.classList.add('match-score-low');
        }
    });
});

// Add slide out animation
const style = document.createElement('style');
style.textContent = `
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
