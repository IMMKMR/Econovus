/* Home page: poster grid + scroll-scrubbed product showcase (photoreal Blender renders) */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { SOLUTIONS } from './data.js';
import { Seq, FRAMES_V } from './seq.js';

gsap.registerPlugin(ScrollTrigger);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const POSTER = (k, i) => `./sequences/${k}/f_${String(i).padStart(3, '0')}.webp?v=${FRAMES_V}`;

export function initHomeShowcase() {
  const grid = $('#home-sol-grid');
  if (grid) {
    grid.innerHTML = SOLUTIONS.map(s => {
      const k = s.builder.startsWith('fam-') ? s.builder + '-light' : s.builder;
      const hi = (s.count || 48) - 6;
      return `<a class="s-pcard" href="./solution.html?id=${s.id}">
      <div class="im"><img src="${POSTER(k, 5)}" alt="${s.name}" loading="lazy"><img src="${POSTER(k, hi)}" alt="" loading="lazy"></div>
      <div class="tx"><small>${s.num} / SOLUTION</small><h4>${s.name}</h4><p>${s.tagline}</p></div></a>`;
    }).join('');
  }
  const sec = $('#showcase'); if (!sec) return;
  const canvas = $('#sc-seq'), nameEl = $('#sc-name'), cap = $('#sc-cap'), prog = $('#sc-prog'), link = $('#sc-link');
  const stats = $$('.s-stat', sec);
  prog.innerHTML = SOLUTIONS.map(() => '<i><b></b></i>').join('');
  const bars = $$('b', prog);
  let seq = null, cur = -1;
  function select(i) {
    cur = i; const s = SOLUTIONS[i];
    const isLightOnly = s.builder.startsWith('fam-');
    seq?.destroy(); seq = new Seq(canvas, isLightOnly ? s.builder + '-light' : s.builder, { count: s.count || 48, fit: isLightOnly ? 'contain' : 'fill' });
    nameEl.innerHTML = `Meet <b>${s.name}</b>`;
    cap.textContent = s.tagline;
    // four stats: two in the left rail, two in the right rail
    stats.forEach((el, k) => { const sp = s.specs[k]; el.innerHTML = sp ? `<b>${sp[1]}</b><small>${sp[0]}</small>` : ''; el.style.display = sp ? '' : 'none'; });
    link.href = `./solution.html?id=${s.id}`;
    gsap.fromTo([nameEl, cap], { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: .6, stagger: .08 });
  }
  select(0);
  const n = SOLUTIONS.length;
  ScrollTrigger.create({
    trigger: sec, start: 'top top', end: 'bottom bottom', scrub: .4,
    onUpdate: self => {
      const p = self.progress, i = Math.min(n - 1, Math.floor(p * n)), local = p * n - i;
      if (i !== cur) select(i);
      seq.set(Math.max(0, Math.min(1, (local - .06) / .84)));
      bars.forEach((b, k) => { b.style.transform = `scaleX(${Math.min(1, Math.max(0, p * n - k))})`; });
      const showStats = local > .2 && local < .92;
      stats.forEach((el, k) => el.classList.toggle('on', showStats && local > .2 + k * .12));
      $('#sc-hint').style.opacity = p > .01 ? 0 : 1;
    },
  });
}
