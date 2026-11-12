const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// Remove emojis
html = html.replace(/[🔴🟢❌✅⚠️💡🚀]/g, '');

// Remove section numbers
html = html.replace(/<div class="section-num">Section \d+<\/div>/g, '');

// Replace font imports
html = html.replace(/family=Inter:[^&]+&/, 'family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&');
html = html.replace(/font-family: 'Inter'/g, "font-family: 'Plus Jakarta Sans'");

// Issue cards style updates
html = html.replace(/border-left: 4px solid/g, 'border-left: 3px solid');
html = html.replace(/padding: 16px 20px;/g, 'padding: 18px 24px;');
html = html.replace(/border-radius: 0 8px 8px 0;/g, 'border-radius: 8px; border: 1px solid var(--gray-200); border-left: 3px solid var(--red); box-shadow: 0 4px 12px rgba(0,0,0,0.03);');
html = html.replace(/\.issue-card\.positive \{ border-left-color: var\(--eco-green\); \}/, '.issue-card.positive { border-left-color: var(--eco-green); background: #fcfdfc; }');
html = html.replace(/\.issue-card \{[\s\S]*?background: var\(--gray-100\);/m, '.issue-card {\n    background: #fff;');

// Soften headings
html = html.replace(/\.section-page h2 \{[\s\S]*?font-size: 30px;/m, ".section-page h2 {\n    font-family: 'Playfair Display', serif;\n    font-size: 28px;\n    font-weight: 700;");

// Update cover title
html = html.replace(/font-size: 52px;/g, 'font-size: 46px; letter-spacing: -0.5px;');

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('HTML updated successfully');
