/* PickUp Sign: menus, language list and the homepage's small interactions. */
(function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); };

  /* menus */
  function menu(btn, panel) {
    if (!btn || !panel) return;
    function show(open) { panel.hidden = !open; btn.setAttribute('aria-expanded', String(open)); }
    btn.addEventListener('click', function (e) { e.stopPropagation(); var open = panel.hidden; closeAll(); show(open); });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) show(false); else e.stopPropagation(); });
    closers.push(function () { show(false); });
  }
  var closers = [];
  function closeAll() { closers.forEach(function (c) { c(); }); }
  menu($('.lang-switch__btn'), $('.lang-switch__dropdown'));
  menu($('.header__menu-btn'), $('#mobileNav'));
  document.addEventListener('click', closeAll);
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var open = $('.header [aria-expanded="true"]'); closeAll(); if (open) open.focus();
  });

  /* offer the visitor's own language */
  (function () {
    var names = {}, here = document.documentElement.lang.split('-')[0], want = (navigator.language || '').split('-')[0].toLowerCase();
    if (want === 'nb' || want === 'nn') want = 'no';
    all('.lang-switch__dropdown a').forEach(function (a) { names[a.lang || a.hreflang] = a; });
    var link = names[want], seen; try { seen = sessionStorage.getItem('lang_dismissed'); } catch (e) {}
    if (!link || want === here || seen) return;
    var bar = document.createElement('div'), a = document.createElement('a'), x = document.createElement('button');
    bar.className = 'lang-suggest'; a.href = link.getAttribute('href'); a.lang = want; a.textContent = link.textContent; x.innerHTML = '&times;'; x.setAttribute('aria-label', 'Dismiss');
    x.onclick = function () { bar.remove(); try { sessionStorage.setItem('lang_dismissed', '1'); } catch (e) {} };
    bar.append(a, x); document.body.append(bar);
    addEventListener('scroll', function leave() { if (scrollY > innerHeight * .25) { bar.remove(); removeEventListener('scroll', leave); } }, { passive: true });   // only on the first screen, so it never sits on what follows
  })();

  /* use cases light up as they reach the middle of the screen */
  var uses = all('.uses li');
  if (uses.length && 'IntersectionObserver' in window) {
    var seeUse = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.classList.toggle('on', e.isIntersecting); }); }, { rootMargin: '-50% 0px -49.9% 0px' });
    uses.forEach(function (u) { seeUse.observe(u); });
  }

  /* the hall behind the homepage */
  var hall = window.PickUpHall, bars = $('.bars'), root = document.documentElement;
  if (!bars) return;

  /* the words over the hall hold their place and fade, instead of scrolling across the sign */
  var parts = all('.words').map(function (w) { return { el: w, home: w.parentNode, y: 0 }; }), covers = all('[data-cover]').map(function (c) { return { el: c, a: 0, b: 0, colour: getComputedStyle(c).backgroundColor }; });
  var colours = $('.colours'), title = $('.colours h2'), pauseAt = 0, leadY = 0, over;
  /* iPhone Safari: hold the colours and the quotes still with a scroll-driven animation rather than position: sticky (home.css says why).
     Each one starts to move when it reaches the place it holds, and stops at the end of the block it's in. */
  var pins = window.CSS && CSS.supports('-webkit-touch-callout', 'none') && CSS.supports('display', 'grid-lanes') ? all('.colours,.quote') : [];
  function down(e) { for (var y = 0; e; e = e.offsetParent) y += e.offsetTop; return y; }
  function pin() {
    pins.forEach(function (e) {
      e.classList.add('pin');
      var box = e.parentNode, y = down(e), at = e === colours ? parseFloat(e.style.getPropertyValue('--stick')) || 0 : parseFloat(getComputedStyle(e).scrollMarginTop);
      var far = Math.max(1, Math.round(down(box) + box.offsetHeight - y - e.offsetHeight)), from = Math.round(y - at);
      e.style.setProperty('--a', from + 'px'); e.style.setProperty('--b', from + far + 'px'); e.style.setProperty('--d', far + 'px');
    });
  }
  /* Browsers that can fade and move the words along with the scroll themselves do (home.css, words). A script can only do it 60 times a second, on a phone that scrolls at 120. */
  var glide = window.CSS && CSS.supports('animation-timeline', 'scroll()') && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  function uncover() {
    var end = $('.end'), foot = $('.footer'), all, tall, on = glide && touch && winH >= 480;       // a phone on its side has no room for all of it at once
    [end, foot].forEach(function (e) { e.classList.toggle('uncover', on); }); if (!on) return;
    end.style.setProperty('--foot', foot.offsetHeight + 'px'); all = document.body.offsetHeight; tall = all - down(end);
    [end, foot].forEach(function (e) { e.style.setProperty('--a', 'calc(' + (all - tall) + 'px - 100svh)'); e.style.setProperty('--b', 'calc(' + all + 'px - 100svh)'); e.style.setProperty('--d', -tall + 'px'); });
  }
  /* A phone's address bar changes the window's height dozens of times in one scroll, and nothing has to be laid out again for that. */
  var touch = matchMedia('(hover: none)').matches, winW = 0, winH = 0;
  function resized() { if (touch && innerWidth === winW && Math.abs(innerHeight - winH) < 160) return; layout(); }
  function layout() {
    if (!touch || innerWidth !== winW || Math.abs(innerHeight - winH) >= 160) { winW = innerWidth; winH = innerHeight; }
    leadY = lead();
    var y = scrollY, h = winH, btn = $('.motion');
    parts.forEach(function (p) { p.was = ''; p.el.classList.toggle('held', p.el.offsetHeight <= h + 1); });   // too tall for the window (large text): let it scroll
    title.style.fontSize = '';                                               // long titles shrink until the swatches fit in the window too
    for (var size = parseFloat(getComputedStyle(title).fontSize), k = 1; colours.offsetHeight > h + 1 && k > .5; k -= .05) title.style.fontSize = size * (k - .05) + 'px';
    colours.style.setProperty('--stick', Math.min(0, h - colours.offsetHeight) + 'px');
    pin();
    uncover();
    parts.forEach(function (p) { var r = p.home.getBoundingClientRect(); p.y = r.top + y + r.height / 2;
      p.el.classList.toggle('glide', glide && p.el.classList.contains('held')); p.el.style.setProperty('--a', Math.round(p.y - h) + 'px'); p.el.style.setProperty('--b', Math.round(p.y) + 'px'); });
    covers.forEach(function (c) { c.a = down(c.el); c.b = c.a + c.el.offsetHeight; c.colour = getComputedStyle(c.el).backgroundColor; });
    if (btn) { btn = btn.getBoundingClientRect(); pauseAt = btn.top + btn.height / 2; }
    place();
  }
  function place() {
    var y = scrollY, h = winH;
    parts.forEach(function (p, i) {
      var off = (p.y - y) / h - .5;
      if (glide && p.el.classList.contains('held')) {                          // drawn a little before they're needed, so nothing is left to do as they appear
        var far = Math.abs(off) > .95 ? 'gone' : off > .46 || off < (i ? -.46 : -.3) ? 'faded' : 'in'; if (far === p.was) return; p.was = far;
        p.el.classList.toggle('gone', far === 'gone'); p.el.classList.toggle('faded', far === 'faded'); return;
      }
      var t = Math.min(1, Math.max(0, i ? (.46 - Math.abs(off)) / .24 : (.3 + off) / .24)), s = p.el.style, now = (t * t * (3 - 2 * t)).toFixed(3) + ' ' + Math.max(-.5, Math.min(.5, off)).toFixed(3);
      if (now === p.was) return; p.was = now;                                  // most of them are off the screen and don't change
      s.setProperty('--in', now.split(' ')[0]); s.setProperty('--off', now.split(' ')[1]);
      p.el.classList.toggle('gone', t === 0 && p.el.classList.contains('held'));
    });
    var flat = covers.find(function (c) { return c.a <= y + pauseAt && c.b >= y + pauseAt; }); if (flat === over) return; over = flat;
    if (flat) root.style.setProperty('--flat', flat.colour);
    root.classList.toggle('covered', !!flat);   // nothing to pause where a flat section is
  }
  /* On an iPhone the page rests a little way down, so the hall can run behind the clock from the start (--lead in home.css). Pulled above that, it settles back.
     Safari can run this before the styles arrive, and drops a scroll made before the page is first shown, so it's read each time and asked for again. */
  var held = false, idle, tries = 0;
  function lead() { return parseFloat(getComputedStyle(document.body).getPropertyValue('--lead')) || 0; }
  function rest(how) { if (!held && scrollY < lead()) scrollTo({ top: lead(), behavior: how }); }
  function pull() { if (scrollY > leadY && !idle) return; clearTimeout(idle); idle = 0; if (scrollY < leadY) idle = setTimeout(rest, 140, 'smooth'); }
  if (window.CSS && CSS.supports('-webkit-touch-callout', 'none')) {
    (function again() { rest('instant'); if (++tries < 12 && !held && (!lead() || scrollY < lead() || tries < 4)) setTimeout(again, 120); })();
    addEventListener('load', function () { rest('instant'); pull(); }); addEventListener('pageshow', function () { rest('instant'); pull(); });
    addEventListener('scroll', pull, { passive: true });
    addEventListener('touchstart', function () { held = true; }, { passive: true });
    ['touchend', 'touchcancel'].forEach(function (t) { addEventListener(t, function (e) { held = e.touches.length > 0; pull(); }, { passive: true }); });
  }

  layout();
  addEventListener('scroll', place, { passive: true });
  addEventListener('resize', resized);
  addEventListener('load', layout);
  if ('ResizeObserver' in window) new ResizeObserver(layout).observe(document.body);

  /* section links go straight there, rather than running through everything in between */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    e.preventDefault(); root.classList.add('cut');
    setTimeout(function () { location.hash = a.hash; place(); root.classList.remove('cut'); }, 170);
  });

  if (!hall) { bars.hidden = true; return; }
  var dots = all('.bars button');
  function pick(i, focus) {
    dots.forEach(function (d, k) { d.setAttribute('aria-checked', String(k === i)); d.tabIndex = k === i ? 0 : -1; });
    if (focus) dots[i].focus(); hall.pick(i);
  }
  dots.forEach(function (d, i) {
    d.addEventListener('click', function () { pick(i); });
    d.addEventListener('keydown', function (e) {
      var to = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!to) return;
      e.preventDefault(); pick((i + to + dots.length) % dots.length, true);
    });
  });
  var motion = $('.motion'), off = false;
  if (motion) {
    motion.addEventListener('click', function () { off = !off; hall.pause(off); motion.setAttribute('aria-pressed', String(off)); motion.firstElementChild.firstElementChild.setAttribute('d', off ? 'M5 3l9 5-9 5z' : 'M4 3h3v10H4zM9 3h3v10H9z'); });
  }
})();
