/* Home banner: a passage of Econovus' own short film (JSW × Times of India, Earth Care Awards), streamed from the
   company's YouTube channel. The local film (#hero-bg-video) plays underneath and shows whenever YouTube is loading,
   restarting or blocked. If the client sends the original file, put it in public/videos, point #hero-bg-video at it
   and delete this script: it will look much sharper (YouTube only has 360p). */
const ID = 'OMMg3VZRp44';
const LEAD = 19.5, FROM = 24.2, TO = 41.2;   // seconds: player controls fade during LEAD-FROM; FROM-TO is what people see

const wrap = document.querySelector('.f-hero-media-wrap');
const skip = matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData;
if (wrap && !skip) {
  if (document.readyState === 'complete') setTimeout(start, 800);
  else addEventListener('load', () => setTimeout(start, 800), { once: true });
}

function start() {
  const box = document.createElement('div');
  box.className = 'f-hero-yt';
  box.setAttribute('aria-hidden', 'true');
  box.innerHTML = '<div></div>';
  wrap.append(box);

  window.onYouTubeIframeAPIReady = () => {
    const player = new window.YT.Player(box.firstElementChild, {
      videoId: ID, host: 'https://www.youtube-nocookie.com',
      playerVars: { autoplay: 1, mute: 1, controls: 0, playsinline: 1, rel: 0, start: Math.floor(LEAD), iv_load_policy: 3, disablekb: 1, fs: 0 },
      events: {
        onReady: e => { e.target.getIframe().tabIndex = -1; e.target.mute(); e.target.playVideo(); run(e.target); },
        onError: () => box.remove(),
      },
    });
    return player;
  };
  const api = document.createElement('script');
  api.src = 'https://www.youtube.com/iframe_api';
  api.onerror = () => box.remove();
  document.head.append(api);

  function run(player) {
    let seen = true, paused = false;
    new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(wrap);
    setInterval(() => {
      if (!box.isConnected) return;
      if (!seen || document.hidden) {
        if (!paused) { paused = true; box.classList.remove('on'); player.pauseVideo(); }
        return;
      }
      if (paused) { paused = false; player.seekTo(LEAD, true); player.playVideo(); return; }   // resuming shows the controls again, so take the lead-in
      const t = player.getCurrentTime();
      box.classList.toggle('on', player.getPlayerState() === 1 && t >= FROM && t < TO - .7);
      if (t >= TO) player.seekTo(LEAD, true);
    }, 200);
  }
}
