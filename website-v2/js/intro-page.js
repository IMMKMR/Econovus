/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — 3-Stage Cinematic Intro Gateway
   Stage 1 (On Load): Plays the official `Econovus logo animation.mov`
     (converted to `videos/logo-intro.mp4`: 3D green box folding -> solid
     green circle -> Econovus emblem -> `econovus` wordmark) cleanly on a
     white studio stage as the website loads.
   Stage 2 (Draw a Circle): Smoothly transitions to the clean forest
     "Draw a Circle" screen (no cluttered 3D boxes covering the text!).
   Stage 3 (Portal Fill -> Page Load): Once the user completes the circle,
     the exact `SVG/Asset 1.svg` emblem emerges from the center, rotates
     smoothly, and expands to fill the entire screen (`scale(22)`), flooding
     the viewport with Econovus green and then parting to reveal the live
     Hero page!
   ═══════════════════════════════════════════════════════════════════════ */

import gsap from 'gsap';

const CONFIG = {
  guideRadius: 145,
  guideRadiusMobile: 105,
  snapThreshold: 0.72,
  detectionTolerance: 95,
};

let isActive = false;
let isDrawingPhaseReady = false;
let isCompleted = false;
let mouseX = 0;
let mouseY = 0;
let centerX = 0;
let centerY = 0;
let guideRadius = CONFIG.guideRadius;
let trailPoints = [];
let particles = [];
let arcProgress = 0;
let animFrameId = null;

// DOM refs
let gateway, trailCanvas, ctx;
let videoStage, logoVideo;
let cursorEl, startDotEl, progressCircle, flashEl, progressPill;
let promptTitle, promptSubtitle, skipBtn, logoEl, svgEl;
let portalLogoEl, portalFloodEl;

// Arc tracking
const ARC_SEGMENTS = 36;
const segmentFilled = new Uint8Array(ARC_SEGMENTS);
let pathHistory = [];
let totalPathLength = 0;
let lastTrackX = null;
let lastTrackY = null;

export function initIntroPage() {
  gateway = document.getElementById('intro-gateway');
  if (!gateway) {
    window.dispatchEvent(new CustomEvent('introComplete'));
    return;
  }

  // Lock scroll during intro
  document.body.style.overflow = 'hidden';
  document.documentElement.style.overflow = 'hidden';

  videoStage = document.getElementById('intro-video-stage');
  logoVideo = document.getElementById('intro-logo-video');

  trailCanvas = document.getElementById('intro-trail-canvas');
  ctx = trailCanvas.getContext('2d');

  cursorEl = document.querySelector('.intro-cursor');
  startDotEl = document.querySelector('.intro-start-dot');
  progressCircle = document.querySelector('.guide-ring-progress');
  flashEl = document.querySelector('.intro-flash');
  progressPill = document.getElementById('intro-progress-pill');
  promptTitle = document.querySelector('.intro-prompt-title');
  promptSubtitle = document.querySelector('.intro-prompt-subtitle');
  skipBtn = document.getElementById('intro-skip-btn');
  logoEl = document.querySelector('.intro-logo');
  svgEl = document.querySelector('.intro-guide-ring');
  portalLogoEl = document.getElementById('intro-portal-logo');
  portalFloodEl = document.getElementById('intro-portal-flood');

  // Hide Draw-a-Circle UI initially until Stage 1 logo animation finishes
  gsap.set([svgEl, startDotEl, promptTitle, promptSubtitle, progressPill, logoEl, cursorEl], {
    opacity: 0,
  });

  resizeCanvas();
  window.addEventListener('resize', resizeCanvas);

  gateway.addEventListener('mousemove', onMouseMove);
  gateway.addEventListener('mousedown', onMouseDown);
  gateway.addEventListener('touchstart', onTouchStart, { passive: false });
  gateway.addEventListener('touchmove', onTouchMove, { passive: false });

  // Double-click during Draw-a-Circle to auto-complete smoothly
  gateway.addEventListener('dblclick', () => {
    if (isDrawingPhaseReady && !isCompleted) autoDrawCircle();
  });

  if (skipBtn) {
    // Allow skipping at any point
    gsap.to(skipBtn, { opacity: 1, duration: 0.5, delay: 0.4 });
    skipBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      completeIntroImmediate();
    });
  }

  isActive = true;
  render();

  // Start Stage 1: Official Econovus Logo Animation Video
  startLogoAnimationStage();
}

// ═══════ STAGE 1: OFFICIAL ECONOVUS LOGO ANIMATION ON LOAD ═══════
function startLogoAnimationStage() {
  if (!videoStage || !logoVideo) {
    transitionToDrawCircleStage();
    return;
  }

  let transitioned = false;
  const finishVideoStage = () => {
    if (transitioned || isCompleted) return;
    transitioned = true;
    transitionToDrawCircleStage();
  };

  logoVideo.muted = true;
  logoVideo.currentTime = 0;

  logoVideo.addEventListener('ended', () => {
    // Brief 0.25s hold on the final "econovus" wordmark frame before revealing Draw a Circle
    setTimeout(finishVideoStage, 250);
  }, { once: true });

  logoVideo.addEventListener('error', finishVideoStage, { once: true });

  // Safety timeout in case autoplay is blocked or video stalls (~4.2s)
  setTimeout(finishVideoStage, 4400);

  logoVideo.play().catch(() => {
    finishVideoStage();
  });
}

// ═══════ STAGE 2: TRANSITION TO CLEAN "DRAW A CIRCLE" GATEWAY ═══════
function transitionToDrawCircleStage() {
  if (isCompleted) return;
  isDrawingPhaseReady = true;

  const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

  if (videoStage) {
    tl.to(videoStage, {
      opacity: 0,
      scale: 1.04,
      duration: 0.75,
      ease: 'power2.inOut',
      onComplete: () => {
        videoStage.style.display = 'none';
      },
    }, 0);
  }

  tl.to(logoEl, { opacity: 1, duration: 0.75 }, 0.35);
  tl.to(cursorEl, { opacity: 1, duration: 0.5 }, 0.4);
  tl.fromTo(svgEl, { opacity: 0, scale: 0.82 }, { opacity: 1, scale: 1, duration: 0.9 }, 0.4);
  tl.fromTo(promptTitle, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.7 }, 0.55);
  tl.fromTo(promptSubtitle, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.7 }, 0.7);
  tl.to(progressPill, { opacity: 1, duration: 0.6 }, 0.8);
  tl.fromTo(startDotEl, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.55, ease: 'back.out(2)' }, 0.7);
}

// ═══════ LAYOUT & RESIZE ═══════
function computeLayout() {
  centerX = window.innerWidth / 2;
  centerY = window.innerHeight / 2;
  guideRadius = window.innerWidth < 768 ? CONFIG.guideRadiusMobile : CONFIG.guideRadius;
  gateway?.style.setProperty('--ring', `${guideRadius * 2 - 6}px`);
}

function resizeCanvas() {
  if (!trailCanvas) return;
  trailCanvas.width = window.innerWidth;
  trailCanvas.height = window.innerHeight;
  computeLayout();
  positionStartDot();
  setupArc();
}

function positionStartDot() {
  if (!startDotEl) return;
  startDotEl.style.left = `${centerX}px`;
  startDotEl.style.top = `${centerY - guideRadius}px`;
}

function setupArc() {
  if (!progressCircle) return;
  const circumference = 2 * Math.PI * guideRadius;
  progressCircle.setAttribute('r', guideRadius);
  progressCircle.style.strokeDasharray = `${circumference}`;
  progressCircle.style.strokeDashoffset = `${circumference * (1 - arcProgress)}`;

  const bgRing = document.querySelector('.guide-ring-bg');
  if (bgRing) bgRing.setAttribute('r', guideRadius);

  if (svgEl) {
    const size = (guideRadius + 24) * 2;
    svgEl.setAttribute('width', size);
    svgEl.setAttribute('height', size);
    svgEl.setAttribute('viewBox', `0 0 ${size} ${size}`);

    const cx = guideRadius + 24;
    const cy = guideRadius + 24;
    progressCircle.setAttribute('cx', cx);
    progressCircle.setAttribute('cy', cy);
    progressCircle.setAttribute('transform', `rotate(-90 ${cx} ${cy})`);
    if (bgRing) {
      bgRing.setAttribute('cx', cx);
      bgRing.setAttribute('cy', cy);
    }
  }
}

// ═══════ MOUSE / TOUCH HANDLERS ═══════
function onMouseMove(e) {
  mouseX = e.clientX;
  mouseY = e.clientY;
  updateCursor(mouseX, mouseY);
  if (isDrawingPhaseReady) trackArc(mouseX, mouseY);
}

function onMouseDown(e) {
  if (isDrawingPhaseReady) trackArc(e.clientX, e.clientY);
}

function onTouchStart(e) {
  if (e.target.closest('.intro-skip')) return;
  e.preventDefault();
  const touch = e.touches[0];
  mouseX = touch.clientX;
  mouseY = touch.clientY;
  updateCursor(mouseX, mouseY);
  if (cursorEl && isDrawingPhaseReady) cursorEl.style.opacity = '1';
}

function onTouchMove(e) {
  if (e.target.closest('.intro-skip')) return;
  e.preventDefault();
  const touch = e.touches[0];
  mouseX = touch.clientX;
  mouseY = touch.clientY;
  updateCursor(mouseX, mouseY);
  if (isDrawingPhaseReady) trackArc(mouseX, mouseY);
}

function updateCursor(x, y) {
  if (!cursorEl) return;
  cursorEl.style.left = `${x}px`;
  cursorEl.style.top = `${y}px`;
}

// ═══════ CIRCLE TRACKING ═══════
function trackArc(x, y) {
  if (isCompleted) return;

  if (lastTrackX === null) {
    lastTrackX = x;
    lastTrackY = y;
    pathHistory.push({ x, y, len: 0 });
    return;
  }

  const dx = x - lastTrackX;
  const dy = y - lastTrackY;
  const dist = Math.hypot(dx, dy);
  if (dist < 4) return;

  totalPathLength += dist;
  pathHistory.push({ x, y, len: totalPathLength });
  if (pathHistory.length > 900) pathHistory.shift();

  const steps = Math.max(1, Math.floor(dist / 4));
  for (let i = 1; i <= steps; i++) {
    const t = i / steps;
    const ix = lastTrackX + dx * t;
    const iy = lastTrackY + dy * t;
    addTrailPoint(ix, iy);
    if (Math.random() > 0.55) spawnParticles(ix, iy);
  }

  lastTrackX = x;
  lastTrackY = y;

  // Angular Segment Detection around center ring
  const relX = x - centerX;
  const relY = y - centerY;
  const rDist = Math.hypot(relX, relY);

  if (Math.abs(rDist - guideRadius) < CONFIG.detectionTolerance) {
    let angle = Math.atan2(relY, relX) + Math.PI / 2;
    if (angle < 0) angle += Math.PI * 2;
    const segIdx = Math.floor((angle / (Math.PI * 2)) * ARC_SEGMENTS) % ARC_SEGMENTS;
    segmentFilled[segIdx] = 1;
    segmentFilled[(segIdx + 1) % ARC_SEGMENTS] = 1;

    let filledCount = 0;
    for (let i = 0; i < ARC_SEGMENTS; i++) filledCount += segmentFilled[i];
    arcProgress = Math.min(1, filledCount / (ARC_SEGMENTS * CONFIG.snapThreshold));
    updateArcVisual();

    if (arcProgress >= 1) {
      completeCircleAndFillScreen();
      return;
    }
  }

  // Fallback Freeform Loop Detection
  for (let i = 0; i < pathHistory.length; i++) {
    const pt = pathHistory[i];
    if (totalPathLength - pt.len < 650) continue;
    if (Math.hypot(x - pt.x, y - pt.y) < 42) {
      let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
      for (let j = i; j < pathHistory.length; j++) {
        const p = pathHistory[j];
        if (p.x < minX) minX = p.x;
        if (p.x > maxX) maxX = p.x;
        if (p.y < minY) minY = p.y;
        if (p.y > maxY) maxY = p.y;
      }
      const w = maxX - minX;
      const h = maxY - minY;
      if (w > 180 && h > 180 && Math.min(w, h) / Math.max(w, h) > 0.4) {
        completeCircleAndFillScreen();
        return;
      }
    }
  }
}

function autoDrawCircle() {
  const dummy = { p: arcProgress };
  gsap.to(dummy, {
    p: 1,
    duration: 0.65,
    ease: 'power2.inOut',
    onUpdate: () => {
      arcProgress = dummy.p;
      updateArcVisual();
    },
    onComplete: () => completeCircleAndFillScreen(),
  });
}

function updateArcVisual() {
  if (!progressCircle) return;
  const circumference = 2 * Math.PI * guideRadius;
  const offset = circumference * (1 - Math.min(1, arcProgress));
  progressCircle.style.strokeDashoffset = `${offset}`;
  gateway?.style.setProperty('--drawn', Math.min(1, arcProgress).toFixed(3));
  if (progressPill) {
    progressPill.textContent = `${Math.round(Math.min(1, arcProgress) * 100)}%`;
  }
}

// ═══════ TRAIL & PARTICLES RENDER ═══════
function addTrailPoint(x, y) {
  trailPoints.push({ x, y, life: 1.0, size: 16 });
  if (trailPoints.length > 400) trailPoints.shift();
}

function spawnParticles(x, y) {
  particles.push({
    x: x + (Math.random() - 0.5) * 14,
    y: y + (Math.random() - 0.5) * 14,
    vx: (Math.random() - 0.5) * 1.5,
    vy: (Math.random() - 0.5) * 1.5 + 0.5,
    life: 1.0,
    size: 1.4 + Math.random() * 1.8,
  });
  if (particles.length > 100) particles.shift();
}

function render() {
  if (!isActive) return;

  ctx.clearRect(0, 0, trailCanvas.width, trailCanvas.height);

  if (trailPoints.length > 0) {
    ctx.save();
    ctx.shadowColor = 'rgba(195, 209, 116, 0.85)';
    ctx.shadowBlur = 12;
    for (let i = trailPoints.length - 1; i >= 0; i--) {
      const pt = trailPoints[i];
      pt.life -= 0.014;
      if (pt.life <= 0) {
        trailPoints.splice(i, 1);
        continue;
      }
      ctx.beginPath();
      ctx.arc(pt.x, pt.y, pt.size * pt.life, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(195, 209, 116, ${pt.life * 0.35})`;
      ctx.fill();
    }
    ctx.restore();
  }

  if (particles.length > 0) {
    ctx.save();
    for (let i = particles.length - 1; i >= 0; i--) {
      const p = particles[i];
      p.x += p.vx;
      p.y += p.vy;
      p.life -= 0.022;
      if (p.life <= 0) {
        particles.splice(i, 1);
        continue;
      }
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.size * p.life, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(200, 224, 48, ${p.life * 0.85})`;
      ctx.fill();
    }
    ctx.restore();
  }

  animFrameId = requestAnimationFrame(render);
}

// ═══════ STAGE 3: CRISP VECTOR LOGO FILLS THE ENTIRE SCREEN WITH SOLID GREEN -> PAGE LOADS ═══════
function completeCircleAndFillScreen() {
  if (isCompleted) return;
  isCompleted = true;

  segmentFilled.fill(1);
  arcProgress = 1;
  updateArcVisual();
  gateway.classList.add('completed');

  const tl = gsap.timeline({
    onComplete: () => completeIntroImmediate(),
  });

  // 1. Fade out prompt, guide ring, start dot, trail, and skip button cleanly
  tl.to(['.intro-prompt', svgEl, startDotEl, cursorEl, trailCanvas, skipBtn, logoEl], {
    opacity: 0,
    duration: 0.25,
    ease: 'power2.out',
  }, 0);

  const painted = (guideRadius * 2 - 6) * (289.17 / 324);   // emblem width inside the blueprint
  // 2. Crisp Asset 1.svg Emblem emerges cleanly at center (NO GPU bitmap scaling blur — animates real SVG width/height!)
  gsap.set(portalLogoEl, {
    opacity: 1,
    width: painted,
    height: painted * (263.41 / 289.17),
    scale: 1,
    rotation: 0,
    xPercent: -50,
    yPercent: -50,
  });

  tl.to(
    portalLogoEl,
    {
      width: painted * 1.08,
      height: painted * 1.08 * (263.41 / 289.17),
      duration: 0.45,
      ease: 'back.out(2.2)',
    },
    0.08
  );

  // 3. Emblem expands using crisp vector width/height to fill the viewport with solid Econovus green
  const targetSize = Math.max(window.innerWidth, window.innerHeight) * 2.8;
  tl.to(
    portalLogoEl,
    {
      width: targetSize,
      height: targetSize * (263.41 / 289.17),
      rotation: 18,
      duration: 0.9,
      ease: 'power3.in',
    },
    0.58
  );

  // 4. Solid Econovus green flood smoothly completes the full-screen green fill cleanly
  tl.to(
    portalFloodEl,
    {
      opacity: 1,
      duration: 0.35,
      ease: 'power2.inOut',
    },
    1.18
  );
}

function completeIntroImmediate() {
  if (!gateway) return;
  isCompleted = true;
  gateway.classList.add('completed');

  document.body.style.overflow = '';
  document.documentElement.style.overflow = '';

  gsap.to(gateway, {
    opacity: 0,
    duration: 0.85,
    ease: 'power2.inOut',
    onComplete: () => {
      isActive = false;
      if (animFrameId) cancelAnimationFrame(animFrameId);
      window.removeEventListener('resize', resizeCanvas);
      gateway.classList.add('hidden');
      window.dispatchEvent(new CustomEvent('introComplete'));
    },
  });
}
