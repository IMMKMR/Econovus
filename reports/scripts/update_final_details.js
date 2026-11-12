const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// 1. Remove Winner column header
html = html.replace('<th>Winner</th>', '');

// Remove the last cell in the table rows
// The table is "Metrics | Econovus | Nefab | Winner"
// The winner cells contain things like "<td>Nefab </td>" or "<td>Nefab  (4x faster)</td>"
html = html.replace(/<td>Nefab.*?<\/td>/g, '');


// 2. Change Database to GitHub / Vercel
html = html.replace('<div class="tech-layer">Database</div>', '<div class="tech-layer">Database & Hosting</div>');
html = html.replace('<div class="tech-name">MongoDB</div>', '<div class="tech-name">Vercel & GitHub</div>');
html = html.replace('<div class="tech-desc">Flexible document store for products, case studies, leads</div>', '<div class="tech-desc">Edge deployment network and Git-based version control</div>');

// 3. Change Cloudflare CDN to Vercel CDN
html = html.replace('<li><strong>CDN:</strong> Cloudflare — DDoS protection, image optimization, global caching</li>', '<li><strong>CDN:</strong> Vercel Edge Network — DDoS protection, image optimization, global caching</li>');

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('Final text updates applied successfully.');
