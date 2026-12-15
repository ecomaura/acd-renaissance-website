/* ACD Renaissance v1.0.0 */
(function () {
  var d = document, b = d.body;
  requestAnimationFrame(function () { b.classList.add('ready'); });
  window.addEventListener('pageshow', function (e) { if (e.persisted) { b.classList.remove('leaving'); b.classList.add('ready'); } });

  var hdr = d.getElementById('hdr'), pg = d.getElementById('progress');
  function onScroll() {
    var y = window.scrollY, h = d.documentElement.scrollHeight - window.innerHeight;
    hdr.classList.toggle('stuck', y > 20);
    pg.style.width = (h > 0 ? y / h * 100 : 0) + '%';
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  var burger = d.getElementById('burger'), nav = d.getElementById('nav');
  function menu(open) {
    nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    b.style.overflow = open ? 'hidden' : '';
  }
  burger.addEventListener('click', function () { menu(!nav.classList.contains('open')); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') menu(false); });
  window.addEventListener('resize', function () { if (window.innerWidth > 1080) menu(false); });

  // page transitions
  d.addEventListener('click', function (e) {
    var a = e.target.closest('a'); if (!a) return;
    var u = a.getAttribute('href');
    if (!u || a.target === '_blank' || /^(#|mailto:|tel:|https?:)/.test(u) || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); menu(false); b.classList.add('leaving');
    setTimeout(function () { location.href = u; }, 230);
  });

  // reveal on scroll
  var els = d.querySelectorAll('[data-r]');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });

  // counters
  var cs = d.querySelectorAll('[data-count]');
  if (cs.length && 'IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (!x.isIntersecting) return; co.unobserve(x.target);
        var el = x.target, to = +el.dataset.count, t0 = performance.now();
        (function step(t) {
          var p = Math.min((t - t0) / 1400, 1);
          el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
          if (p < 1) requestAnimationFrame(step); else el.textContent = to + '+';
        })(t0);
      });
    }, { threshold: .6 });
    cs.forEach(function (c) { co.observe(c); });
  }

  // product filter
  var f = d.querySelector('.filters');
  if (f) f.addEventListener('click', function (e) {
    var btn = e.target.closest('button'); if (!btn) return;
    f.querySelectorAll('button').forEach(function (x) { x.classList.toggle('on', x === btn); });
    d.querySelectorAll('#pgrid .pc').forEach(function (c) {
      var show = btn.dataset.f === 'all' || c.dataset.cat.split(' ').indexOf(btn.dataset.f) > -1;
      c.classList.toggle('hide', !show);
      if (show) { c.classList.add('in'); c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); }
    });
  });

  // enquiry form -> WhatsApp
  var form = d.getElementById('enq');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var n = form.elements['name'], m = form.elements['msg'], ok = true;
    [n, m].forEach(function (x) { var bad = !x.value.trim(); x.classList.toggle('bad', bad); if (bad) ok = false; });
    var note = d.getElementById('fmsg');
    if (!ok) { note.textContent = 'Please fill in your name and message.'; return; }
    var t = 'Hello ACD Renaissance,\nName: ' + n.value.trim() + '\nCompany: ' + (form.company.value.trim() || '-') +
      '\nInterest: ' + form.interest.value + '\n\n' + m.value.trim();
    window.open('https://wa.me/918411935923?text=' + encodeURIComponent(t), '_blank', 'noopener');
    note.textContent = 'Opening WhatsApp...';
  });
})();
