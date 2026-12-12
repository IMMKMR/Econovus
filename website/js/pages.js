/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — sub-page controller (solutions, solution detail, sustainability,
   ecometer, technology, insights, contact, legal)
   ═══════════════════════════════════════════════════════════════════════ */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { mountShell } from './shell.js';
import { SOLUTIONS, INDUSTRIES, ENPDP, PRESS, ACCOLADES, CERTS, CONTACT, CAREER_AREAS, SOCIAL_ICONS } from './data.js';
import {
  supportsWebGL, createStage, mountPackage, snapshotAll, heroField, buildBoard,
  buildForest, buildGlobe, buildContainerFill, buildPalletCompare, labelSprite, setExplode,
} from './pkg3d.js';
import * as THREE from 'three';
import { solutionsPage, solutionDetail } from './pages-product.js';
import { Seq } from './seq.js';
import './ecometer-link.js';

gsap.registerPlugin(ScrollTrigger);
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
const arrow = '<span class="f-btn-arrow">↗</span>';

/* ═══════ SUSTAINABILITY ═══════ */
function sustainabilityPage() {
  const ps = new Seq($('#pc-seq'), 'pallets'), sl = $('#pc-slide');
  sl.addEventListener('input', () => ps.set(sl.value / 100));
  const pairs = [
    ['Wooden pallets', 'ESP paper pallets', 'AAA paper pallet: lighter, waterproof, ISPM-15 exempt.'],
    ['Poly bag VCI', 'Biodegradable VCI', 'Glassine bag replaces polybag for corrosion protection.'],
    ['Pinewood & plywood boxes', 'Sustainable palletless box', 'Corrugated blocks turn goods into their own platform.'],
    ['Plastic edge guards', 'Edge protector & moulded pulp corner', 'Fibre-based corner protection that recycles with the carton.'],
  ];
  $('#pairs').innerHTML = pairs.map((p, i) => `<div class="p-card p-rv"><span class="p-num">0${i + 1} / SWAP</span><h4><s style="opacity:.5">${p[0]}</s> → ${p[1]}</h4><p>${p[2]}</p></div>`).join('');
}

/* ═══════ TECHNOLOGY ═══════ */
function technologyPage() {
  $('#enpdp').innerHTML = ENPDP.map((s, i) => `<div class="p-step"><b>STEP ${String(i + 1).padStart(2, '0')}</b><h5>${s[0]}</h5>${s[1] ? `<p>${s[1]}</p>` : ""}</div>`).join('');
  const bs = new Seq($('#bd-seq'), 'board'), bl = $('#bd-explode');
  bl.addEventListener('input', () => bs.set(bl.value / 100));
  ScrollTrigger.create({ trigger: '#bd-seq', start: 'top 70%', once: true, onEnter: () => gsap.to(bl, { value: 100, duration: 2.6, ease: 'power3.inOut', onUpdate: () => bs.set(bl.value / 100) }) });
  const cs = new Seq($('#ct-seq'), 'container'), cl = $('#ct-fill'), out = $('#ct-out');
  const upd = () => { cs.set(cl.value / 100); out.textContent = Math.round(cl.value) + '%'; };
  cl.addEventListener('input', upd);
  ScrollTrigger.create({ trigger: '#ct-seq', start: 'top 70%', once: true, onEnter: () => gsap.to(cl, { value: 100, duration: 4.5, ease: 'power1.inOut', onUpdate: upd }) });
}

/* ═══════ INSIGHTS ═══════ */
function insightsPage() {
  $('#accolades').innerHTML = ACCOLADES.map(a => `<div class="p-card p-rv"><div class="p-year">${a.year}</div><h4>${a.title}</h4><p>${a.body}</p></div>`).join('');
  $('#press').innerHTML = PRESS.map(p => `<div class="p-press p-rv"><small>${p.src}</small><h4>${p.title}</h4><span class="p-tag">${p.type}</span></div>`).join('');
  $('#certs').innerHTML = CERTS.map(c => `<div class="p-cert p-rv">${c}</div>`).join('');
}

/* ═══════ CONTACT + CAREERS ═══════ */
function contactPage() {
  $('#c-info').innerHTML = `
    <div class="p-info-row"><small>Head office</small><span>${CONTACT.company}<br><span style="font-size:15px;font-weight:400;color:var(--text-muted)">${CONTACT.address}</span></span></div>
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
const active = { solutions: 'solutions', solution: 'solutions', sustainability: 'sustainability', technology: 'technology', insights: 'insights', contact: 'contact', legal: '' }[page];
mountShell(active);
document.addEventListener('DOMContentLoaded', () => { }); // shell mounts synchronously (module scripts are deferred)
hero(); reveals(); counters();
const wipe = document.getElementById('wipe'); if (wipe) setTimeout(() => gsap.to(wipe, { opacity: 0, duration: .8, onComplete: () => wipe.remove() }), 450);
({ solutions: solutionsPage, solution: solutionDetail, sustainability: sustainabilityPage, technology: technologyPage, insights: insightsPage, contact: contactPage }[page] || (() => { }))();
requestAnimationFrame(() => { reveals(); ScrollTrigger.refresh(); });
