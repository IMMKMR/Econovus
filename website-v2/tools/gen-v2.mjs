import fs from 'fs';
const W = 'F:/COVANA/Econovus/website-v2/';
let h = fs.readFileSync(W + 'index.html', 'utf8');
const A = fs.readFileSync('chapters.html', 'utf8'), B = fs.readFileSync('chapters2.html', 'utf8');
const cut = (s, from, to, ins) => { const a = s.indexOf(from), b = s.indexOf(to); if (a < 0 || b < 0) throw new Error('marker ' + from + ' / ' + to); return s.slice(0, a) + ins + '\n    ' + s.slice(b); };
h = cut(h, '<!-- ─── 04 / SOLUTIONS', '<!-- ─── 06 / INSIDE ECONOVUS', A);
h = h.replace('<!-- ─── 08 / INDIA.', B + '\n    <!-- ─── 08 / INDIA.');
// v2 numbering: chapters 02–07, then inside 08, impact 09, recognition 10, global 11
h = h.replace('05 / INSIDE ECONOVUS', '08 / INSIDE ECONOVUS').replace('06 / IMPACT THAT ADDS UP', '09 / IMPACT THAT ADDS UP')
     .replace('07 / Who we work with', '10 / Who we work with').replace(/(09|10) \/ Recognition/, '11 / Recognition').replace('08 / GLOBAL EXPERTISE', '12 / GLOBAL EXPERTISE');
h = h.replace('<body class="page-home">', '<body class="page-home v2">');
if (!h.includes('home-v2.css')) h = h.replace('<link rel="stylesheet" href="./css/intro-page.css">', '<link rel="stylesheet" href="./css/intro-page.css">\n  <link rel="stylesheet" href="./css/home-v2.css">');
if (!h.includes('home-v2.js')) h = h.replace('<script type="module" src="./js/main.js"></script>', '<script type="module" src="./js/main.js"></script>\n  <script type="module" src="./js/home-v2.js"></script>');
h = h.replace(/href="#solutions"/g, 'href="#solutions"');
fs.writeFileSync(W + 'home-v2.html', h);
console.log('ok', h.length, (h.match(/id="solutions"/g) || []).length, (h.match(/id="contact"/g) || []).length);
