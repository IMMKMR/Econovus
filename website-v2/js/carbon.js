/* "How we became carbon neutral": one disc of photographs tells the four steps as you scroll.
   Sizes are illustrative, not to scale. */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

const ramp = (p, a, b) => { const t = Math.max(0, Math.min(1, (p - a) / (b - a))); return t * t * (3 - 2 * t); };
const START = [0, .25, .5, .76];
const STORY = .82;              // the last part of the pinned scroll is the forest taking over the screen

export function carbonStory() {
  const sec = document.getElementById('neutral'); if (!sec) return;
  const $ = s => sec.querySelector(s), steps = [...sec.querySelectorAll('.cn-steps li')], imgs = [...sec.querySelectorAll('.cn-disc > *')];
  const disc = $('.cn-disc'), sweep = $('.cn-sweep'), ticks = $('.cn-ticks'), was = $('.cn-was'), ring = $('.cn-ring');
  const FULL = 172 / 200, SMALL = 144 / 200;
  function draw(p) {
    const shrink = ramp(p, .24, .42), grow = ramp(p, .76, .92);
    const r = FULL - (FULL - SMALL) * shrink + (1 - SMALL) * grow;
    disc.style.clipPath = `circle(${r * 50}% at 50% 50%)`;
    sweep.style.strokeDashoffset = 1 - ramp(p, 0, .2);            // measuring scale runs round the footprint
    ticks.style.opacity = 1 - grow;
    was.style.opacity = ramp(p, .25, .33) * (1 - grow);           // where it started
    ring.style.strokeDashoffset = 1 - ramp(p, .5, .72);           // offset closes the loop
    ring.style.opacity = p > .5 ? 1 - ramp(p, .78, .86) : 0;
    imgs.forEach((im, i) => { im.style.opacity = i ? ramp(p, START[i] - .01, START[i] + .05) : 1; im.style.transform = `scale(${1.14 - .14 * ramp(p, START[i] - .02, START[i] + .24)})`; });
    const now = START.filter(a => p >= a).length - 1;
    steps.forEach((li, i) => { li.classList.toggle('on', i === now); li.classList.toggle('done', i < now); li.style.setProperty('--p', i < now ? 1 : i > now ? 0 : Math.min(1, (p - START[i]) / ((START[i + 1] ?? .96) - START[i]))); });
  }
  const st = { p: 0 };
  gsap.to(st, { p: 1, ease: 'none', onUpdate: () => draw(Math.min(1, st.p / STORY)), scrollTrigger: { trigger: sec, start: 'top top', end: 'bottom bottom', scrub: .5 } });
  draw(0);
  forestHandover(sec, $('.cn-visual'));
}

/* A single video feeds all three canvases, so the same leaves keep moving before, during and after the
   hand-over. To use other footage, replace public/videos/nature.mp4; any shape works. */
function canopy(canvases) {
  const still = new Image(), v = document.createElement('video'), reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ctx = canvases.map(c => c.getContext('2d'));
  const size = (w, h) => canvases.forEach(c => { c.width = w; c.height = h; });
  size(1080, 1080);
  still.onload = () => { if (v.readyState < 2) ctx.forEach((g, i) => g.drawImage(still, 0, 0, canvases[i].width, canvases[i].height)); };
  still.src = './client/cn-neutral.webp';
  Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'auto' });
  if (!reduced) v.src = './videos/nature.mp4';
  v.addEventListener('loadeddata', () => { if (v.videoWidth !== canvases[0].width || v.videoHeight !== canvases[0].height) size(v.videoWidth, v.videoHeight); paint(); });
  const paint = () => ctx.forEach((g, i) => g.drawImage(v, 0, 0, canvases[i].width, canvases[i].height));
  let t = -1, was = -1;
  return (near, which) => {
    if (reduced) return;
    if (!near) { if (!v.paused) v.pause(); return; }
    if (v.paused) v.play().catch(() => {});
    if (v.readyState < 2) return;
    if (which !== was) { was = which; paint(); t = v.currentTime; }                    // everything matches at the moment of switching
    else if (v.currentTime !== t) { t = v.currentTime; ctx[which].drawImage(v, 0, 0, canvases[which].width, canvases[which].height); }
  };
}

/* The forest disc swells until it fills the screen, then the same photograph settles into the square
   picture of the next section. One fixed layer does both, so the image never jumps or cross-fades. */
function forestHandover(from, disc) {
  const next = document.getElementById('measure'), card = next?.querySelector('.cn-square'), stage = next?.querySelector('.cn-next-stage');
  if (!card) return;
  const layer = document.createElement('div'), img = document.createElement('canvas');
  layer.className = 'cn-flood'; layer.setAttribute('aria-hidden', 'true'); layer.append(img); document.body.append(layer);
  const pic = card.querySelector('canvas'), live = canopy([disc.querySelector('canvas'), img, pic]), lerp = (a, b, t) => a + (b - a) * t, clamp = v => Math.max(0, Math.min(1, v)), ease = t => t * t * (3 - 2 * t);
  let A = 0, B = 0, shown = null;
  // pin the next section only when its content fits the screen
  const fit = () => next.classList.toggle('pin', stage.firstElementChild.offsetHeight + 40 <= innerHeight);
  fit(); addEventListener('resize', fit);
  gsap.ticker.add(() => {
    const vw = document.documentElement.clientWidth, vh = innerHeight;
    const f = from.getBoundingClientRect(), n = next.getBoundingClientRect();
    const pa = -f.top / Math.max(1, f.height - vh), pinned = n.height - vh > vh * .5;
    const ta = clamp((pa - .84) / .13), tb = clamp(pinned ? (-n.top / (n.height - vh) - .04) / .7 : -n.top / (vh * .45));
    // smooth, but jump straight to the end states so anchor links never flash green
    if (ta === 0 && pa < .7) A = 0; else A += (ta - A) * .16;
    if (tb === 1 && n.bottom < vh * .9) B = 1; else B += (tb - B) * .16;
    if (n.bottom < 0) A = 1;
    const on = A > .002 && B < .998;
    live(f.top < vh && n.bottom > 0, on ? 1 : n.top > 0 ? 0 : 2);
    if (on !== shown) { shown = on; layer.style.visibility = on ? 'visible' : 'hidden'; }
    pic.style.visibility = on ? 'hidden' : 'visible';
    if (!on) return;
    const ar = img.width / img.height, cover = (w, h) => Math.max(h, w / ar);
    const big = (Math.hypot(vw, vh) + 4) * Math.max(1, 1 / ar), a = ease(clamp(A)), b = ease(clamp(B));
    let cx, cy, h;
    if (B < .002) {
      const d = disc.getBoundingClientRect(), x = d.left + d.width / 2, y = d.top + d.height / 2;
      cx = lerp(x, vw / 2, a); cy = lerp(y, vh / 2, a);
      const far = Math.hypot(Math.max(cx, vw - cx), Math.max(cy, vh - cy));
      const r = lerp(d.width / 2, far + 2, a);
      h = 2 * r * Math.max(1, 1 / ar);                            // photo always covers the whole circle
      layer.style.clipPath = `circle(${r}px at ${cx}px ${cy}px)`;
    } else {
      const c = card.getBoundingClientRect(), L = lerp(0, c.left, b), T = lerp(0, c.top, b), Rr = lerp(vw, c.right, b), Bt = lerp(vh, c.bottom, b);
      cx = (L + Rr) / 2; cy = (T + Bt) / 2; h = Math.max(cover(Rr - L, Bt - T), lerp(big, cover(c.width, c.height), b));
      layer.style.clipPath = `inset(${T}px ${vw - Rr}px ${vh - Bt}px ${L}px)`;
    }
    img.style.height = h + 'px'; img.style.width = h * ar + 'px';
    img.style.transform = `translate(${cx - h * ar / 2}px, ${cy - h / 2}px)`;
  });
}
