/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — Main Application Controller
   Coordinates:
   1. Interactive "Draw a Circle" + 3D Morph Intro (`intro-page.js`)
   2. Persistent Scroll-Driven 3D Morphing Logo (`logo-scroll.js`)
   3. Interactive 3D Deconstructed Solution Boxes (`deconstructed-boxes.js`)
   4. Video Playback & Controls (Hero Background Video + Made With Purpose Video)
   5. GSAP ScrollTrigger Section Reveal Animations & Enquiry Form
   ═══════════════════════════════════════════════════════════════════════ */

import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { initHybridScrollEngine, registerSectionFlow } from './scroll-engine.js';
import { initIntroPage } from './intro-page.js';
import { initLogoScrollJourney } from './logo-scroll.js';
import { initDeconstructedBoxes } from './deconstructed-boxes.js';
import { initHomeShowcase } from './home-showcase.js';
import './client.js';
import './ecometer-link.js';

gsap.registerPlugin(ScrollTrigger);

// ═══════ HEADER & NAVIGATION ═══════
function initHeader() {
  // Mobile menu toggle
  const mobileBtn = document.getElementById('mobile-menu-btn');
  const nav = document.getElementById('header-nav');
  if (mobileBtn && nav) {
    mobileBtn.addEventListener('click', () => {
      nav.classList.toggle('active');
      mobileBtn.classList.toggle('active');
    });

    nav.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        nav.classList.remove('active');
        mobileBtn.classList.remove('active');
      });
    });
  }
}

// ═══════ VIDEO CONTROLLERS (HERO BG + MADE WITH PURPOSE SECTION) ═══════
function initVideos() {
  const heroVideo = document.getElementById('hero-bg-video');
  if (heroVideo) {
    heroVideo.muted = true;
    heroVideo.play().catch(() => {});
  }

  const purposeVideo = document.getElementById('made-with-purpose-video');
  const toggleBtn = document.getElementById('purpose-video-toggle');
  const statusSpan = document.getElementById('purpose-video-status');

  if (purposeVideo) {
    purposeVideo.muted = true;
    purposeVideo.play().catch(() => {});

    if (toggleBtn && statusSpan) {
      toggleBtn.addEventListener('click', () => {
        if (purposeVideo.paused) {
          purposeVideo.play();
          statusSpan.textContent = purposeVideo.muted
            ? 'Inside Econovus · Playing'
            : 'Inside Econovus · Sound On';
        } else if (purposeVideo.muted) {
          purposeVideo.muted = false;
          statusSpan.textContent = 'Inside Econovus · Sound On';
        } else {
          purposeVideo.muted = true;
          statusSpan.textContent = 'Inside Econovus · Muted';
        }
      });
    }
  }
}

// ═══════ SCROLL REVEAL & IMPACT COUNTER ANIMATIONS ═══════
function initScrollAnimations() {
  const fadeEls = document.querySelectorAll('[data-anim="fade-up"]');
  fadeEls.forEach((el) => {
    gsap.fromTo(
      el,
      { opacity: 0, y: 18 },
      {
        opacity: 1,
        y: 0,
        duration: 1.05,
        ease: 'power2.out',
        scrollTrigger: {
          trigger: el,
          start: 'top 90%',
          toggleActions: 'play none none none',
        },
      }
    );
  });

  // Animated Number Counters for 03 / IMPACT THAT ADDS UP (93%, 15%, 1 Ton+, 500+) & About Us stats
  const counterEls = document.querySelectorAll('[data-count-target]');
  counterEls.forEach((el, idx) => {
    const target = parseFloat(el.dataset.countTarget);
    const startVal = parseFloat(el.dataset.countStart || '0');
    const prefix = el.dataset.countPrefix || '';
    const suffix = el.dataset.countSuffix || '';
    const decimals = parseInt(el.dataset.countDecimals || '0', 10);

    const counterState = { val: startVal };

    ScrollTrigger.create({
      trigger: el,
      start: 'top 88%',
      onEnter: () => {
        gsap.fromTo(
          counterState,
          { val: startVal },
          {
            val: target,
            duration: 1.85,
            delay: (idx % 4) * 0.12,
            ease: 'power3.out',
            onUpdate: () => {
              const formatted =
                decimals > 0
                  ? counterState.val >= target - 0.05
                    ? target.toFixed(0)
                    : counterState.val.toFixed(decimals)
                  : Math.round(counterState.val).toString();
              el.textContent = `${prefix}${formatted}${suffix}`;
            },
          }
        );

        gsap.fromTo(
          el,
          { scale: 0.94, filter: 'brightness(1.35)' },
          {
            scale: 1,
            filter: 'brightness(1)',
            duration: 1.4,
            delay: (idx % 4) * 0.12,
            ease: 'expo.out',
          }
        );
      },
      onLeaveBack: () => {
        el.textContent = `${prefix}${startVal}${suffix}`;
      },
    });
  });

  // Animated Editorial Rules & Contour Wave Parallax in 03 / IMPACT THAT ADDS UP
  document.querySelectorAll('.f-anim-rule, .f-rule-impact-full').forEach((rule, idx) => {
    gsap.fromTo(
      rule,
      { scaleX: 0, transformOrigin: 'left center' },
      {
        scaleX: 1,
        duration: 1.25,
        delay: idx * 0.1,
        ease: 'expo.out',
        scrollTrigger: {
          trigger: rule,
          start: 'top 92%',
          toggleActions: 'play none none reverse',
        },
      }
    );
  });

  const impactContours = document.querySelector('.f-impact-contours img');
  if (impactContours) {
    gsap.fromTo(
      impactContours,
      { yPercent: -6, rotate: -4 },
      {
        yPercent: 6,
        rotate: 4,
        ease: 'none',
        scrollTrigger: {
          trigger: '#sustainability',
          start: 'top bottom',
          end: 'bottom top',
          scrub: 1,
        },
      }
    );
  }
}

// ═══════ ENQUIRY FORM HANDLER ═══════
function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const btn = document.getElementById('submit-btn');
    const labelSpan = btn?.querySelector('span');
    if (!btn || !labelSpan) return;

    const origText = labelSpan.textContent;
    labelSpan.textContent = 'Sending enquiry…';
    btn.disabled = true;

    setTimeout(() => {
      labelSpan.textContent = 'Enquiry Sent ✓';
      setTimeout(() => {
        labelSpan.textContent = origText;
        btn.disabled = false;
        form.reset();
      }, 2800);
    }, 1000);
  });
}

// ═══════ BOOTSTRAP ═══════
document.addEventListener('DOMContentLoaded', () => {
  initHeader();
  initVideos();
  initContactForm();
  initHybridScrollEngine();

  const isHomePage = document.body.classList.contains('page-home');

  // Initialize 3D Deconstructed Boxes on any page that has `.f-box-3d-viewport` (Home & About Us)
  initDeconstructedBoxes();
  initScrollAnimations();

  if (isHomePage) {
    initHomeShowcase();
    initLogoScrollJourney();
    registerSectionFlow([
      '.home-after-showcase',
      '#industries',
      '#ch-scale',
      '#inside-econovus',
      '#sustainability',
      '#clients',
      '#global-expertise',
      '#certifications',
      '#contact',
      '.f-footer',
    ]);
    registerSectionFlow([
      '.home-after-showcase',
      '#industries',
      '#ch-scale',
      '#inside-econovus',
      '#sustainability',
      '#clients',
      '#global-expertise',
      '#certifications',
      '#contact',
      '.f-footer',
    ]);
    initIntroPage();

    window.addEventListener('introComplete', () => {
      ScrollTrigger.refresh();
    }, { once: true });
  }
});
