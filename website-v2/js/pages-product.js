/* Exeron-style product pages: Solutions explorer + scroll-driven solution story */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { SOLUTIONS, INDUSTRIES } from './data.js';
import { Seq, FRAMES_V } from './seq.js';
import { photoGrid } from './client.js';
import { mountDetails, carScene } from './details.js';

gsap.registerPlugin(ScrollTrigger);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const POSTER = (k, i) => `./sequences/${k}/f_${String(i).padStart(3, '0')}.webp?v=${FRAMES_V}`;
/* transparent (-light) render if it exists, else the studio render */
const lightCache = {};
const lightKey = k => (lightCache[k] ||= fetch(POSTER(k + '-light', 0), { method: 'HEAD' })
  .then(r => (r.ok && (r.headers.get('content-type') || '').includes('image') ? k + '-light' : k)).catch(() => k));

/* hero product on the light top section: shown at once, then it opens, holds, closes and repeats while on screen */
function heroSeq(el, builder, count = 48) {
  const seq = new Seq(el, builder + '-light', { count, fit: 'contain', zoom: 1.05 }), st = { p: 0 };
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const set = () => seq.set(st.p);
  const tl = gsap.timeline({ repeat: -1, repeatDelay: 1.6, paused: true })
    .to(st, { p: .9, duration: 2.6, ease: 'power2.inOut', onUpdate: set }).to(st, { p: 0, duration: 2, ease: 'power2.inOut', onUpdate: set }, '+=2.6');
  let seen = false, ready = false;
  const go = () => { if (seen && ready) tl.play(); else tl.pause(); };
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; go(); }).observe(el);
  const t0 = performance.now();
  (function wait() { if (seq.loaded() >= Math.min(44, count - 4) || (seq.loaded() >= 12 && performance.now() - t0 > 2500)) { ready = true; go(); } else requestAnimationFrame(wait); })();
}

/* solution card: hover (or keyboard focus) takes the product apart, leaving puts it back together.
   Touch screens have no hover, so there the card in the middle of the screen opens. */
function explodeCard(card, builder, count = 48) {
  const REST = 5 / (count - 1), OPEN = (count - 6) / (count - 1), st = { p: REST };          // same frames as the poster / the fully open view
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let seq = null, want = false, tw = null;
  const go = () => {
    const to = want ? OPEN : REST;
    tw?.kill();
    tw = gsap.to(st, { p: to, duration: still ? 0 : (want ? 1.7 : 1.1) * Math.max(.25, Math.abs(to - st.p) / (OPEN - REST)), ease: 'power2.inOut', onUpdate: () => {
      seq.set(st.p);
    } });
  };
  const load = async () => {
    const key = await lightKey(builder);
    seq = new Seq(card.querySelector('canvas'), key, { count, fit: key.endsWith('-light') ? 'contain' : 'fill', blend: false });
    seq.set(st.p);
    const t0 = performance.now();                                 // wait for most frames so the first play is smooth
    (function wait() {
      if (seq.loaded() >= Math.min(40, count - 4) || (seq.loaded() >= 9 && performance.now() - t0 > 1500)) { seq.set(st.p); card.classList.add('live'); card._ready = true; go(); }
      else requestAnimationFrame(wait);
    })();
  };
  const set = on => { if (want === on) return; want = on; if (card._ready) go(); else if (on && !card._asked) { card._asked = true; load(); } };
  if (matchMedia('(hover: hover)').matches) {
    card.addEventListener('pointerenter', () => set(true)); card.addEventListener('pointerleave', () => set(false));
    card.addEventListener('focus', () => set(card.matches(':focus-visible'))); card.addEventListener('blur', () => set(false));
  } else new IntersectionObserver(es => es.forEach(e => set(e.isIntersecting)), { rootMargin: '-42% 0px -42% 0px' }).observe(card.querySelector('.im'));
}

export function solutionsPage() {
  heroSeq($('#hero-seq'), SOLUTIONS[0].builder, SOLUTIONS[0].count || 48);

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
    const isLightOnly = s.builder.startsWith('fam-');
    seq = new Seq($('#sr-canvas'), isLightOnly ? s.builder + '-light' : s.builder, { count: s.count || 48, fit: isLightOnly ? 'contain' : 'fill' }); seq.set(state.p);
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
    <div class="im"><img src="${POSTER(s.builder + '-light', 5)}" onerror="this.onerror=null;this.src='${POSTER(s.builder, 5)}'" alt="${s.name}" loading="lazy"><canvas aria-hidden="true"></canvas></div>
    <div class="tx"><small>${s.num} / SOLUTION</small><h4>${s.name}</h4><p>${s.tagline}</p></div></a>`).join('');
  $$('.s-pcard', grid).forEach((c, i) => explodeCard(c, SOLUTIONS[i].builder, SOLUTIONS[i].count || 48));
  const filters = [
    ['all', 'All solutions'],
    ['ckd', 'CKD – Car'],
    ['solar', 'Solar'],
    ['consumer', 'Consumer goods (TV & Appliances)'],
    ['heavy', 'Heavy duty'],
    ['dangerous', 'EV Battery (UN3480)'],
    ['returnable', 'Returnable'],
    ['engineering', 'Engineering & onsite'],
  ];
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
  $('#d-next').innerHTML = `<a class="f-btn-rect f-btn-lime-white" href="./solution.html?id=${prv.id}"><span class="ico ico-left" aria-hidden="true"></span><span>${prv.name}</span></a><a class="f-btn-rect f-btn-aqua-blue" href="./solution.html?id=${nxt.id}"><span>${nxt.name}</span><span class="f-btn-arrow" aria-hidden="true"></span></a>`;

  if (s.id === 'battery') carScene(); else heroSeq($('#hero-seq'), s.builder, s.count || 48);
  mountDetails(s.id);
  if (s.id === 'battery') {
    $('#photos')?.insertAdjacentHTML('beforebegin', `
      <section class="p-section dark patent-band" id="un-cert">
        <div class="p-wrap">
          <div class="patent-grid">
            <div class="p-rv">
              <div class="p-kicker">UN certification · IMDGC / UN3480</div>
              <h2 class="p-h2">Certified for dangerous goods.</h2>
              <p class="p-lead">Econovus Packaging Pvt Ltd is certified by the <strong style="color:#fff;font-weight:500">Indian Institute of Packaging (IIP)</strong> under Directorate General of Shipping approval for hazardous EV lithium-ion battery transport.</p>
              <p class="p-lead" style="margin-top:16px">Every UN3480 pack is tested to IMDG-Code Volume-I standards so cells stay insulated, vented and contained across sea, air and road freight.</p>
              <div class="p-grid c2" style="margin-top:28px;gap:0">
                <div class="p-spec"><small>UN Marking</small><b>4G/Y 399/S/23</b></div>
                <div class="p-spec"><small>Registration</small><b>IND/230383415</b></div>
                <div class="p-spec"><small>Certificate No.</small><b>83415 · 02 May 2023</b></div>
                <div class="p-spec"><small>Authority</small><b>IIP · Govt. of India</b></div>
              </div>
              <ul class="p-list" style="margin-top:26px">
                <li>Tested under IMDG-Code Volume-I &amp; Directorate General of Shipping rules</li>
                <li>Approved for 4G fibreboard box specification up to 399 kg gross mass</li>
                <li>Legible, permanent UN3480 compliance marking on every shipped unit</li>
              </ul>
            </div>
            <figure class="patent-frame p-rv">
              <div class="patent-mat">
                <img src="./client/un-certificate-3480.webp" alt="Indian Institute of Packaging UN Certificate No. 83415 — UN Marking 4G/Y 399/S/23 IND/230383415 for Econovus Packaging Pvt Ltd" loading="lazy">
              </div>
              <figcaption><span>IIP UN Certificate · No. 83415</span><small>UN 4G/Y 399/S/23 · IND/230383415</small></figcaption>
            </figure>
          </div>
        </div>
      </section>
    `);
  }
  photoGrid($('#d-photos'), s.photos);
  if (!s.industries.length) $('#d-inds').previousElementSibling.remove();

  if (s.id === 'battery') return;                                 // its scene replaces the dark story
  const isLightOnly = s.builder.startsWith('fam-');
  const seq = new Seq($('#st-seq'), isLightOnly ? s.builder + '-light' : s.builder, { count: s.count || 48, fit: isLightOnly ? 'contain' : 'fill' });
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
