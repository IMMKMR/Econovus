const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// Add new CSS classes for filled sections
const newCSS = `
  /* ═══════ FILLED SECTIONS (Covana Style) ═══════ */
  .section-filled-light {
    background-color: #f8fafc;
  }
  .section-filled-dark {
    background-color: var(--eco-navy);
    color: var(--white);
  }
  .section-filled-dark h2, .section-filled-dark h3, .section-filled-dark h4 {
    color: var(--white);
  }
  .section-filled-dark p, .section-filled-dark ul, .section-filled-dark li {
    color: rgba(255,255,255,0.85);
  }
  .section-filled-dark .section-divider {
    background: linear-gradient(90deg, var(--covana-orange), #ffba4d);
  }
  .section-filled-dark .tech-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
  }
  .section-filled-dark .tech-card .tech-name {
    color: var(--white);
  }
  .section-filled-dark .tech-card .tech-desc {
    color: rgba(255,255,255,0.7);
  }
  .section-filled-dark .tech-card .tech-layer {
    color: var(--covana-orange);
  }
  .section-filled-dark .metrics-table th {
    background: rgba(0,0,0,0.3);
    border-bottom: 1px solid rgba(255,255,255,0.1);
  }
  .section-filled-dark .metrics-table td {
    border-bottom: 1px solid rgba(255,255,255,0.1);
    color: var(--white);
  }
  .section-filled-dark .metrics-table tbody tr:nth-child(even) {
    background: rgba(255,255,255,0.02);
  }
  /* ═══════ SCREENSHOT CONTAINERS ═══════ */`;

html = html.replace('/* ═══════ SCREENSHOT CONTAINERS ═══════ */', newCSS);

// Apply classes to sections
// 03 PageSpeed Analysis
html = html.replace(/<!-- ═══════════════ 03 PAGESPEED ANALYSIS ═══════════════ -->\s*<div class="section-page">/, '<!-- ═══════════════ 03 PAGESPEED ANALYSIS ═══════════════ -->\n<div class="section-page section-filled-light">');

// 05 Competitor Benchmark
html = html.replace(/<!-- ═══════════════ 05 COMPETITOR BENCHMARK ═══════════════ -->\s*<div class="section-page">/, '<!-- ═══════════════ 05 COMPETITOR BENCHMARK ═══════════════ -->\n<div class="section-page section-filled-light">');

// 07 Tech Stack
html = html.replace(/<!-- ═══════════════ 07 TECH STACK ═══════════════ -->\s*<div class="section-page">/, '<!-- ═══════════════ 07 TECH STACK ═══════════════ -->\n<div class="section-page section-filled-dark">');

// Make sure the table in section 7 looks good by ensuring strong tags inside section 7 are white
html = html.replace(/\.section-page ul li strong \{ color: var\(--gray-900\); \}/, '.section-page ul li strong { color: var(--gray-900); }\n  .section-filled-dark ul li strong { color: var(--white); }');

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('Filled sections applied.');
