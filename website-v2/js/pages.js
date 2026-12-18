/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — sub-page controller (solutions, solution detail, sustainability,
   ecometer, technology, insights, contact, legal)
   ═══════════════════════════════════════════════════════════════════════ */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { mountShell } from './shell.js';
import { SOLUTIONS, INDUSTRIES, ENPDP, PRESS, ACCOLADES, CONTACT, CAREER_AREAS, SOCIAL_ICONS } from './data.js';
import { solutionsPage, solutionDetail } from './pages-product.js';
import { Seq } from './seq.js';
import './client.js';
import { carbonStory } from './carbon.js';
import { initHybridScrollEngine, registerSectionFlow } from './scroll-engine.js';
import './ecometer-link.js';

gsap.registerPlugin(ScrollTrigger);
initHybridScrollEngine();
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const page = document.body.dataset.page;
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ═══════ generic behaviours ═══════ */
function reveals() {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
  $$('.p-rv').forEach((el, i) => { el.style.transitionDelay = (i % 4) * 70 + 'ms'; io.observe(el); });
}
function counters() {
  $$('[data-count]').forEach(el => {
    const to = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0), pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    const o = { v: 0 };
    ScrollTrigger.create({ trigger: el, start: 'top 90%', once: true, onEnter: () => gsap.to(o, { v: to, duration: 2, ease: 'power3.out', onUpdate: () => { el.textContent = pre + o.v.toFixed(dec) + suf; } }) });
  });
}
function tilt() {
  if (reduced) return;
  $$('.p-card:not(.no-tilt)').forEach(c => {
    c.addEventListener('pointermove', e => {
      const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      c.style.transform = `perspective(900px) rotateY(${x * 7}deg) rotateX(${-y * 7}deg) translateZ(6px)`;
    });
    c.addEventListener('pointerleave', () => { c.style.transform = ''; });
  });
}
function hero() {
  
  gsap.from('.p-hero-inner > *', { y: 36, opacity: 0, duration: 1.1, stagger: .12, ease: 'power3.out', delay: .1 });
}
function noGL(container) {
  container.insertAdjacentHTML('beforeend', '<div class="no-webgl-note">3D preview needs WebGL — please try a modern browser.</div>');
}
const arrow = '<span class="f-btn-arrow" aria-hidden="true"></span>';

/* plays a scene from 0 to 1 while it travels through the viewport */
function onScroll(sel, fn, { start = 'top 78%', end = 'center 38%' } = {}) {
  const st = { p: 0 };
  gsap.to(st, { p: 1, ease: 'none', onUpdate: () => fn(st.p), scrollTrigger: { trigger: sel, start, end, scrub: .6, invalidateOnRefresh: true } });
}

/* ═══════ SUSTAINABILITY ═══════ */
function sustainabilityPage() {
  carbonStory();
  const ps = new Seq($('#pc-seq'), 'pallets');
  onScroll('#pc-seq', p => ps.set(p));
}

/* ═══════ ECOMETER LANDING ═══════ */
function ecometerPage() {
  carbonStory();
  const ps = new Seq($('#pc-seq'), 'pallets');
  onScroll('#pc-seq', v => ps.set(v));
  // assisted scroll: one flick lands each section cleanly; tall sections (the pinned story) glide freely first
  registerSectionFlow(['main > section:nth-of-type(1)', '#eco-data', 'main > section:nth-of-type(3)', '#neutral', '#example', '#swaps', 'main > section:nth-of-type(7)', 'main > section:nth-of-type(8)', '.p-cta-band', '.f-footer']);
}

/* ═══════ TECHNOLOGY ═══════ */
function technologyPage() {
  $('#enpdp').innerHTML = ENPDP.map((s, i) => `<div class="p-step"><b>STEP ${String(i + 1).padStart(2, '0')}</b><h5>${s[0]}</h5>${s[1] ? `<p>${s[1]}</p>` : ""}</div>`).join('');
  const bs = new Seq($('#bd-seq'), 'board');
  onScroll('#bd-seq', p => bs.set(p));
  // container section is light: use the transparent render (sits on the page) once it exists, else the studio one
  const ctEl = $('#ct-seq'), out = $('#ct-out'), bar = $('#ct-bar');
  let cs = null, fill = 0;
  const upd = () => {
    cs?.set(fill);
    const pct = Math.round(Math.max(0, Math.min(1, (fill - .1) / .8)) * 100);
    out.textContent = pct + '%';
    if (bar) bar.style.width = pct + '%';
  };   // cartons land between ~10% and ~90% of the render
  fetch('./sequences/container-light/f_000.webp', { method: 'HEAD' })
    .then(r => r.ok && (r.headers.get('content-type') || '').includes('image')).catch(() => false)
    .then(light => {
      cs = new Seq(ctEl, light ? 'container-light' : 'container', light ? { fit: 'contain', zoom: 1.05 } : {});
      ctEl.closest('.s-card')?.classList.toggle('bare', light);
      upd();
    });
  ScrollTrigger.create({
    trigger: '#container',
    start: 'top top',
    end: '+=1500',
    pin: true,
    scrub: .5,
    invalidateOnRefresh: true,
    onUpdate: self => { fill = self.progress; upd(); },
  });
  window.addEventListener('load', () => ScrollTrigger.refresh(), { once: true });
}

/* ═══════ INSIGHTS ═══════ */
function insightsPage() {
  $('#accolades').innerHTML = ACCOLADES.map(a => `<div class="p-card p-rv"><div class="p-year">${a.year}</div><h4>${a.title}</h4><p>${a.body}</p></div>`).join('');
  $('#award-photos').innerHTML = ACCOLADES.filter(a => a.img).map(a => `<figure><img src="./client/${a.img}.webp" alt="${a.title}" loading="lazy"><figcaption>${a.title}</figcaption></figure>`).join('');
  $('#press').innerHTML = PRESS.map(p => `<div class="p-press p-rv"><small>${p.src}</small><h4>${p.title}</h4><span class="p-tag">${p.type}</span></div>`).join('');
}

/* ═══════ CONTACT + CAREERS ═══════ */
function contactPage() {
  $('#c-info').innerHTML = `
    <div class="p-info-row"><small>Head office</small><span>${CONTACT.company}<br><span style="font-size:15px;font-weight:400;opacity:.75">${CONTACT.address}</span></span></div>
    <div class="p-info-row"><small>Locations</small><span style="font-size:16px;line-height:1.7">${CONTACT.locations.map(([a, b]) => `${a}${b ? `<span style="opacity:.65"> · ${b}</span>` : ''}`).join('<br>')}</span></div>
    <div class="p-info-row"><small>Call</small>${CONTACT.phones.map(p => `<a href="tel:${p.replace(/\s/g, '')}">${p}</a>`).join(' · ')}</div>
    <div class="p-info-row"><small>Email</small><a href="mailto:${CONTACT.emails.sales}">${CONTACT.emails.sales}</a> · <a href="mailto:${CONTACT.emails.md}">${CONTACT.emails.md}</a></div>
    <div class="p-info-row"><small>Follow</small><span class="f-social">${CONTACT.social.map(([n, u]) => `<a href="${u}" target="_blank" rel="noopener" aria-label="Econovus on ${n}">${SOCIAL_ICONS[n]}</a>`).join('')}</span></div>`;
  $('#career-areas').innerHTML = CAREER_AREAS.map((c, i) => `<div class="p-card p-rv"><span class="p-num">0${i + 1}</span><h4>${c[0]}</h4><p>${c[1]}</p></div>`).join('');

  const tabs = $$('.p-tabs button'), panels = { enquiry: $('#form-enquiry'), careers: $('#form-careers') };
  function sel(name) { tabs.forEach(t => t.classList.toggle('on', t.dataset.tab === name)); Object.entries(panels).forEach(([k, v]) => { v.hidden = k !== name; }); if (name === 'careers') history.replaceState(null, '', '#careers'); else history.replaceState(null, '', location.pathname); }
  tabs.forEach(t => t.addEventListener('click', () => sel(t.dataset.tab)));
  sel(location.hash === '#careers' ? 'careers' : 'enquiry');
  addEventListener('hashchange', () => sel(location.hash === '#careers' ? 'careers' : 'enquiry'));
  $$('form.p-form').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault(); const b = $('button[type=submit] span', f), o = b.textContent;
    b.textContent = 'Sending…'; setTimeout(() => { b.textContent = 'Sent ✓ — we\'ll be in touch'; setTimeout(() => { b.textContent = o; f.reset(); }, 2800); }, 900);
  }));
  const fi = $('#cv-file'); fi?.addEventListener('change', () => { $('#cv-name').textContent = fi.files[0]?.name || 'Attach CV (PDF, DOC)'; });
}

/* ═══════ BOOT ═══════ */
const active = { ecometer: 'sustainability', solutions: 'solutions', solution: 'solutions', sustainability: 'sustainability', technology: 'technology', insights: 'insights', contact: 'contact', legal: '' }[page];
mountShell(active);
document.addEventListener('DOMContentLoaded', () => { }); // shell mounts synchronously (module scripts are deferred)
hero(); reveals(); counters();
const wipe = document.getElementById('wipe'); if (wipe) gsap.to(wipe, { opacity: 0, duration: .3, onComplete: () => wipe.remove() });   // the page is ready by now: no waiting
({ solutions: solutionsPage, solution: solutionDetail, sustainability: sustainabilityPage, ecometer: ecometerPage, technology: technologyPage, insights: insightsPage, contact: contactPage }[page] || (() => { }))();
requestAnimationFrame(() => { reveals(); ScrollTrigger.refresh(); });
