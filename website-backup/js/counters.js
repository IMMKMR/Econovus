/* ═══════════════════════════════════════════
   ECONOVUS — Animated Number Counters
   ═══════════════════════════════════════════ */

import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

export function initCounters() {
  const counters = document.querySelectorAll('.stat-number[data-target]');
  
  counters.forEach(counter => {
    const target = parseInt(counter.dataset.target, 10);
    
    ScrollTrigger.create({
      trigger: counter.closest('.stat-item'),
      start: 'top 80%',
      onEnter: () => {
        animateCounter(counter, target);
      },
      once: true,
    });
  });
}

function animateCounter(element, target) {
  const obj = { value: 0 };
  
  gsap.to(obj, {
    value: target,
    duration: 2,
    ease: 'power2.out',
    onUpdate: () => {
      element.textContent = Math.round(obj.value);
    }
  });
}
