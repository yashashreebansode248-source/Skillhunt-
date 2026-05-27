// SkillHunt - Main JavaScript

// Alert auto dismiss - 4 seconds baad gayab ho jayega
setTimeout(() => {
    document.querySelectorAll('.alert').forEach(a => {
        a.style.transition = 'opacity 0.3s';
        a.style.opacity = '0';
        setTimeout(() => a.remove(), 300);
    });
}, 4000);

// Inquiry form validation
const inquiryForm = document.querySelector('form[action="/inquiry"]');
if (inquiryForm) {
    inquiryForm.addEventListener('submit', function(e) {
        const name  = this.querySelector('[name="full_name"]').value.trim();
        const phone = this.querySelector('[name="phone"]').value.trim();

        if (!name) {
            e.preventDefault();
            alert('❌ Please enter your Full Name!');
            return;
        }
        if (!phone || phone.length < 10) {
            e.preventDefault();
            alert('❌ Please enter a valid Phone Number!');
            return;
        }
    });
}

// Search bar - Enter dabane pe search ho
document.querySelectorAll('.nav-search input').forEach(input => {
    input.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            const q = this.value.trim();
            if (q) window.location.href = '/courses?search=' + encodeURIComponent(q);
        }
    });
});

// Course card hover effect
document.querySelectorAll('.course-card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-6px)';
    });
    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
    });
});

console.log('✅ SkillHunt JS Loaded!');