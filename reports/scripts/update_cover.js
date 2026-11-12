const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// Change cover page background to bright
html = html.replace(/background: linear-gradient\(160deg, var\(--eco-navy\).*?\);/, 'background: var(--light-bg);');

// Change cover text colors to dark
html = html.replace(/\.cover-title \{\s*font-size/g, '.cover-title { color: var(--eco-navy); font-size');
html = html.replace(/color: rgba\(255,255,255,0\.6\);/g, 'color: var(--gray-700);');
html = html.replace(/color: rgba\(255,255,255,0\.25\);/g, 'color: var(--gray-500);');
html = html.replace(/background: rgba\(255,255,255,0\.06\);/g, 'background: rgba(0,0,0,0.04);');
html = html.replace(/border: 1px solid rgba\(255,255,255,0\.12\);/g, 'border: 1px solid rgba(0,0,0,0.08);');
html = html.replace(/color: var\(--eco-green-light\);/g, 'color: var(--covana-orange);');

// Change the covana white logo to color logo
html = html.replace(/covana-white infinity\.png/, 'covana-color.png');

// The highlight class might need adjustment
html = html.replace(/background: linear-gradient\(135deg, var\(--eco-green-light\), var\(--eco-green\)\);/, 'background: linear-gradient(135deg, var(--covana-orange), #d97706);');

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('Cover page updated to bright theme.');
