const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// 1. Change grid-template-columns
html = html.replace('grid-template-columns: repeat(4, 1fr);', 'grid-template-columns: repeat(3, 1fr);');

// 2. Line 680ish
html = html.replace('directly impacting SEO rankings, user experience, and credibility.', 'directly impacting user experience, conversion rates, and brand credibility.');

// 3. Remove SEO score cards (both desktop and mobile)
html = html.replace(/<div class="score-card"><div class="score-value score-[a-z]+">\d+<\/div><div class="score-label">SEO<\/div><\/div>/g, '');

// 4. Line 776ish
html = html.replace('Essential for B2B SEO, thought leadership, and industry-specific user journeys.', 'Essential for B2B buyer research, thought leadership, and industry-specific user journeys.');

// 5. Line 925ish
html = html.replace('Server-Side Rendering, sub-second load times, perfect SEO', 'Server-Side Rendering, sub-second load times, perfect accessibility');

// 6. Line 969ish
html = html.replace('SEO boost', 'Enhanced Trust');

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('HTML SEO updates applied successfully');
