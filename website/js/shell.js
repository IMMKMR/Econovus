import { NAV } from './data.js';

export function renderHeader(active) {
  const dk = document.body.classList.contains('dk');
  const links = NAV.map(n => {
    const act = n.key === active ? ' active' : '';
    if (!n.children) return `<a href="${n.href}" class="f-nav-link${act}">${n.label}</a>`;
    return `<div class="f-nav-item"><a href="${n.href}" class="f-nav-link${act}">${n.label} <span style="font-size:10px;opacity:.7">▾</span></a>
      <div class="f-nav-dd">${n.children.map(c => `<a href="${c.href}"${c.ecometer ? ' data-ecometer' : ''}>${c.label}</a>`).join('')}</div></div>`;
  }).join('');
  return `<header id="main-header" class="f-header">
    <div class="f-header-inner">
      <a href="./index.html" class="f-header-logo" aria-label="Econovus Home"><img src="./figma/${dk ? 'wordmark-footer' : 'wordmark-header'}.svg" alt="Econovus" width="399" height="48"></a>
      <nav class="f-header-nav" id="header-nav" aria-label="Primary Navigation">${links}</nav>
      <a href="./contact.html" class="f-btn-rect f-btn-header"><span>Let’s talk</span><span class="f-btn-arrow">↗</span></a>
      <button class="f-mobile-toggle" id="mobile-menu-btn" aria-label="Toggle Menu" type="button"><span></span><span></span><span></span></button>
    </div>
    <div class="f-header-divider"></div>
  </header>`;
}

export function renderFooter() {
  return `<footer class="f-footer">
    <div class="f-container f-footer-container">
      <div class="f-footer-top">
        <div class="f-footer-brand">
          <a href="./index.html" class="f-footer-logo"><img src="./figma/wordmark-footer.svg" alt="Econovus" width="399" height="48"></a>
          <div class="f-footer-tagline"><p>Better packaging.</p><p>A lighter footprint.</p></div>
        </div>
        <div class="f-footer-cols">
          <div class="f-footer-col"><h4 class="f-footer-heading">EXPLORE</h4>
            <a href="./about.html">About us</a><a href="./solutions.html">Solutions</a><a href="./sustainability.html">Sustainability</a><a href="#" data-ecometer>Ecometer</a></div>
          <div class="f-footer-col"><h4 class="f-footer-heading">CONNECT</h4>
            <a href="./technology.html">Technology</a><a href="./insights.html">Insights &amp; press</a><a href="./contact.html">Contact</a><a href="./contact.html#careers">Careers</a></div>
          <div class="f-footer-col f-footer-col-statement"><h4 class="f-footer-heading">INDIA. BUILT FOR THE WORLD.</h4>
            <div class="f-footer-statement"><p>Carbon-neutral thinking.</p><p>Industrial-strength engineering.</p></div></div>
        </div>
      </div>
      <div class="f-footer-divider"></div>
      <div class="f-footer-bottom">
        <p class="f-footer-copy">© ${new Date().getFullYear()} Econovus Packaging Pvt. Ltd. All rights reserved.</p>
        <div class="f-footer-legal"><a href="./legal.html#privacy">Privacy policy</a><a href="./legal.html#terms">Terms of use</a><span class="f-social"><a href="https://in.linkedin.com/company/econovusindia" target="_blank" rel="noopener" aria-label="Econovus on LinkedIn"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M5.2 3.6a2.1 2.1 0 1 1-4.2 0 2.1 2.1 0 0 1 4.2 0zM1.2 8h3.8v13H1.2V8zm6.4 0h3.7v1.8h.1c.5-1 1.8-2 3.7-2 3.9 0 4.7 2.6 4.7 6V21h-3.9v-6.4c0-1.5 0-3.5-2.1-3.5s-2.4 1.6-2.4 3.4V21H7.6V8z"/></svg></a><a href="https://www.instagram.com/econovusindia" target="_blank" rel="noopener" aria-label="Econovus on Instagram"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.1"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg></a><a href="https://www.youtube.com/channel/UC-ftwXxiIhxDmpCjzqn4oEw" target="_blank" rel="noopener" aria-label="Econovus on YouTube"><svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><path fill="currentColor" d="M22.6 7.2a2.9 2.9 0 0 0-2-2C18.8 4.7 12 4.7 12 4.7s-6.8 0-8.6.5a2.9 2.9 0 0 0-2 2A30 30 0 0 0 .9 12a30 30 0 0 0 .5 4.8 2.9 2.9 0 0 0 2 2c1.8.5 8.6.5 8.6.5s6.8 0 8.6-.5a2.9 2.9 0 0 0 2-2 30 30 0 0 0 .5-4.8 30 30 0 0 0-.5-4.8zM9.8 15V9l5.6 3-5.6 3z"/></svg></a><a href="https://www.facebook.com/EconovusIndia" target="_blank" rel="noopener" aria-label="Econovus on Facebook"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M13.6 21.5v-8.2h2.8l.4-3.3h-3.2V7.9c0-.9.3-1.6 1.6-1.6h1.7V3.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3V10H7.4v3.3h2.8v8.2h3.4z"/></svg></a></span></div>
      </div>
    </div>
  </footer>`;
}

export function mountShell(active) {
  const h = document.getElementById('app-header'); if (h) h.outerHTML = renderHeader(active);
  const f = document.getElementById('app-footer'); if (f) f.outerHTML = renderFooter();
  const btn = document.getElementById('mobile-menu-btn'), nav = document.getElementById('header-nav');
  if (btn && nav) {
    btn.addEventListener('click', () => { nav.classList.toggle('active'); btn.classList.toggle('active'); });
  }
}
