/* PickUp Sign: menus, language list and the homepage's small interactions. */
(function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); }, all = function (s) { return [].slice.call(document.querySelectorAll(s)); };

  /* What scrolls: the window, or .roll on the homepages in iPhone Safari (home.css says why) */
  var inner = window.CSS && CSS.supports('-webkit-touch-callout', 'none') && CSS.supports('display', 'grid-lanes') && $('.roll'), port = inner || window, PORT = inner ? 70 : 0;
  function where() { return inner ? inner.scrollTop : scrollY; }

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
    port.addEventListener('scroll', function leave() { if (where() > innerHeight * .25) { bar.remove(); port.removeEventListener('scroll', leave); } }, { passive: true });   // only on the first screen, so it never sits on what follows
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
  // without the hall there's no phone to show the colours on, so this section holds up a plain sign of its own (home.css, plain-sign)
  var plain = document.createElement('div'), stage = document.getElementById('hall');
  plain.className = 'plain-sign'; plain.setAttribute('aria-hidden', 'true'); plain.appendChild(document.createElement('p')).textContent = stage ? stage.dataset.name2 : ''; $('.colours').prepend(plain);
  var colours = $('.colours'), title = $('.colours h2'), pauseAt = 0, over;
  function down(e) { for (var y = 0; e; e = e.offsetParent) y += e.offsetTop; return y - PORT; }
  /* Browsers that can fade and move the words along with the scroll themselves do (home.css, words). A script can only do it 60 times a second, on a phone that scrolls at 120. */
  var glide = window.CSS && CSS.supports('animation-timeline', 'scroll()') && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* Except the first words in Safari. About one load in five, it leaves them standing at full strength while the next words appear on top, although the page
     itself says they've faded (Jamie's iPhone, 30 Dec 2026, and simulated iOS 26 and 27). They're on the screen as the page starts, which the others aren't. */
  var safari = 'GestureEvent' in window;
  function ending() {
    var end = $('.end'), foot = $('.footer'), words = $('.final-cta'), on = touch && winH >= 480 && winH > winW, y;       // a phone on its side has no room for it
    [end, foot].forEach(function (e) { e.classList.toggle('stand', on); }); if (!on) return;
    y = down(end); words.style.setProperty('--a', Math.round(y - winH * .14) + 'px'); words.style.setProperty('--b', Math.round(y + winH * .14) + 'px');
  }
  /* A phone's address bar changes the window's height dozens of times in one scroll, and nothing has to be laid out again for that. */
  var touch = matchMedia('(hover: none)').matches, winW = 0, winH = 0;
  function resized() { if (touch && !inner && innerWidth === winW && Math.abs(innerHeight - winH) < 160) return; layout(); }
  function layout() {
    if (!touch || inner || innerWidth !== winW || Math.abs(innerHeight - winH) >= 160) { winW = innerWidth; winH = innerHeight; }
    var y = where(), h = winH, btn = $('.motion');
    parts.forEach(function (p) { p.was = ''; p.el.classList.toggle('held', p.el.offsetHeight <= h + 1); });   // too tall for the window (large text): let it scroll
    title.style.fontSize = '';                                               // long titles shrink until the swatches fit in the window too
    for (var size = parseFloat(getComputedStyle(title).fontSize), k = 1; colours.offsetHeight > h + 1 && k > .5; k -= .05) title.style.fontSize = size * (k - .05) + 'px';
    colours.style.setProperty('--stick', Math.min(0, h - colours.offsetHeight) + 'px');
    ending();
    parts.forEach(function (p) { var r = p.home.getBoundingClientRect(); p.y = r.top + y + r.height / 2;
      p.glide = glide && p.el.classList.contains('held') && !(safari && p === parts[0]); p.el.classList.toggle('glide', p.glide); p.el.style.setProperty('--a', Math.round(p.y - h) + 'px'); p.el.style.setProperty('--b', Math.round(p.y) + 'px'); });
    covers.forEach(function (c) { c.a = down(c.el); c.b = c.a + c.el.offsetHeight; c.colour = getComputedStyle(c.el).backgroundColor; });
    if (btn) { btn = btn.getBoundingClientRect(); pauseAt = btn.top + btn.height / 2; }
    place();
  }
  function place() {
    var y = where(), h = winH;
    parts.forEach(function (p, i) {
      var off = (p.y - y) / h - .5;
      if (p.glide) {                          // drawn a little before they're needed, so nothing is left to do as they appear, and hidden outright once they've passed
        var far = off > .95 || off < -.47 ? 'gone' : off > .46 || off < (i ? -.46 : -.3) ? 'faded' : 'in'; if (far === p.was) return; p.was = far;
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
  /* On an iPhone the page itself stays where it is, with its top edge behind the clock. Safari can run this before the styles arrive, and drops a scroll made
     before the page is first shown, so it's asked for again. A reload or the back button returns to the same place, which Safari only does for pages that scroll. */
  if (inner) {
    var stay = function () { if (tapped) return; if (Math.abs(scrollY - PORT) > .5) scrollTo(0, PORT); if (!finger) root.classList.toggle('up', scrollY > PORT - 1); }, finger = 0, tapped = false, tries = 0, key = 'at ' + location.pathname, nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0], old;
    history.scrollRestoration = 'manual';
    (function again() { stay(); if (++tries < 12) setTimeout(again, 120); })();
    // a tap on the clock means "back to the top". Safari does that to the page, so when the page moves up and nobody has touched it or turned the phone, pass it on.
    // Safari ignores a scroll made while it's still moving the page, and then the page and the screen disagree. So it's left to finish, and put back afterwards
    ['touchstart', 'touchmove', 'touchend', 'resize'].forEach(function (t) { addEventListener(t, function () { finger = performance.now(); }, { passive: true, capture: true }); });
    addEventListener('scroll', function () {
      if (tapped || scrollY > PORT - 1 || !finger || performance.now() - finger < 1000) return;
      tapped = true; inner.scrollTo({ top: 0, behavior: 'smooth' });
      setTimeout(function () { scrollTo({ top: PORT, behavior: 'smooth' }); }, 500);
      setTimeout(function () { tapped = false; scrollTo(0, PORT - 1); requestAnimationFrame(function () { requestAnimationFrame(stay); }); }, 1300);
    });
    ['scroll', 'resize', 'load', 'pageshow'].forEach(function (t) { addEventListener(t, stay); });
    addEventListener('pagehide', function () { try { sessionStorage.setItem(key, inner.scrollTop); } catch (e) {} });
    try { old = +sessionStorage.getItem(key); } catch (e) {}
    if (old && nav && nav.type !== 'navigate') addEventListener('load', function () { inner.scrollTop = old; if (document.fonts) document.fonts.ready.then(function () { layout(); inner.scrollTop = old; }); });
  }

  layout();
  port.addEventListener('scroll', place, { passive: true });
  addEventListener('resize', resized);
  addEventListener('load', layout);
  if ('ResizeObserver' in window) new ResizeObserver(layout).observe($('main'));

  /* section links go straight there, rather than running through everything in between */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    e.preventDefault(); root.classList.add('cut');
    setTimeout(function () { location.hash = a.hash; place(); root.classList.remove('cut'); }, 170);
  });

  var dots = all('.bars button');
  function pick(i, focus) {
    dots.forEach(function (d, k) { d.setAttribute('aria-checked', String(k === i)); d.tabIndex = k === i ? 0 : -1; });
    if (focus) dots[i].focus(); if (hall) hall.pick(i);
    dress(dots[i]);
  }
  function dress(d) { ['--c', '--i'].forEach(function (v) { colours.style.setProperty(v + 'now', d.style.getPropertyValue(v)); }); }
  dress($('.bars [aria-checked=true]'));
  dots.forEach(function (d, i) {
    d.addEventListener('click', function () { pick(i); });
    d.addEventListener('keydown', function (e) {
      var to = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!to) return;
      e.preventDefault(); pick((i + to + dots.length) % dots.length, true);
    });
  });
  var motion = $('.motion'), off = false;
  if (motion && hall) {
    motion.addEventListener('click', function () { off = !off; hall.pause(off); motion.setAttribute('aria-pressed', String(off)); motion.firstElementChild.firstElementChild.setAttribute('d', off ? 'M5 3l9 5-9 5z' : 'M4 3h3v10H4zM9 3h3v10H9z'); });
  }
})();
