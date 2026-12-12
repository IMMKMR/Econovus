/* Exeron-style product pages: Solutions explorer + scroll-driven solution story */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { SOLUTIONS, INDUSTRIES } from './data.js';
import { Seq, idleLoop } from './seq.js';

gsap.registerPlugin(ScrollTrigger);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const POSTER = (k, i) => `./sequences/${k}/f_${String(i).padStart(3, '0')}.webp`;
/* transparent (-light) render if it exists, else the studio render */
const lightCache = {};
const lightKey = k => (lightCache[k] ||= fetch(POSTER(k + '-light', 0), { method: 'HEAD' })
  .then(r => (r.ok && (r.headers.get('content-type') || '').includes('image') ? k + '-light' : k)).catch(() => k));

export function solutionsPage() {
  const heroEl = $('#hero-seq');
  fetch('./sequences/battery-hd/f_000.webp', { method: 'HEAD' })
    .then(r => r.ok && (r.headers.get('content-type') || '').includes('image'))
    .catch(() => false)
    .then(hd => idleLoop(new Seq(heroEl, hd ? 'battery-hd' : SOLUTIONS[0].builder, { count: hd ? 72 : 48 }), 0, .42, .00004));

  /* explorer: runs on its own — each product assembles, explodes, re-assembles, then the next one plays */
  const tabs = $('#sr-side'), label = $('#sr-name'), open = $('#sr-open'), bar = $('#sr-bar');
  tabs.innerHTML = SOLUTIONS.map((s, i) => `<button data-i="${i}" class="${i ? '' : 'on'}"><span>${s.num}</span>${s.name}</button>`).join('');
  let seq = null, cur = 0, visible = true;
  const tl = gsap.timeline({ paused: true });
  const state = { p: 0, t: 0 };
  function show(i) {
    cur = i; const s = SOLUTIONS[i];
    $$('button', tabs).forEach((b, k) => b.classList.toggle('on', k === i));
    seq?.destroy(); seq = null;
    lightKey(s.builder).then(key => { if (cur !== i) return; seq?.destroy();
      seq = new Seq($('#sr-canvas'), key, key.endsWith('-light') ? { fit: 'contain', zoom: 1.06 } : {});
      $('#sr-canvas').classList.toggle('studio', !key.endsWith('-light')); seq.set(state.p); });
    label.textContent = s.name; open.href = `./solution.html?id=${s.id}`;
    $('#sr-tag').textContent = s.tagline;
    tl.clear(); state.p = 0; state.t = 0;
    tl.to(state, { p: 1, duration: 3.2, ease: 'power2.inOut', onUpdate: () => seq?.set(state.p) }, .6)
      .to(state, { p: 0, duration: 2.6, ease: 'power2.inOut', onUpdate: () => seq?.set(state.p) }, '+=1.4')
      .to(state, { t: 1, duration: tl.duration() + .4, ease: 'none', onUpdate: () => { bar.style.transform = `scaleX(${state.t})`; } }, 0)
      .call(() => show((cur + 1) % SOLUTIONS.length));
    tl.restart(); if (!visible) tl.pause();
  }
  show(0);
  tabs.addEventListener('click', e => { const b = e.target.closest('button'); if (b) show(+b.dataset.i); });
  ScrollTrigger.create({ trigger: '#sr-canvas', start: 'top bottom', end: 'bottom top', onToggle: st => { visible = st.isActive; visible ? tl.play() : tl.pause(); } });

  const grid = $('#sol-cards');
  grid.innerHTML = SOLUTIONS.map(s => `<a class="s-pcard" href="./solution.html?id=${s.id}">
    <div class="im"><img src="${POSTER(s.builder + '-light', 5)}" onerror="this.onerror=null;this.src='${POSTER(s.builder, 5)}'" alt="${s.name}" loading="lazy"><img src="${POSTER(s.builder + '-light', 42)}" onerror="this.onerror=null;this.src='${POSTER(s.builder, 42)}'" alt="" loading="lazy"></div>
    <div class="tx"><small>${s.num} / SOLUTION</small><h4>${s.name}</h4><p>${s.tagline}</p></div></a>`).join('');
  const filters = [['all', 'All solutions'], ['returnable', 'Returnable'], ['expendable', 'Expendable'], ['dangerous', 'Dangerous goods'], ['vehicle', 'Vehicles'], ['engineering', 'Engineering & service']];
  const fe = $('#sol-filters');
  fe.innerHTML = filters.map(([k, l], i) => `<button class="p-tag ${i ? '' : 'on'}" data-k="${k}" type="button">${l}</button>`).join('');
  fe.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    $$('button', fe).forEach(x => x.classList.toggle('on', x === b));
    $$('.s-pcard', grid).forEach((c, i) => { c.style.display = b.dataset.k === 'all' || SOLUTIONS[i].tags.includes(b.dataset.k) ? '' : 'none'; });
  });
  $('#industries').innerHTML = INDUSTRIES.map(i => `<div class="p-ind p-rv"><img src="${i.img}" alt="${i.name}" loading="lazy"><div><h4>${i.name}</h4><p>${i.note}</p></div></div>`).join('');
}

export function solutionDetail() {
  const id = new URLSearchParams(location.search).get('id') || SOLUTIONS[0].id;
  const idx = Math.max(0, SOLUTIONS.findIndex(s => s.id === id));
  const s = SOLUTIONS[idx];
  document.title = `${s.name} — Econovus`;
  $('#d-crumb').textContent = s.name;
  $('#d-num').textContent = `${s.num} / SOLUTION`;
  $('#d-title').innerHTML = s.name.replace(/(\S+)$/, '<em>$1</em>');
  $('#d-lead').textContent = s.desc;
  $('#d-name').innerHTML = `Meet <b>${s.name}</b>`;
  $('#d-specs').innerHTML = s.specs.map(([a, b]) => `<div class="p-spec"><small>${a}</small><b>${b}</b></div>`).join('');
  $('#d-features').innerHTML = s.features.map(f => `<li>${f}</li>`).join('');
  $('#d-inds').innerHTML = s.industries.map(i => `<span class="p-tag">${i}</span>`).join('');
  const nxt = SOLUTIONS[(idx + 1) % SOLUTIONS.length], prv = SOLUTIONS[(idx + SOLUTIONS.length - 1) % SOLUTIONS.length];
  $('#d-next').innerHTML = `<a class="f-btn-rect f-btn-lime-white" href="./solution.html?id=${prv.id}"><span>← ${prv.name}</span></a><a class="f-btn-rect f-btn-aqua-blue" href="./solution.html?id=${nxt.id}"><span>${nxt.name}</span><span class="f-btn-arrow">↗</span></a>`;

  idleLoop(new Seq($('#hero-seq'), s.builder), 0, .2);

  const seq = new Seq($('#st-seq'), s.builder);
  const caps = [s.desc, ...s.features];
  const cap = $('#st-cap'), bars = $('#st-prog');
  bars.innerHTML = caps.map(() => '<i><b></b></i>').join('');
  const stats = $$('.s-stat');
  stats.forEach((el, k) => { const sp = s.specs[k]; el.innerHTML = sp ? `<b>${sp[1]}</b><small>${sp[0]}</small>` : ''; el.style.display = sp ? '' : 'none'; });
  const barEls = $$('b', bars);
  let last = -1;
  cap.textContent = caps[0];
  ScrollTrigger.create({
    trigger: '#story', start: 'top top', end: 'bottom bottom', scrub: .4,
    onUpdate: self => {
      const p = self.progress;
      seq.set(Math.max(0, Math.min(1, (p - .04) / .9)));
      const i = Math.min(caps.length - 1, Math.floor(p * caps.length));
      if (i !== last) { last = i; cap.textContent = caps[i]; gsap.fromTo(cap, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: .5 }); }
      barEls.forEach((b, k) => { b.style.transform = `scaleX(${Math.min(1, Math.max(0, p * caps.length - k))})`; });
      stats.forEach((el, k) => el.classList.toggle('on', p > .1 + k * .12 && p < .96));
      $('.s-scrollhint').style.opacity = p > .03 ? 0 : 1;
    },
  });
}
