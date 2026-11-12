const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// The user wants side-by-side for PageSpeed. We'll define a utility CSS class first.
html = html.replace('/* ═══════ SCREENSHOT CONTAINERS ═══════ */', `
  .side-by-side {
    display: grid;
    grid-template-columns: 45% 55%;
    gap: 30px;
    align-items: start;
    margin: 24px 0;
  }
  .side-by-side > .screenshot-container {
    margin: 0;
  }
  .side-by-side > .data-col {
    display: flex;
    flex-direction: column;
    gap: 16px;
  }
  .side-by-side .score-grid {
    margin: 0;
  }
  .side-by-side .metrics-table {
    margin: 0;
  }
  .side-by-side .issue-card, .side-by-side .warning-box {
    margin: 0;
  }
  /* ═══════ SCREENSHOT CONTAINERS ═══════ */`);

// Now wrap 3.1 Desktop
const desktopRegex = /<div class="screenshot-container">\s*<div class="screenshot-label"><span class="dot dot-amber"><\/span> Google Lighthouse — econovus\.co\.in \(Desktop\) — Core Web Vitals: FAILED<\/div>\s*<img src="httpseconovus\.co\.in Desktop\.jpeg" alt="Full PageSpeed Desktop Report">\s*<\/div>\s*<div class="score-grid">[\s\S]*?<\/table>\s*<div class="issue-card">[\s\S]*?<\/div>/;

html = html.replace(desktopRegex, (match) => {
    // split the match to separate image from data
    const imgEnd = match.indexOf('</div>\n\n  <div class="score-grid">');
    if(imgEnd === -1) return match;
    const imgPart = match.substring(0, imgEnd + 6);
    const dataPart = match.substring(imgEnd + 6);
    return `<div class="side-by-side">\n  ${imgPart}\n  <div class="data-col">\n${dataPart}\n  </div>\n</div>`;
});

// Now wrap 3.2 Mobile
const mobileRegex = /<div class="screenshot-container">\s*<div class="screenshot-label"><span class="dot dot-red"><\/span> Google Lighthouse — econovus\.co\.in \(Mobile\)<\/div>\s*<img src="httpseconovus\.co\.in Mobile\.jpeg" alt="Full PageSpeed Mobile Report">\s*<\/div>\s*<div class="score-grid">[\s\S]*?<\/table>\s*<div class="warning-box">[\s\S]*?<\/div>/;

html = html.replace(mobileRegex, (match) => {
    const imgEnd = match.indexOf('</div>\n\n  <div class="score-grid">');
    if(imgEnd === -1) return match;
    const imgPart = match.substring(0, imgEnd + 6);
    const dataPart = match.substring(imgEnd + 6);
    return `<div class="side-by-side">\n  ${imgPart}\n  <div class="data-col">\n${dataPart}\n  </div>\n</div>`;
});

// Now wrap 3.5 Nefab
const nefabRegex = /<div class="screenshot-container">\s*<div class="screenshot-label"><span class="dot dot-green"><\/span> PageSpeed Insights — nefab\.com \(Desktop\) — 58\/100 Performance<\/div>\s*<img src="nefab D\.jpeg" alt="Nefab PageSpeed Desktop">\s*<\/div>\s*<div class="issue-card positive">[\s\S]*?<\/div>/;

html = html.replace(nefabRegex, (match) => {
    const imgEnd = match.indexOf('</div>\n\n  <div class="issue-card positive">');
    if(imgEnd === -1) return match;
    const imgPart = match.substring(0, imgEnd + 6);
    const dataPart = match.substring(imgEnd + 6);
    return `<div class="side-by-side">\n  ${imgPart}\n  <div class="data-col">\n${dataPart}\n  </div>\n</div>`;
});

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('PageSpeed layouts updated to side-by-side.');
