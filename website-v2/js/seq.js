/* Scroll-scrubbed photoreal frame sequences (Blender Cycles renders). */
/* Raise this number (also in the preload lines of solutions.html and solution.html) whenever frames in public/sequences are replaced: browsers keep old pictures with the same name. */
export const FRAMES_V = 5;
const cache = {};

export class Seq {
  constructor(canvas, key, { count = 48, base = './sequences/', ext = 'webp', fit = 'fill', maxZoom = 0, zoom = 1, blend = false, over = 1 } = {}) {
    this.over = over;                                   // draw at more than screen size when CSS enlarges the canvas later
    this.blend = blend; this.fit = fit; this.maxZoom = maxZoom; this.zoom = zoom; this.c = canvas; this.ctx = canvas.getContext('2d'); this.key = key; this.count = count;
    this.frames = (cache[key] ||= new Array(count).fill(null));
    this.base = base; this.ext = ext; this.pos = 0; this.ready = false;
    this._onReady = [];
    this.load();
    this.size();
    this._ro = new ResizeObserver(() => { this.size(); this.draw(); });
    this._ro.observe(canvas);
  }
  loaded() { return this.frames.filter(Boolean).length; }
  url(i) { return `${this.base}${this.key}/f_${String(i).padStart(3, '0')}.${this.ext}?v=${FRAMES_V}`; }
  load() {
    // first, last and every 6th frame for instant scrubbing, then fill the rest
    const order = [0, this.count - 1];
    for (let i = 6; i < this.count - 1; i += 6) order.push(i);
    for (let i = 1; i < this.count - 1; i++) if (!order.includes(i)) order.push(i);
    order.forEach((i, n) => {
      if (this.frames[i]) return;
      const img = new Image(); img.decoding = 'async';
      img.onload = () => { this.frames[i] = img; if (!this.ready) { this.ready = true; this._onReady.forEach(f => f()); } this.draw(); };
      setTimeout(() => { img.src = this.url(i); }, n < 8 ? 0 : n * 12);
    });
  }
  whenReady(f) { this.ready ? f() : this._onReady.push(f); }
  size() {
    const dpr = Math.min((window.devicePixelRatio || 1) * this.over, 2);
    const w = this.c.clientWidth, h = this.c.clientHeight;
    if (!w || !h) return;
    this.c.width = Math.round(w * dpr); this.c.height = Math.round(h * dpr);
  }
  nearest(i, dir) {
    for (let k = 0; k < this.count; k++) { const j = i + dir * k; if (j >= 0 && j < this.count && this.frames[j]) return this.frames[j]; }
    return null;
  }
  set(p) { this.pos = Math.max(0, Math.min(1, p)); this.draw(); }
  draw() {
    if (this.muted) return;
    const raw = this.pos * (this.count - 1), f = this.blend ? raw : Math.round(raw), a = Math.floor(f), b = Math.min(this.count - 1, a + 1), t = f - a;
    const A = this.frames[a] || this.nearest(a, -1) || this.nearest(a, 1);
    if (!A) return;
    const g = this.ctx, W = this.c.width, H = this.c.height;
    const put = img => {
      if (this.fit === 'contain') { const k = Math.min(W / img.naturalWidth, H / img.naturalHeight) * (this.zoom || 1), dw = img.naturalWidth * k, dh = img.naturalHeight * k; return g.drawImage(img, (W - dw) / 2, (H - dh) / 2, dw, dh); }
      if (this.fit !== 'cover') return g.drawImage(img, 0, 0, W, H);
      let s = Math.max(W / img.naturalWidth, H / img.naturalHeight);
      if (this.maxZoom) s = Math.min(s, W / img.naturalWidth * this.maxZoom);
      const dw = img.naturalWidth * s, dh = img.naturalHeight * s;
      g.drawImage(img, (W - dw) / 2, (H - dh) / 2, dw, dh);
    };
    g.clearRect(0, 0, W, H);
    g.globalAlpha = 1; put(A);
    const B = this.frames[b];
    const k = this.blend === 'soft' ? t : Math.min(1, Math.max(0, (t - .4) / .2));   // brief dissolve around the midpoint only — avoids double edges
    if (B && B !== A && k > 0) { g.globalAlpha = k; put(B); g.globalAlpha = 1; }
  }
  destroy() { this.muted = true; this._ro.disconnect(); }
}

/* autoplay ping-pong between two positions (hero / hover) */
export function idleLoop(seq, from = 0, to = .22, speed = .00006) {
  let raf, t0 = performance.now(), run = true;
  const tick = now => {
    if (!run) return;
    const k = (Math.sin((now - t0) * speed * 6) + 1) / 2;
    seq.set(from + (to - from) * k);
    raf = requestAnimationFrame(tick);
  };
  raf = requestAnimationFrame(tick);
  return { stop() { run = false; cancelAnimationFrame(raf); }, start() { if (!run) { run = true; t0 = performance.now(); raf = requestAnimationFrame(tick); } } };
}
