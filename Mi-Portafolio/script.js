// PORTFOLIO DE SEBASTIAN PUPO CASTRO - VERSIÓN NEON 🚀

// 1. CAMBIO DE TEMA
const themeToggle = document.getElementById('theme-toggle');
if (themeToggle) {
    // Cargar tema guardado (por defecto oscuro para el neon)
    const savedTheme = localStorage.getItem('theme') || 'dark';
    document.body.setAttribute('data-theme', savedTheme);
    themeToggle.innerHTML = savedTheme === 'dark' ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
    
    // Cambiar tema al hacer clic
    themeToggle.addEventListener('click', () => {
        const currentTheme = document.body.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        
        document.body.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        
        // Cambiar icono con efecto
        themeToggle.style.transform = 'rotate(360deg)';
        setTimeout(() => {
            themeToggle.style.transform = 'rotate(0deg)';
            themeToggle.innerHTML = newTheme === 'dark' ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
        }, 300);
    });
}

// 2. NAVEGACIÓN SUAVE CON EFECTO NEON
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        if (targetId === '#') return;
        
        const targetElement = document.querySelector(targetId);
        if (targetElement) {
            // Efecto de destello en el link clickeado
            this.style.textShadow = '0 0 20px var(--primary), 0 0 30px var(--primary)';
            setTimeout(() => {
                this.style.textShadow = '';
            }, 300);
            
            window.scrollTo({
                top: targetElement.offsetTop - 80,
                behavior: 'smooth'
            });
        }
    });
});

// 3. ANIMAR BARRAS DE HABILIDADES CON EFECTO NEON
function animateSkills() {
    const skillBars = document.querySelectorAll('.skill-progress');
    skillBars.forEach((bar, index) => {
        const width = bar.getAttribute('data-width');
        if (width) {
            setTimeout(() => {
                bar.style.width = width + '%';
                // Efecto de pulso al completar
                setTimeout(() => {
                    bar.style.boxShadow = '0 0 25px var(--primary), 0 0 50px var(--primary)';
                }, 1500);
            }, 300 + (index * 100)); // Animación escalonada
        }
    });
}

// 4. FORMULARIO DE CONTACTO CON EFECTOS
const contactForm = document.getElementById('contactForm');
if (contactForm) {
    // Efecto en inputs al hacer focus
    const inputs = contactForm.querySelectorAll('input, textarea');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.style.transform = 'scale(1.02)';
            this.style.boxShadow = '0 0 25px rgba(0, 255, 255, 0.6)';
        });
        
        input.addEventListener('blur', function() {
            this.style.transform = 'scale(1)';
            this.style.boxShadow = '0 0 20px rgba(0, 255, 255, 0.3)';
        });
    });
    
    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const name = document.getElementById('name').value;
        const email = document.getElementById('email').value;
        const message = document.getElementById('message').value;
        
        // Validación
        if (!name || !email || !message) {
            showNeonAlert('⚠️ Por favor completa todos los campos', 'warning');
            return;
        }
        
        if (!email.includes('@')) {
            showNeonAlert('⚠️ Por favor ingresa un email válido', 'warning');
            return;
        }
        
        // Efecto de envío exitoso
        showNeonAlert(`✨ ¡Gracias ${name}! Tu mensaje ha sido enviado.\n\n📧 Te contactaré pronto a: ${email}`, 'success');
        
        // Limpiar formulario con animación
        setTimeout(() => {
            contactForm.reset();
        }, 500);
    });
}

// 5. FUNCIÓN PARA ALERTAS NEON PERSONALIZADAS
function showNeonAlert(message, type = 'success') {
    const alert = document.createElement('div');
    alert.textContent = message;
    alert.style.cssText = `
        position: fixed;
        top: 100px;
        left: 50%;
        transform: translateX(-50%) translateY(-100px);
        background: ${type === 'success' ? 'rgba(0, 255, 255, 0.9)' : 'rgba(255, 0, 255, 0.9)'};
        color: #000;
        padding: 20px 40px;
        border-radius: 10px;
        font-weight: bold;
        z-index: 10000;
        box-shadow: 0 0 30px ${type === 'success' ? '#00ffff' : '#ff00ff'};
        border: 2px solid ${type === 'success' ? '#00ffff' : '#ff00ff'};
        white-space: pre-line;
        text-align: center;
        transition: all 0.5s ease;
    `;
    
    document.body.appendChild(alert);
    
    // Animación de entrada
    setTimeout(() => {
        alert.style.transform = 'translateX(-50%) translateY(0)';
    }, 10);
    
    // Remover después de 4 segundos
    setTimeout(() => {
        alert.style.transform = 'translateX(-50%) translateY(-100px)';
        alert.style.opacity = '0';
        setTimeout(() => alert.remove(), 500);
    }, 4000);
}

// 6. MENÚ MÓVIL CON ANIMACIÓN
const menuToggle = document.querySelector('.menu-toggle');
const navLinks = document.querySelector('.nav-links');

if (menuToggle && navLinks) {
    menuToggle.addEventListener('click', () => {
        const isOpen = navLinks.style.display === 'flex';
        
        if (!isOpen) {
            navLinks.style.display = 'flex';
            navLinks.style.flexDirection = 'column';
            navLinks.style.position = 'absolute';
            navLinks.style.top = '100%';
            navLinks.style.left = '0';
            navLinks.style.width = '100%';
            navLinks.style.background = 'rgba(10, 10, 10, 0.98)';
            navLinks.style.padding = '20px';
            navLinks.style.boxShadow = '0 10px 40px rgba(0, 255, 255, 0.5)';
            navLinks.style.borderTop = '2px solid var(--primary)';
            navLinks.style.animation = 'slideDown 0.3s ease';
        } else {
            navLinks.style.animation = 'slideUp 0.3s ease';
            setTimeout(() => {
                navLinks.style.display = 'none';
            }, 300);
        }
    });
}

// 7. ANIMACIÓN DE IMAGEN DE PERFIL CON EFECTO NEON
const profilePic = document.getElementById('profile-pic');
if (profilePic) {
    profilePic.addEventListener('mouseenter', () => {
        profilePic.style.transform = 'scale(1.1) rotate(5deg)';
        profilePic.style.transition = 'transform 0.4s ease';
        profilePic.parentElement.style.boxShadow = '0 0 50px var(--primary), 0 0 100px var(--primary)';
    });
    
    profilePic.addEventListener('mouseleave', () => {
        profilePic.style.transform = 'scale(1) rotate(0deg)';
        profilePic.parentElement.style.boxShadow = '0 0 30px var(--primary), 0 0 60px var(--primary)';
    });
}

// 8. ANIMACIÓN AL HACER SCROLL CON EFECTOS
function checkScroll() {
    const skills = document.querySelectorAll('.skill-progress');
    skills.forEach(skill => {
        const rect = skill.getBoundingClientRect();
        if (rect.top < window.innerHeight - 100) {
            const width = skill.getAttribute('data-width');
            if (width && !skill.classList.contains('animated')) {
                skill.style.width = width + '%';
                skill.classList.add('animated');
            }
        }
    });
    
    // Efecto parallax en hero
    const hero = document.querySelector('.hero');
    if (hero) {
        const scrolled = window.pageYOffset;
        hero.style.transform = `translateY(${scrolled * 0.5}px)`;
    }
}

// 9. CURSOR PERSONALIZADO CON EFECTO NEON (OPCIONAL)
function createNeonCursor() {
    const cursor = document.createElement('div');
    cursor.style.cssText = `
        width: 20px;
        height: 20px;
        border: 2px solid var(--primary);
        border-radius: 50%;
        position: fixed;
        pointer-events: none;
        z-index: 9999;
        transition: all 0.1s ease;
        box-shadow: 0 0 20px var(--primary);
        display: none;
    `;
    document.body.appendChild(cursor);
    
    document.addEventListener('mousemove', (e) => {
        cursor.style.display = 'block';
        cursor.style.left = e.clientX - 10 + 'px';
        cursor.style.top = e.clientY - 10 + 'px';
    });
    
    // Efecto al hacer click
    document.addEventListener('click', (e) => {
        const ripple = document.createElement('div');
        ripple.style.cssText = `
            width: 10px;
            height: 10px;
            border: 2px solid var(--primary);
            border-radius: 50%;
            position: fixed;
            left: ${e.clientX - 5}px;
            top: ${e.clientY - 5}px;
            pointer-events: none;
            z-index: 9999;
            animation: ripple 0.6s ease-out;
        `;
        document.body.appendChild(ripple);
        setTimeout(() => ripple.remove(), 600);
    });
}

// 10. EFECTO DE PARTÍCULAS EN EL FONDO (OPCIONAL)
function createParticles() {
    const hero = document.querySelector('.hero');
    if (!hero) return;
    
    for (let i = 0; i < 50; i++) {
        const particle = document.createElement('div');
        particle.style.cssText = `
            position: absolute;
            width: 2px;
            height: 2px;
            background: var(--primary);
            border-radius: 50%;
            left: ${Math.random() * 100}%;
            top: ${Math.random() * 100}%;
            opacity: ${Math.random()};
            box-shadow: 0 0 10px var(--primary);
            animation: float ${5 + Math.random() * 10}s ease-in-out infinite;
        `;
        hero.appendChild(particle);
    }
}

// 11. AGREGAR ANIMACIONES CSS DINÁMICAMENTE
function addAnimations() {
    const style = document.createElement('style');
    style.textContent = `
        @keyframes ripple {
            to {
                width: 100px;
                height: 100px;
                opacity: 0;
            }
        }
        
        @keyframes float {
            0%, 100% {
                transform: translateY(0) translateX(0);
            }
            50% {
                transform: translateY(-50px) translateX(30px);
            }
        }
        
        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes slideUp {
            from {
                opacity: 1;
                transform: translateY(0);
            }
            to {
                opacity: 0;
                transform: translateY(-20px);
            }
        }
    `;
    document.head.appendChild(style);
}

// 12. INICIALIZAR TODO
window.addEventListener('load', () => {
    animateSkills();
    addAnimations();
    createNeonCursor();
    createParticles();
    
    console.log('%c✨ PORTAFOLIO NEON CARGADO ✨', 'color: #00ffff; font-size: 20px; text-shadow: 0 0 10px #00ffff;');
    console.log('%c🚀 Sebastian Pupo Castro', 'color: #ff00ff; font-size: 16px; text-shadow: 0 0 10px #ff00ff;');
    console.log('%c📧 Email: sebastianpupo8@gmail.com', 'color: #00ffff;');
    console.log('%c📱 Teléfono: +57 314 553 9168', 'color: #ffff00;');
});

window.addEventListener('scroll', checkScroll);