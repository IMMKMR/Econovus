/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — Ultra-Subtle, Seamless Scroll-Driven Logo Choreography
   1. Uses the exact 10 paths of `f:\COVANA\Econovus\SVG\Asset 1.svg`, kept
      100% intact as one cohesive emblem.
   2. Sits cleanly in the background (`z-index: 3`, below all `.f-container`
      text at `z-index: 5`) so it NEVER covers or blocks text.
   3. Both static `.f-split-logo-top` and `.f-split-logo-bottom` are hidden
      when this engine is active so there is NEVER a double/ghost logo!
   4. Subtle, Damped Scroll Journey:
      - Hero (`#hero`): Rests calmly in `#logo-anchor-hero` on the right side
        with gentle, damped 3D depth and subtle mouse parallax.
      - Hero -> 01 / INTRODUCTION (`#purpose`): As you scroll out of the Hero,
        the intact emblem glides smoothly along a gentle curve into the
        bottom-left background seam between `#purpose` (ivory) and
        `#engineering` (green), completing its movement early so when you
        read `01 / INTRODUCTION`, it is ALREADY calmly settled in place!
      - Seamless Background Split: Across the `#purpose` / `#engineering`
        boundary, a single `userSpaceOnUse` horizontal gradient (`#092F26 -> #0C743C`
        above the seam, `#76AB26 -> #4E9622` below the seam) updates smoothly
        every frame so the emblem blends into both backgrounds with zero seam
        lag.
      - Direct Transition from `02 / OUR SOLUTIONS` to `LET’S BUILD SOMETHING BETTER`:
        As `#solutions` enters, the emblem softly fades and glides out,
        staying completely hidden through Solutions, Impact, Inside Econovus,
        and Global Expertise, and then softly rises and fades into place in
        the bottom-left slot of `LET’S BUILD SOMETHING BETTER` (`#contact`).
   ═══════════════════════════════════════════════════════════════════════ */

import * as THREE from 'three';
import { SVGLoader } from 'three/examples/jsm/loaders/SVGLoader.js';

// Exact 10 paths from `f:\COVANA\Econovus\SVG\Asset 1.svg`
const ASSET_1_PATHS = [
  {
    id: 'asset1-p0',
    cls: 'cls-4',
    color: '#56891b',
    d: 'M119.06,69.92l-2.54,3.78c-9.73,5.84-18.57,12.99-27,20.55l-.14,3.19-27.14-13.59-.11,44.45-2.05,8.7c-13.25,29.62-14.07,63.48-3.07,93.94l-.31,4.81c-8.5-4.66-15.15-11.96-22.26-18.97-3.74-3.68-6.83-7.11-8.47-11.27-12.68-21.74-13.51-50.73-8.25-74.91,6.94-31.94,27.5-63.03,54.46-81.69.57-.39,1.31-.55,2.09-.69s1.65-.15,2.49-.12l42.28,21.81Z',
  },
  {
    id: 'asset1-p1',
    cls: 'cls-3',
    color: '#a4bb12',
    d: 'M76.78,48.11C25.03,83.78,2.76,146.34,25.99,205.52-16.55,150.28-5.33,77.19,48.38,33.29l28.41,14.82Z',
  },
  {
    id: 'asset1-p2',
    cls: 'cls-2',
    color: '#27651a',
    d: 'M56.71,235.76c-13.98-34.98-12.29-74.43,5.42-107.46l-.02,111.14c-2.73-.54-3.84-2.83-5.41-3.69Z',
  },
  {
    id: 'asset1-p3',
    cls: 'cls-5',
    color: '#054610',
    d: 'M275.08,110.31c-1.04,1.42-2.33,2.16-4.24,3.4l-132.01,70.37.11,37.26,150.24-81.91c-2.11,33.54-17.64,62.5-41.11,84.32-23.39,21.71-52.73,34.74-84.49,38.38-17.72,2.45-34.76,1.2-51.69-2.26-2.51-.68-4.13-1.92-4.87-3.73-6.26-75.37,49.76-135.03,122.07-147.3,7.8-1.32,37.32-4.36,43.43-1.09,1.12.6,2,1.4,2.58,2.56Z',
  },
  {
    id: 'asset1-p4',
    cls: 'cls-1',
    color: '#0e5314',
    d: 'M276.16,110.58c-.24.12-.78-.2-1.08-.27-8.68-1.96-18.24-2.04-27.79-1.5-79.98,4.5-145.93,67.25-138.14,149.07,1.19.58,2.27,1.24,2.73,1.99-4.78-.98-9.8-1.71-14.58-4.2l.05-109.03,1.3-4.63c14.89-21.86,36.62-39.13,60.57-49.93l4.92,1.05,32.43,16.7,6.14-2.8c5.5-.26,10.03-2.17,13.59-5.74,2.59.03,14.14-7.8,14.38-8.61.03-.1-.12-1.41-.39-1.94-3.78-2.39-7.26-5.72-1.61-7.96,6.46-2.55,42.72,3.78,49.18,8.33,4.78,3.37,9.15,13.39,1.36,15.41l-3.07,4.07Z',
  },
  {
    id: 'asset1-p5',
    cls: 'cls-4',
    color: '#56891b',
    d: 'M263.61,57.77c4.22,3.41,7.11,8.59,9.54,13.97l-5.25-.58c-32.72-17.63-67.08-20.49-103.29-15.52-.41.06-.77.45-1.11.95l-48.96-25.39c-1.1-1.67-.94-2.54.8-3.28,23.78-10.08,62.37-8.9,87.27-2.92,21.92,5.27,45.93,15.74,61.01,32.77Z',
  },
  {
    id: 'asset1-p6',
    cls: 'cls-3',
    color: '#a4bb12',
    d: 'M263.61,57.77c-17.39-14.04-36.86-24.5-59.05-30.22-29.09-7.5-59.07-6.85-87.71,1.9-1.15.35-1.79,1.05-2.31,1.75l-33.81-17.79C142.59-13.39,214.7.52,258.68,50.36c2.16,2.45,3.79,4.74,4.94,7.41Z',
  },
  {
    id: 'asset1-p7',
    cls: 'cls-2',
    color: '#27651a',
    d: 'M164.13,93.14c-2.25-.16-3.9.63-6.11,1.66-24.83,11.58-45.27,29.6-60.68,51.84l-.04-45.42-7.91-3.78-2.8-3.21c10.12-9.2,20.42-17.61,32.47-24.31l45.07,23.22Z',
  },
  {
    id: 'asset1-p8',
    cls: 'cls-2',
    color: '#27651a',
    d: 'M273.15,71.73c4.3,4.95,6.44,12.11,8.97,18.54l-4.92.37c-18.51-6.91-38.56-9.38-58.22-8.48,1.26.63,1.26,1.65.71,3.06l-56.2-28.63c-.09-.69-.68-1.19-.58-2.34,37.88-7.4,76.56-1.45,110.23,17.49Z',
  },
  {
    id: 'asset1-p9',
    cls: 'cls-1',
    color: '#0e5314',
    d: 'M282.12,90.27c1.86,4.72,3.19,9.64,4.44,15.1l-10.4,5.21c.45-1.65.34-3.65,1.54-5.54l4.07-1.88c-.96-10.94-7.36-12.37-17.26-14.64l-9.88-2.27c-3.36-.77-6.44-.74-9.91-1.07-6.13-.59-11.8-1.42-17.52-.06,1.63,3.77,2.71,5.56,5.47,5.71.48.4.57,1.88,0,2.08-5.63,2.05-5.47,8.27-15.46,9.7-2.06,4.53-10.32,6.58-14.52,4.43l27.82-15.49-10.83-6.33-6.18-4.7c23.08-2.16,46.65,1.59,68.61,9.76Z',
  },
];

// Build 3D extruded mesh from `SVG/Asset 1.svg` for the 3D Intro Stage (`intro-page.js`)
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

export function initLogoScrollJourney() {
  const stage = document.getElementById('traveling-logo-stage');
  if (!stage) return;

  // Render exact `SVG/Asset 1.svg` inside the background-integrated traveling rig
  stage.innerHTML = `
    <div class="traveling-logo-rig" id="traveling-logo-rig">
      <div class="traveling-logo-inner" id="traveling-logo-inner">
        <svg id="Layer_2" data-name="Layer 2" class="traveling-logo-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 289.17 263.41">
          <defs>
            <style>
              #traveling-logo-stage .cls-1 { fill: #0e5314; }
              #traveling-logo-stage .cls-2 { fill: #27651a; }
              #traveling-logo-stage .cls-3 { fill: #a4bb12; }
              #traveling-logo-stage .cls-4 { fill: #56891b; }
              #traveling-logo-stage .cls-5 { fill: #054610; }
            </style>
            <!-- Smooth Horizontal Seam Split Gradient for 01/INTRODUCTION & 03/ENGINEERING -->
            <linearGradient id="split-seam-gradient" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="263.41">
              <stop offset="0%" stop-color="#092F26" />
              <stop id="seam-stop-top" offset="50%" stop-color="#0C743C" />
              <stop id="seam-stop-bot" offset="50%" stop-color="#76AB26" />
              <stop offset="100%" stop-color="#4E9622" />
            </linearGradient>
            <filter id="asset1-3d-shadow" x="-20%" y="-20%" width="140%" height="140%">
              <feDropShadow dx="-5" dy="8" stdDeviation="5" flood-color="#032208" flood-opacity="0.32" />
            </filter>
          </defs>

          <!-- Subtle 3D Extrusion Depth Backing (Only visible in Hero & Contact) -->
          <g id="traveling-depth-group" transform="translate(-4, 6)" opacity="0.38">
            ${ASSET_1_PATHS.map(
              (p) => `<path class="emblem-depth-slice" data-for="${p.id}" fill="#04290a" d="${p.d}"/>`
            ).join('')}
          </g>

          <!-- Clean geometric silhouette for the split (two-tone) state: true ellipse + straight parallel cuts -->
          <g id="emblem-clean">
            <mask id="emblem-clean-mask" maskUnits="userSpaceOnUse" x="-80" y="-80" width="460" height="440">
              <rect x="-80" y="-80" width="460" height="440" fill="#fff"/>
              <polygon points="-60.00,-60.20 230.60,91.20 196.25,110.30 -60.00,-23.21" fill="#000"/>
              <polygon points="138.75,183.98 340.00,74.70 340.00,111.56 138.75,220.84" fill="#000"/>
              <polygon points="62.00,83.75 97.00,101.98 97.00,320.00 62.00,320.00" fill="#000"/>
            </mask>
            <ellipse cx="144.585" cy="131.705" rx="144.585" ry="131.705" fill="url(#split-seam-gradient)" mask="url(#emblem-clean-mask)"/>
          </g>

          <!-- Exact Asset 1.svg Layer_1-2 hierarchy (100% Intact) -->
          <g id="Layer_1-2" data-name="Layer 1" filter="url(#asset1-3d-shadow)">
            <g>
              <path id="${ASSET_1_PATHS[0].id}" class="${ASSET_1_PATHS[0].cls} emblem-slice" d="${ASSET_1_PATHS[0].d}"/>
              <path id="${ASSET_1_PATHS[1].id}" class="${ASSET_1_PATHS[1].cls} emblem-slice" d="${ASSET_1_PATHS[1].d}"/>
              <path id="${ASSET_1_PATHS[2].id}" class="${ASSET_1_PATHS[2].cls} emblem-slice" d="${ASSET_1_PATHS[2].d}"/>
              <g>
                <path id="${ASSET_1_PATHS[3].id}" class="${ASSET_1_PATHS[3].cls} emblem-slice" d="${ASSET_1_PATHS[3].d}"/>
                <path id="${ASSET_1_PATHS[4].id}" class="${ASSET_1_PATHS[4].cls} emblem-slice" d="${ASSET_1_PATHS[4].d}"/>
                <path id="${ASSET_1_PATHS[5].id}" class="${ASSET_1_PATHS[5].cls} emblem-slice" d="${ASSET_1_PATHS[5].d}"/>
                <path id="${ASSET_1_PATHS[6].id}" class="${ASSET_1_PATHS[6].cls} emblem-slice" d="${ASSET_1_PATHS[6].d}"/>
                <path id="${ASSET_1_PATHS[7].id}" class="${ASSET_1_PATHS[7].cls} emblem-slice" d="${ASSET_1_PATHS[7].d}"/>
                <path id="${ASSET_1_PATHS[8].id}" class="${ASSET_1_PATHS[8].cls} emblem-slice" d="${ASSET_1_PATHS[8].d}"/>
                <path id="${ASSET_1_PATHS[9].id}" class="${ASSET_1_PATHS[9].cls} emblem-slice" d="${ASSET_1_PATHS[9].d}"/>
              </g>
            </g>
          </g>
        </svg>
      </div>
    </div>
  `;

  document.body.classList.add('morph-logo-active');

  const rig = document.getElementById('traveling-logo-rig');
  const inner = document.getElementById('traveling-logo-inner');
  const depthGroup = document.getElementById('traveling-depth-group');
  const mainGroup = stage.querySelector('#Layer_1-2');

  const sliceEls = ASSET_1_PATHS.map((p) => ({
    cfg: p,
    el: document.getElementById(p.id),
  }));

  const state = {
    x: window.innerWidth * 0.72,
    y: window.innerHeight * 0.5,
    size: 460,
    rotZ: 9.07,
    rotX: 5,
    rotY: -7,
    opacity: 1,
    depthOpacity: 0.38,
    isSplitMode: false,
    isLocked: false,
  };

  // Very subtle, damped mouse parallax (max 5 degrees in Hero/Contact, 0 in Split)
  const mouse = { x: 0, y: 0, tx: 0, ty: 0 };
  window.addEventListener(
    'mousemove',
    (e) => {
      mouse.tx = (e.clientX / window.innerWidth - 0.5) * 6;
      mouse.ty = (e.clientY / window.innerHeight - 0.5) * -6;
    },
    { passive: true }
  );

  function getAnchorBox(el, fallback) {
    if (!el) return fallback;
    const r = el.getBoundingClientRect();
    if (r.width <= 0 || r.height <= 0) return fallback;
    return {
      cx: r.left + r.width / 2,
      cy: r.top + r.height / 2,
      size: Math.max(r.width, r.height),
    };
  }

  function getSplitSeamBox() {
    const topEl = document.getElementById('logo-anchor-purpose-split');
    const engEl = document.getElementById('engineering');
    if (!topEl || !engEl) {
      return { cx: window.innerWidth * 0.2, cy: window.innerHeight * 0.5, size: 780 };
    }
    const tr = topEl.getBoundingClientRect();
    const er = engEl.getBoundingClientRect();
    return {
      cx: tr.left + tr.width * 0.48,
      cy: er.top, // Exact horizontal boundary between 01/INTRODUCTION and 03/ENGINEERING
      size: window.innerWidth <= 900 ? tr.width : Math.max(520, tr.width * 0.96),   // phones: css/mobile.css leaves room for exactly this size
    };
  }

  // Smooth quintic easing for ultra-refined, non-abrupt transitions
  function smootherstep(t) {
    const c = Math.max(0, Math.min(1, t));
    return c * c * c * (c * (c * 6 - 15) + 10);
  }

  function updateLogoOnScroll() {
    const heroAnchor = document.getElementById('logo-anchor-hero');
    const purposeSection = document.getElementById('purpose');
    const splitTopAnchor = document.getElementById('logo-anchor-purpose-split');
    const engSection = document.getElementById('engineering');
    const solutionsSection = document.getElementById('solutions');
    const contactSection = document.getElementById('contact');
    const contactAnchor = document.getElementById('logo-anchor-contact');

    if (!heroAnchor || !splitTopAnchor || !solutionsSection || !contactSection || !contactAnchor) {
      return;
    }

    const vh = window.innerHeight;
    const heroBox = getAnchorBox(heroAnchor, { cx: window.innerWidth * 0.72, cy: vh * 0.5, size: 460 });
    const splitBox = getSplitSeamBox();
    const contactBox = getAnchorBox(contactAnchor, { cx: window.innerWidth * 0.25, cy: vh * 0.7, size: 440 });

    const purposeRect = purposeSection ? purposeSection.getBoundingClientRect() : splitTopAnchor.getBoundingClientRect();
    const solRect = solutionsSection.getBoundingClientRect();
    const contactRect = contactSection.getBoundingClientRect();

    // 1. Hero -> Purpose/Engineering Seam
    // Completes smoothly while scrolling from Hero into Purpose so when `01 / INTRODUCTION`
    // is in view, e1 === 1 and the logo LOCKS 1:1 onto the seam and scrolls with the page!
    const rawP1 = (vh * 0.94 - purposeRect.top) / (vh * 0.72);
    const e1 = smootherstep(rawP1);

    // 2. Direct, gentle arrival at "LET'S BUILD SOMETHING BETTER" (#contact)
    const rawContactEnter = (vh * 0.95 - contactRect.top) / (vh * 0.58);
    const ec = smootherstep(rawContactEnter);

    // Check if the Purpose/Engineering seam has scrolled completely off the top of the viewport
    const seamOffTop = splitBox.cy + splitBox.size * 0.6 < -40;

    if (ec > 0.005) {
      // ── IN "LET'S BUILD SOMETHING BETTER" (#contact) ──
      // Softly rises 36px and scales from 0.92 -> 1.0 into `#logo-anchor-contact`, then locks 1:1
      state.x = contactBox.cx;
      state.y = contactBox.cy + (1 - ec) * 36;
      state.size = contactBox.size * (0.92 + 0.08 * ec);
      state.rotZ = (1 - ec) * -6;
      state.rotX = 4 * ec;
      state.rotY = -6 * ec;
      state.opacity = ec;
      state.depthOpacity = 0.35 * ec;
      state.isSplitMode = false;
      state.isLocked = ec >= 0.995;
    } else if (e1 >= 0.995 && seamOffTop) {
      // ── OFF-SCREEN ABOVE VIEWPORT UNTIL "LET'S BUILD SOMETHING BETTER" ──
      state.x = splitBox.cx;
      state.y = splitBox.cy;
      state.size = splitBox.size;
      state.rotZ = 0;
      state.rotX = 0;
      state.rotY = 0;
      state.opacity = 0;
      state.depthOpacity = 0;
      state.isSplitMode = true;
      state.isLocked = true;
    } else {
      // ── HERO -> PURPOSE/ENGINEERING SEAM (LOCKS 1:1 IN PLACE ONCE LANDED) ──
      const isLockedAtSeam = e1 >= 0.995;
      const baseCx = isLockedAtSeam ? splitBox.cx : heroBox.cx + (splitBox.cx - heroBox.cx) * e1;
      const baseCy = isLockedAtSeam ? splitBox.cy : heroBox.cy + (splitBox.cy - heroBox.cy) * e1;
      const baseSize = isLockedAtSeam ? splitBox.size : heroBox.size * 0.9 + (splitBox.size - heroBox.size * 0.9) * e1;

      state.x = baseCx;
      state.y = baseCy;
      state.size = baseSize;

      state.rotZ = isLockedAtSeam ? 0 : 9.07 * (1 - e1);
      state.rotX = isLockedAtSeam ? 0 : 5 * (1 - e1);
      state.rotY = isLockedAtSeam ? 0 : -7 * (1 - e1);
      state.opacity = 1;
      state.depthOpacity = isLockedAtSeam ? 0 : 0.38 * (1 - e1);
      state.isSplitMode = e1 > 0.38;
      state.isLocked = isLockedAtSeam;

      // Keep horizontal seam gradient locked cleanly to the exact #purpose / #engineering boundary
      if (engSection) {
        const stopTop = document.getElementById('seam-stop-top');
        const stopBot = document.getElementById('seam-stop-bot');
        if (stopTop && stopBot) {
          let splitRatio = 0.5;
          if (!isLockedAtSeam) {
            const engTop = engSection.getBoundingClientRect().top;
            const logoH = Math.max(1, baseSize * (263.41 / 289.17));
            const logoTop = baseCy - logoH / 2;
            splitRatio = Math.max(0, Math.min(1, (engTop - logoTop) / logoH));
          }
          const pct = `${(splitRatio * 100).toFixed(2)}%`;
          stopTop.setAttribute('offset', pct);
          stopBot.setAttribute('offset', pct);
        }
      }
    }
  }

  window.addEventListener('scroll', updateLogoOnScroll, { passive: true });
  window.addEventListener('resize', updateLogoOnScroll);
  updateLogoOnScroll();

  const current = {
    x: state.x,
    y: state.y,
    size: state.size,
    rotZ: state.rotZ,
    rotX: state.rotX,
    rotY: state.rotY,
    opacity: state.opacity,
  };

  let lastSplitMode = null;

  function tick() {
    updateLogoOnScroll();

    // Ultra-smooth damping
    mouse.x += (mouse.tx - mouse.x) * 0.05;
    mouse.y += (mouse.ty - mouse.y) * 0.05;

    // When locked at the seam (or Contact), snap 1:1 with zero lerp lag so it behaves as if bolted to the page!
    if (state.isLocked) {
      current.x = state.x;
      current.y = state.y;
      current.size = state.size;
      current.rotZ = state.rotZ;
      current.rotX = state.rotX;
      current.rotY = state.rotY;
      current.opacity = state.opacity;
    } else {
      const posLerp = state.isSplitMode ? 0.38 : 0.14;
      current.x += (state.x - current.x) * posLerp;
      current.y += (state.y - current.y) * posLerp;
      current.size += (state.size - current.size) * posLerp;
      current.rotZ += (state.rotZ - current.rotZ) * 0.14;
      current.rotX += (state.rotX - current.rotX) * 0.14;
      current.rotY += (state.rotY - current.rotY) * 0.14;
      current.opacity += (state.opacity - current.opacity) * 0.16;
    }

    const w = current.size;
    const h = current.size * (263.41 / 289.17);

    rig.style.width = `${w.toFixed(1)}px`;
    rig.style.height = `${h.toFixed(1)}px`;
    rig.style.opacity = `${Math.max(0, Math.min(1, current.opacity)).toFixed(3)}`;
    rig.style.transform = `translate3d(${(current.x - w / 2).toFixed(1)}px, ${(current.y - h / 2).toFixed(1)}px, 0) rotate(${current.rotZ.toFixed(2)}deg)`;

    const tiltFactor = state.depthOpacity > 0.05 ? 1 : 0;
    const rx = (current.rotX + mouse.y * 0.4) * tiltFactor;
    const ry = (current.rotY + mouse.x * 0.4) * tiltFactor;
    inner.style.transform = `perspective(1200px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;

    if (depthGroup) {
      depthGroup.setAttribute('opacity', state.depthOpacity.toFixed(2));
    }

    if (state.isSplitMode !== lastSplitMode) {
      lastSplitMode = state.isSplitMode;
      stage.querySelector('svg')?.classList.toggle('is-split', state.isSplitMode);
      if (state.isSplitMode) {
        mainGroup.removeAttribute('filter');
        sliceEls.forEach(({ el }) => {
          el.style.fill = 'url(#split-seam-gradient)';
        });
      } else {
        mainGroup.setAttribute('filter', 'url(#asset1-3d-shadow)');
        sliceEls.forEach(({ el }) => {
          el.style.fill = '';
        });
      }
    }

    requestAnimationFrame(tick);
  }

  tick();
}
