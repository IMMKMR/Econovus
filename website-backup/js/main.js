/* ═══════════════════════════════════════════
   ECONOVUS — Main JavaScript
   GSAP ScrollTrigger + All Animations
   ═══════════════════════════════════════════ */

import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { initParticles } from './particles.js';
import { initCounters } from './counters.js';
import { initThreeScene } from './three-scene.js';

gsap.registerPlugin(ScrollTrigger);

// ═══════ PRELOADER ═══════
function initPreloader() {
  const preloader = document.getElementById('preloader');
  
  window.addEventListener('load', () => {
    gsap.to(preloader, {
      opacity: 0,
      duration: 0.6,
      delay: 2.2,
      ease: 'power2.out',
      onComplete: () => {
        preloader.classList.add('hide');
        document.body.style.overflow = '';
        initHeroAnimations();
      }
    });
  });
}

// ═══════ HEADER SCROLL EFFECT ═══════
function initHeader() {
  const header = document.getElementById('main-header');
  
  ScrollTrigger.create({
    start: 'top -80',
    onUpdate: (self) => {
      if (self.scroll() > 80) {
        header.classList.add('scrolled');
      } else {
        header.classList.remove('scrolled');
      }
    }
  });

  // Smooth scroll for nav links
  document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      const targetId = link.getAttribute('href');
      if (targetId === '#') return;
      
      const target = document.querySelector(targetId);
      if (target) {
        window.scrollTo({
          top: target.offsetTop - 80,
          behavior: 'smooth'
        });
      }
    });
  });

  // Mobile menu
  const mobileBtn = document.getElementById('mobile-menu-btn');
  const nav = document.getElementById('header-nav');
  if (mobileBtn) {
    mobileBtn.addEventListener('click', () => {
      nav.classList.toggle('active');
      mobileBtn.classList.toggle('active');
    });
  }
}

// ═══════ HERO ANIMATIONS ═══════
function initHeroAnimations() {
  const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

  // Badge
  tl.to('[data-anim="fade-up"][data-delay="0.5"]', {
    opacity: 1,
    y: 0,
    duration: 0.8,
  }, 0.3);

  // Title
  tl.to('.hero-title', {
    opacity: 1,
    duration: 0.1,
  }, 0.5);

  // Animate title chars
  const titleEl = document.querySelector('.hero-title');
  if (titleEl) {
    const text = titleEl.innerHTML;
    // Simple word-by-word animation
    const words = titleEl.textContent.split(/\s+/);
    titleEl.innerHTML = text; // Keep the <br>
    
    tl.fromTo(titleEl, 
      { opacity: 0, y: 30 },
      { opacity: 1, y: 0, duration: 1, ease: 'power3.out' },
      0.5
    );
  }

  // Subtitle
  tl.to('.hero-subtitle', {
    opacity: 1,
    y: 0,
    duration: 0.8,
  }, 1.0);

  // Actions
  tl.to('.hero-actions', {
    opacity: 1,
    y: 0,
    duration: 0.8,
  }, 1.3);

  // Wordmark draw animation
  const wordmarkPaths = document.querySelectorAll('.wordmark-path');
  tl.to('.hero-wordmark', {
    opacity: 1,
    duration: 0.4,
  }, 1.6);

  wordmarkPaths.forEach((path, i) => {
    const length = path.getTotalLength ? path.getTotalLength() : 1000;
    path.style.strokeDasharray = length;
    path.style.strokeDashoffset = length;
    
    tl.to(path, {
      strokeDashoffset: 0,
      duration: 2,
      ease: 'power2.inOut',
    }, 1.8 + i * 0.1);
  });

  // Scroll indicator
  tl.to('.scroll-indicator', {
    opacity: 1,
    y: 0,
    duration: 0.6,
  }, 2.0);

  // Parallax on hero bg
  gsap.to('.hero-bg-image', {
    yPercent: 20,
    ease: 'none',
    scrollTrigger: {
      trigger: '.section-hero',
      start: 'top top',
      end: 'bottom top',
      scrub: 1,
    }
  });
}

// ═══════ SCROLL ANIMATIONS ═══════
function initScrollAnimations() {
  // Fade up animations
  document.querySelectorAll('[data-anim="fade-up"]').forEach(el => {
    // Skip hero elements (handled separately)
    if (el.closest('.section-hero')) return;
    
    gsap.to(el, {
      opacity: 1,
      y: 0,
      duration: 0.8,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: el,
        start: 'top 85%',
        toggleActions: 'play none none reverse',
      }
    });
  });

  // Scale in animations
  document.querySelectorAll('[data-anim="scale-in"]').forEach(el => {
    gsap.to(el, {
      opacity: 1,
      scale: 1,
      duration: 1,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: el,
        start: 'top 85%',
        toggleActions: 'play none none reverse',
      }
    });
  });

  // Split lines animation
  document.querySelectorAll('[data-anim="split-lines"]').forEach(el => {
    // Skip hero (handled separately)
    if (el.closest('.section-hero')) return;

    gsap.fromTo(el, 
      { opacity: 0, y: 40 },
      {
        opacity: 1,
        y: 0,
        duration: 1.2,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: el,
          start: 'top 85%',
          toggleActions: 'play none none reverse',
        }
      }
    );
  });

  // Split words (brand statement)
  document.querySelectorAll('[data-anim="split-words"]').forEach(el => {
    const children = el.querySelectorAll('.word-group, .word-accent, .word-highlight');
    
    gsap.fromTo(children,
      { opacity: 0, y: 30 },
      {
        opacity: 1,
        y: 0,
        duration: 0.8,
        stagger: 0.12,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: el,
          start: 'top 80%',
          toggleActions: 'play none none reverse',
        }
      }
    );
  });

  // Slide in animations
  document.querySelectorAll('[data-anim="slide-in"]').forEach(el => {
    const delay = parseFloat(el.dataset.delay) || 0;
    
    gsap.to(el, {
      opacity: 1,
      x: 0,
      duration: 0.8,
      delay: delay,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: el,
        start: 'top 90%',
        toggleActions: 'play none none reverse',
      }
    });
  });
}

// ═══════ 3D CARD TILT ═══════
function initCardTilt() {
  document.querySelectorAll('[data-anim="card-3d"]').forEach((card, index) => {
    const delay = parseFloat(card.dataset.delay) || 0;

    // Scroll reveal
    gsap.to(card, {
      opacity: 1,
      y: 0,
      rotateX: 0,
      duration: 0.8,
      delay: delay,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: card,
        start: 'top 85%',
        toggleActions: 'play none none reverse',
      }
    });

    // 3D tilt on mouse move
    const inner = card.querySelector('.card-inner');
    if (!inner) return;

    card.addEventListener('mousemove', (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      const rotateX = (y - centerY) / centerY * -6;
      const rotateY = (x - centerX) / centerX * 6;

      gsap.to(inner, {
        rotateX: rotateX,
        rotateY: rotateY,
        duration: 0.3,
        ease: 'power2.out',
        transformPerspective: 800,
      });
    });

    card.addEventListener('mouseleave', () => {
      gsap.to(inner, {
        rotateX: 0,
        rotateY: 0,
        duration: 0.5,
        ease: 'power3.out',
      });
    });
  });
}

// ═══════ STATS SECTION ═══════
function initStatsAnimations() {
  const statsSection = document.querySelector('.section-stats');
  if (!statsSection) return;

  // Stat bars
  ScrollTrigger.create({
    trigger: statsSection,
    start: 'top 70%',
    onEnter: () => {
      document.querySelectorAll('.stat-bar-fill').forEach(bar => {
        const width = bar.dataset.width || 0;
        bar.classList.add('animate');
        setTimeout(() => {
          bar.style.width = width + '%';
        }, 100);
      });
    },
    once: true,
  });

  // Counter animations
  document.querySelectorAll('[data-anim="counter"]').forEach(el => {
    const delay = parseFloat(el.dataset.delay) || 0;
    
    gsap.to(el, {
      opacity: 1,
      y: 0,
      duration: 0.8,
      delay: delay,
      ease: 'power3.out',
      scrollTrigger: {
        trigger: el,
        start: 'top 85%',
        toggleActions: 'play none none reverse',
      }
    });
  });
}

// ═══════ SUSTAINABILITY PARALLAX ═══════
function initSustainabilityParallax() {
  const bgImg = document.querySelector('.sustainability-bg-img');
  if (!bgImg) return;

  gsap.to(bgImg, {
    yPercent: 15,
    ease: 'none',
    scrollTrigger: {
      trigger: '.section-sustainability',
      start: 'top bottom',
      end: 'bottom top',
      scrub: 1,
    }
  });
}

// ═══════ SCROLL INDICATOR CLICK ═══════
function initScrollIndicator() {
  const btn = document.getElementById('scroll-indicator');
  if (btn) {
    btn.addEventListener('click', () => {
      const nextSection = document.getElementById('brand-statement');
      if (nextSection) {
        nextSection.scrollIntoView({ behavior: 'smooth' });
      }
    });
  }
}

// ═══════ CONTACT FORM ═══════
function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const btn = form.querySelector('#submit-btn');
    const originalText = btn.querySelector('span').textContent;
    
    btn.querySelector('span').textContent = 'Sending...';
    btn.disabled = true;

    // Simulate submission
    setTimeout(() => {
      btn.querySelector('span').textContent = 'Assessment Requested ✓';
      btn.style.background = 'var(--eco-forest)';
      
      setTimeout(() => {
        btn.querySelector('span').textContent = originalText;
        btn.disabled = false;
        btn.style.background = '';
        form.reset();
      }, 3000);
    }, 1500);
  });
}

// ═══════ INITIALIZE ═══════
document.addEventListener('DOMContentLoaded', () => {
  // Init Three.js first so it can handle the preloader fade out when the model loads
  initThreeScene();

  window.addEventListener('modelLoaded', () => {
    initHeroAnimations();
  });

  // initPreloader(); <-- We handle preloader hide in three-scene.js now
  initHeader();
  initScrollAnimations();
  initCardTilt();
  initStatsAnimations();
  initCounters();
  initSustainabilityParallax();
  initScrollIndicator();
  initContactForm();

  // Init particles after a short delay (optional now that we have 3D, but can keep as an overlay)
  setTimeout(() => {
    initParticles('hero-particles');
  }, 100);
});
