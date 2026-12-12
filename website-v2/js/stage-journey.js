/* Home, "Every stage of the journey".
   Wide screens: three tall photo panels fill the screen; as you scroll, each stage opens wide in turn while the other
   two narrow to slim panels, and its photos wipe from one to the next. Clicking a slim panel goes to that stage.
   Phones: the three stages stay stacked, each with a moving strip of photos. */
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

const PANELS = [                                        // large pictures only; [file, focus point]
  [['stage-design', '50% 50%'], ['stage-battery', '50% 50%'], ['stage-heavy', '50% 50%'], ['stage-ckd', '50% 50%'], ['stage-people', '50% 40%']],   // our 3D models, then the workshop
  [['dun-2', '50% 50%'], ['/figma/about-validation.png', '50% 50%'], ['dun-1', '50% 40%'], ['ind-renewable', '50% 50%'], ['ibc-1', '50% 50%'], ['ind-steel', '50% 60%']],
  [['op-shell', '50% 55%'], ['op-seats', '50% 50%'], ['op-engine', '50% 50%'], ['op-glass', '50% 50%'], ['op-biw', '50% 50%'], ['op-skd', '50% 50%'], ['op-skd-van', '50% 60%']],
];
const STRIPS = [
  ['cad-fea', 'fam-engine', 'cad-frame', 'fam-axle', 'cad-fill', 'fam-body', 'fam-torque', 'rk-open'],
  ['plant-1', 'dun-2', '/figma/about-validation.png', 'pp-stack', 'op-panel-slots', 'plant-3', 'gi-photo', 'dun-3'],
  ['op-engine', 'op-shell', 'op-skd-van', 'op-biw', 'op-glass', 'op-kits', 'op-rack', 'ckd-lashing'],
];
const DRAWING = /^(fam-|cad-fea|rk-open)/;
const src = n => n.startsWith('/') ? '.' + n : `./client/${n}.webp`;
const clamp = gsap.utils.clamp(0, 1), ease = x => x * x * (3 - 2 * x);

const section = document.querySelector('.f-engineering'), grid = section?.querySelector('.f-eng-grid');
if (grid) {
  const cols = [...grid.querySelectorAll('.f-eng-col')], wide = matchMedia('(min-width: 901px)');
  let built = null;
  const layout = () => {
    section.classList.toggle('journey', wide.matches);
    if (wide.matches) built ||= panels(); else strips();
    ScrollTrigger.refresh();
  };
  layout(); wide.addEventListener('change', layout);

  function strips() {
    cols.forEach((col, i) => {
      if (col.querySelector('.eng-strip')) return;
      const s = document.createElement('div'); s.className = 'eng-strip'; s.setAttribute('aria-hidden', 'true');
      s.innerHTML = `<div>${[...STRIPS[i], ...STRIPS[i]].map(n => `<img src="${src(n)}" alt=""${DRAWING.test(n) ? ' class="fit"' : ''}>`).join('')}</div>`;
      col.append(s);
    });
  }

  function panels() {
    const run = document.createElement('div'); run.className = 'jr-run';
    run.innerHTML = `<div class="jr-stage">${cols.map((c, i) => {
      const t = c.querySelector('.f-eng-col-title').innerHTML;
      return `<button type="button" class="jr-panel" aria-label="Go to stage ${i + 1}">${PANELS[i].map(([f, pos]) => `<span class="jr-pic"><img src="${src(f)}" alt="" style="object-position:${pos}"></span>`).join('')}
        <span class="jr-slim"><i>0${i + 1}</i><b>${t}</b></span>
        <span class="jr-open"><i>0${i + 1}</i><b>${t}</b><em>${c.querySelector('.f-eng-col-desc').textContent.trim()}</em></span></button>`;
    }).join('')}</div>`;
    section.append(run);
    const stage = run.firstElementChild, ps = [...stage.children], N = ps.length, SLIM = .17;
    const pics = ps.map(p => [...p.querySelectorAll('.jr-pic')]);
    const paint = p => {
      const x = p * N;
      ps.forEach((el, i) => {
        const a = ease(clamp(i === 0 ? 1 : (x - i + .2) / .4)) * ease(clamp(i === N - 1 ? 1 : (i + 1 - x + .2) / .4));   // opens and closes around the stage boundaries
        el.style.flexGrow = SLIM + (1 - SLIM) * a; el.style.setProperty('--a', a);
        const q = clamp(x - i), n = pics[i].length;
        pics[i].forEach((f, k) => {
          const t = k ? ease(clamp((q * n - k + .22) / .4)) : 1;
          f.style.clipPath = `inset(${(1 - t) * 100}% 0 0 0)`;
          f.firstElementChild.style.transform = `translateX(-50%) scale(${1.12 - .12 * clamp((q * n - k + .22) / 1.3)})`;
        });
      });
    };
    paint(0);
    const st = ScrollTrigger.create({ trigger: run, start: 'top top', end: 'bottom bottom', scrub: .6, onUpdate: s => paint(s.progress) });
    ps.forEach((el, i) => el.addEventListener('click', () => scrollTo({ top: st.start + (st.end - st.start) * (i + .3) / N, behavior: 'smooth' })));
    return run;
  }
}
