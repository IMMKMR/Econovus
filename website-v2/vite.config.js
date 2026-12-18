import { defineConfig } from 'vite'

export default defineConfig({
  base: './',
  plugins: [
    {
      name: 'figma-capture-inject',
      transformIndexHtml(html) {
        return html.replace(
          '</head>',
          `<script src="https://mcp.figma.com/mcp/html-to-design/capture.js" async></script>
<script>
if (location.search.includes('figmaStatic=1')) {
  const s = document.createElement('style');
  s.textContent = \`
    #intro-gateway, #traveling-logo-stage { display: none !important; }
    html, body { overflow: auto !important; height: auto !important; }
    .v2-chapter, .p-story, .s-story, [class*="chapter"], [class*="pin-spacer"], .pin-spacer {
      height: auto !important; min-height: 0 !important; padding-top: 0 !important; padding-bottom: 0 !important;
    }
    .v2-sticky, .p-story-pin, .s-pin {
      position: relative !important; top: auto !important; height: auto !important;
      min-height: 760px !important; padding: 72px 0 !important; overflow: visible !important;
    }
    .p-rv, [data-anim], .v2-figures div, .ab-rv, .reveal, .fade-up {
      opacity: 1 !important; visibility: visible !important; transform: none !important;
      transition: none !important; animation: none !important;
    }
    .v2-plate canvas, .v2-plate img.figma-3d-snap {
      display: block !important; width: 100% !important; aspect-ratio: 16 / 9 !important; object-fit: cover !important;
    }
  \`;
  document.head.appendChild(s);

  const prepStatic = () => {
    // 1. Force all scroll-reveal elements & counters visible
    document.querySelectorAll('.p-rv, [data-anim], .ab-rv, .reveal').forEach(el => {
      el.classList.add('in', 'anim-visible', 'is-visible');
      el.style.opacity = '1';
      el.style.visibility = 'visible';
      el.style.transform = 'none';
    });
    document.querySelectorAll('.v2-figures div').forEach(el => el.classList.add('on'));
    document.querySelectorAll('.v2-steps, .v2-index, .v2-ind-list, #ind-imgs, .p-story-copy').forEach(list => {
      const first = list.querySelector('li, img, .step');
      if (first) first.classList.add('on');
    });
    document.querySelectorAll('[data-count]').forEach(el => {
      const to = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0);
      if (!isNaN(to)) el.textContent = (el.dataset.pre || '') + to.toFixed(dec) + (el.dataset.suf || '');
    });
    // Remove GSAP ScrollTrigger pin-spacers height inflation
    document.querySelectorAll('.pin-spacer').forEach(sp => {
      sp.style.height = 'auto';
      sp.style.padding = '0';
      const child = sp.firstElementChild;
      if (child) { child.style.position = 'relative'; child.style.transform = 'none'; child.style.inset = 'auto'; }
    });
    // 2. Replace every 3D / sequence <canvas> with a crisp static <img>
    const fallbackMap = [
      ['fold', './sequences/battery/f_024.webp'],
      ['board', './sequences/board/f_024.webp'],
      ['pallet', './sequences/pallets/f_024.webp'],
      ['pc-seq', './sequences/pallets/f_024.webp'],
      ['bd-seq', './sequences/board/f_024.webp'],
      ['ct-seq', './sequences/container/f_024.webp'],
      ['container', './sequences/container/f_024.webp'],
      ['sol', './figma/solution-0.png'],
    ];
    document.querySelectorAll('canvas').forEach((cv, idx) => {
      if (cv.dataset.figmaReplaced || cv.id === 'intro-trail-canvas' || cv.id === 'solutions-boxes-canvas') return;
      const rect = cv.getBoundingClientRect();
      if (rect.width < 40 || rect.height < 40) return;
      let src = '';
      try {
        const d = cv.toDataURL('image/png');
        if (d && d.length > 5000) src = d;
      } catch (e) {}
      if (!src) {
        const id = (cv.id + ' ' + (cv.parentElement?.id || '') + ' ' + cv.className).toLowerCase();
        const hit = fallbackMap.find(([k]) => id.includes(k));
        src = hit ? hit[1] : ('./figma/solution-' + (idx % 7) + '.png');
      }
      const img = document.createElement('img');
      img.src = src;
      img.className = (cv.className || '') + ' figma-3d-snap';
      img.style.cssText = cv.style.cssText + ';width:100%;height:100%;object-fit:contain;display:block;';
      cv.dataset.figmaReplaced = '1';
      cv.replaceWith(img);
    });
  };
  window.addEventListener('load', () => {
    setTimeout(prepStatic, 700);
    setTimeout(prepStatic, 1600);
  });
}
</script>
</head>`
        );
      },
    },
  ],
  server: {
    port: process.env.FIGMA ? Number(process.env.PORT) : 5173,
    host: process.env.FIGMA ? (process.env.FIGMA_DEV_SERVER_HOST || '0.0.0.0') : undefined,
    strictPort: Boolean(process.env.FIGMA),
  },
  build: {
    rollupOptions: {
      input: {
        main: 'index.html',
        about: 'about.html',
        exploded: 'exploded-view.html',
        warehouse: 'warehouse.html',
        solutions: 'solutions.html',
        solution: 'solution.html',
        sustainability: 'sustainability.html',
        ecometer: 'ecometer.html',
        technology: 'technology.html',
        insights: 'insights.html',
        contact: 'contact.html',
        legal: 'legal.html',
        homeV2: 'home-v2.html'
      }
    }
  }
})

