/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — Unified 3D Cycles Hero-to-Introduction Travel & Exeron Portal
   Powered by the shared Hybrid Assisted-Stop + Slow Smooth Inertia engine
   (`scroll-engine.js`):
   - Scroll 1 (Hero -> 01 / INTRODUCTION, 1.9s sine.inOut):
     Glides the single 3D Hero emblem downward & center (`f_000 -> f_018`) and
     softly reveals `01 / INTRODUCTION` cleanly above it.
   - Scroll 2 (01 / INTRODUCTION -> Full-Bleed 3D Portal, 3.4s sine.inOut):
     Lifts intro copy clear, tilts & extrudes beveled 3D walls across
     Econovus's gradients (`f_018 -> f_089`), zooms full-bleed into
     `--grad-section-eng`, and reveals `FROM FIRST SKETCH TO FINAL SHIPMENT`.
   ═══════════════════════════════════════════════════════════════════════ */

import * as THREE from 'three';
import { SVGLoader } from 'three/examples/jsm/loaders/SVGLoader.js';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { registerScrollZone, smoothScrollToY } from './scroll-engine.js';

gsap.registerPlugin(ScrollTrigger);

const TOTAL_FRAMES = 90;
const TRAVEL_END_FRAME = 18;
const PORTAL_CACHE_V = 'p90';

// Exact normalized projection of the emblem inside f_000..f_018 (1280x720, cam=(0, 0.34, 12.6), lens=55mm)
const EMBLEM_UV_X = 0.5;
const EMBLEM_UV_Y = 0.5733;
const EMBLEM_W_FRAC = 0.3507;

const ASSET_1_PATHS = [
  {
    id: 'asset1-p0',
    color: '#56891b',
    d: 'M119.06,69.92l-2.54,3.78c-9.73,5.84-18.57,12.99-27,20.55l-.14,3.19-27.14-13.59-.11,44.45-2.05,8.7c-13.25,29.62-14.07,63.48-3.07,93.94l-.31,4.81c-8.5-4.66-15.15-11.96-22.26-18.97-3.74-3.68-6.83-7.11-8.47-11.27-12.68-21.74-13.51-50.73-8.25-74.91,6.94-31.94,27.5-63.03,54.46-81.69.57-.39,1.31-.55,2.09-.69s1.65-.15,2.49-.12l42.28,21.81Z',
  },
  {
    id: 'asset1-p1',
    color: '#a4bb12',
    d: 'M76.78,48.11C25.03,83.78,2.76,146.34,25.99,205.52-16.55,150.28-5.33,77.19,48.38,33.29l28.41,14.82Z',
  },
  {
    id: 'asset1-p2',
    color: '#27651a',
    d: 'M56.71,235.76c-13.98-34.98-12.29-74.43,5.42-107.46l-.02,111.14c-2.73-.54-3.84-2.83-5.41-3.69Z',
  },
  {
    id: 'asset1-p3',
    color: '#054610',
    d: 'M275.08,110.31c-1.04,1.42-2.33,2.16-4.24,3.4l-132.01,70.37.11,37.26,150.24-81.91c-2.11,33.54-17.64,62.5-41.11,84.32-23.39,21.71-52.73,34.74-84.49,38.38-17.72,2.45-34.76,1.2-51.69-2.26-2.51-.68-4.13-1.92-4.87-3.73-6.26-75.37,49.76-135.03,122.07-147.3,7.8-1.32,37.32-4.36,43.43-1.09,1.12.6,2,1.4,2.58,2.56Z',
  },
  {
    id: 'asset1-p4',
    color: '#0e5314',
    d: 'M276.16,110.58c-.24.12-.78-.2-1.08-.27-8.68-1.96-18.24-2.04-27.79-1.5-79.98,4.5-145.93,67.25-138.14,149.07,1.19.58,2.27,1.24,2.73,1.99-4.78-.98-9.8-1.71-14.58-4.2l.05-109.03,1.3-4.63c14.89-21.86,36.62-39.13,60.57-49.93l4.92,1.05,32.43,16.7,6.14-2.8c5.5-.26,10.03-2.17,13.59-5.74,2.59.03,14.14-7.8,14.38-8.61.03-.1-.12-1.41-.39-1.94-3.78-2.39-7.26-5.72-1.61-7.96,6.46-2.55,42.72,3.78,49.18,8.33,4.78,3.37,9.15,13.39,1.36,15.41l-3.07,4.07Z',
  },
  {
    id: 'asset1-p5',
    color: '#56891b',
    d: 'M263.61,57.77c4.22,3.41,7.11,8.59,9.54,13.97l-5.25-.58c-32.72-17.63-67.08-20.49-103.29-15.52-.41.06-.77.45-1.11.95l-48.96-25.39c-1.1-1.67-.94-2.54.8-3.28,23.78-10.08,62.37-8.9,87.27-2.92,21.92,5.27,45.93,15.74,61.01,32.77Z',
  },
  {
    id: 'asset1-p6',
    color: '#a4bb12',
    d: 'M263.61,57.77c-17.39-14.04-36.86-24.5-59.05-30.22-29.09-7.5-59.07-6.85-87.71,1.9-1.15.35-1.79,1.05-2.31,1.75l-33.81-17.79C142.59-13.39,214.7.52,258.68,50.36c2.16,2.45,3.79,4.74,4.94,7.41Z',
  },
  {
    id: 'asset1-p7',
    color: '#27651a',
    d: 'M164.13,93.14c-2.25-.16-3.9.63-6.11,1.66-24.83,11.58-45.27,29.6-60.68,51.84l-.04-45.42-7.91-3.78-2.8-3.21c10.12-9.2,20.42-17.61,32.47-24.31l45.07,23.22Z',
  },
  {
    id: 'asset1-p8',
    color: '#27651a',
    d: 'M273.15,71.73c4.3,4.95,6.44,12.11,8.97,18.54l-4.92.37c-18.51-6.91-38.56-9.38-58.22-8.48,1.26.63,1.26,1.65.71,3.06l-56.2-28.63c-.09-.69-.68-1.19-.58-2.34,37.88-7.4,76.56-1.45,110.23,17.49Z',
  },
  {
    id: 'asset1-p9',
    color: '#0e5314',
    d: 'M282.12,90.27c1.86,4.72,3.19,9.64,4.44,15.1l-10.4,5.21c.45-1.65.34-3.65,1.54-5.54l4.07-1.88c-.96-10.94-7.36-12.37-17.26-14.64l-9.88-2.27c-3.36-.77-6.44-.74-9.91-1.07-6.13-.59-11.8-1.42-17.52-.06,1.63,3.77,2.71,5.56,5.47,5.71.48.4.57,1.88,0,2.08-5.63,2.05-5.47,8.27-15.46,9.7-2.06,4.53-10.32,6.58-14.52,4.43l27.82-15.49-10.83-6.33-6.18-4.7c23.08-2.16,46.65,1.59,68.61,9.76Z',
  },
];

// Kept exported for compatibility with any Three.js consumers
export function buildExtrudedEconovusLogo() {
  const loader = new SVGLoader();
  const svgMarkup = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 289.17 263.41">
    ${ASSET_1_PATHS.map((p) => `<path fill="${p.color}" d="${p.d}"/>`).join('')}
  </svg>`;
  const svgData = loader.parse(svgMarkup);

  const rawGroup = new THREE.Group();
  const cx = 148;
  const cy = 132;
  const scaleFactor = 2.0 / 280;

  svgData.paths.forEach((path, idx) => {
    const baseColor = path.color ? path.color.clone() : new THREE.Color(0x27651a);
    const shapes = path.toShapes ? path.toShapes(true) : SVGLoader.createShapes(path);
    shapes.forEach((shape) => {
      const depth = 14 + (idx % 5) * 3;
      const geo = new THREE.ExtrudeGeometry(shape, {
        depth,
        bevelEnabled: true,
        bevelThickness: 1.8,
        bevelSize: 1.2,
        bevelSegments: 3,
        curveSegments: 24,
      });
      geo.translate(-cx, -cy, -depth / 2);
      geo.scale(scaleFactor, -scaleFactor, scaleFactor);

      const mat = new THREE.MeshStandardMaterial({
        color: baseColor,
        roughness: 0.25,
        metalness: 0.18,
      });
      const mesh = new THREE.Mesh(geo, mat);
      mesh.position.z = (idx - 4.5) * 0.012;
      rawGroup.add(mesh);
    });
  });

  return { group: rawGroup };
}

function clamp(v, a = 0, b = 1) {
  return Math.max(a, Math.min(b, v));
}

function lerp(a, b, t) {
  return a + (b - a) * t;
}

function smoothstep(t) {
  const c = clamp(t);
  return c * c * (3 - 2 * c);
}

function smootherstep(t) {
  const c = clamp(t);
  return c * c * c * (c * (c * 6 - 15) + 10);
}

class UnifiedPortalCanvas {
  constructor(canvas, count = TOTAL_FRAMES) {
    this.c = canvas;
    this.ctx = canvas.getContext('2d');
    this.count = count;
    this.frames = new Array(count).fill(null);
    this.dpr = 1;
    this.onLoadCallback = null;
    this.size();
    this.load();
    this._ro = new ResizeObserver(() => {
      this.size();
      if (this.onLoadCallback) this.onLoadCallback();
    });
    this._ro.observe(canvas);
  }

  url(i) {
    return `./sequences/logo-portal/f_${String(i).padStart(3, '0')}.webp?v=${PORTAL_CACHE_V}`;
  }

  size() {
    this.dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = this.c.clientWidth || window.innerWidth;
    const h = this.c.clientHeight || window.innerHeight;
    if (!w || !h) return;
    this.c.width = Math.round(w * this.dpr);
    this.c.height = Math.round(h * this.dpr);
  }

  load() {
    const order = [0, TRAVEL_END_FRAME, this.count - 1];
    for (let i = 3; i < this.count - 1; i += 3) {
      if (!order.includes(i)) order.push(i);
    }
    for (let i = 1; i < this.count - 1; i++) {
      if (!order.includes(i)) order.push(i);
    }
    order.forEach((i, n) => {
      const img = new Image();
      img.decoding = 'async';
      img.onload = () => {
        this.frames[i] = img;
        if (this.onLoadCallback) this.onLoadCallback();
      };
      setTimeout(() => {
        img.src = this.url(i);
      }, n < 28 ? 0 : (n - 28) * 3);
    });
  }

  nearest(i, dir) {
    for (let k = 0; k < this.count; k++) {
      const j = i + dir * k;
      if (j >= 0 && j < this.count && this.frames[j]) return this.frames[j];
    }
    return null;
  }

  computeDrawRect(img, drawState) {
    const W = this.c.width;
    const H = this.c.height;
    const nw = img.naturalWidth;
    const nh = img.naturalHeight;
    const dpr = this.dpr;

    const coverScale = Math.max(W / nw, H / nh);
    const restFitScale = Math.min(coverScale, Math.min(W / (nw * 0.45), H / nh));
    const zoomMix = smoothstep((drawState.portalP - 0.16) / 0.48);
    const sPortal = lerp(restFitScale, coverScale, zoomMix);

    const dwPortal = nw * sPortal;
    const dhPortal = nh * sPortal;
    const dxPortal = (W - dwPortal) / 2;
    const dyPortal = (H - dhPortal) / 2;

    if (drawState.eTravel >= 0.9995) {
      return { dx: dxPortal, dy: dyPortal, dw: dwPortal, dh: dhPortal };
    }

    const e = drawState.eTravel;
    const dwHero = (drawState.heroSize * dpr) / EMBLEM_W_FRAC;
    const dhHero = dwHero * (nh / nw);
    const parallaxFade = 1 - e;
    const hx = (drawState.heroCx + drawState.mouseX * 9 * parallaxFade) * dpr;
    const hy = (drawState.heroCy + drawState.mouseY * 7 * parallaxFade) * dpr;
    const dxHero = hx - EMBLEM_UV_X * dwHero;
    const dyHero = hy - EMBLEM_UV_Y * dhHero;

    const downwardArcPx = Math.sin(Math.PI * e) * (0.065 * H);
    const dw = lerp(dwHero, dwPortal, e);
    const dh = lerp(dhHero, dhPortal, e);
    const dx = lerp(dxHero, dxPortal, e);
    const dy = lerp(dyHero, dyPortal, e) + downwardArcPx;

    return { dx, dy, dw, dh };
  }

  renderFrame(frameFloat, drawState) {
    const clamped = clamp(frameFloat, 0, this.count - 1);
    const a = Math.floor(clamped);
    const b = Math.min(this.count - 1, a + 1);
    const t = clamped - a;

    const A = this.frames[a] || this.nearest(a, -1) || this.nearest(a, 1);
    if (!A) return;

    const g = this.ctx;
    g.clearRect(0, 0, this.c.width, this.c.height);

    const rectA = this.computeDrawRect(A, drawState);
    g.globalAlpha = 1;
    g.drawImage(A, rectA.dx, rectA.dy, rectA.dw, rectA.dh);

    const B = this.frames[b];
    if (B && B !== A && t > 0.002) {
      const rectB = this.computeDrawRect(B, drawState);
      g.globalAlpha = t;
      g.drawImage(B, rectB.dx, rectB.dy, rectB.dw, rectB.dh);
      g.globalAlpha = 1;
    }
  }
}

export function initLogoScrollJourney() {
  const purposeSection = document.getElementById('purpose');
  const stageContainer = document.getElementById('traveling-logo-stage');
  if (!purposeSection || !stageContainer) return;

  document.body.classList.add('portal-3d-active');

  stageContainer.innerHTML = `<canvas class="lp-fixed-canvas" id="logo-portal-canvas" aria-hidden="true"></canvas>`;
  const canvas = document.getElementById('logo-portal-canvas');

  const origOverline =
    purposeSection.querySelector('.f-overline')?.textContent?.trim() || '01 / INTRODUCTION';
  const origBody =
    purposeSection.querySelector('.f-purpose-body')?.textContent?.trim() ||
    'We bring material science, intelligent design and manufacturing together to build packaging that performs in transit and makes a difference beyond it.';
  const origBtn = purposeSection.querySelector('.f-btn-purpose');
  const btnHref = origBtn?.getAttribute('href') || './about.html';
  const btnLabel = origBtn?.querySelector('span')?.textContent?.trim() || 'Get to know Econovus';

  const engSection = document.getElementById('engineering');
  const engOverline =
    engSection?.querySelector('.f-eng-header .f-overline')?.textContent?.trim() ||
    'FROM FIRST SKETCH TO FINAL SHIPMENT';

  purposeSection.classList.add('lp-runway');
  purposeSection.innerHTML = `
    <div class="lp-stage">
      <div class="lp-intro-top" id="lp-intro-top">
        <p class="f-overline">${origOverline}</p>
        <h2 class="lp-intro-title">
          <span>Packaging is more than protection.</span>
          <span>It’s <em>progress, engineered.</em></span>
        </h2>
      </div>

      <div class="lp-intro-bottom" id="lp-intro-bottom">
        <div class="lp-intro-bottom-inner">
          <p class="lp-intro-body">${origBody}</p>

          <button type="button" class="lp-scroll-cue" id="lp-scroll-cue-1" aria-label="Play 3D brand portal transition">
            <span>Scroll</span>
            <svg viewBox="0 0 18 26">
              <path d="M9 2v20M4 17l5 5 5-5" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </button>

          <div class="lp-intro-cta-wrap">
            <a href="${btnHref}" class="f-btn-rect f-btn-dark-teal f-btn-purpose">
              <span>${btnLabel}</span>
              <span class="f-btn-arrow" aria-hidden="true"></span>
            </a>
          </div>
        </div>
      </div>

      <div class="lp-reveal" id="lp-reveal">
        <p class="f-overline">${engOverline}</p>
        <h2 class="lp-reveal-title">
          <span>One partner.</span>
          <span>Every stage of the journey.</span>
        </h2>
        <p class="lp-reveal-sub">
          CAD-led engineering, validated manufacturing and onsite export deployment — unified under one carbon-neutral roof.
        </p>
        <div class="lp-reveal-stages" aria-hidden="true">
          <span><i>01</i> Design &amp; engineer</span>
          <span><i>02</i> Manufacture &amp; test</span>
          <span><i>03</i> Pack &amp; deploy</span>
        </div>
        <div class="lp-scroll-cue lp-reveal-cue" aria-hidden="true">
          <svg viewBox="0 0 18 26">
            <path d="M9 2v20M4 17l5 5 5-5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
      </div>
    </div>
  `;

  const heroAnchor = document.getElementById('logo-anchor-hero');
  const contactEmblem = document.querySelector('#logo-anchor-contact img');
  const introTop = document.getElementById('lp-intro-top');
  const introBottom = document.getElementById('lp-intro-bottom');
  const revealEl = document.getElementById('lp-reveal');
  const cueBtn = document.getElementById('lp-scroll-cue-1');

  const portalCanvas = new UnifiedPortalCanvas(canvas, TOTAL_FRAMES);
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const mouse = { x: 0, y: 0, tx: 0, ty: 0 };
  if (!reducedMotion) {
    window.addEventListener(
      'mousemove',
      (e) => {
        mouse.tx = (e.clientX / window.innerWidth - 0.5) * 2;
        mouse.ty = (e.clientY / window.innerHeight - 0.5) * 2;
      },
      { passive: true }
    );
  }

  let curFrame = 0;
  let curETravel = 0;
  let initialized = false;

  function getStopsAndHeroRest() {
    const y = window.scrollY || window.pageYOffset || 0;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const pRect = purposeSection.getBoundingClientRect();
    const stop1 = Math.max(1, Math.round(y + pRect.top));
    const stop2 = Math.round(stop1 + Math.max(1, pRect.height - vh));

    let heroRest = { cx: vw * 0.72, cy: vh * 0.5, size: Math.min(vw, vh) * 0.42 };
    if (heroAnchor) {
      const r = heroAnchor.getBoundingClientRect();
      if (r.width > 10 && r.height > 10) {
        heroRest = {
          cx: r.left + r.width / 2,
          cy: r.top + y + r.height / 2,
          size: Math.min(r.width, r.height) * 0.94,
        };
      }
    }

    return { y, vh, pRect, stop0: 0, stop1, stop2, heroRest };
  }

  function updateScene(snap = false) {
    const { y, vh, pRect, stop1, heroRest } = getStopsAndHeroRest();

    if (pRect.bottom <= 0) {
      if (stageContainer.style.visibility !== 'hidden') {
        stageContainer.style.visibility = 'hidden';
      }
      if (contactEmblem) {
        contactEmblem.style.transform = `perspective(1100px) translate3d(${(mouse.x * 4).toFixed(1)}px, ${(mouse.y * 3.5).toFixed(1)}px, 0) rotateX(${(-mouse.y * 4).toFixed(2)}deg) rotateY(${(mouse.x * 4.5).toFixed(2)}deg)`;
      }
      return;
    }

    if (stageContainer.style.visibility === 'hidden') {
      stageContainer.style.visibility = 'visible';
    }

    const rawTravel = clamp(y / Math.max(1, stop1), 0, 1);
    const targetETravel = smootherstep(rawTravel);

    const pinRunway = Math.max(1, pRect.height - vh);
    const pinnedP = pRect.top <= 0 ? clamp(-pRect.top / pinRunway, 0, 1) : 0;

    const portalP = clamp(pinnedP / 0.90, 0, 1);
    const targetFrame =
      rawTravel < 1
        ? targetETravel * TRAVEL_END_FRAME
        : TRAVEL_END_FRAME + portalP * (TOTAL_FRAMES - 1 - TRAVEL_END_FRAME);

    if (snap || !initialized) {
      curFrame = targetFrame;
      curETravel = targetETravel;
      initialized = true;
    } else {
      curFrame += (targetFrame - curFrame) * 0.25;
      curETravel += (targetETravel - curETravel) * 0.25;
      if (Math.abs(targetFrame - curFrame) < 0.005) curFrame = targetFrame;
      if (Math.abs(targetETravel - curETravel) < 0.001) curETravel = targetETravel;
    }

    const introEnter = smoothstep((rawTravel - 0.58) / 0.40);
    const introExit = smoothstep(pinnedP / 0.28);
    const introAlpha = introEnter * (1 - introExit);
    const introTopY = (1 - introEnter) * 16 - introExit * 44;
    const introBotY = (1 - introEnter) * 16 + introExit * 26;

    if (introTop) {
      introTop.style.opacity = `${introAlpha.toFixed(3)}`;
      introTop.style.transform = `translate3d(0, ${introTopY.toFixed(1)}px, 0)`;
    }
    if (introBottom) {
      introBottom.style.opacity = `${introAlpha.toFixed(3)}`;
      introBottom.style.transform = `translate3d(0, ${introBotY.toFixed(1)}px, 0)`;
      introBottom.style.pointerEvents = introAlpha > 0.45 ? 'auto' : 'none';
    }

    const revIn = smoothstep((pinnedP - 0.72) / 0.25);
    if (revealEl) {
      revealEl.style.opacity = `${revIn.toFixed(3)}`;
      revealEl.style.transform = `translate3d(0, ${((1 - revIn) * 26).toFixed(1)}px, 0) scale(${(0.975 + 0.025 * revIn).toFixed(4)})`;
      revealEl.classList.toggle('is-active', revIn > 0.6);
    }

    portalCanvas.renderFrame(curFrame, {
      eTravel: curETravel,
      portalP,
      heroCx: heroRest.cx,
      heroCy: heroRest.cy,
      heroSize: heroRest.size,
      mouseX: mouse.x,
      mouseY: mouse.y,
    });
  }

  // Register Zone 1 (Hero -> 01 / INTRODUCTION -> Full-Bleed 3D Portal) with the shared Hybrid Scroll Engine
  registerScrollZone(() => {
    const { stop0, stop1, stop2 } = getStopsAndHeroRest();
    return {
      id: 'portal',
      autoHandoff: false,
      startDownY: 0,
      endDownY: stop2 - 14,
      startUpY: 2,
      endUpY: stop2 + 44,
      steps: [
        { y: stop0, reverseDuration: 1.8, ease: 'sine.inOut' },
        { y: stop1, duration: 1.9, reverseDuration: 2.7, ease: 'sine.inOut' },
        { y: stop2, duration: 3.4, reverseDuration: 2.7, ease: 'sine.inOut' },
      ],
    };
  });

  if (cueBtn) {
    cueBtn.addEventListener('click', () => {
      const { stop2 } = getStopsAndHeroRest();
      smoothScrollToY(stop2, 3.4, 'sine.inOut');
    });
  }

  portalCanvas.onLoadCallback = () => updateScene(true);
  window.addEventListener('ecoScrollFrame', () => updateScene(true));

  function tick() {
    mouse.x += (mouse.tx - mouse.x) * 0.06;
    mouse.y += (mouse.ty - mouse.y) * 0.06;
    updateScene(false);
    requestAnimationFrame(tick);
  }

  updateScene(true);
  requestAnimationFrame(() => {
    ScrollTrigger.refresh();
    tick();
  });
}
