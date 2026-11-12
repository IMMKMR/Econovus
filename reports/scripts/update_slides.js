const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// Remove Playfair Display
html = html.replace(/font-family:\s*'Playfair Display',\s*serif;/g, '');

// Increase max-width for slide format
html = html.replace(/max-width: 920px;/g, 'max-width: 1100px;');

// If there's an import for Playfair Display, remove it
html = html.replace(/&family=Playfair\+Display:wght@700;800/, '');

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('Fonts and layout updated for slides format.');
