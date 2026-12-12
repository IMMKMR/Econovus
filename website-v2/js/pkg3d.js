/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — Shared 3D engine
   Procedural, explodable models for every packaging solution + reusable
   scenes (hero field, forest, globe, AAA board). No external assets.
   ═══════════════════════════════════════════════════════════════════════ */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

/* ─────────────── textures & materials ─────────────── */
const texCache = {};
function canvasTex(key, w, h, draw, repeat) {
  if (texCache[key]) return texCache[key];
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); }
  return (texCache[key] = t);
}

function kraftTex() {
  return canvasTex('kraft', 256, 256, (g, w, h) => {
    g.fillStyle = '#c9a176'; g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 6) { g.fillStyle = x % 12 ? 'rgba(90,60,30,.07)' : 'rgba(255,240,215,.06)'; g.fillRect(x, 0, 3, h); }
    for (let i = 0; i < 1800; i++) { g.fillStyle = Math.random() > .5 ? 'rgba(60,40,20,.05)' : 'rgba(255,245,230,.05)'; g.fillRect(Math.random() * w, Math.random() * h, 2, 2); }
  }, [2, 2]);
}

function brandTex() {
  return canvasTex('brand', 512, 256, (g, w, h) => {
    g.fillStyle = '#c9a176'; g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 6) { g.fillStyle = 'rgba(90,60,30,.06)'; g.fillRect(x, 0, 3, h); }
    g.fillStyle = '#1b4d20'; g.font = '600 54px "Plus Jakarta Sans", Inter, sans-serif';
    g.fillText('econovus', 56, 150);
    g.beginPath(); g.arc(38, 132, 11, 0, Math.PI * 2); g.fillStyle = '#a4bb12'; g.fill();
    g.fillStyle = '#1b4d20'; g.font = '500 16px Inter, sans-serif';
    g.fillText('CARBON-NEUTRAL PACKAGING', 58, 182);
    // handling marks
    g.strokeStyle = '#1b4d20'; g.lineWidth = 3;
    g.strokeRect(410, 80, 60, 60);
    g.beginPath(); g.moveTo(425, 125); g.lineTo(440, 95); g.lineTo(455, 125); g.stroke();
  });
}

function hazardTex() {
  return canvasTex('hazard', 256, 256, (g, w, h) => {
    g.fillStyle = '#20262b'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#a4bb12'; g.fillRect(0, h - 36, w, 8);
    g.save(); g.translate(128, 112); g.rotate(Math.PI / 4);
    g.fillStyle = '#fff'; g.fillRect(-52, -52, 104, 104);
    g.strokeStyle = '#111'; g.lineWidth = 5; g.strokeRect(-48, -48, 96, 96);
    g.restore();
    g.fillStyle = '#111'; g.font = '700 44px Inter, sans-serif'; g.textAlign = 'center'; g.fillText('9', 128, 130);
    g.fillStyle = '#e8efe2'; g.font = '600 18px Inter, sans-serif'; g.fillText('Li-ion · UN3480', 128, 220);
  });
}

function ribTex(color) {
  return canvasTex('rib' + color, 128, 128, (g, w, h) => {
    g.fillStyle = color; g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 16) { g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(x, 0, 5, h); g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(x + 5, 0, 3, h); }
  }, [6, 1]);
}

function woodTex() {
  return canvasTex('wood', 256, 128, (g, w, h) => {
    g.fillStyle = '#b98a58'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 3) { g.fillStyle = `rgba(${60 + Math.random() * 40},35,15,${0.05 + Math.random() * 0.08})`; g.fillRect(0, y, w, 1 + Math.random() * 2); }
    g.fillStyle = 'rgba(70,40,15,.25)'; g.beginPath(); g.ellipse(80, 60, 18, 7, 0, 0, 7); g.fill();
  });
}

const M = {};
export function mats() {
  if (M.kraft) return M;
  M.kraft = new THREE.MeshStandardMaterial({ map: kraftTex(), roughness: .92, metalness: 0 });
  M.kraftDark = new THREE.MeshStandardMaterial({ color: '#b78c5e', map: kraftTex(), roughness: .95 });
  M.brand = new THREE.MeshStandardMaterial({ map: brandTex(), roughness: .9 });
  M.paper = new THREE.MeshStandardMaterial({ color: '#d9c7a6', roughness: .95 });
  M.white = new THREE.MeshStandardMaterial({ color: '#f3f4ef', roughness: .85 });
  M.foam = new THREE.MeshStandardMaterial({ color: '#eef1ec', roughness: 1 });
  M.dark = new THREE.MeshStandardMaterial({ color: '#232a2e', roughness: .45, metalness: .5 });
  M.metal = new THREE.MeshStandardMaterial({ color: '#aeb7bf', roughness: .32, metalness: .9 });
  M.steel = new THREE.MeshStandardMaterial({ color: '#6b747b', roughness: .4, metalness: .85 });
  M.green = new THREE.MeshStandardMaterial({ color: '#1f7a2e', roughness: .5, metalness: .05 });
  M.deepGreen = new THREE.MeshStandardMaterial({ color: '#0e4a1c', roughness: .55 });
  M.lime = new THREE.MeshStandardMaterial({ color: '#a4bb12', roughness: .4, emissive: '#566a00', emissiveIntensity: .35 });
  M.wood = new THREE.MeshStandardMaterial({ map: woodTex(), roughness: .85 });
  M.hazard = new THREE.MeshStandardMaterial({ map: hazardTex(), roughness: .5 });
  M.strap = new THREE.MeshStandardMaterial({ color: '#1a1f22', roughness: .35 });
  M.wrap = new THREE.MeshPhysicalMaterial({ color: '#ffffff', transparent: true, opacity: .16, roughness: .1, clearcoat: 1, side: THREE.DoubleSide, depthWrite: false });
  M.glass = new THREE.MeshPhysicalMaterial({ color: '#0a1418', roughness: .05, metalness: .2, clearcoat: 1 });
  M.car = new THREE.MeshPhysicalMaterial({ color: '#1d78c9', roughness: .25, metalness: .6, clearcoat: 1, clearcoatRoughness: .1 });
  M.tyre = new THREE.MeshStandardMaterial({ color: '#15191b', roughness: .8 });
  M.container = new THREE.MeshStandardMaterial({ map: ribTex('#1a6b4a'), roughness: .55, metalness: .35 });
  M.containerIn = new THREE.MeshStandardMaterial({ color: '#16473a', roughness: .7, side: THREE.DoubleSide });
  return M;
}

/* ─────────────── geometry helpers ─────────────── */
function rb(w, h, d, mat, r = .02, pos = [0, 0, 0]) {
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), mat);
  m.position.set(...pos); m.castShadow = m.receiveShadow = true; return m;
}
function cyl(rt, rbm, h, mat, pos = [0, 0, 0], seg = 28) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rbm, h, seg), mat);
  m.position.set(...pos); m.castShadow = m.receiveShadow = true; return m;
}
function part(label, obj, explode = [0, 0, 0]) {
  obj.userData.base = obj.position.clone();
  obj.userData.explode = new THREE.Vector3(...explode);
  obj.userData.label = label;
  return obj;
}
function pack(parts, extra = {}) {
  const g = new THREE.Group();
  parts.forEach(p => g.add(p));
  g.userData.parts = parts;
  Object.assign(g.userData, extra);
  return g;
}
export function setExplode(group, t) {
  group.userData.parts.forEach(p => p.position.copy(p.userData.base).addScaledVector(p.userData.explode, t));
}

/* wooden or paper pallet — origin at floor, height .22 */
function pallet(kind = 'paper', w = 3, d = 2.4) {
  const g = new THREE.Group();
  const m = kind === 'wood' ? mats().wood : mats().paper;
  const n = 5;
  for (let i = 0; i < n; i++) g.add(rb(w, .05, .3, m, .01, [0, .195, -d / 2 + .2 + i * ((d - .4) / (n - 1))]));
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) g.add(rb(.3, .12, .3, kind === 'wood' ? m : mats().kraftDark, .02, [-w / 2 + .25 + i * (w - .5) / 2, .095, -d / 2 + .2 + j * (d - .4) / 2]));
  for (let i = 0; i < 3; i++) g.add(rb(w, .04, .22, m, .01, [0, .02, -d / 2 + .15 + i * (d - .3) / 2]));
  return g;
}

function strapLoop(x, y0, h, depth, mat) {
  const g = new THREE.Group();
  g.add(rb(.09, .025, depth + .04, mat, .005, [x, y0 + h, 0]));
  g.add(rb(.09, h, .025, mat, .005, [x, y0 + h / 2, depth / 2 + .02]));
  g.add(rb(.09, h, .025, mat, .005, [x, y0 + h / 2, -depth / 2 - .02]));
  return g;
}

function openBox(w, h, d, t, mat, y0 = 0) {
  const g = new THREE.Group();
  g.add(rb(w, t, d, mat, .01, [0, y0 + t / 2, 0]));
  g.add(rb(w, h, t, mat, .01, [0, y0 + h / 2, d / 2 - t / 2]));
  g.add(rb(w, h, t, mat, .01, [0, y0 + h / 2, -d / 2 + t / 2]));
  g.add(rb(t, h, d - 2 * t, mat, .01, [w / 2 - t / 2, y0 + h / 2, 0]));
  g.add(rb(t, h, d - 2 * t, mat, .01, [-w / 2 + t / 2, y0 + h / 2, 0]));
  return g;
}
function lidBox(w, h, d, t, mat, y0 = 0) {
  const g = new THREE.Group();
  g.add(rb(w, t, d, mat, .01, [0, y0 + h - t / 2, 0]));
  [[0, 1], [0, -1]].forEach(([, s]) => g.add(rb(w, h - t, t, mat, .01, [0, y0 + (h - t) / 2, s * (d / 2 - t / 2)])));
  [1, -1].forEach(s => g.add(rb(t, h - t, d - 2 * t, mat, .01, [s * (w / 2 - t / 2), y0 + (h - t) / 2, 0])));
  return g;
}

/* ─────────────── package builders ─────────────── */
export const BUILDERS = {
  battery() {
    const m = mats();
    const pal = pallet('paper');
    const tray = openBox(2.9, .95, 2.3, .06, m.kraft, .24);
    const foam = new THREE.Group();
    foam.add(rb(2.7, .22, 2.1, m.foam, .03, [0, .5, 0]));
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => foam.add(rb(.38, .7, .38, m.foam, .04, [a * 1.2, .82, b * .9])));
    const bat = new THREE.Group();
    bat.add(rb(2.0, .68, 1.5, m.dark, .06, [0, .96, 0]));
    bat.add(rb(2.02, .12, 1.52, m.lime, .03, [0, 1.15, 0]));
    const lab = new THREE.Mesh(new THREE.PlaneGeometry(.9, .45), m.hazard); lab.position.set(0, .96, .76); bat.add(lab);
    [-.6, .6].forEach(x => bat.add(cyl(.07, .07, .14, m.metal, [x, 1.36, 0])));
    const lid = lidBox(3.0, .55, 2.4, .06, m.brand, 1.24);
    const lidTop = lidBox(3.0, .55, 2.4, .06, m.kraft, 1.24); // kraft fallback not added
    const straps = new THREE.Group();
    [-.8, .8].forEach(x => straps.add(strapLoop(x, .24, 1.62, 2.44, m.strap)));
    return pack([
      part('ESP paper pallet', pal, [0, -.5, 0]),
      part('Corrugated tray', tray, [0, .15, 0]),
      part('Foam cradle', foam, [0, 1.0, 0]),
      part('Battery pack', bat, [0, 1.9, 0]),
      part('Telescopic lid', lid, [0, 2.9, 0]),
      part('PET strapping', straps, [0, 3.7, 0]),
    ], { cam: [5.2, 3.6, 6.2], target: [0, 1.2, 0] });
  },

  heavy() {
    const m = mats();
    const pal = pallet('paper', 3.2, 2.2);
    const engine = new THREE.Group();
    engine.add(rb(1.7, .8, .9, m.steel, .08, [0, .85, 0]));
    for (let i = 0; i < 4; i++) engine.add(rb(.32, .32, .6, m.metal, .05, [-.6 + i * .4, 1.4, 0]));
    engine.add(cyl(.34, .34, .18, m.dark, [1.0, .85, 0]).rotateZ(Math.PI / 2));
    const pipe = cyl(.07, .07, 1.6, m.metal, [0, 1.15, .5]); pipe.rotation.z = Math.PI / 2; engine.add(pipe);
    engine.position.y = 0;
    const walls = new THREE.Group();
    const t = .1, W = 3.1, D = 2.1, H = 1.7;
    walls.add(rb(W, H, t, m.kraft, .02, [0, .26 + H / 2, D / 2]));
    walls.add(rb(W, H, t, m.kraft, .02, [0, .26 + H / 2, -D / 2]));
    walls.add(rb(t, H, D - .2, m.brand, .02, [W / 2, .26 + H / 2, 0]));
    walls.add(rb(t, H, D - .2, m.kraft, .02, [-W / 2, .26 + H / 2, 0]));
    const frame = new THREE.Group();
    frame.add(rb(W + .2, .12, .2, m.kraftDark, .02, [0, .26 + H + .06, D / 2]));
    frame.add(rb(W + .2, .12, .2, m.kraftDark, .02, [0, .26 + H + .06, -D / 2]));
    frame.add(rb(.2, .12, D, m.kraftDark, .02, [W / 2, .26 + H + .06, 0]));
    frame.add(rb(.2, .12, D, m.kraftDark, .02, [-W / 2, .26 + H + .06, 0]));
    const cover = rb(W + .3, .1, D + .3, m.kraft, .03, [0, .26 + H + .18, 0]);
    const bands = new THREE.Group();
    [-1, 0, 1].forEach(i => bands.add(strapLoop(i * .95, .22, H + .3, D + .3, m.steel)));
    return pack([
      part('Heavy-duty base', pal, [0, -.4, 0]),
      part('Engine assembly', engine, [0, 1.7, 0]),
      part('AAA wall panels', walls, [0, .0, 0]),
      part('Top frame', frame, [0, 2.4, 0]),
      part('Cover', cover, [0, 3.2, 0]),
      part('Steel banding', bands, [0, 3.9, 0]),
    ], { cam: [5.8, 3.8, 6.5], target: [0, 1.2, 0], wallSpread: true });
  },

  returnable() {
    const m = mats();
    const base = rb(3.0, .22, 2.4, m.deepGreen, .04, [0, .11, 0]);
    const walls = new THREE.Group();
    const H = 1.2, t = .08;
    walls.add(rb(3.0, H, t, m.green, .03, [0, .22 + H / 2, 1.16]));
    walls.add(rb(3.0, H, t, m.green, .03, [0, .22 + H / 2, -1.16]));
    walls.add(rb(t, H, 2.4, m.green, .03, [1.46, .22 + H / 2, 0]));
    walls.add(rb(t, H, 2.4, m.green, .03, [-1.46, .22 + H / 2, 0]));
    const div = new THREE.Group();
    [-.5, .5].forEach(x => div.add(rb(.05, .9, 2.2, m.white, .01, [x, .67, 0])));
    [0].forEach(z => div.add(rb(2.9, .9, .05, m.white, .01, [0, .67, z])));
    const items = new THREE.Group();
    const spots = [[-1, -.6], [0, -.6], [1, -.6], [-1, .6], [0, .6], [1, .6]];
    spots.forEach(([a, b]) => {
      const s = cyl(.2, .2, 1.0, m.metal, [a * 1.0 + .0, .75, b], 24);
      const ring = cyl(.28, .28, .1, m.steel, [a * 1.0, 1.15, b], 24);
      items.add(s, ring);
    });
    const lid = rb(3.1, .1, 2.5, m.green, .04, [0, 1.46, 0]);
    const loop = new THREE.Group();
    const torus = new THREE.Mesh(new THREE.TorusGeometry(.75, .055, 14, 60, Math.PI * 1.6), m.lime);
    torus.rotation.x = Math.PI / 2; torus.castShadow = true;
    const tip = new THREE.Mesh(new THREE.ConeGeometry(.16, .34, 16), m.lime);
    tip.position.set(.75 * Math.cos(Math.PI * 1.6), 0, .75 * Math.sin(Math.PI * 1.6)); tip.rotation.z = -Math.PI * .1; tip.rotation.x = Math.PI / 2;
    loop.add(torus, tip); loop.position.y = 2.3;
    const grp = pack([
      part('Base platform', base, [0, -.4, 0]),
      part('Folding walls', walls, [0, .3, 0]),
      part('Dividers', div, [0, .9, 0]),
      part('Part cradles', items, [0, 1.5, 0]),
      part('Lid', lid, [0, 2.2, 0]),
      part('Return loop', loop, [0, 1.1, 0]),
    ], { cam: [5, 3.8, 6], target: [0, 1.1, 0] });
    grp.userData.tick = (dt) => { loop.rotation.y += dt * 1.4; };
    return grp;
  },

  design() {
    const m = mats();
    const lineMat = (c, o = 1) => new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: o });
    const edges = (geo, c, o) => { const l = new THREE.LineSegments(new THREE.EdgesGeometry(geo), lineMat(c, o)); return l; };
    const grid = new THREE.GridHelper(6, 24, 0x1d9578, 0xb9cdb2); grid.position.y = 0.01; grid.material.transparent = true; grid.material.opacity = .55;
    const gearGroup = new THREE.Group();
    gearGroup.add(rb(1.8, 1.0, 1.2, m.steel, .1, [0, .65, 0]));
    gearGroup.add(cyl(.45, .45, .5, m.metal, [0, .65, .85], 32).rotateX(Math.PI / 2));
    gearGroup.add(cyl(.28, .28, .6, m.dark, [-1.0, .65, 0], 24).rotateZ(Math.PI / 2));
    const shell = new THREE.Group();
    const sg = new THREE.BoxGeometry(3.0, 1.9, 2.2);
    const sm = edges(sg, '#105014', 1); sm.position.y = 1.0;
    const skin = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ color: '#a4bb12', transparent: true, opacity: .09, depthWrite: false })); skin.position.y = 1.0;
    shell.add(sm, skin);
    const dims = new THREE.Group();
    const dimLine = (a, b, text) => {
      const pts = [new THREE.Vector3(...a), new THREE.Vector3(...b)];
      dims.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), lineMat('#c8e030')));
      [a, b].forEach(p => { const tk = new THREE.Mesh(new THREE.SphereGeometry(.05, 12, 12), m.lime); tk.position.set(...p); dims.add(tk); });
      const sp = labelSprite(text); sp.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .18, (a[2] + b[2]) / 2); dims.add(sp);
    };
    dimLine([-1.5, 0, 1.35], [1.5, 0, 1.35], '1200 mm');
    dimLine([1.7, 0, 1.1], [1.7, 1.9, 1.1], '780 mm');
    dimLine([1.7, 0, -1.1], [1.7, 0, 1.1], '900 mm');
    const path = new THREE.Group();
    const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(-2, 3, 0), new THREE.Vector3(-.6, 2.2, .4), new THREE.Vector3(0, 1.2, 0)]);
    const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 30, .035, 8), m.lime); path.add(tube);
    const target = new THREE.Mesh(new THREE.TorusGeometry(.35, .025, 8, 40), m.lime); target.rotation.x = Math.PI / 2; target.position.set(2.1, .05, 0); path.add(target);
    return pack([
      part('Blueprint grid', grid, [0, -.2, 0]),
      part('Product model', gearGroup, [0, .5, 0]),
      part('Packaging envelope', shell, [0, 1.6, 0]),
      part('Dimension lines', dims, [0, .9, .6]),
      part('Load path', path, [0, 1.4, 0]),
      part('Validation target', (() => { const g = new THREE.Group(); const r = new THREE.Mesh(new THREE.RingGeometry(.5, .56, 48), new THREE.MeshBasicMaterial({ color: '#1d9578', side: THREE.DoubleSide })); r.rotation.x = -Math.PI / 2; r.position.set(0, .03, 0); g.add(r); const r2 = r.clone(); r2.scale.setScalar(1.8); g.add(r2); return g; })(), [0, 2.2, 0]),
    ], { cam: [5.5, 3.5, 6.2], target: [0, 1, 0], noShadow: true });
  },

  expendable() {
    const m = mats();
    const pal = pallet('paper', 2.6, 2.2);
    const carton = rb(2.4, 1.6, 2.0, m.kraft, .04, [0, 1.06, 0]);
    const cartonBrand = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 1.0), m.brand); cartonBrand.position.set(0, 1.06, 1.011);
    const cart = new THREE.Group(); cart.add(carton, cartonBrand);
    const prot = new THREE.Group();
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => prot.add(rb(.12, 1.7, .12, m.white, .02, [a * 1.22, 1.06, b * 1.02])));
    const cap = rb(2.55, .14, 2.15, m.kraftDark, .04, [0, 1.95, 0]);
    const wrap = new THREE.Mesh(new RoundedBoxGeometry(2.7, 2.1, 2.3, 2, .08), m.wrap); wrap.position.y = 1.1;
    const label = new THREE.Mesh(new THREE.PlaneGeometry(.55, .38), new THREE.MeshStandardMaterial({ color: '#fff' })); label.position.set(.8, .6, 1.02);
    return pack([
      part('ESP paper pallet', pal, [0, -.5, 0]),
      part('Edge protectors', prot, [0, .0, 0]),
      part('Product carton', cart, [0, .9, 0]),
      part('Top cap', cap, [0, 1.8, 0]),
      part('Stretch wrap', wrap, [0, 2.4, 0]),
      part('Label', label, [0, 1.3, .8]),
    ], { cam: [5, 3.2, 5.8], target: [0, 1.1, 0] });
  },

  ckd() {
    const m = mats();
    const pal = pallet('paper', 4.2, 2.1);
    const body = new THREE.Group();
    body.add(rb(3.4, .55, 1.5, m.car, .22, [0, .85, 0]));
    body.add(rb(1.8, .22, 1.3, m.car, .1, [.1, 1.2, 0]));
    const roof = new THREE.Group();
    roof.add(rb(1.7, .5, 1.3, m.car, .2, [-.1, 1.5, 0]));
    const win = rb(1.5, .3, 1.34, m.glass, .1, [-.1, 1.52, 0]); roof.add(win);
    const wheels = new THREE.Group();
    [[-1.1, .5], [1.1, .5], [-1.1, -.5], [1.1, -.5]].forEach(([x, z]) => {
      const w = cyl(.36, .36, .3, m.tyre, [x, .62, z * 1.62 / 1.0 * .55], 30); w.rotation.x = Math.PI / 2; wheels.add(w);
      const hub = cyl(.2, .2, .32, m.metal, [x, .62, z * 1.62 * .55], 20); hub.rotation.x = Math.PI / 2; wheels.add(hub);
    });
    const cage = new THREE.Group();
    const H = 1.9, W = 4.2, D = 2.0;
    [[1, 1], [-1, 1], [1, -1], [-1, -1]].forEach(([a, b]) => cage.add(rb(.14, H, .14, m.kraftDark, .02, [a * (W / 2 - .07), .22 + H / 2, b * (D / 2 - .07)])));
    [1, -1].forEach(b => cage.add(rb(W, .14, .14, m.kraftDark, .02, [0, .22 + H, b * (D / 2 - .07)])));
    [1, -1].forEach(a => cage.add(rb(.14, .14, D, m.kraftDark, .02, [a * (W / 2 - .07), .22 + H, 0])));
    cage.add(rb(W, .5, .08, m.brand, .02, [0, .55, D / 2]));
    cage.add(rb(W, .5, .08, m.kraft, .02, [0, .55, -D / 2]));
    const bands = new THREE.Group();
    [-1.3, 0, 1.3].forEach(i => bands.add(strapLoop(i, .2, H + .1, D + .1, m.strap)));
    return pack([
      part('Base pallet', pal, [0, -.5, 0]),
      part('Wheel set', wheels, [0, -.1, 0]),
      part('Vehicle body', body, [0, .9, 0]),
      part('Roof module', roof, [0, 2.1, 0]),
      part('Corrugated cage', cage, [0, 0, 0]),
      part('Strapping', bands, [0, 3.4, 0]),
    ], { cam: [6.8, 3.6, 6.2], target: [0, 1.1, 0], cageSpread: true });
  },

  onsite() {
    const m = mats();
    const shell = new THREE.Group();
    const L = 4.4, W = 1.7, H = 1.8;
    shell.add(rb(L, .1, W, m.container, .02, [0, .05, 0]));
    shell.add(rb(L, .1, W, m.container, .02, [0, H, 0]));
    shell.add(rb(L, H, .1, m.container, .02, [0, H / 2, -W / 2]));
    shell.add(rb(L, H, .1, m.container, .02, [0, H / 2, W / 2]));
    shell.add(rb(.1, H, W, m.container, .02, [-L / 2, H / 2, 0]));
    shell.position.set(-.6, 0, -.6);
    const doors = new THREE.Group();
    const d1 = rb(.08, H, W / 2, m.container, .02, [0, H / 2, W / 4]); d1.rotation.y = 0;
    const d2 = rb(.08, H, W / 2, m.container, .02, [0, H / 2, -W / 4]);
    doors.add(d1, d2); doors.position.set(-.6 + L / 2, 0, -.6);
    const loaded = new THREE.Group();
    for (let i = 0; i < 3; i++) {
      const p = pallet('paper', 1.3, 1.5); p.scale.setScalar(.8); p.position.set(-2 + i * 1.15, 0, -.6); loaded.add(p);
      loaded.add(rb(1.0, .9, 1.1, m.brand, .03, [-2 + i * 1.15, .78, -.6]));
    }
    const station = new THREE.Group();
    station.add(rb(1.8, .1, .8, m.metal, .03, [1.6, .8, 1.6]));
    [[-.8, -.3], [.8, -.3], [-.8, .3], [.8, .3]].forEach(([a, b]) => station.add(rb(.08, .8, .08, m.steel, .01, [1.6 + a, .4, 1.6 + b])));
    station.add(rb(.5, .3, .4, m.kraft, .02, [1.3, 1.0, 1.6]));
    const cartons = new THREE.Group();
    for (let i = 0; i < 6; i++) cartons.add(rb(.6, .45, .5, m.brand, .02, [2.6 - (i % 3) * .66, .27 + Math.floor(i / 3) * .46, -1.4]));
    const jack = new THREE.Group();
    jack.add(rb(.4, .06, 1.3, m.lime, .02, [0, .09, 0]));
    jack.add(rb(.1, 1.0, .1, m.lime, .02, [0, .55, -.6]));
    jack.add(rb(.35, .06, .06, m.dark, .01, [0, 1.05, -.6]));
    jack.position.set(-2.6, 0, 1.5);
    return pack([
      part('Shipping container', shell, [-.8, 0, -.3]),
      part('Container doors', doors, [1.2, 0, .6]),
      part('Loaded pallets', loaded, [0, 1.2, 0]),
      part('Packing station', station, [0, 0, 1.0]),
      part('Finished cartons', cartons, [1.0, 1.4, 0]),
      part('Pallet jack', jack, [-1.0, 0, .8]),
    ], { cam: [6.2, 4.2, 7], target: [0, .9, 0] });
  },
};

/* text sprite */
export function labelSprite(text, { color = '#105014', bg = 'rgba(255,255,255,.92)', size = .7 } = {}) {
  const c = document.createElement('canvas'); c.width = 256; c.height = 80;
  const g = c.getContext('2d');
  g.fillStyle = bg; g.beginPath(); g.roundRect(4, 8, 248, 64, 14); g.fill();
  g.fillStyle = color; g.font = '700 32px Inter, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 128, 42);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, depthTest: false, transparent: true }));
  s.scale.set(size * 3.2, size, 1); s.renderOrder = 10; return s;
}

/* ─────────────── stage ─────────────── */
const supportsWebGL = (() => { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; } })();
export { supportsWebGL };

export function createStage(container, opts = {}) {
  const o = Object.assign({ fov: 32, cam: [5, 3.5, 6], target: [0, 1, 0], controls: true, autoRotate: .8, shadow: true, env: true, floor: true, zoom: false, alpha: true, exposure: 1.05 }, opts);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: o.alpha, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = o.exposure;
  renderer.shadowMap.enabled = o.shadow; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.domElement.style.cssText = 'width:100%;height:100%;display:block;touch-action:pan-y;';
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  if (o.env) {
    const pm = new THREE.PMREMGenerator(renderer);
    scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
    scene.environmentIntensity = .75;
  }
  const camera = new THREE.PerspectiveCamera(o.fov, 1, .1, 200);
  camera.position.set(...o.cam);

  const hemi = new THREE.HemisphereLight('#ffffff', '#b9c9a8', .55); scene.add(hemi);
  const sun = new THREE.DirectionalLight('#fff6e8', 2.2);
  sun.position.set(5, 9, 6); sun.castShadow = o.shadow;
  sun.shadow.mapSize.set(2048, 2048); sun.shadow.camera.near = 1; sun.shadow.camera.far = 30;
  Object.assign(sun.shadow.camera, { left: -7, right: 7, top: 7, bottom: -7 }); sun.shadow.bias = -.0004; sun.shadow.radius = 5;
  scene.add(sun);
  const rim = new THREE.DirectionalLight('#9fd8ff', .9); rim.position.set(-6, 4, -5); scene.add(rim);

  if (o.floor) {
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.ShadowMaterial({ opacity: .22 }));
    fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; scene.add(fl);
    const disc = new THREE.Mesh(new THREE.RingGeometry(3.6, 3.66, 96), new THREE.MeshBasicMaterial({ color: '#a4bb12', transparent: true, opacity: .55, side: THREE.DoubleSide }));
    disc.rotation.x = -Math.PI / 2; disc.position.y = .005; scene.add(disc);
    const disc2 = new THREE.Mesh(new THREE.RingGeometry(4.3, 4.32, 96), new THREE.MeshBasicMaterial({ color: '#1d9578', transparent: true, opacity: .3, side: THREE.DoubleSide }));
    disc2.rotation.x = -Math.PI / 2; disc2.position.y = .004; scene.add(disc2);
    scene.userData.rings = [disc, disc2];
  }

  let controls = null;
  const target = new THREE.Vector3(...o.target);
  if (o.controls) {
    controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true; controls.dampingFactor = .06;
    controls.enableZoom = o.zoom; controls.enablePan = false;
    controls.minPolarAngle = .35; controls.maxPolarAngle = Math.PI / 2 - .04;
    controls.autoRotate = !!o.autoRotate; controls.autoRotateSpeed = o.autoRotate || 0;
    controls.target.copy(target);
    let idle;
    controls.addEventListener('start', () => { controls.autoRotate = false; clearTimeout(idle); });
    controls.addEventListener('end', () => { idle = setTimeout(() => { controls.autoRotate = !!o.autoRotate; }, 2500); });
  } else camera.lookAt(target);

  const frameFns = new Set();
  let visible = true, raf = 0, last = performance.now(), disposed = false;
  const clock = { t: 0 };
  function size() {
    const w = container.clientWidth || 1, h = container.clientHeight || 1;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  const ro = new ResizeObserver(size); ro.observe(container); size();
  const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { rootMargin: '120px' }); io.observe(container);

  function loop(now) {
    if (disposed) return;
    raf = requestAnimationFrame(loop);
    const dt = Math.min((now - last) / 1000, .05); last = now;
    if (!visible || document.hidden) return;
    clock.t += dt;
    if (controls) controls.update();
    frameFns.forEach(fn => fn(dt, clock.t));
    renderer.render(scene, camera);
  }
  raf = requestAnimationFrame(loop);

  return {
    THREE, renderer, scene, camera, controls, target, container,
    onFrame(fn) { frameFns.add(fn); return () => frameFns.delete(fn); },
    renderOnce() { renderer.render(scene, camera); },
    dispose() { disposed = true; cancelAnimationFrame(raf); ro.disconnect(); io.disconnect(); renderer.dispose(); renderer.domElement.remove(); },
  };
}

/* mount a package on a stage and wire explode / tick / hover tooltips */
export function mountPackage(stage, key, { tooltip } = {}) {
  const group = BUILDERS[key]();
  stage.scene.add(group);
  const u = group.userData;
  if (u.cam) { stage.camera.position.set(...u.cam); }
  if (u.target) { stage.target.set(...u.target); if (stage.controls) stage.controls.target.copy(u.target ? new THREE.Vector3(...u.target) : stage.target); }
  if (u.noShadow) stage.renderer.shadowMap.enabled = true;
  let explode = 0;
  const api = {
    group,
    get explode() { return explode; },
    set(t) { explode = t; setExplode(group, t); if (u.wallSpread) spreadWalls(group, t); if (u.cageSpread) spreadCage(group, t); },
    remove() { stage.scene.remove(group); },
  };
  if (u.tick) stage.onFrame(dt => u.tick(dt));
  if (tooltip) enableHover(stage, group, tooltip);
  return api;
}

function spreadWalls(group, t) {
  const w = group.userData.parts.find(p => p.userData.label === 'AAA wall panels');
  if (!w) return;
  const [a, b, c, d] = w.children;
  a.position.z = a.userData.z0 ??= a.position.z; b.position.z = b.userData.z0 ??= b.position.z;
  c.position.x = c.userData.x0 ??= c.position.x; d.position.x = d.userData.x0 ??= d.position.x;
  a.position.z = a.userData.z0 + t * .9; b.position.z = b.userData.z0 - t * .9;
  c.position.x = c.userData.x0 + t * 1.0; d.position.x = d.userData.x0 - t * 1.0;
}
function spreadCage(group, t) {
  const w = group.userData.parts.find(p => p.userData.label === 'Corrugated cage');
  if (!w) return;
  w.scale.setScalar(1 + t * .18);
  w.position.y = w.userData.base.y - t * .08;
}

export function enableHover(stage, group, tipEl) {
  const ray = new THREE.Raycaster(), mouse = new THREE.Vector2();
  const el = stage.renderer.domElement;
  el.addEventListener('pointermove', e => {
    const r = el.getBoundingClientRect();
    mouse.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(mouse, stage.camera);
    const hit = ray.intersectObjects(group.userData.parts, true)[0];
    if (!hit) { tipEl.classList.remove('on'); el.style.cursor = 'grab'; return; }
    let o = hit.object; while (o && !o.userData.label) o = o.parent;
    if (o) {
      tipEl.textContent = o.userData.label;
      tipEl.style.left = (e.clientX - r.left) + 'px'; tipEl.style.top = (e.clientY - r.top) + 'px';
      tipEl.classList.add('on'); el.style.cursor = 'pointer';
    }
  });
  el.addEventListener('pointerleave', () => tipEl.classList.remove('on'));
}

/* one-shot thumbnails so cards don't each need a live WebGL context */
export function snapshotAll(keys, w = 640, h = 480) {
  const out = {};
  const holder = document.createElement('div'); holder.style.cssText = `position:fixed;left:-9999px;width:${w}px;height:${h}px`;
  document.body.appendChild(holder);
  const st = createStage(holder, { controls: false, autoRotate: 0, floor: true });
  st.renderer.setPixelRatio(1); st.renderer.setSize(w, h, false);
  keys.forEach(k => {
    const api = mountPackage(st, k); api.set(.0);
    const u = api.group.userData;
    st.camera.position.set(u.cam[0] * .98, u.cam[1] * .95, u.cam[2] * .98); st.camera.lookAt(...u.target);
    st.camera.aspect = w / h; st.camera.updateProjectionMatrix();
    st.renderer.render(st.scene, st.camera);
    out[k] = st.renderer.domElement.toDataURL('image/png');
    api.remove();
  });
  st.dispose(); holder.remove();
  return out;
}

/* ─────────────── hero particle field ─────────────── */
export function heroField(container, { count = 70, palette = ['#a4bb12', '#1d9578', '#3aa0e6', '#c3d174', '#0d753d'] } = {}) {
  const st = createStage(container, { controls: false, floor: false, shadow: false, env: true, fov: 45, cam: [0, 0, 9], target: [0, 0, 0], exposure: 1.1 });
  const geos = [new RoundedBoxGeometry(.6, .45, .5, 2, .06), new THREE.IcosahedronGeometry(.34, 0), new THREE.TorusGeometry(.3, .08, 10, 28), new THREE.CylinderGeometry(.22, .22, .5, 6)];
  const items = [];
  for (let i = 0; i < count; i++) {
    const mat = new THREE.MeshStandardMaterial({ color: palette[i % palette.length], roughness: .35, metalness: .15, transparent: true, opacity: .92 });
    const m = new THREE.Mesh(geos[i % geos.length], mat);
    m.position.set((Math.random() - .5) * 20, (Math.random() - .5) * 9, -Math.random() * 9 + 1);
    m.rotation.set(Math.random() * 6, Math.random() * 6, 0);
    const s = .5 + Math.random() * 1.1; m.scale.setScalar(s);
    m.userData = { v: new THREE.Vector3((Math.random() - .5) * .12, (Math.random() - .5) * .12, 0), r: (Math.random() - .5) * .8, bob: Math.random() * 6 };
    st.scene.add(m); items.push(m);
  }
  const mouse = { x: 0, y: 0 };
  window.addEventListener('pointermove', e => { mouse.x = (e.clientX / innerWidth - .5); mouse.y = (e.clientY / innerHeight - .5); }, { passive: true });
  st.onFrame((dt, t) => {
    items.forEach(m => {
      m.rotation.x += m.userData.r * dt; m.rotation.y += m.userData.r * .7 * dt;
      m.position.y += Math.sin(t * .6 + m.userData.bob) * .0035;
    });
    st.camera.position.x += (mouse.x * 2.2 - st.camera.position.x) * .04;
    st.camera.position.y += (-mouse.y * 1.4 - st.camera.position.y) * .04;
    st.camera.lookAt(0, 0, 0);
  });
  return st;
}

/* ─────────────── AAA 7-layer board ─────────────── */
export function buildBoard() {
  const m = mats();
  const liner = new THREE.MeshStandardMaterial({ map: kraftTex(), roughness: .9 });
  const flute = new THREE.MeshStandardMaterial({ color: '#b5875a', roughness: .9, side: THREE.DoubleSide });
  const W = 3.6, D = 2.4;
  const parts = [];
  const mkFlute = () => {
    const s = new THREE.Shape(); const n = 40, amp = .09, wl = W / 12;
    const top = [], bot = [];
    for (let i = 0; i <= n * 3; i++) { const x = -W / 2 + (i / (n * 3)) * W; const y = Math.sin((x / wl) * Math.PI * 2) * amp; top.push([x, y + .014]); bot.push([x, y - .014]); }
    s.moveTo(top[0][0], top[0][1]); top.forEach(p => s.lineTo(p[0], p[1])); bot.reverse().forEach(p => s.lineTo(p[0], p[1])); s.closePath();
    const geo = new THREE.ExtrudeGeometry(s, { depth: D, bevelEnabled: false, curveSegments: 4 });
    geo.translate(0, 0, -D / 2);
    const mesh = new THREE.Mesh(geo, flute); mesh.castShadow = mesh.receiveShadow = true; return mesh;
  };
  for (let i = 0; i < 7; i++) {
    const isLiner = i % 2 === 0;
    const o = isLiner ? rb(W, .035, D, liner, .008) : mkFlute();
    o.position.y = i * .16;
    parts.push(part(isLiner ? `Liner ${Math.floor(i / 2) + 1}` : `Flute ${Math.ceil(i / 2)}`, o, [0, (i - 3) * .55, 0]));
  }
  return pack(parts, { cam: [4.6, 3.1, 5.4], target: [0, .5, 0] });
}

/* ─────────────── forest ─────────────── */
export function buildForest(stage, max = 360) {
  const T = stage.THREE;
  const trunkG = new T.CylinderGeometry(.05, .08, .5, 6); trunkG.translate(0, .25, 0);
  const crownG = new T.ConeGeometry(.3, .8, 8); crownG.translate(0, .85, 0);
  const crown2G = new T.ConeGeometry(.22, .6, 8); crown2G.translate(0, 1.2, 0);
  const trunk = new T.InstancedMesh(trunkG, new T.MeshStandardMaterial({ color: '#6b4a2b', roughness: .9 }), max);
  const crown = new T.InstancedMesh(crownG, new T.MeshStandardMaterial({ color: '#1f7a2e', roughness: .7 }), max);
  const crown2 = new T.InstancedMesh(crown2G, new T.MeshStandardMaterial({ color: '#4f9a22', roughness: .7 }), max);
  [trunk, crown, crown2].forEach(i => { i.castShadow = true; i.receiveShadow = true; stage.scene.add(i); });
  const island = new T.Mesh(new T.CylinderGeometry(6.4, 6.8, .5, 64), new T.MeshStandardMaterial({ color: '#7aa642', roughness: 1 }));
  island.position.y = -.25; island.receiveShadow = true; stage.scene.add(island);
  const soil = new T.Mesh(new T.CylinderGeometry(6.8, 4.2, 1.2, 64), new T.MeshStandardMaterial({ color: '#5a4630', roughness: 1 }));
  soil.position.y = -1.1; stage.scene.add(soil);
  const pos = [];
  const golden = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < max; i++) { const r = 6.0 * Math.sqrt((i + .5) / max), a = i * golden; pos.push([Math.cos(a) * r + (Math.random() - .5) * .25, Math.sin(a) * r + (Math.random() - .5) * .25, .7 + Math.random() * .6]); }
  const dummy = new T.Object3D();
  const state = { shown: 0, target: 0 };
  function apply() {
    for (let i = 0; i < max; i++) {
      const p = pos[i]; const k = Math.min(1, Math.max(0, state.shown - i));
      const s = k * k * (3 - 2 * k) * p[2];
      dummy.position.set(p[0], 0, p[1]); dummy.scale.setScalar(Math.max(s, 1e-4)); dummy.rotation.y = i;
      dummy.updateMatrix(); trunk.setMatrixAt(i, dummy.matrix); crown.setMatrixAt(i, dummy.matrix); crown2.setMatrixAt(i, dummy.matrix);
    }
    trunk.instanceMatrix.needsUpdate = crown.instanceMatrix.needsUpdate = crown2.instanceMatrix.needsUpdate = true;
  }
  apply();
  stage.onFrame(dt => { if (Math.abs(state.target - state.shown) > .01) { state.shown += (state.target - state.shown) * Math.min(1, dt * 3.2); apply(); } });
  return { setTrees(n) { state.target = Math.min(max, n); }, max };
}

/* ─────────────── globe with export routes ─────────────── */
export function buildGlobe(stage) {
  const T = stage.THREE;
  const R = 2.2, g = new T.Group(); stage.scene.add(g);
  const core = new T.Mesh(new T.SphereGeometry(R * .985, 64, 64), new T.MeshStandardMaterial({ color: '#0b3a2d', roughness: .6, metalness: .2 }));
  g.add(core);
  const N = 2600, pts = new Float32Array(N * 3), gold = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < N; i++) { const y = 1 - (i / (N - 1)) * 2, r = Math.sqrt(1 - y * y), a = i * gold; pts.set([Math.cos(a) * r * R, y * R, Math.sin(a) * r * R], i * 3); }
  const pg = new T.BufferGeometry(); pg.setAttribute('position', new T.BufferAttribute(pts, 3));
  g.add(new T.Points(pg, new T.PointsMaterial({ color: '#8ccbb8', size: .03, transparent: true, opacity: .8 })));
  const ll = (lat, lon, r = R) => { const phi = (90 - lat) * Math.PI / 180, th = (lon + 180) * Math.PI / 180; return new T.Vector3(-r * Math.sin(phi) * Math.cos(th), r * Math.cos(phi), r * Math.sin(phi) * Math.sin(th)); };
  const pune = ll(18.76, 73.78);
  const dests = [[51.9, 4.5], [1.3, 103.8], [25.2, 55.3], [34, -118], [-26.2, 28], [-33.8, 151.2], [35.6, 139.7], [-23.5, -46.6]];
  const pm = new T.Mesh(new T.SphereGeometry(.07, 16, 16), new T.MeshBasicMaterial({ color: '#c8e030' })); pm.position.copy(pune); g.add(pm);
  const halo = new T.Mesh(new T.RingGeometry(.1, .13, 32), new T.MeshBasicMaterial({ color: '#c8e030', side: T.DoubleSide, transparent: true })); halo.position.copy(pune); halo.lookAt(pune.clone().multiplyScalar(2)); g.add(halo);
  const arcs = dests.map(([la, lo]) => {
    const e = ll(la, lo), mid = pune.clone().add(e).multiplyScalar(.5).normalize().multiplyScalar(R * (1.35 + pune.distanceTo(e) * .06));
    const curve = new T.QuadraticBezierCurve3(pune, mid, e);
    const geo = new T.BufferGeometry().setFromPoints(curve.getPoints(80));
    const line = new T.Line(geo, new T.LineBasicMaterial({ color: '#c8e030', transparent: true, opacity: .9 })); geo.setDrawRange(0, 0); g.add(line);
    const dot = new T.Mesh(new T.SphereGeometry(.045, 10, 10), new T.MeshBasicMaterial({ color: '#91cff7' })); dot.position.copy(e); g.add(dot);
    return { geo, n: 81, t: Math.random() * 3 };
  });
  stage.onFrame((dt, t) => {
    g.rotation.y += dt * .08;
    arcs.forEach(a => { a.t += dt * .45; const p = a.t % 4; a.geo.setDrawRange(0, Math.floor(Math.min(1, p / 1.6) * a.n)); });
    const s = 1 + ((t * .8) % 1) * 1.8; halo.scale.setScalar(s); halo.material.opacity = 1 - ((t * .8) % 1);
  });
  return g;
}

/* ─────────────── container fill (technology) ─────────────── */
export function buildContainerFill(stage) {
  const T = stage.THREE, m = mats();
  const L = 6, W = 2.4, H = 2.5;
  const g = new T.Group(); stage.scene.add(g);
  const frame = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(L, H, W)), new T.LineBasicMaterial({ color: '#105014' }));
  frame.position.y = H / 2; g.add(frame);
  const floor = new T.Mesh(new T.BoxGeometry(L, .06, W), new T.MeshStandardMaterial({ color: '#1a6b4a', roughness: .6 })); floor.position.y = .03; floor.receiveShadow = true; g.add(floor);
  const boxes = [];
  const bw = 1.0, bh = .8, bd = 1.1;
  for (let x = 0; x < 6; x++) for (let z = 0; z < 2; z++) for (let y = 0; y < 3; y++) {
    const b = rb(bw - .04, bh - .04, bd - .04, y % 2 ? m.kraft : m.brand, .03, [-L / 2 + bw / 2 + x * bw + .02, .06 + bh / 2 + y * bh, -W / 2 + bd / 2 + z * (W / 2) + .02]);
    b.visible = false; g.add(b); boxes.push(b);
  }
  const state = { shown: 0, target: 0 };
  stage.onFrame(dt => {
    state.shown += (state.target - state.shown) * Math.min(1, dt * 4);
    boxes.forEach((b, i) => { const k = Math.min(1, Math.max(0, state.shown - i)); b.visible = k > .01; b.scale.setScalar(.3 + .7 * k); b.position.y = b.userData.y ??= b.position.y; b.position.y = b.userData.y + (1 - k) * 2.2; });
  });
  return { setFill(frac) { state.target = frac * boxes.length; }, total: boxes.length, group: g };
}

/* ─────────────── pallet comparison (sustainability) ─────────────── */
export function buildPalletCompare(stage) {
  const wood = pallet('wood', 2.2, 1.8), paper = pallet('paper', 2.2, 1.8);
  wood.position.x = -1.5; paper.position.x = 1.5;
  [wood, paper].forEach(p => { p.scale.setScalar(1.0); stage.scene.add(p); });
  const m = mats();
  const loadW = rb(1.8, 1.0, 1.4, m.kraft, .03, [-1.5, .75, 0]); const loadP = rb(1.8, 1.0, 1.4, m.brand, .03, [1.5, .75, 0]);
  stage.scene.add(loadW, loadP);
  const l1 = labelSprite('Wooden pallet', { size: .55 }); l1.position.set(-1.5, 2.0, 0); const l2 = labelSprite('ESP paper pallet', { color: '#ffffff', bg: 'rgba(31,122,46,.95)', size: .55 }); l2.position.set(1.5, 2.0, 0);
  stage.scene.add(l1, l2);
  return { wood, paper };
}
