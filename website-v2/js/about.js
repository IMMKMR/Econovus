/* About page (v2): hero entrance, scroll-folded box in the philosophy section, connected manufacturing steps */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { Seq } from './seq.js';

gsap.registerPlugin(ScrollTrigger);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));

/* hero: slow settle of the factory photo + gentle parallax */
const hero = $('.f-about-hero');
if (hero) {
  requestAnimationFrame(() => hero.classList.add('is-in'));
  gsap.to('.f-about-hero-bg', { yPercent: 12, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
}

/* philosophy: a flat sheet folds into the box as the section scrolls through the screen */
const fold = $('#about-fold');
if (fold) {
  const meter = $('.about-fold-meter i');
  const pick = fetch('./sequences/fold-light/f_000.webp', { method: 'HEAD' })
    .then(r => r.ok && (r.headers.get('content-type') || '').includes('image')).catch(() => false);
  let seq = null, p = 0;
  ScrollTrigger.create({
    trigger: fold, start: 'top bottom+=400', once: true,
    onEnter: () => pick.then(light => {
      seq = new Seq(fold, light ? 'fold-light' : 'fold', light ? { count: 72, fit: 'contain', zoom: 1.4 } : { count: 72 });
      seq.set(p);
    }),
  });
  ScrollTrigger.create({
    trigger: '.f-about-philosophy', start: 'top 75%', end: 'bottom 35%', scrub: .6,
    onUpdate: s => { p = clamp(s.progress); seq?.set(p); if (meter) meter.style.transform = `scaleX(${p})`; },
  });
}

/* manufacturing: the line draws across and each step lights as it is reached */
const grid = $('.f-mfg-steps-grid');
if (grid) {
  const line = document.createElement('span');
  line.className = 'mfg-line';
  grid.prepend(line);
  const steps = $$('.f-mfg-step', grid);
  ScrollTrigger.create({
    trigger: grid, start: 'top 85%', end: 'top 45%', scrub: .5,
    onUpdate: s => {
      line.style.transform = `scaleX(${s.progress})`;
      steps.forEach((el, i) => el.classList.toggle('on', s.progress >= i / steps.length + .02));
    },
  });
}
