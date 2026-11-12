const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// 1. Remove 2.1 Weak Headline (Brand messaging)
html = html.replace(/<div class="issue-card">\s*<h4> Weak Headline — No Quantifiable Value<\/h4>\s*<p>.*?<\/p>\s*<\/div>/g, '');

// 2. Remove 2.3 Copy Tone is Casual (Brand messaging)
html = html.replace(/<div class="issue-card">\s*<h4> Copy Tone is Casual, Not Enterprise<\/h4>\s*<p>.*?<\/p>\s*<\/div>/g, '');

// 3. Remove 2.4 Statistics Are Underwhelming (Brand achievements)
html = html.replace(/<div class="issue-card">\s*<h4> Statistics Are Underwhelming<\/h4>\s*<p>.*?<\/p>\s*<\/div>/g, '');

// 4. Remove 2.4 "As a young organisation..." (Brand messaging)
html = html.replace(/<div class="issue-card">\s*<h4> "As a young organisation, our steps are cautious" — Undermines Confidence<\/h4>\s*<p>.*?<\/p>\s*<\/div>/g, '');

// 5. Replace 2.5 Strength - Impressive Client Roster (Brand assets) with a pure UX critique
const clientRosterOld = /<div class="issue-card positive">\s*<h4> Strength — Impressive Client Roster<\/h4>\s*<p>Stellantis, GM, Hyundai WIA, Schindler, Kubota, Reliance Jio — genuinely impressive. However, these logos are in a basic slider that's easy to miss. They should be prominently positioned higher with case study links for each client.<\/p>\s*<\/div>/g;

const clientRosterNew = `<div class="issue-card">
    <h4> Client Logo Slider Lacks Interactivity</h4>
    <p>The client logos are placed in a basic automated slider without user controls. There are no interactive elements, hover states, or links to dedicated case studies, which limits user engagement and navigational flow.</p>
  </div>`;

html = html.replace(clientRosterOld, clientRosterNew);

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('Brand-related critiques removed and replaced with UX critiques.');
