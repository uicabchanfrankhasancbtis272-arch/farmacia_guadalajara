// ===== FUNCIONALIDADES MEJORADAS =====

// Inicialización cuando el DOM está listo
document.addEventListener('DOMContentLoaded', function() {
    initImageLoading();
    initProductCards();
    initSmoothScrolling();
    initCountdownTimers();
    initCartAnimations();
});

// ===== MANEJO DE IMÁGENES =====
function initImageLoading() {
    // Lazy loading para imágenes
    const images = document.querySelectorAll('img[data-src]');
    
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    images.forEach(img => imageObserver.observe(img));
}

// Fallback para imágenes rotas
document.addEventListener('error', function(e) {
    if (e.target.tagName === 'IMG') {
        e.target.src = '/static/images/productos/default/producto-default.jpg';
        e.target.alt = 'Imagen no disponible';
        e.target.classList.add('img-error');
    }
}, true);

// ===== TARJETAS DE PRODUCTO INTERACTIVAS =====
function initProductCards() {
    const productCards = document.querySelectorAll('.product-card');
    
    productCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px)';
            this.style.boxShadow = '0 15px 35px rgba(0, 0, 0, 0.15)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = '0 5px 15px rgba(0, 0, 0, 0.08)';
        });
        
        // Efecto de click
        card.addEventListener('click', function(e) {
            if (!e.target.closest('.btn')) {
                this.style.transform = 'scale(0.98)';
                setTimeout(() => {
                    this.style.transform = '';
                }, 150);
            }
        });
    });
}

// ===== SCROLL SUAVE =====
function initSmoothScrolling() {
    const links = document.querySelectorAll('a[href^="#"]');
    
    links.forEach(link => {
        link.addEventListener('click', function(e) {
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
}

// ===== COUNTDOWN TIMERS =====
function initCountdownTimers() {
    const timers = document.querySelectorAll('.countdown-timer');
    
    timers.forEach(timer => {
        const endTime = timer.dataset.endTime;
        if (endTime) {
            startCountdown(timer, endTime);
        }
    });
}

function startCountdown(timerElement, endTime) {
    function updateTimer() {
        const now = new Date().getTime();
        const end = new Date(endTime).getTime();
        const distance = end - now;
        
        if (distance < 0) {
            timerElement.innerHTML = 'Oferta finalizada';
            return;
        }
        
        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);
        
        timerElement.innerHTML = `
            <div class="countdown-item">
                <span class="countdown-number">${days}</span>
                <span class="countdown-label">Días</span>
            </div>
            <div class="countdown-item">
                <span class="countdown-number">${hours}</span>
                <span class="countdown-label">Horas</span>
            </div>
            <div class="countdown-item">
                <span class="countdown-number">${minutes}</span>
                <span class="countdown-label">Min</span>
            </div>
            <div class="countdown-item">
                <span class="countdown-number">${seconds}</span>
                <span class="countdown-label">Seg</span>
            </div>
        `;
    }
    
    updateTimer();
    setInterval(updateTimer, 1000);
}

// ===== ANIMACIONES DEL CARRITO =====
function initCartAnimations() {
    // Animación al agregar al carrito
    document.addEventListener('click', function(e) {
        if (e.target.closest('.add-to-cart')) {
            const button = e.target.closest('.add-to-cart');
            animateAddToCart(button);
        }
    });
}

function animateAddToCart(button) {
    const originalText = button.innerHTML;
    
    // Efecto visual
    button.style.transform = 'scale(0.95)';
    button.innerHTML = '<i class="fas fa-check"></i> Agregado';
    button.classList.add('btn-success');
    button.classList.remove('btn-primary');
    
    setTimeout(() => {
        button.style.transform = '';
        button.innerHTML = originalText;
        button.classList.remove('btn-success');
        button.classList.add('btn-primary');
    }, 2000);
}

// ===== BÚSQUEDA EN TIEMPO REAL =====
function initSearch() {
    const searchInput = document.getElementById('searchProducts');
    if (searchInput) {
        let searchTimeout;
        
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                performSearch(this.value);
            }, 300);
        });
    }
}

function performSearch(query) {
    // Implementar búsqueda AJAX aquí
    console.log('Buscando:', query);
}

// ===== GESTIÓN DE FAVORITOS =====
function toggleFavorite(productId, button) {
    button.classList.toggle('active');
    button.querySelector('i').classList.toggle('fas');
    button.querySelector('i').classList.toggle('far');
    
    // Animación de corazón
    button.style.transform = 'scale(1.2)';
    setTimeout(() => {
        button.style.transform = 'scale(1)';
    }, 300);
    
    // Aquí iría la llamada AJAX para guardar en favoritos
}

// ===== NOTIFICACIONES =====
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} notification`;
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" onclick="this.parentElement.remove()"></button>
    `;
    
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 9999;
        min-width: 300px;
        animation: slideInRight 0.3s ease-out;
    `;
    
    document.body.appendChild(notification);
    
    // Auto-remove después de 5 segundos
    setTimeout(() => {
        if (notification.parentElement) {
            notification.style.animation = 'slideOutRight 0.3s ease-in';
            setTimeout(() => notification.remove(), 300);
        }
    }, 5000);
}

// ===== ANIMACIONES CSS =====
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
    
    .countdown-item {
        display: inline-block;
        text-align: center;
        margin: 0 5px;
        padding: 10px;
        background: rgba(255, 255, 255, 0.2);
        border-radius: 8px;
        min-width: 60px;
    }
    
    .countdown-number {
        display: block;
        font-size: 1.5rem;
        font-weight: bold;
    }
    
    .countdown-label {
        display: block;
        font-size: 0.8rem;
        opacity: 0.8;
    }
    
    .img-error {
        filter: grayscale(100%);
        opacity: 0.7;
    }
`;
document.head.appendChild(style);

// ===== FORM VALIDATION =====
function validateForm(form) {
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

// ===== LOADING STATES =====
function setLoadingState(element, isLoading) {
    if (isLoading) {
        element.classList.add('loading');
        element.disabled = true;
    } else {
        element.classList.remove('loading');
        element.disabled = false;
    }
}

// Exportar funciones para uso global
window.toggleFavorite = toggleFavorite;
window.showNotification = showNotification;
window.validateForm = validateForm;
window.setLoadingState = setLoadingState;