/* The homepage with ?speed on its address: times the page as it is, without the hall, and as a plain page while someone scrolls, then shows the numbers. Nothing is sent anywhere. */
(function () {
  'use strict';
  var lab = window.PickUpHall.lab, SECONDS = 7, box = document.createElement('div'), head = document.createElement('b'), body = document.createElement('pre'), resized = 0;
  var tests = [{ name: 'now' }, { name: 'empty', off: true }, { name: 'plain', off: true, plain: true }];
  box.style.cssText = 'position:fixed;left:12px;bottom:12px;width:calc(86vw - 12px);box-sizing:border-box;z-index:200;background:#FFCB00;color:#000;padding:12px 14px;border-radius:14px;font:600 16px/1.3 -apple-system,sans-serif;pointer-events:none';
  body.style.cssText = 'margin:6px 0 0;font:12px/1.45 ui-monospace,monospace;white-space:pre-wrap'; box.append(head, body); document.body.append(box);
  addEventListener('resize', function () { resized++; });
  var at = -1, spent = 0, gaps = [], last = 0, y = scrollY, moved = 0, rows = [], done = false, shown = 0;
  function middle(a) { return a.length ? a.slice().sort(function (p, q) { return p - q; })[a.length >> 1] : 0; }
  function pad(s, n) { s = String(s); while (s.length < n) s = s.length && isNaN(parseFloat(s)) ? s + ' ' : ' ' + s; return s; }
  function next() {
    if (at >= 0) {
      var total = gaps.reduce(function (a, b) { return a + b; }, 0);
      rows.push(pad(at + 1 + ' ' + tests[at].name, 9).padEnd(9) + pad(Math.round(gaps.length / total * 1000), 4) + pad(Math.round(Math.max.apply(0, gaps.concat(0))), 6) + pad(Math.round(100 * gaps.filter(function (g) { return g > 25; }).length / Math.max(1, gaps.length)), 5) + pad(middle(lab.cpu).toFixed(1), 6) + pad(Math.round(middle(lab.gpu)), 5) + pad(resized, 4));
    }
    at++; spent = 0; gaps = []; lab.cpu.length = lab.gpu.length = 0; resized = 0; last = 0;
    if (at < tests.length) { lab.set(tests[at]); head.textContent = 'Test ' + (at + 1) + ' of ' + tests.length + '. Keep scrolling up and down.'; return; }
    done = true; lab.set(tests[0]); head.textContent = 'Done. Please send a screenshot of this, and the number that felt smoothest.';
    body.textContent = 'test     fps worst late  draw  gpu bar\n' + rows.join('\n') + '\n' + lab.about() + ' | ' + innerWidth + 'x' + innerHeight + ' | ' + (navigator.userAgent.match(/Version\/\S+|Chrome\/\d+/) || [''])[0];
  }
  function tick(now) {
    if (done) return; requestAnimationFrame(tick); lab.poll();
    if (scrollY !== y) { y = scrollY; moved = now; }
    if (last && now - moved < 250) { gaps.push(now - last); spent += now - last; }      // only while the page is moving
    last = now; if (spent > SECONDS * 1000) return next();
    var left = Math.ceil(SECONDS - spent / 1000); if (left !== shown) { shown = left; body.textContent = left + ' seconds left. Notice which number feels smoothest.'; }
  }
  window.PickUpHall.ready.then(function () { setTimeout(function () { next(); requestAnimationFrame(tick); }, 1200); });
})();
