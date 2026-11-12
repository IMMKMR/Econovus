const fs = require('fs');
let html = fs.readFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', 'utf8');

// Fix cover-title color. Remove any existing color rules and set to navy
html = html.replace(/\.cover-title\s*\{([^}]*)\}/, (match, inner) => {
    let newInner = inner.replace(/color:\s*var\(--white\);/g, '');
    newInner = newInner.replace(/color:\s*var\(--eco-navy\);/g, '');
    return `.cover-title { color: var(--eco-navy); ${newInner} }`;
});

// Also make sure the footer text is readable (if it was white)
html = html.replace(/\.cover-footer\s*\{([^}]*)\}/, (match, inner) => {
    let newInner = inner.replace(/color:\s*var\(--gray-500\);/g, ''); // if already changed
    newInner = newInner.replace(/color:\s*rgba\(255,255,255,0\.25\);/g, '');
    return `.cover-footer { color: var(--gray-600); ${newInner} }`;
});

fs.writeFileSync('f:/COVANA/Econovus/Econovus_Website_Analysis_Report.html', html);
console.log('Cover page colors fixed for readability.');
