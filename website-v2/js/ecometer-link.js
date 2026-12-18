/* The Ecometer is a separate, external site. Every link marked data-ecometer points here. */
import { ECOMETER_URL } from './data.js';

function wire() {
  document.querySelectorAll('[data-ecometer]').forEach(a => {
    if (!ECOMETER_URL) {
      // until the Ecometer site address is set, a button can name a fallback page (e.g. contact) instead of going nowhere
      const fb = a.dataset.ecometerFallback;
      if (fb) { a.setAttribute('href', fb); a.title = 'Ecometer is launching soon: talk to us for early access'; }
      else { a.setAttribute('href', '#'); a.title = 'Ecometer link coming soon'; }
      return;
    }
    a.href = ECOMETER_URL; a.target = '_blank'; a.rel = 'noopener';
  });
}
// links rendered later (shared header/footer) are caught on click as well
document.addEventListener('click', e => {
  const a = e.target.closest?.('[data-ecometer]');
  if (!a) return;
  if (!ECOMETER_URL) { if (!a.dataset.ecometerFallback) e.preventDefault(); return; }
  if (a.getAttribute('href') !== ECOMETER_URL) { e.preventDefault(); window.open(ECOMETER_URL, '_blank', 'noopener'); }
});
wire();
document.addEventListener('DOMContentLoaded', wire);
addEventListener('load', wire);
export { wire as wireEcometer };
