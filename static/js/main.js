// fasoEbook - JavaScript léger pour interactions UX et effets de scroll

document.addEventListener('DOMContentLoaded', function() {
    // ============================================
    // Navbar scroll effect
    // ============================================
    const navbar = document.querySelector('.navbar');
    let lastScroll = 0;
    
    window.addEventListener('scroll', function() {
        const currentScroll = window.pageYOffset;
        
        // Ajouter classe scrolled quand on scroll
        if (currentScroll > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
        
        lastScroll = currentScroll;
    });

    // ============================================
    // Mobile search toggle
    // ============================================
    const mobileSearchToggle = document.getElementById('mobile-search-toggle');
    const navCenter = document.querySelector('.nav-center');
    const searchInput = document.getElementById('search-input');
    
    // Fonction pour fermer la recherche mobile (accessible globalement dans le scope)
    let closeMobileSearch = function() {
        if (navCenter && window.innerWidth <= 768) {
            navCenter.classList.remove('active');
        }
    };
    
    if (mobileSearchToggle) {
        mobileSearchToggle.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            
            if (navCenter) {
                const isActive = navCenter.classList.contains('active');
                navCenter.classList.toggle('active');
                
                // Si on ouvre la recherche, focus sur l'input
                if (!isActive && searchInput) {
                    setTimeout(() => {
                        searchInput.focus();
                    }, 200);
                }
            }
        });
    }
    
    if (navCenter) {
        // Fermer la recherche si on clique en dehors
        document.addEventListener('click', function(e) {
            if (navCenter.classList.contains('active')) {
                if (!navCenter.contains(e.target) && 
                    mobileSearchToggle && 
                    !mobileSearchToggle.contains(e.target)) {
                    navCenter.classList.remove('active');
                }
            }
        });
        
        // Fermer la recherche quand on soumet le formulaire
        const searchForm = document.getElementById('search-form');
        if (searchForm) {
            searchForm.addEventListener('submit', function() {
                if (window.innerWidth <= 768) {
                    navCenter.classList.remove('active');
                }
            });
        }
    }

    // ============================================
    // Account dropdown menu
    // ============================================
    const accountToggle = document.getElementById('account-toggle');
    const accountDropdown = document.querySelector('.account-dropdown');
    
    if (accountToggle && accountDropdown) {
        accountToggle.addEventListener('click', function(e) {
            e.preventDefault();
            accountDropdown.classList.toggle('active');
        });
        
        // Fermer le dropdown quand on clique en dehors
        document.addEventListener('click', function(e) {
            if (!accountDropdown.contains(e.target)) {
                accountDropdown.classList.remove('active');
            }
        });
        
        // Fermer le dropdown quand on clique sur un lien du menu
        const accountMenuLinks = accountDropdown.querySelectorAll('.account-menu a');
        accountMenuLinks.forEach(link => {
            link.addEventListener('click', function() {
                accountDropdown.classList.remove('active');
            });
        });
    }

    // ============================================
    // Mobile menu toggle
    // ============================================
    const mobileMenuToggle = document.querySelector('.mobile-menu-toggle');
    const navMenu = document.querySelector('.nav-menu');
    
    if (mobileMenuToggle) {
        mobileMenuToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
            const icon = this.querySelector('i');
            if (navMenu.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-times');
            } else {
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });
        
        // Fermer le menu quand on clique sur un lien (sauf le toggle du compte)
        const navLinks = navMenu.querySelectorAll('a:not(#account-toggle)');
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                // Ne pas fermer si c'est un lien du dropdown du compte
                if (!this.closest('.account-menu')) {
                    navMenu.classList.remove('active');
                    const icon = mobileMenuToggle.querySelector('i');
                    icon.classList.remove('fa-times');
                    icon.classList.add('fa-bars');
                }
            });
        });
        
        // Fermer le menu quand on clique sur un lien du dropdown du compte
        if (accountDropdown) {
            const accountMenuLinks = accountDropdown.querySelectorAll('.account-menu a');
            accountMenuLinks.forEach(link => {
                link.addEventListener('click', function() {
                    accountDropdown.classList.remove('active');
                    navMenu.classList.remove('active');
                    const icon = mobileMenuToggle.querySelector('i');
                    icon.classList.remove('fa-times');
                    icon.classList.add('fa-bars');
                });
            });
        }
    }

    // ============================================
    // Smooth scroll absolu
    // ============================================
    // Smooth scroll pour tous les liens d'ancrage (uniquement les ancres, pas les liens normaux)
    document.querySelectorAll('a[href^="#"]:not(.footer-link)').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            // Ne traiter que les vraies ancres (commençant par # suivi d'un caractère)
            if (href !== '#' && href.length > 1 && href.startsWith('#')) {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    const offsetTop = target.offsetTop - 80; // Compenser la navbar
                    window.scrollTo({
                        top: offsetTop,
                        behavior: 'smooth'
                    });
                }
            }
            // Ne pas empêcher le comportement par défaut pour les autres liens
        });
    });
    

    // ============================================
    // Scroll animations (fade-in, slide-in)
    // ============================================
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                // Ne plus observer une fois visible pour performance
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Observer les éléments avec classes d'animation
    const animatedElements = document.querySelectorAll(
        '.ebook-card, .advantage-card, .ebook-detail-content, .cart-item, .order-card'
    );
    
    animatedElements.forEach((el, index) => {
        // Ajouter un délai progressif pour un effet cascade
        setTimeout(() => {
            el.classList.add('fade-in');
            observer.observe(el);
        }, index * 50);
    });

    // ============================================
    // Animation fade-in pour les messages
    // ============================================
    const messages = document.querySelectorAll('.alert');
    messages.forEach((msg, index) => {
        msg.style.opacity = '0';
        msg.style.transform = 'translateY(-10px)';
        msg.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
        
        setTimeout(() => {
            msg.style.opacity = '1';
            msg.style.transform = 'translateY(0)';
        }, 100 + (index * 100));
        
        // Auto-hide après 5 secondes
        setTimeout(() => {
            msg.style.opacity = '0';
            msg.style.transform = 'translateY(-10px)';
            setTimeout(() => {
                msg.style.display = 'none';
            }, 300);
        }, 5000 + (index * 500));
    });

    // ============================================
    // Parallax effect léger pour hero section
    // ============================================
    const hero = document.querySelector('.hero');
    if (hero) {
        window.addEventListener('scroll', function() {
            const scrolled = window.pageYOffset;
            const rate = scrolled * 0.5;
            hero.style.transform = `translateY(${rate}px)`;
        });
    }

    // ============================================
    // Ajout au panier avec animation
    // ============================================
    const addToCartButtons = document.querySelectorAll('.add-to-cart-btn, .btn-add-cart');
    addToCartButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            // Animation de feedback
            this.style.transform = 'scale(0.95)';
            setTimeout(() => {
                this.style.transform = '';
            }, 200);
        });
    });

    // ============================================
    // Scroll to top button (optionnel)
    // ============================================
    let scrollToTopBtn = document.createElement('button');
    scrollToTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i>';
    scrollToTopBtn.className = 'scroll-to-top';
    scrollToTopBtn.style.cssText = `
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background-color: var(--color-orange);
        color: white;
        border: none;
        cursor: pointer;
        display: none;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        box-shadow: var(--shadow-medium);
        z-index: 999;
        transition: all 0.3s ease;
    `;
    
    document.body.appendChild(scrollToTopBtn);
    
    window.addEventListener('scroll', function() {
        if (window.pageYOffset > 300) {
            scrollToTopBtn.style.display = 'flex';
        } else {
            scrollToTopBtn.style.display = 'none';
        }
    });
    
    scrollToTopBtn.addEventListener('click', function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
    
    scrollToTopBtn.addEventListener('mouseenter', function() {
        this.style.transform = 'scale(1.1)';
        this.style.backgroundColor = '#B45309';
    });
    
    scrollToTopBtn.addEventListener('mouseleave', function() {
        this.style.transform = 'scale(1)';
        this.style.backgroundColor = 'var(--color-orange)';
    });

    // ============================================
    // Recherche asynchrone
    // ============================================
    const searchForm = document.getElementById('search-form');
    const searchResults = document.getElementById('search-results');
    let searchTimeout;
    let currentSearchRequest = null;

    if (searchInput && searchResults) {
        // Recherche au fur et à mesure de la saisie
        searchInput.addEventListener('input', function() {
            const query = this.value.trim();
            
            // Annuler la requête précédente si elle existe
            if (currentSearchRequest) {
                currentSearchRequest.abort();
            }
            
            // Masquer les résultats si la recherche est vide
            if (query.length < 2) {
                searchResults.classList.remove('active');
                searchResults.innerHTML = '';
                return;
            }
            
            // Délai avant de lancer la recherche (debounce)
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                performSearch(query);
            }, 300);
        });
        
        // Afficher les résultats quand on focus sur l'input
        searchInput.addEventListener('focus', function() {
            const query = this.value.trim();
            if (query.length >= 2 && searchResults.innerHTML) {
                searchResults.classList.add('active');
            }
        });
        
        // Masquer les résultats quand on clique en dehors
        document.addEventListener('click', function(e) {
            if (!e.target.closest('.search-container')) {
                searchResults.classList.remove('active');
            }
        });
        
        // Empêcher le submit du formulaire si on utilise la recherche asynchrone
        searchForm.addEventListener('submit', function(e) {
            const query = searchInput.value.trim();
            if (query.length >= 2) {
                // Laisser le formulaire se soumettre normalement pour une recherche complète
                return true;
            }
            e.preventDefault();
            return false;
        });
    }
    
    function performSearch(query) {
        if (!query || query.length < 2) {
            return;
        }
        
        // Afficher le loader
        searchResults.innerHTML = '<div class="search-results-loading"><i class="fas fa-spinner"></i> Recherche en cours...</div>';
        searchResults.classList.add('active');
        
        // Créer une nouvelle requête
        const xhr = new XMLHttpRequest();
        currentSearchRequest = xhr;
        
        // Utiliser l'URL relative pour l'API de recherche
        const searchApiUrl = '/api/recherche/';
        xhr.open('GET', `${searchApiUrl}?q=${encodeURIComponent(query)}`, true);
        xhr.setRequestHeader('X-Requested-With', 'XMLHttpRequest');
        
        xhr.onload = function() {
            if (xhr.status === 200) {
                try {
                    const data = JSON.parse(xhr.responseText);
                    displaySearchResults(data);
                } catch (e) {
                    console.error('Erreur parsing JSON:', e);
                    searchResults.innerHTML = '<div class="search-results-empty">Erreur lors de la recherche</div>';
                }
            } else {
                searchResults.innerHTML = '<div class="search-results-empty">Erreur lors de la recherche</div>';
            }
            currentSearchRequest = null;
        };
        
        xhr.onerror = function() {
            searchResults.innerHTML = '<div class="search-results-empty">Erreur de connexion</div>';
            currentSearchRequest = null;
        };
        
        xhr.onabort = function() {
            currentSearchRequest = null;
        };
        
        xhr.send();
    }
    
    function displaySearchResults(data) {
        if (!data.ebooks || data.ebooks.length === 0) {
            searchResults.innerHTML = '<div class="search-results-empty">Aucun résultat trouvé</div>';
            return;
        }
        
        let html = '';
        data.ebooks.forEach(ebook => {
            html += `
                <a href="${ebook.detail_url}" class="search-results-item">
                    <div class="search-results-item-cover">
                        ${ebook.cover_url ? 
                            `<img src="${ebook.cover_url}" alt="${ebook.title}">` : 
                            '<div class="ebook-placeholder" style="font-size: 1.5rem; display: flex; align-items: center; justify-content: center; height: 100%;">📖</div>'
                        }
                    </div>
                    <div class="search-results-item-info">
                        <h4>${escapeHtml(ebook.title)}</h4>
                        <p>${escapeHtml(ebook.price)}</p>
                        <span>${ebook.pages} pages</span>
                    </div>
                </a>
            `;
        });
        
        searchResults.innerHTML = html;
        searchResults.classList.add('active');
        
        // Fermer la recherche mobile quand on clique sur un résultat
        if (window.innerWidth <= 768) {
            const resultItems = searchResults.querySelectorAll('.search-results-item');
            resultItems.forEach(item => {
                item.addEventListener('click', function() {
                    closeMobileSearch();
                });
            });
        }
    }
    
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // ============================================
    // FAQ Accordion
    // ============================================
    const faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(item => {
        const question = item.querySelector('.faq-question');
        if (question) {
            question.addEventListener('click', function() {
                const isActive = item.classList.contains('active');
                
                // Fermer tous les autres items
                faqItems.forEach(otherItem => {
                    if (otherItem !== item) {
                        otherItem.classList.remove('active');
                    }
                });
                
                // Toggle l'item actuel
                if (isActive) {
                    item.classList.remove('active');
                } else {
                    item.classList.add('active');
                }
            });
        }
    });

    // ============================================
    // Testimonials Carousel
    // ============================================
    const testimonialsCarousel = document.querySelector('.testimonials-carousel');
    if (testimonialsCarousel) {
        const slides = testimonialsCarousel.querySelectorAll('.testimonial-slide');
        const prevBtn = testimonialsCarousel.querySelector('.carousel-prev');
        const nextBtn = testimonialsCarousel.querySelector('.carousel-next');
        const indicators = testimonialsCarousel.querySelectorAll('.carousel-indicator');
        
        let currentSlide = 0;
        const totalSlides = slides.length;
        
        function showSlide(index) {
            // S'assurer que l'index est dans les limites
            if (index < 0) {
                currentSlide = totalSlides - 1;
            } else if (index >= totalSlides) {
                currentSlide = 0;
            } else {
                currentSlide = index;
            }
            
            // Mettre à jour les slides
            slides.forEach((slide, i) => {
                slide.classList.remove('active');
                if (i === currentSlide) {
                    slide.classList.add('active');
                }
            });
            
            // Mettre à jour les indicateurs
            indicators.forEach((indicator, i) => {
                indicator.classList.remove('active');
                if (i === currentSlide) {
                    indicator.classList.add('active');
                }
            });
        }
        
        // Navigation précédent
        if (prevBtn) {
            prevBtn.addEventListener('click', function() {
                showSlide(currentSlide - 1);
            });
        }
        
        // Navigation suivant
        if (nextBtn) {
            nextBtn.addEventListener('click', function() {
                showSlide(currentSlide + 1);
            });
        }
        
        // Navigation par indicateurs
        indicators.forEach((indicator, index) => {
            indicator.addEventListener('click', function() {
                showSlide(index);
            });
        });
        
        // Auto-play optionnel (désactivé par défaut, peut être activé)
        // let autoPlayInterval = setInterval(() => {
        //     showSlide(currentSlide + 1);
        // }, 5000);
        
        // Pause auto-play au survol
        // testimonialsCarousel.addEventListener('mouseenter', () => {
        //     clearInterval(autoPlayInterval);
        // });
        
        // Reprendre auto-play quand on quitte
        // testimonialsCarousel.addEventListener('mouseleave', () => {
        //     autoPlayInterval = setInterval(() => {
        //         showSlide(currentSlide + 1);
        //     }, 5000);
        // });
    }

    // ============================================
    // Testimonial Modal
    // ============================================
    const testimonialModal = document.getElementById('testimonial-modal');
    const openTestimonialBtn = document.getElementById('open-testimonial-modal');
    const closeTestimonialBtn = document.getElementById('close-testimonial-modal');
    
    if (openTestimonialBtn && testimonialModal) {
        openTestimonialBtn.addEventListener('click', function() {
            testimonialModal.classList.add('active');
            document.body.style.overflow = 'hidden'; // Empêcher le scroll du body
        });
    }
    
    if (closeTestimonialBtn && testimonialModal) {
        closeTestimonialBtn.addEventListener('click', function() {
            testimonialModal.classList.remove('active');
            document.body.style.overflow = ''; // Réactiver le scroll
        });
    }
    
    // Fermer la modal en cliquant en dehors
    if (testimonialModal) {
        testimonialModal.addEventListener('click', function(e) {
            if (e.target === testimonialModal) {
                testimonialModal.classList.remove('active');
                document.body.style.overflow = '';
            }
        });
    }
    
    // Fermer la modal avec la touche Escape
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && testimonialModal && testimonialModal.classList.contains('active')) {
            testimonialModal.classList.remove('active');
            document.body.style.overflow = '';
        }
    });
    
    // Rating stars interaction
    const ratingStars = document.querySelectorAll('.rating-star');
    ratingStars.forEach(star => {
        star.addEventListener('click', function() {
            const rating = this.dataset.rating;
            const radio = document.getElementById(`rating-${rating}`);
            if (radio) {
                radio.checked = true;
            }
        });
    });
    
    // File upload preview
    const photoInput = document.getElementById('testimonial-photo');
    const photoPreview = document.getElementById('photo-preview');
    
    if (photoInput && photoPreview) {
        photoInput.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                if (file.type.startsWith('image/')) {
                    const reader = new FileReader();
                    reader.onload = function(e) {
                        photoPreview.innerHTML = `
                            <img src="${e.target.result}" alt="Aperçu">
                            <button type="button" class="file-preview-remove" onclick="document.getElementById('testimonial-photo').value=''; document.getElementById('photo-preview').innerHTML=''; document.getElementById('photo-preview').classList.remove('active');">Supprimer</button>
                        `;
                        photoPreview.classList.add('active');
                    };
                    reader.readAsDataURL(file);
                } else {
                    alert('Veuillez sélectionner une image valide.');
                    photoInput.value = '';
                }
            }
        });
    }

    // ============================================
    // Hero Carousel (Auto-play, sans boutons)
    // ============================================
    const heroCarousel = document.querySelector('.hero-carousel');
    if (heroCarousel) {
        const slides = heroCarousel.querySelectorAll('.hero-carousel-slide');
        let currentSlide = 0;
        const totalSlides = slides.length;
        
        if (totalSlides > 1) {
            function showNextSlide() {
                // Masquer la slide actuelle
                slides[currentSlide].classList.remove('active');
                
                // Passer à la suivante
                currentSlide = (currentSlide + 1) % totalSlides;
                
                // Afficher la nouvelle slide
                slides[currentSlide].classList.add('active');
            }
            
            // Auto-play toutes les 4 secondes
            setInterval(showNextSlide, 4000);
        }
    }

    // ============================================
    // Lazy loading pour les images (amélioration performance)
    // ============================================
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    if (img.dataset.src) {
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                        observer.unobserve(img);
                    }
                }
            });
        });

        document.querySelectorAll('img[data-src]').forEach(img => {
            imageObserver.observe(img);
        });
    }
});
