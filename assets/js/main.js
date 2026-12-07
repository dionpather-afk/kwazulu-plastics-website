/* KwaZulu Plastics — site behaviour. No tracking, no cookies, no data stored. */
(function () {
  'use strict';
  var WA_NUMBER = '27836600466';                    // Jay (Sales) — confirm WhatsApp number with client
  var SALES_EMAIL = 'sales@kwazuluplastics.co.za';

  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  if (btn) {
    btn.addEventListener('click', function () {
      var open = document.body.classList.toggle('menu-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('menu-open')) {
        document.body.classList.remove('menu-open');
        btn.setAttribute('aria-expanded', 'false');
        btn.focus();
      }
    });
  }

  // Reveal on scroll
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.1 });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add('in'); });
  }

  // Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // Pre-fill the quote form from ?item=...
  var params;
  try { params = new URLSearchParams(window.location.search); } catch (e) { params = null; }
  var item = params ? params.get('item') : null;
  var prodField = document.getElementById('q-products');
  if (item && prodField && !prodField.value) {
    prodField.value = String(item).slice(0, 120) + ' — quantity: \nSize: ';
  }

  // Forms: validate, then open WhatsApp or email with the message filled in
  document.querySelectorAll('form[data-msg]').forEach(function (form) {
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    form.querySelectorAll('[data-send]').forEach(function (b) {
      b.addEventListener('click', function () {
        var ok = true, lines = [form.getAttribute('data-msg'), ''];
        form.querySelectorAll('[data-label]').forEach(function (f) {
          var wrap = f.closest('div');
          var val = (f.value || '').trim();
          var bad = (f.required && !val) ||
                    (f.type === 'email' && val && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val)) ||
                    (f.type === 'tel' && val && val.replace(/\D/g, '').length < 9);
          if (wrap) wrap.classList.toggle('invalid', !!bad);
          if (bad) ok = false;
          if (val) lines.push(f.getAttribute('data-label') + ': ' + val);
        });
        if (!ok) {
          var first = form.querySelector('.invalid input, .invalid textarea, .invalid select');
          if (first) first.focus();
          return;
        }
        var text = lines.join('\n');
        var url;
        if (b.getAttribute('data-send') === 'email') {
          url = 'mailto:' + SALES_EMAIL + '?subject=' + encodeURIComponent('Website enquiry — KwaZulu Plastics') + '&body=' + encodeURIComponent(text);
          window.location.href = url;
        } else {
          url = 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(text);
          window.open(url, '_blank', 'noopener');
        }
      });
    });
  });
})();
