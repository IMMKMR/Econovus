/* Home v2 — scroll chapters (photoreal Blender sequences) inside the original homepage.
   main.js still runs the logo-circle intro, header, hero and the travelling emblem. */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { Seq } from './seq.js';
import { SOLUTIONS, INDUSTRIES, ACCOLADES, PRESS } from './data.js';
import { smoothScrollToY } from './scroll-engine.js';

gsap.registerPlugin(ScrollTrigger);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const ramp = (p, a, b) => smooth((p - a) / (b - a));
const fmt = (n, d = 0) => n.toLocaleString('en-IN', { maximumFractionDigits: d, minimumFractionDigits: d });

/* progress 0..1 through a pinned chapter, smoothed by scrub */
function chapter(sel, fn, scrub = .6) {
  const proxy = { p: 0 };
  gsap.timeline({ scrollTrigger: { trigger: sel, start: 'top top', end: 'bottom bottom', scrub } })
    .to(proxy, { p: 1, ease: 'none', duration: 1, onUpdate: () => fn(proxy.p) });
  fn(0);
}

/* use the transparent (-light) render if it has been rendered, else the original studio render in its frame */
const avail = {};
const hasLight = key => (avail[key] ||= fetch(`./sequences/${key}-light/f_000.webp`, { method: 'HEAD' }).then(r => r.ok && (r.headers.get('content-type') || '').includes('image')).catch(() => false));
async function pickSeq(canvas, key, opts) {
  if (await hasLight(key)) { canvas.classList.remove('studio'); return new Seq(canvas, key + '-light', { ...opts, fit: 'contain', zoom: opts?.zoom || 1.08 }); }
  canvas.classList.add('studio'); return new Seq(canvas, key, { count: opts?.count || 48 });
}

/* frames start downloading only when the chapter is ~2 screens away */
function lazySeq(canvas, key, opts) {
  const o = { seq: null, p: 0, busy: false, set(p) { this.p = p; this.seq?.set(p); }, async make() { if (this.seq || this.busy) return; this.busy = true; this.seq = opts?.studio ? (canvas.classList.add('studio'), new Seq(canvas, key, opts)) : await pickSeq(canvas, key, opts); this.seq.set(this.p); } };
  ScrollTrigger.create({ trigger: canvas.closest('section'), start: 'top 300%', once: true, onEnter: () => o.make() });
  return o;
}

const markOn = (els, p) => els.forEach(el => el.classList.toggle('on', p >= +el.dataset.at));

/* ═══ A · ONE SHEET ═══ */
if ($('#ch-fold')) {
  const seq = lazySeq($('#fold-seq'), 'fold', { count: 72, zoom: 1.12 });
  const steps = $$('#fold-steps li');
  const at = [0, .2, .5, .8];   // where each step begins in the fold timeline
  chapter('#ch-fold', p => {
    const f = ramp(p, .04, .9);
    seq.set(f);
    const a = at.filter(x => f >= x).length - 1;
    steps.forEach((li, i) => li.classList.toggle('on', i === a));
  });
}

/* ═══ B · THE MATERIAL ═══ */
if ($('#ch-board')) {
  const seq = lazySeq($('#board-seq'), 'board');
  const figs = $$('#board-figs > div');
  chapter('#ch-board', p => { seq.set(ramp(p, .05, .85)); markOn(figs, p); });
}

/* ═══ C · THE SWAP ═══ */
if ($('#ch-swap')) {
  const seq = lazySeq($('#swap-seq'), 'pallets', { zoom: 1.05 });
  const rows = $$('#swap-table tbody tr');
  chapter('#ch-swap', p => { seq.set(ramp(p, .05, .85)); markOn(rows, p); });
}

/* ═══ D · SOLUTIONS ═══ */
if ($('#sol-index')) {
  const n = SOLUTIONS.length, canvas = $('#sol-seq');
  $('#sol-index').innerHTML = SOLUTIONS.map((s, i) => `<li data-i="${i}"><i>${s.num}</i>${s.name}</li>`).join('');
  const items = $$('#sol-index li'), seqs = {};
  const get = i => (seqs[i] ||= pickSeq(canvas, SOLUTIONS[i].builder).then(q => { q.muted = true; return q; }));
  let cur = -1, active = null, started = false;
  let want = 0;
  function select(i) {
    if (i === cur) return;
    cur = i; want = i;
    items.forEach((li, k) => li.classList.toggle('on', k === i));
    $('#sol-link').href = `./solution.html?id=${SOLUTIONS[i].id}`;
    $('#sol-link').setAttribute('aria-label', `Open ${SOLUTIONS[i].name}`);
    get(i).then(q => {
      if (want !== i) return;
      Object.values(seqs).forEach(pr => pr.then(x => { x.muted = x !== q; }));
      active = q; q.muted = false; q.set(pos);
    });
    if (i + 1 < n) setTimeout(() => get(i + 1), 500);
  }
  let pos = 0;
  ScrollTrigger.create({ trigger: '#solutions', start: 'top 300%', once: true, onEnter: () => { started = true; select(0); } });
  chapter('#solutions', p => {
    if (!started) return;
    const x = clamp(p, 0, .9999) * n, i = Math.floor(x);
    select(i);
    pos = ramp(x - i, .08, .86); active?.set(pos);
    items.forEach((li, k) => li.style.setProperty('--p', clamp(x - k)));
  }, .5);
  items.forEach(li => li.addEventListener('click', () => {
    const sec = $('#solutions'), top = sec.getBoundingClientRect().top + scrollY, len = sec.offsetHeight - innerHeight;
    smoothScrollToY(top + len * ((+li.dataset.i + .55) / n), 1.8, 'sine.inOut');
  }));
}

/* ═══ E · INDUSTRIES ═══ */
if ($('#ch-ind')) {
  const list = $('#ind-list'), imgs = $('#ind-imgs'), note = $('#ind-note');
  list.innerHTML = INDUSTRIES.map((d, i) => `<li data-i="${i}"><i>${String(i + 1).padStart(2, '0')}</i>${d.name}</li>`).join('');
  imgs.innerHTML = INDUSTRIES.map((d, i) => `<img src="${d.img}" alt="${d.name}" loading="lazy">`).join('');
  const lis = $$('li', list), ims = $$('img', imgs);
  let cur = -1, hover = -1;
  const show = i => {
    if (i === cur) return; cur = i;
    lis.forEach((li, k) => li.classList.toggle('on', k === i));
    ims.forEach((im, k) => im.classList.toggle('on', k === i));
    note.innerHTML = `<b>${String(i + 1).padStart(2, '0')} / ${INDUSTRIES.length}</b><span>${INDUSTRIES[i].note}</span>`;
  };
  show(0);
  let last = 0;
  chapter('#ch-ind', p => { last = Math.min(INDUSTRIES.length - 1, Math.floor(ramp(p, .04, .94) * INDUSTRIES.length)); if (hover < 0) show(last); }, .3);
  lis.forEach(li => {
    li.addEventListener('mouseenter', () => { hover = +li.dataset.i; show(hover); });
    li.addEventListener('mouseleave', () => { hover = -1; show(last); });
  });
}

/* ═══ F · SCALE (user-controlled smooth inertia scrubbing 0% -> 100%) ═══ */
if ($('#ch-scale')) {
  const seq = lazySeq($('#scale-seq'), 'container', { studio: true }), out = $('#fill-pct');
  chapter('#ch-scale', p => {
    const f = ramp(p, .05, .88);
    seq.set(f);
    out.textContent = Math.round(clamp((f - .1) / .8) * 100);   // cartons land between ~10% and ~90% of the render
  });
}

/* ═══ RECOGNITION ═══ */
if ($('#acc')) $('#acc').innerHTML = ACCOLADES.map(a => `<div class="v2-rec-row v2-rv"><b>${a.year}</b><h4>${a.title}</h4><p>${a.body}</p></div>`).join('');
if ($('#press')) $('#press').innerHTML = PRESS.map(p => `<article class="v2-rv"><small>${p.src} · ${p.type}</small><p>${p.title}</p></article>`).join('');
$$('.v2-rv').forEach((el, i) => gsap.to(el, { opacity: 1, y: 0, duration: .9, ease: 'power3.out', delay: (i % 3) * .07, scrollTrigger: { trigger: el, start: 'top 90%' } }));

/* layout changes after the intro and image loads */
addEventListener('introComplete', () => ScrollTrigger.refresh());
addEventListener('load', () => ScrollTrigger.refresh());
