/* The cookie banner. It shows until it's closed, and this browser remembers that. Nothing is sent anywhere. */
(() => {
  const box = document.getElementById('cookie');
  if (!box) return;
  const key = 'cookie-banner';
  try { if (localStorage.getItem(key)) return; } catch { /* storage is off, so it shows each time */ }
  // At the bottom of a small screen it would cover the store badge, so there it waits for a later section.
  // It waits a moment for the picture, so it arrives whole
  const show = () => { const on = () => { box.hidden = false; }; Promise.race([box.querySelector('img').decode(), new Promise((done) => setTimeout(done, 1500))]).then(on, on); };
  const later = document.querySelectorAll('main > section:not(:first-of-type)');
  if (!later.length || (matchMedia('(min-width:1280px) and (min-height:790px)').matches && !/^(ar|ja|ko|zh)/.test(document.documentElement.lang))) show();
  else {
    const watch = new IntersectionObserver((all) => {
      if (!all.some((e) => e.isIntersecting)) return;
      watch.disconnect();
      show();
    }, { rootMargin: '0px 0px -30% 0px' });
    later.forEach((part) => watch.observe(part));
  }
  box.querySelector('button').addEventListener('click', () => {
    box.hidden = true;
    try { localStorage.setItem(key, 'closed'); } catch { /* as above */ }
  });
})();
