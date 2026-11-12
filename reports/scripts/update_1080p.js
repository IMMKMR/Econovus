const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// Increase max-width to fully utilize 1920x1080
html = html.replace(/max-width: 1100px;/g, 'max-width: 1500px;');
html = html.replace(/max-width: 920px;/g, 'max-width: 1500px;');

// Make font slightly larger for presentation
html = html.replace(/font-size: 14px;/g, 'font-size: 16px;');

// If the side-by-side exists, adjust it
html = html.replace(/grid-template-columns: 45% 55%;/, 'grid-template-columns: 35% 65%;');

// Make side-by-side gap larger
html = html.replace(/gap: 30px;/, 'gap: 50px;');

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('Updated for 1080p presentation format.');
