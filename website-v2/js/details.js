/* Builds the detail sections on the About and product pages from details-data.js */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { Seq, FRAMES_V } from './seq.js';
import * as D from './details-data.js';

gsap.registerPlugin(ScrollTrigger);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const src = n => n.startsWith('/') ? '.' + n : `./client/${n}.webp`;
const head = (kicker, title, lead = '') => `<p class="dx-kicker">${kicker}</p><h2 class="dx-h">${title}</h2>${lead ? `<p class="dx-lead">${lead}</p>` : ''}`;

/* ─── blocks ─── */
const sec = (body, cls = '') => `<section class="dx dx-sec ${cls}"><div class="dx-wrap">${body}</div></section>`;
const split = (text, im, alt) => `<div class="dx-split"><div>${text}</div><img class="dx-cut" src="${src(im)}" alt="${alt}" loading="lazy"></div>`;
const grid = items => `<div class="dx-grid">${items.map(([im, cap]) => `<figure><img src="${src(im)}" alt="${cap}" loading="lazy"><figcaption>${cap}</figcaption></figure>`).join('')}</div>`;
const table = rows => `<dl class="dx-table">${rows.map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`;
const list = (a, cls = 'dx-ticks', tag = 'ul') => `<${tag} class="${cls}">${a.map(x => `<li>${x}</li>`).join('')}</${tag}>`;
const figures = () => `<div class="dx-figs">${D.ONSITE_FIGURES.map(([b, s]) => `<div><b>${b}</b><span>${s}</span></div>`).join('')}</div>`;
const stage = key => {
  const d = D.STAGES[key];
  return `<section class="dx dx-stage" style="--n:${d.steps.length}"><div class="dx-pin">
    <div class="dx-text">${head(d.kicker, d.title)}<ol class="dx-steps">${d.steps.map(([t, x]) => `<li><b>${t}</b><span>${x}</span></li>`).join('')}</ol></div>
    <div class="dx-view">${d.steps.map(([t, , im, fit]) => `<figure${fit ? ' class="fit"' : ''}><img src="${src(im)}" alt="${t}"></figure>`).join('')}</div>
  </div></section>`;
};
/* a grid of 3D packs that open on hover */
const packs = (kicker, title, lead, items, cls = '', tone = '') => sec(`${head(kicker, title, lead)}
  <div class="dx-fam ${cls}">${items.map(([k, n]) => `<figure data-key="${k}" tabindex="0" aria-label="${n}: shown in 3D"><div><img src="./sequences/fam-${k}-light/f_000.webp?v=${FRAMES_V}" alt="" loading="lazy"><canvas aria-hidden="true"></canvas></div><figcaption>${n}</figcaption></figure>`).join('')}</div>`, tone);
/* closing section: big statements light up in turn as they pass mid-screen, and the picture beside them changes with them */
const got = (kicker, title, items) => `<section class="dx dx-got"><div class="dx-wrap"><div class="dx-gotpic" aria-hidden="true"><div>${items.map(([, , im]) => `<img src="${src(im)}" alt="" loading="lazy">`).join('')}</div></div>
  <div>${head(kicker, title)}<ol>${items.map(([t, x, im]) => `<li><img src="${src(im)}" alt="" loading="lazy"><b>${t}</b><span>${x}</span></li>`).join('')}</ol></div></div></section>`;
const families = () => packs('Automotive', 'A pack for every part family.', 'Also motors, mouldings, bumpers, windshields, linkages, fenders, housings, intake manifolds, exhaust tubes, floor frames and front impact beams.', D.FAMILIES);
/* ─── product pages ─── */
const DETAILS = {
  battery: () => sec(`${head('UN3480', 'What the number means.')}<div class="dx-three">${D.UN3480.map(([t, x]) => `<div><h3>${t}</h3><p>${x}</p></div>`).join('')}</div>
      <div class="dx-duo"><figure><img src="${src('un-timber')}" alt="Framed timber box on a pallet with UN marking" loading="lazy"><figcaption>Timber box</figcaption></figure><figure><img src="${src('un-fibre')}" alt="Corrugated box on a pallet with UN marking" loading="lazy"><figcaption>Corrugated box</figcaption></figure></div>`)
    + sec(`${head('Why it matters', 'Three risks, answered by design.')}
    <div class="dx-pairs">${D.BATTERY_RISKS.map(([t, a, b]) => `<div><h3>${t}</h3><p>${a}</p><span class="ico ico-right" aria-label="our answer"></span><p class="ans">${b}</p></div>`).join('')}</div>`, 'alt')
    + sec(split(head('Returnable version', 'Used again, shipment after shipment.') + table([['Safe', 'UN-compliant materials'], ['Reuse', 'Designed for multiple shipment cycles'], ['Reduce', 'Lower logistics cost and less single-use waste']]), 'bat-returnable', 'Returnable battery packaging')),
  'solar-packaging': () => packs('3D interactive pack', '8-in-1 solar panel pack, take it apart.', 'Point at the pack to lift the top cap, open the Rotolock sleeve holder and fan out all eight PV modules.', D.SOLAR_PACKS, '', 'alt')
    + stage('solar')
    + sec(split(head('Export-ready pallets', 'Zero fumigation, zero moisture damage.', 'Pair solar module cartons and inverter crates with ISPM-15 exempt ESP paper pallets or corrosion-free GI steel pallets.') + table(D.GI_SPEC), 'gi-top', 'Roll-formed GI steel pallet') + list(D.GI_PLUS), 'alt'),
  'heavy-duty-export': () => packs('What we pack', 'Nine heavy parts, nine ways to hold them.', 'Point at a pack to open it. Each one is built around the part: its weight, its weak points and how it is loaded and unloaded.', D.HEAVY_PACKS, '', 'alt') + stage('heavy'),
  returnable: () => sec(`${head('The range', 'Four kinds of packaging that come back.')}<div class="dx-kinds">${D.RETURNABLES.map(([im, t, x]) => `<article><div><img src="${src(im)}" alt="" loading="lazy"></div><h3>${t}</h3><p>${x}</p></article>`).join('')}</div>`)
    + sec(split(head('Rackeasy', 'Folds to about a third of its height.', 'A returnable steel skid, customisable to the part. Folded, twice as many fit in a container for the trip home.') + table(D.RACKEASY), 'rk-open', 'Rackeasy returnable steel skid, assembled'), 'alt')
    + sec(head('Tracked end to end', 'You always know where it is.') + list(D.TRACKING) + grid([['op-rack', 'Custom steel rack, wrapped for export'], ['op-kits', 'Framed kits in the container'], ['op-skd', 'Steel skid for a complete body']])),
  'design-engineering': () => packs('We design, prototype and test', 'From heavy industry to lunch.', 'The same design team works on export crates, steel skids, printed cartons and food packs. Point at one to open it.', D.DESIGN_PACKS)
    + sec(head('Our approach', 'Five pillars under every design.') + table(D.PILLARS), 'alt')
    + sec(head('Before a design is approved', 'Six questions it has to answer.') + list(D.QUESTIONS.map(([q, a]) => `<b>${q}</b><span>${a}</span>`), 'dx-ask', 'ol'))
    + sec(split(head('Where we start', 'What we need from you.') + list(D.INPUTS), 'cad-frame', 'Vehicle packaging study in CAD'), 'alt'),
  expendable: () => packs('Consumer goods & white goods', 'TVs, refrigerators, appliances and one-way packs.', 'EPS-free AAA paper dunnage, high-BCT appliance sleeves, die-cut cartons and multi-colour flexo boxes for TVs, refrigerators, washing machines, e-commerce and food. Point at a pack to open it.', D.EXPENDABLE_PACKS, 'four', 'alt')
    + stage('expendable')
    + sec(split(head('Roll-formed steel', 'The GI pallet in detail.') + table(D.GI_SPEC), 'gi-top', 'Roll-formed GI steel pallet') + list(D.GI_PLUS), 'alt')
    + sec(head('Paper dunnage', 'Cut to the part, not nailed to it.') + grid([['dun-2', 'A slot for every part'], ['dun-3', 'Panels set between slotted rails'], ['dun-4', 'Wrapped and crated']])),
  'ckd-skd-cbu': () => stage('ckd')
    + sec(`${head('The CKD process', 'Eleven steps, one system.', 'The CKD Toolkit checks every kit against the approved BOM and records each part from receipt to container.')}${list(D.CKD_FLOW, 'dx-flow', 'ol')}`, 'alt')
    + got('What you get', 'Nothing missing. Nothing guessed.', D.CKD_GET),
  onsite: () => stage('onsite')
    + sec(`${head('At your premises', 'A trained team, already at work.')}${figures()}<h3 class="dx-sub">Run on the CKD Toolkit</h3>${table(D.TOOLKIT)}`, 'alt'),
};

/* ─── About page ─── */
const ABOUT = {
  why: () => sec(`<div class="dx-wide">${head('02 / THE CHALLENGE', '<span>Exports are growing.</span><span>Export packaging has not kept pace.</span>')}</div>
    <div class="dx-why"><figure><img src="${src('why-timber')}" alt="Stacked timber crates" loading="lazy"><figcaption>Conventional timber crating</figcaption></figure><figure><img src="${src('why-foam')}" alt="Discarded foam packaging at a roadside" loading="lazy"><figcaption>Single-use foam waste</figcaption></figure></div>
    <div class="dx-four">${D.CHALLENGE.map(([t, x]) => `<div><h3>${t}</h3><p>${x}</p></div>`).join('')}</div>`),
  design: () => stage('design'),
  live: () => `<h3 class="cl-sub">Already live on the floor</h3>${table(D.LIVE)}`,
  onsite: () => sec(`${head('07 / ON THE CUSTOMER’S FLOOR', 'Part of our team works inside yours.', 'Our people pack, load and lash at OEM plants, from A-class body panels to complete vehicles.')}
    <div class="dx-mosaic"><img src="${src('op-shell')}" alt="Vehicle body shell on a steel skid" loading="lazy"><img src="${src('op-biw')}" alt="Body in white wrapped for export" loading="lazy"><img src="${src('op-engine')}" alt="Export engines in a wooden crate" loading="lazy"></div>
    ${figures()}<a class="dx-link" href="./solution.html?id=onsite">See onsite packaging <span class="ico ico-right" aria-hidden="true"></span></a>`, 'alt'),
  milestones: () => sec(`${head('08 / THE STORY SO FAR', 'Seven years, one direction.')}<ol class="dx-time">${D.MILESTONES.map(([y, t, x]) => `<li><b>${y}</b><h3>${t}</h3><p>${x}</p></li>`).join('')}</ol>`),
};

/* ─── mount ─── */
$$('[data-about]').forEach(el => { el.outerHTML = ABOUT[el.dataset.about](); });
$$('[data-families]').forEach(el => { el.outerHTML = families(); });
/* battery page: the scene is the top of the page. The car stands beside the title on the light page. Scrolling lifts it apart
   and the battery sinks out of it into the black part, where it opens and is packed. Light and black are two renders of the
   same move, so the battery lines up exactly while the black rises over it. The page's own title, text and buttons become the first caption. */
export function carScene() {
  const hero = document.querySelector('.s-hero'), st = document.createElement('section');
  st.className = 'dx dx-ev'; st.id = 'scene';
  st.innerHTML = `<div class="dx-evpin"><canvas aria-hidden="true"></canvas><div class="dx-night" aria-hidden="true"><canvas></canvas></div><div class="dx-evtext"><div class="on first"></div>${D.EV_STORY.slice(1).map(([t, x]) => `<div><p class="dx-kicker">UN certified battery packaging</p><h2 class="dx-h">${t}</h2><p class="dx-lead">${x}</p></div>`).join('')}</div>
    <div class="dx-evbar" aria-hidden="true">${D.EV_STORY.map(() => '<i></i>').join('')}</div></div>`;
  st.querySelector('.first').append(...hero.querySelector('.p-wrap').children);
  hero.replaceWith(st); document.querySelector('#story')?.remove();
  st.querySelector('a[href="#story"]')?.addEventListener('click', e => { e.preventDefault(); scrollTo({ top: st.offsetTop + (st.offsetHeight - innerHeight) * .5, behavior: 'smooth' }); });
}
export function mountDetails(id) {
  const el = document.querySelector('#d-deep');
  if (el) el.outerHTML = DETAILS[id]?.() || '';
  animate();
}

/* hover or keyboard focus opens the pack and takes the part to pieces; leaving closes it again.
   Touch screens have no hover, so there the pack in the middle of the screen opens. */
function openPack(card) {
  card.dataset.on = 1;
  const COUNT = 36, st = { p: 0 }, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let seq = null, want = false, ready = false, tw = null;
  const go = () => {
    const to = want ? 1 : 0; tw?.kill();
    tw = gsap.to(st, { p: to, duration: still ? 0 : (want ? 1.9 : 1.2) * Math.max(.25, Math.abs(to - st.p)), ease: 'power2.inOut', onUpdate: () => seq.set(st.p) });
  };
  const load = () => {
    seq = new Seq(card.querySelector('canvas'), `fam-${card.dataset.key}-light`, { count: COUNT, fit: 'contain' });
    const t0 = performance.now();                       // wait for most frames, so the first opening is smooth
    (function wait() {
      const n = seq.loaded();
      if (n >= COUNT - 4 || (n >= 8 && performance.now() - t0 > 1500)) { seq.set(0); card.classList.add('live'); ready = true; go(); } else requestAnimationFrame(wait);
    })();
  };
  const set = on => { if (want === on) return; want = on; if (ready) go(); else if (on && !seq) load(); };
  if (matchMedia('(hover: hover)').matches) {
    card.addEventListener('pointerenter', () => set(true)); card.addEventListener('pointerleave', () => set(false));
    card.addEventListener('focus', () => set(card.matches(':focus-visible'))); card.addEventListener('blur', () => set(false));
  } else new IntersectionObserver(es => es.forEach(e => set(e.isIntersecting)), { rootMargin: '-42% 0px -42% 0px' }).observe(card.firstElementChild);
}

/* a photo rises beside the cursor for each step; on touch, tapping a step shows it above that step */
function hoverPics(list, pics) {
  list.dataset.on = 1;
  const items = $$('li', list), box = document.createElement('div');
  box.className = 'dx-peek';
  box.setAttribute('aria-hidden', 'true');
  document.body.append(box);
  const load = () => { if (!box.firstChild) box.innerHTML = pics.map(f => `<img src="${src(f)}" alt="">`).join(''); };
  new IntersectionObserver(([e], o) => { if (e.isIntersecting) { load(); o.disconnect(); } }, { rootMargin: '600px' }).observe(list);

  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const toX = gsap.quickTo(box, 'x', { duration: still ? 0 : .55, ease: 'power3' }), toY = gsap.quickTo(box, 'y', { duration: still ? 0 : .55, ease: 'power3' });
  let cur = -1, z = 1;
  const place = (x, y, jump) => {
    x = gsap.utils.clamp(12, innerWidth - box.offsetWidth - 12, x);
    y = gsap.utils.clamp(12, innerHeight - box.offsetHeight - 12, y);
    if (jump) { toX(x, x); toY(y, y); } else { toX(x); toY(y); }
  };
  const show = i => {
    if (i === cur) return;
    load();
    const img = box.children[i];
    img.style.zIndex = ++z;                           // the new photo wipes up over the last one
    gsap.killTweensOf(img);
    gsap.fromTo(img, { clipPath: 'inset(100% 0% 0% 0%)', scale: 1.14 }, { clipPath: 'inset(0% 0% 0% 0%)', scale: 1, duration: still || cur < 0 ? 0 : .6, ease: 'power3.out' });
    items.forEach((el, k) => el.classList.toggle('on', k === i));
    cur = i;
    box.classList.add('in');
    list.classList.add('peeking');
  };
  const hide = () => { cur = -1; box.classList.remove('in'); list.classList.remove('peeking'); items.forEach(el => el.classList.remove('on')); };
  const beside = (e, i, jump) => {                     // slides sideways with the cursor, but stays clear of the row being read
    const r = items[i].getBoundingClientRect(), h = box.offsetHeight, above = r.top - h - 10;
    place(e.clientX - box.offsetWidth * .35, above > 70 ? above : r.bottom + 10, jump);
  };
  items.forEach((el, i) => {
    el.addEventListener('pointerenter', e => { if (e.pointerType !== 'mouse') return; beside(e, i, cur < 0); show(i); });
    el.addEventListener('click', e => {
      if (e.pointerType === 'mouse') return;
      if (cur === i) return hide();
      const r = el.getBoundingClientRect();
      place(r.left, r.top - box.offsetHeight - 10, cur < 0);
      show(i);
    });
  });
  list.addEventListener('pointermove', e => { if (e.pointerType === 'mouse' && cur >= 0) beside(e, cur); });
  list.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') hide(); });
  addEventListener('scroll', () => { if (cur >= 0) hide(); }, { passive: true });
}

function animate() {
  const clamp = gsap.utils.clamp(0, 1);
  $$('.dx-stage:not([data-on])').forEach(st => {
    st.dataset.on = 1;
    const figs = $$('.dx-view figure', st), steps = $$('.dx-steps li', st), n = figs.length;
    const paint = p => {
      const x = p * n;                                  // each step holds, then the next picture wipes up over it
      const cur = Math.min(n - 1, Math.floor(x + .12));
      figs.forEach((f, i) => {
        const t = i ? clamp((x - i + .3) / .42) : 1;
        f.style.clipPath = `inset(${(1 - t) * 100}% 0 0 0)`;
        f.style.visibility = t ? 'visible' : 'hidden';
        f.firstElementChild.style.transform = `scale(${1.1 - .1 * clamp((x - i + .3) / 1.3)})`;
      });
      steps.forEach((s, i) => { s.classList.toggle('on', i === cur); s.style.setProperty('--p', clamp(x - i)); });
    };
    paint(0);
    ScrollTrigger.create({ trigger: st, start: 'top top', end: 'bottom bottom', scrub: .5, onUpdate: s => paint(s.progress) });
  });
  $$('.dx-ev:not([data-on])').forEach(st => {
    st.dataset.on = 1;
    // one 96-frame move in two renders: frames 0-41 light, 27-95 black
    const [c1, c2] = $$('canvas', st), day = new Seq(c1, 'evstory-light', { count: 42, fit: 'contain' }); let dark = null;
    const night = st.querySelector('.dx-night'), txt = $$('.dx-evtext > div', st), bars = $$('.dx-evbar i', st), at = D.EV_STORY.map(x => x[2]);
    const loadDark = () => { dark ||= new Seq(c2, 'evstory-night', { count: 69, fit: 'contain', over: 1.6 }); };
    day.whenReady(() => setTimeout(loadDark, 600));
    let f = 0, moved = performance.now(), seen = false, was = -1;
    const paint = p => {
      const t = clamp((p - .03) / .93), up = clamp((t - .3) / .1), k = up * up * (3 - 2 * up); f = t * 95;
      day.set(clamp(f / 41)); if (p > 0) loadDark(); dark?.set(clamp((f - 27) / 68));
      // once everything is black the picture is free to move: lean in on the open battery, ease back out for the crate
      const ramp = (a, b) => { const v = clamp((t - a) / (b - a)); return v * v * (3 - 2 * v); }, tall = innerWidth <= 800;
      const near = ramp(.4, .48) * (1 - ramp(.58, .7)), lift = ramp(.4, .48);
      c2.style.transform = `translateY(${-lift * (tall ? 13 : 2)}vh) scale(${1 + near * (tall ? .62 : .16) + lift * (tall ? .06 : 0)})`;
      night.style.clipPath = `inset(${(1 - k) * 100}% 0 0 0)`; st.classList.toggle('night', k > .9);
      let cur = 0; at.forEach((v, i) => { if (t >= v) cur = i; bars[i].style.setProperty('--p', clamp((t - v) / ((at[i + 1] ?? 1) - v))); });
      if (t > .345 && t < at[2]) cur = -1;                // no caption while the edge of the black passes it
      txt.forEach((e, i) => e.classList.toggle('on', i === cur));
    };

    /* resting poses. When the scroll stops, the page glides to the nearest one (mouse and trackpad only) and the model then
       turns slowly left and right: 41 views, 12 degrees either side, the middle one being the pose itself. */
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(hover: none)').matches;
    const POSES = [['car', 0, c1], ['lift', 26, c1], ['cells', 51, c2], ['pallet', 75, c2], ['crate', 95, c2]].map(([n, at, c]) => ({ n, at, c, p: .03 + .93 * at / 95 }));
    const o = { i: 20 }; let on = null, age = 0, back = null, then = performance.now();
    const main = q => (q.c === c1 ? day : dark);
    const load = q => { q.seq ||= Object.assign(new Seq(q.c, `evturn-${q.n}`, { count: 41, fit: 'contain', over: q.c === c2 ? 1.6 : 1, blend: 'soft' }), { muted: true }); return q.seq; };
    const stop = () => { if (!on) return; on.seq.muted = true; main(on).muted = false; on = null; main(POSES[0]).draw(); dark?.draw(); };
    const tick = now => {
      const dt = Math.min(60, now - then); then = now; if (seen) requestAnimationFrame(tick); if (still) return;
      const q = POSES.reduce((a, b) => (Math.abs(b.at - f) < Math.abs(a.at - f) ? b : a)), rest = now - moved;
      if (main(q)?.loaded() > main(q)?.count * .8 && rest > 150) load(q);
      if (!on && rest > 500 && Math.abs(q.at - f) < 1.3 && q.seq?.loaded() >= 41 && main(q)) { on = q; age = 0; o.i = 20; main(q).muted = true; q.seq.muted = false; }
      if (on && !back) { age += dt; o.i = 20 + 20 * Math.sin(age / 18000 * Math.PI * 2) * Math.min(1, age / 2500); on.seq.set(o.i / 40); }
    };
    new IntersectionObserver(([e]) => { const v = e.isIntersecting; if (v && !seen) { seen = true; then = performance.now(); requestAnimationFrame(tick); } seen = v; }).observe(st);
    ScrollTrigger.create({ trigger: st, start: 'top top', end: 'bottom bottom', scrub: .5,
      snap: still || touch ? false : { snapTo: p => (p < .03 || p > .955 ? p : POSES.reduce((a, b) => (Math.abs(b.p - p) < Math.abs(a.p - p) ? b : a)).p), delay: .3, duration: { min: .35, max: 1.4 }, ease: 'power2.inOut', inertia: false },
      onUpdate: ({ progress: p }) => {
        if (Math.abs(p - was) > .0004) {
          moved = performance.now(); was = p;
          if (on && !back) back = gsap.to(o, { i: 20, duration: .28, ease: 'power2.out', onUpdate: () => on?.seq.set(o.i / 40), onComplete: () => { back = null; stop(); } });   // swing back to the pose, then carry on
        }
        paint(p);
      } });
  });
  $$('.dx-got:not([data-on])').forEach(g => {
    g.dataset.on = 1;
    const li = $$('li', g), im = $$('.dx-gotpic img', g); let cur = -1, z = 1;
    const show = i => {
      if (i === cur) return; const first = cur < 0; cur = i; li.forEach((e, k) => e.classList.toggle('on', k === i)); im[i].style.zIndex = ++z;
      gsap.fromTo(im[i], { clipPath: 'inset(100% 0% 0% 0%)', scale: 1.12 }, { clipPath: 'inset(0% 0% 0% 0%)', scale: 1, duration: first ? 0 : .9, ease: 'power3.out' });
    };
    show(0);
    li.forEach((e, i) => { ScrollTrigger.create({ trigger: e, start: 'top 58%', end: 'bottom 58%', onToggle: s => s.isActive && show(i) }); e.addEventListener('pointerenter', v => v.pointerType === 'mouse' && show(i)); });
  });
  $$('.dx-fam figure:not([data-on])').forEach(openPack);
  $$('.dx-flow:not([data-on])').forEach(el => hoverPics(el, D.CKD_FLOW_PICS));
  $$('.dx-ask:not([data-on])').forEach(el => hoverPics(el, D.QUESTIONS.map(q => q[2])));
  $$('.dx-time:not([data-on])').forEach(t => {
    t.dataset.on = 1;
    const li = $$('li', t);
    ScrollTrigger.create({ trigger: t, start: 'top 80%', end: 'bottom 45%', scrub: .5, onUpdate: s => {
      t.style.setProperty('--p', s.progress);
      li.forEach((el, i) => el.classList.toggle('on', s.progress >= i / li.length));
    } });
  });
}
animate();
