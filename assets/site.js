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
  })();

  /* use cases light up as they reach the middle of the screen */
  var uses = all('.uses li');
  if (uses.length && 'IntersectionObserver' in window) {
    var seeUse = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.classList.toggle('on', e.isIntersecting); }); }, { rootMargin: '-50% 0px -49.9% 0px' });
    uses.forEach(function (u) { seeUse.observe(u); });
  }

  /* the hall behind the homepage */
  var hall = window.PickUpHall, bars = $('.bars');
  if (!bars) return;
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
    var on = new Set(), seeCover = new IntersectionObserver(function (es) { es.forEach(function (e) { on[e.isIntersecting ? 'add' : 'delete'](e.target); }); document.documentElement.classList.toggle('covered', on.size > 0); }, { rootMargin: '-90% 0px 0px 0px' });
    all('[data-cover]').forEach(function (c) { seeCover.observe(c); });
  }
})();
