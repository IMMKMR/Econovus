/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — Hybrid Assisted-Stop + Slow Smooth Inertia Scroll Engine
   Combines:
   1. Assisted Cinematic Stops (`sine.inOut`):
      On key 3D & interactive multi-beat zones (Hero -> Intro -> 3D Portal,
      Engineering Stages, 3D Packaging Showcase, Container Scale), one gentle
      scroll notch or swipe plays the entire animation beat cleanly and rests
      on the stop — zero frantic continuous scrolling required.
   2. Slow Smooth Inertia (`requestAnimationFrame` wheel damping):
      Across all reading & editorial sections on the homepage and subpages,
      notched wheel clicks and trackpad bursts are damped into calm, silky,
      unhurried inertial glide (~0.62x speed) synced to GSAP ScrollTrigger.
   ═══════════════════════════════════════════════════════════════════════ */

import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));

const zoneGetters = [];
let singleton = null;

/**
 * Register a dynamic assisted-stop zone.
 * `getter()` returns `{ id, startDownY, endDownY, startUpY, endUpY, autoHandoff?, steps: [{ y, duration?, reverseDuration?, ease? }] }` or `null`.
 */
export function registerScrollZone(getter) {
  if (typeof getter === 'function') {
    zoneGetters.push(getter);
  }
}

/**
 * Register clean boundary-aligned assisted transitions across editorial/reading sections:
 * - Short sections (<= 1 viewport) transition smoothly to the next section on one scroll.
 * - Tall sections (> 1 viewport) glide freely with Slow Smooth Inertia inside,
 *   then align the next section cleanly at the top on one scroll near the bottom edge.
 */
export function registerSectionFlow(selectors) {
  function measureItems() {
    const y = window.scrollY || window.pageYOffset || 0;
    const vh = window.innerHeight;
    const maxY = Math.max(0, document.documentElement.scrollHeight - vh);
    const items = [];

    for (const sel of selectors) {
      const el = typeof sel === 'string' ? document.querySelector(sel) : sel;
      if (!el || !el.isConnected || getComputedStyle(el).display === 'none') continue;
      const r = el.getBoundingClientRect();
      if (r.height < 20) continue;
      const top = Math.round(r.top + y);
      const bottom = Math.round(r.bottom + y);
      const landY = Math.min(maxY, top);
      items.push({ top, bottom, height: r.height, landY });
    }
    return { y, vh, items };
  }

  // Downward section-to-section handoffs
  registerScrollZone(() => {
    const { y, vh, items } = measureItems();
    for (let i = 0; i < items.length - 1; i++) {
      const cur = items[i];
      const next = items[i + 1];
      const triggerStart = cur.height <= vh + 50 ? cur.top - 48 : Math.max(cur.top, cur.bottom - vh - 64);
      if (y >= triggerStart && y < next.landY - 14) {
        return {
          id: 'flow-down',
          startDownY: triggerStart,
          endDownY: next.landY - 14,
          startUpY: 1,
          endUpY: 0,
          steps: [{ y: next.landY, duration: 1.95, ease: 'sine.inOut' }],
        };
      }
    }
    return null;
  });

  // Upward section-to-section handoffs
  registerScrollZone(() => {
    const { y, vh, items } = measureItems();
    for (let i = 1; i < items.length; i++) {
      const cur = items[i];
      const prev = items[i - 1];
      if (y > cur.landY - 48 && y <= cur.landY + 56) {
        const prevTarget = prev.height <= vh + 50 ? prev.landY : Math.max(prev.top, prev.bottom - vh);
        return {
          id: 'flow-up',
          startDownY: 1,
          endDownY: 0,
          startUpY: prevTarget + 14,
          endUpY: cur.landY + 56,
          steps: [{ y: prevTarget, reverseDuration: 1.9, ease: 'sine.inOut' }],
        };
      }
    }
    return null;
  });
}

export function smoothScrollToY(targetY, duration = 1.4, ease = 'sine.inOut') {
  if (singleton) {
    singleton.scrollToY(targetY, duration, ease);
  } else {
    window.scrollTo({ top: targetY, left: 0, behavior: 'instant' });
  }
}

export function initHybridScrollEngine() {
  if (singleton) return singleton;

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isCoarsePointer = window.matchMedia('(pointer: coarse)').matches;

  document.documentElement.style.scrollBehavior = 'auto';

  let currentY = window.scrollY || window.pageYOffset || 0;
  let targetY = currentY;
  let inertiaActive = false;

  let activeTween = null;
  let tweenDir = 0;
  let lastTweenEndTime = -9999;

  let lastWheelTime = 0;
  let lastWheelDir = 0;
  let bypassUntil = 0;

  function maxScrollY() {
    return Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
  }

  function isBlockingUI() {
    if (document.body.style.overflow === 'hidden') return true;
    const gw = document.getElementById('intro-gateway');
    if (gw && !gw.classList.contains('hidden') && !gw.classList.contains('completed')) {
      return true;
    }
    const nav = document.getElementById('header-nav');
    if (nav && nav.classList.contains('active')) return true;
    return false;
  }

  function isInsideNativeScrollArea(target) {
    let el = target;
    while (el && el !== document.body && el !== document.documentElement) {
      if (el.nodeType === 1) {
        const oy = getComputedStyle(el).overflowY;
        if ((oy === 'auto' || oy === 'scroll') && el.scrollHeight > el.clientHeight + 2) {
          return true;
        }
      }
      el = el.parentElement;
    }
    return false;
  }

  function getZones() {
    const zones = [];
    for (const getter of zoneGetters) {
      try {
        const z = getter();
        if (z && Array.isArray(z.steps) && z.steps.length) {
          zones.push(z);
        }
      } catch (_) {
        // Ignore transient DOM state
      }
    }
    return zones;
  }

  function findAssistedStep(fromY, dir, onlyAutoHandoff = false) {
    const zones = getZones();
    const tol = 14;
    const vh = window.innerHeight;

    for (const z of zones) {
      if (onlyAutoHandoff && !z.autoHandoff) continue;
      const steps = z.steps;

      if (dir > 0) {
        if (fromY >= z.startDownY && fromY < z.endDownY) {
          for (let i = 0; i < steps.length; i++) {
            const s = steps[i];
            if (s.y > fromY + tol) {
              const prevY = i > 0 ? steps[i - 1].y : z.startDownY;
              const span = Math.max(1, s.y - prevY);
              const frac = clamp((s.y - fromY) / span, 0.52, 1);
              return {
                zone: z,
                targetY: s.y,
                duration: (s.duration ?? 2.4) * frac,
                ease: s.ease || 'sine.inOut',
              };
            }
          }
        }
      } else {
        if (fromY > z.startUpY && fromY <= z.endUpY) {
          for (let i = steps.length - 1; i >= 0; i--) {
            const s = steps[i];
            if (s.y < fromY - tol) {
              const nextY = i < steps.length - 1 ? steps[i + 1].y : z.endUpY;
              const span = Math.max(1, nextY - s.y);
              const frac = clamp((fromY - s.y) / span, 0.52, 1);
              const baseDur = s.reverseDuration ?? steps[i + 1]?.reverseDuration ?? s.duration ?? 2.1;
              return {
                zone: z,
                targetY: s.y,
                duration: baseDur * frac,
                ease: s.ease || 'sine.inOut',
              };
            }
          }
        }
      }
    }
    return null;
  }

  function cancelActiveTween() {
    if (activeTween) {
      activeTween.kill();
      activeTween = null;
    }
    tweenDir = 0;
  }

  function scrollToY(destY, duration = 1.4, ease = 'sine.inOut', dirHint = 0) {
    const clampedDest = clamp(Math.round(destY), 0, maxScrollY());
    inertiaActive = false;
    cancelActiveTween();

    const startY = window.scrollY || window.pageYOffset || 0;
    if (Math.abs(clampedDest - startY) < 2 || reducedMotion) {
      window.scrollTo({ top: clampedDest, left: 0, behavior: 'instant' });
      currentY = clampedDest;
      targetY = clampedDest;
      ScrollTrigger.update();
      window.dispatchEvent(new CustomEvent('ecoScrollFrame', { detail: { y: clampedDest } }));
      return;
    }

    tweenDir = dirHint || (clampedDest > startY ? 1 : -1);
    const proxy = { y: startY };

    activeTween = gsap.to(proxy, {
      y: clampedDest,
      duration: Math.max(0.4, duration),
      ease,
      onUpdate: () => {
        window.scrollTo({ top: proxy.y, left: 0, behavior: 'instant' });
        currentY = proxy.y;
        targetY = proxy.y;
        ScrollTrigger.update();
        window.dispatchEvent(new CustomEvent('ecoScrollFrame', { detail: { y: proxy.y } }));
      },
      onComplete: () => {
        window.scrollTo({ top: clampedDest, left: 0, behavior: 'instant' });
        currentY = clampedDest;
        targetY = clampedDest;
        ScrollTrigger.update();
        window.dispatchEvent(new CustomEvent('ecoScrollFrame', { detail: { y: clampedDest } }));
        activeTween = null;
        tweenDir = 0;
        lastTweenEndTime = performance.now();
      },
    });
  }

  // Keep engine synced if scrollbar thumb or native jump moves page directly
  window.addEventListener(
    'scroll',
    () => {
      if (activeTween || inertiaActive) return;
      currentY = window.scrollY || window.pageYOffset || 0;
      targetY = currentY;
    },
    { passive: true }
  );

  // Smooth anchor links site-wide
  document.addEventListener('click', (e) => {
    const a = e.target.closest?.('a[href^="#"]');
    if (!a) return;
    const href = a.getAttribute('href');
    if (!href || href === '#') return;
    const target = document.querySelector(href);
    if (!target) return;

    e.preventDefault();
    const dest = target.getBoundingClientRect().top + (window.scrollY || 0);
    const dist = Math.abs(dest - (window.scrollY || 0));
    const dur = clamp(1.0 + dist / 3200, 1.1, 2.2);
    bypassUntil = performance.now() + Math.round(dur * 1000) + 500;
    scrollToY(dest, dur, 'sine.inOut');
  });

  // ═══════ UNIFIED DESKTOP WHEEL & TRACKPAD HANDLER ═══════
  if (!reducedMotion) {
    window.addEventListener(
      'wheel',
      (e) => {
        if (isBlockingUI()) return;
        if (e.ctrlKey || e.metaKey) return;
        if (isInsideNativeScrollArea(e.target)) return;

        let dy = e.deltaY;
        if (e.deltaMode === 1) dy *= 34;
        else if (e.deltaMode === 2) dy *= window.innerHeight;
        if (Math.abs(dy) < 0.8) return;

        const now = performance.now();
        const dir = dy > 0 ? 1 : -1;
        const gap = now - lastWheelTime;
        lastWheelTime = now;

        e.preventDefault();

        // If playing an assisted tween: allow clean direction reversal, otherwise let current beat finish
        if (activeTween) {
          if (dir !== tweenDir && gap > 75) {
            const yNow = window.scrollY || window.pageYOffset || 0;
            const rev = findAssistedStep(yNow, dir, false);
            lastWheelDir = dir;
            if (rev) {
              scrollToY(rev.targetY, rev.duration, rev.ease, dir);
            } else {
              cancelActiveTween();
              currentY = yNow;
              targetY = clamp(yNow + dy * 0.62, 0, maxScrollY());
              inertiaActive = true;
            }
          }
          return;
        }

        // Suppress continuous trackpad momentum immediately following an assisted stop arrival
        const isTrailingMomentum =
          dir === lastWheelDir && now - lastTweenEndTime < 900 && gap < 135;
        if (isTrailingMomentum) {
          return;
        }

        lastWheelDir = dir;
        const yNow = window.scrollY || window.pageYOffset || 0;

        // 1. Inside an Assisted-Stop zone -> trigger the clean beat
        if (now >= bypassUntil) {
          const plan = findAssistedStep(yNow, dir, false);
          if (plan) {
            scrollToY(plan.targetY, plan.duration, plan.ease, dir);
            return;
          }
        }

        // 2. Reading / intermediate section -> Slow Smooth Inertia
        if (!inertiaActive) {
          currentY = yNow;
          targetY = yNow;
          inertiaActive = true;
        }

        const cappedDelta = Math.sign(dy) * Math.min(Math.abs(dy) * 0.62, 110);
        targetY = clamp(targetY + cappedDelta, 0, maxScrollY());
      },
      { passive: false }
    );

    // ═══════ TOUCH ASSIST (Assisted-Stop Zones; native touch inertia stays intact elsewhere) ═══════
    if (isCoarsePointer || 'ontouchstart' in window) {
      let touchY0 = null;
      let touchX0 = null;
      let touchHandled = false;

      window.addEventListener(
        'touchstart',
        (e) => {
          if (e.touches.length !== 1) return;
          touchY0 = e.touches[0].clientY;
          touchX0 = e.touches[0].clientX;
          touchHandled = false;
        },
        { passive: true }
      );

      window.addEventListener(
        'touchmove',
        (e) => {
          if (isBlockingUI()) return;
          if (touchY0 === null || e.touches.length !== 1) return;
          const dy = touchY0 - e.touches[0].clientY;
          const dx = touchX0 - e.touches[0].clientX;
          if (Math.abs(dx) > Math.abs(dy)) return;

          if (activeTween) {
            if (!touchHandled && Math.abs(dy) >= 14) {
              const dir = dy > 0 ? 1 : -1;
              if (dir !== tweenDir) {
                const yNow = window.scrollY || window.pageYOffset || 0;
                const rev = findAssistedStep(yNow, dir, false);
                if (rev) {
                  touchHandled = true;
                  scrollToY(rev.targetY, rev.duration, rev.ease, dir);
                }
              }
            }
            e.preventDefault();
            return;
          }

          if (touchHandled || Math.abs(dy) < 14) return;
          const dir = dy > 0 ? 1 : -1;
          const yNow = window.scrollY || window.pageYOffset || 0;
          const plan = findAssistedStep(yNow, dir, false);
          if (plan) {
            touchHandled = true;
            e.preventDefault();
            scrollToY(plan.targetY, plan.duration, plan.ease, dir);
          }
        },
        { passive: false }
      );
    }

    // ═══════ KEYBOARD NAVIGATION (Arrow / Page / Space) ═══════
    window.addEventListener('keydown', (e) => {
      if (isBlockingUI()) return;
      const tag = document.activeElement?.tagName;
      if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || document.activeElement?.isContentEditable) {
        return;
      }

      let dir = 0;
      if (e.key === 'ArrowDown' || e.key === 'PageDown' || (e.key === ' ' && !e.shiftKey)) {
        dir = 1;
      } else if (e.key === 'ArrowUp' || e.key === 'PageUp' || (e.key === ' ' && e.shiftKey)) {
        dir = -1;
      }
      if (!dir) return;

      const yNow = window.scrollY || window.pageYOffset || 0;
      if (activeTween) {
        if (dir !== tweenDir) {
          const rev = findAssistedStep(yNow, dir, false);
          if (rev) scrollToY(rev.targetY, rev.duration, rev.ease, dir);
        }
        e.preventDefault();
        return;
      }

      const plan = findAssistedStep(yNow, dir, false);
      if (plan) {
        e.preventDefault();
        scrollToY(plan.targetY, plan.duration, plan.ease, dir);
      } else {
        e.preventDefault();
        const stepPx = e.key === 'PageDown' || e.key === 'PageUp' ? window.innerHeight * 0.72 : window.innerHeight * 0.36;
        if (!inertiaActive) {
          currentY = yNow;
          targetY = yNow;
          inertiaActive = true;
        }
        targetY = clamp(targetY + dir * stepPx, 0, maxScrollY());
      }
    });
  }

  // Slow Smooth Inertia rAF loop
  function rafLoop() {
    if (inertiaActive && !activeTween) {
      const diff = targetY - currentY;
      if (Math.abs(diff) < 0.35) {
        currentY = targetY;
        window.scrollTo({ top: currentY, left: 0, behavior: 'instant' });
        ScrollTrigger.update();
        window.dispatchEvent(new CustomEvent('ecoScrollFrame', { detail: { y: currentY } }));
        inertiaActive = false;
      } else {
        currentY += diff * 0.072;
        window.scrollTo({ top: currentY, left: 0, behavior: 'instant' });
        ScrollTrigger.update();
        window.dispatchEvent(new CustomEvent('ecoScrollFrame', { detail: { y: currentY } }));

        // Auto-handoff into assisted showcase / scale chapters when slow inertia enters their boundary
        if (performance.now() >= bypassUntil) {
          const dir = diff > 0 ? 1 : -1;
          const handoff = findAssistedStep(currentY, dir, true);
          if (handoff) {
            lastWheelDir = dir;
            scrollToY(handoff.targetY, handoff.duration, handoff.ease, dir);
          }
        }
      }
    }
    requestAnimationFrame(rafLoop);
  }
  requestAnimationFrame(rafLoop);

  singleton = {
    scrollToY,
    isTweening: () => Boolean(activeTween),
  };
  return singleton;
}
