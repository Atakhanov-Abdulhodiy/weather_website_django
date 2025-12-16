// Main JavaScript File for Weather Auth API (Light Theme Compatible)

// ====================================
// Alert/Message Auto-dismiss
// ====================================
document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.animation = 'fadeOut 0.3s ease';
            setTimeout(() => {
                alert.remove();
            }, 300);
        }, 5000);
    });

    // Close button for alerts
    const closeButtons = document.querySelectorAll('.alert-close');
    closeButtons.forEach(button => {
        button.addEventListener('click', function() {
            const alert = this.closest('.alert');
            alert.style.animation = 'fadeOut 0.3s ease';
            setTimeout(() => {
                alert.remove();
            }, 300);
        });
    });
});

// ====================================
// Fade Out Animation (Light Smooth)
// ====================================
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeOut {
        from {
            opacity: 1;
            transform: scale(1);
        }
        to {
            opacity: 0;
            transform: scale(0.95);
        }
    }
    .fade-in {
        animation: fadeIn 0.5s ease-out;
    }
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
`;
document.head.appendChild(style);

// ====================================
// Mobile Menu Toggle (Hamburger for Light Theme)
// ====================================
const hamburgerBtn = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');

if (hamburgerBtn && navMenu) {
    hamburgerBtn.addEventListener('click', function() {
        navMenu.classList.toggle('active');
        this.classList.toggle('active');
        // Light theme: Add overlay effect
        document.body.classList.toggle('menu-open');
    });

    // Close menu on outside click
    document.addEventListener('click', function(e) {
        if (!navMenu.contains(e.target) && !hamburgerBtn.contains(e.target)) {
            navMenu.classList.remove('active');
            hamburgerBtn.classList.remove('active');
            document.body.classList.remove('menu-open');
        }
    });
}

// ====================================
// Smooth Scroll
// ====================================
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

// ====================================
// Form Validation (Light Glow on Error)
// ====================================
const forms = document.querySelectorAll('form');
forms.forEach(form => {
    form.addEventListener('submit', function(e) {
        const inputs = form.querySelectorAll('input[required], select[required]');
        let isValid = true;

        inputs.forEach(input => {
            if (!input.value.trim()) {
                isValid = false;
                input.style.boxShadow = '0 0 0 2px rgba(239, 68, 68, 0.2)';
                input.style.borderColor = 'rgba(239, 68, 68, 0.3)';

                setTimeout(() => {
                    input.style.boxShadow = '';
                    input.style.borderColor = '';
                }, 2000);
            }
        });

        if (!isValid) {
            e.preventDefault();
            showNotification('Please fill in all required fields', 'error');
        }
    });
});

// ====================================
// Password Toggle Visibility (Light Text Swap)
// ====================================
window.togglePassword = function(fieldId) {
    const field = document.getElementById(fieldId);
    const toggle = field.parentElement.querySelector('.password-toggle');

    if (field.type === 'password') {
        field.type = 'text';
        if (toggle) toggle.textContent = 'Hide';
    } else {
        field.type = 'password';
        if (toggle) toggle.textContent = 'Show';
    }
};

// ====================================
// Notification System (Light Styled Alerts)
// ====================================
function showNotification(message, type = 'info') {
    const container = document.querySelector('.messages-container') || createMessageContainer();

    const alert = document.createElement('div');
    alert.className = `alert alert-${type} fade-in glass-alert`;

    const icon = type === 'success' ? '✓' : type === 'error' ? '✕' : 'ℹ️';

    alert.innerHTML = `
        <span class="alert-icon">${icon}</span>
        <span class="alert-text">${message}</span>
        <button class="alert-close" aria-label="Close">&times;</button>
    `;
    container.appendChild(alert);

    // Auto-remove
    setTimeout(() => {
        alert.style.animation = 'fadeOut 0.3s ease';
        setTimeout(() => {
            alert.remove();
        }, 300);
    }, 5000);
}

function createMessageContainer() {
    const container = document.createElement('div');
    container.className = 'messages-container';
    document.body.insertBefore(container, document.body.firstChild);
    return container;
}

// ====================================
// Light Theme Enhancements: Subtle Hover Effects
// ====================================
document.addEventListener('DOMContentLoaded', function() {
    // Add hover glow to glass elements
    const glassElements = document.querySelectorAll('.glass-card, .glass-form, .light-card, .light-btn');
    glassElements.forEach(el => {
        el.addEventListener('mouseenter', function() {
            this.style.boxShadow = '0 4px 12px rgba(0, 0, 0, 0.1)';
            this.style.transform = 'translateY(-1px)';
        });
        el.addEventListener('mouseleave', function() {
            this.style.boxShadow = '';
            this.style.transform = '';
        });
    });

    // Responsive: Close menu on resize
    window.addEventListener('resize', function() {
        if (window.innerWidth > 768) {
            navMenu.classList.remove('active');
            hamburgerBtn.classList.remove('active');
            document.body.classList.remove('menu-open');
        }
    });
});