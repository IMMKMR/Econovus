/* Fills every [data-c] block from data.js (facts and photos supplied by the client, Oct 2026) */
import { STATS, CLIENTS, LEADERS, PLANTS, REACH, SWAPS, PLATFORMS, INNOVATIONS, INDUSTRIES, CERTS, SOCIAL_ICONS } from './data.js';

const src = n => `./client/${n}.webp`;
const img = (n, alt, cls = '') => `<img src="${src(n)}" alt="${alt}" loading="lazy"${cls ? ` class="${cls}"` : ''}>`;
const R = {
  stats: () => STATS.map(([v, l]) => `<div><b>${v}</b><span>${l}</span></div>`).join(''),
  // two rows drifting in opposite directions; each list is repeated so the loop has no gap
  clients: () => [CLIENTS.slice(0, 11), CLIENTS.slice(11)].map((row, i) => {
    const list = hidden => `<ul${hidden ? ' aria-hidden="true"' : ''}>${row.map(([n, f]) => `<li><img src="${src('logo-' + f)}" alt="${hidden ? '' : n}"></li>`).join('')}</ul>`;
    return `<div class="cl-row${i ? ' rev' : ''}">${list(false)}${list(true)}</div>`;
  }).join(''),
  leaders: () => LEADERS.map(p => `<article class="cl-leader">${img('leader-' + p.id, p.name)}
    <div class="cl-leader-h"><h3>${p.name}</h3>${p.url ? `<a href="${p.url}" target="_blank" rel="noopener" class="f-leader-in" aria-label="${p.name} on LinkedIn">${SOCIAL_ICONS.LinkedIn}</a>` : ''}</div>
    <p class="role">${p.role}</p><p>${p.note}</p></article>`).join(''),
  plants: () => PLANTS.map(p => `<article>${img(p.img, p.name)}<h4>${p.name}</h4><small>${p.size}</small><p>${p.does}</p></article>`).join(''),
  reach: () => REACH.map(([r, c]) => `<div><dt>${r}</dt><dd>${c}</dd></div>`).join(''),
  swaps: () => SWAPS.map(([a, ai, b, bi]) => `<div class="cl-swap"><figure>${img(ai, a)}<figcaption>${a}</figcaption></figure><span class="ico ico-right" aria-label="replaced by"></span><figure class="new">${img(bi, b)}<figcaption>${b}</figcaption></figure></div>`).join(''),
  platforms: () => PLATFORMS.map(p => `<article><h3>${p.name}</h3><p>${p.line}</p><ul class="p-list">${p.points.map(x => `<li>${x}</li>`).join('')}</ul>${p.ecometer ? '<a href="#" data-ecometer class="cl-link">Open the Ecometer <span class="ico ico-up-right" aria-hidden="true"></span></a>' : ''}</article>`).join(''),
  certs: () => CERTS.map(c => `<li><div class="cl-seal${c.full ? ' full' : ''}">${c.iso
    ? `<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"/><circle cx="60" cy="60" r="47.5"/><path class="i" transform="translate(40 19) scale(1.25)" d="${c.icon}"/><text x="60" y="79">ISO</text><text class="n" x="60" y="95">${c.iso}</text></svg>`
    : img(c.img, '')}</div><b>${c.name}</b><span>${c.what}</span></li>`).join(''),
  innovations: () => INNOVATIONS.map(p => `<article><div class="im">${img(p.img, p.name)}</div><small>${p.status}</small><h4>${p.name}</h4><p>${p.text}</p></article>`).join(''),
  industries: () => INDUSTRIES.map(d => `<div class="p-ind"><img src="${d.img}" alt="${d.name}" loading="lazy"><div><h4>${d.name}</h4><p>${d.note}</p></div></div>`).join(''),
};
document.querySelectorAll('[data-c]').forEach(el => { const f = R[el.dataset.c]; if (f) el.innerHTML = f(); });

/* real photographs on a product page */
export function photoGrid(el, photos) {
  if (!el) return;
  if (!photos?.length) { el.closest('section')?.remove(); return; }
  el.innerHTML = photos.map(([f, cap]) => `<figure${/^(ckd-(?!pack)|paper-pallet|gi-photo|bat-un|bat-ret|ret-metal|op-)/.test(f) ? ' class="photo"' : ''}>${img(f, cap)}<figcaption>${cap}</figcaption></figure>`).join('');
}
