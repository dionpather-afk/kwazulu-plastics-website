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

/* ---- Order list (v1.1): kept only in this browser, sent via WhatsApp or email ---- */
(function () {
  'use strict';
  var WA_NUMBER = '27836600466';
  var SALES_EMAIL = 'sales@kwazuluplastics.co.za';
  var KEY = 'kzp-order-v1';
  var mem = [];
  function load() { try { var v = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(v) ? v : []; } catch (e) { return mem; } }
  function save(list) { mem = list; try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {} updateCount(); }
  function clean(s, n) { return String(s == null ? '' : s).replace(/[\u0000-\u001f]/g, ' ').slice(0, n); }
  function updateCount() {
    var n = load().filter(function (l) { return l.p; }).length;
    document.querySelectorAll('[data-order-count]').forEach(function (b) { b.textContent = n; b.hidden = n === 0; });
  }
  var toast = document.querySelector('.toast'), tt;
  function showToast(msg) {
    if (!toast) return;
    toast.textContent = msg + ' ';
    var a = document.createElement('a'); a.href = 'order.html'; a.textContent = 'View order →'; toast.appendChild(a);
    toast.hidden = false; clearTimeout(tt); tt = setTimeout(function () { toast.hidden = true; }, 4000);
  }

  // "Add to order" buttons on product pages
  document.querySelectorAll('[data-add]').forEach(function (b) {
    b.addEventListener('click', function () {
      var name = clean(b.getAttribute('data-add'), 120), list = load();
      var found = list.filter(function (l) { return l.p === name; })[0];
      if (found) { found.q = String((parseInt(found.q, 10) || 0) + 1); } else { list.push({ p: name, s: '', q: '1' }); }
      save(list);
      b.textContent = '✓ Added'; b.classList.add('added');
      setTimeout(function () { b.textContent = '+ Add to order'; b.classList.remove('added'); }, 1800);
      showToast(name + ' added to your order.');
    });
  });
  updateCount();

  // Order page
  var form = document.getElementById('order-form');
  if (!form) return;
  var box = document.getElementById('order-lines');
  var uid = 0;
  function lineHTML(id) {
    return '<div class="f-prod"><label for="p' + id + '">Product</label><input id="p' + id + '" list="product-list" maxlength="120" placeholder="e.g. PVC pipes"></div>' +
           '<div><label for="s' + id + '">Size / details</label><input id="s' + id + '" maxlength="80" placeholder="e.g. 110mm x 6m"></div>' +
           '<div><label for="q' + id + '">Qty</label><input id="q' + id + '" type="number" min="1" step="1" inputmode="numeric"></div>' +
           '<button type="button" class="rm" aria-label="Remove this item">×</button>';
  }
  function addLine(l, focus) {
    var id = ++uid, row = document.createElement('div');
    row.className = 'order-line'; row.innerHTML = lineHTML(id);
    row.querySelector('#p' + id).value = l ? clean(l.p, 120) : '';
    row.querySelector('#s' + id).value = l ? clean(l.s, 80) : '';
    row.querySelector('#q' + id).value = l ? clean(l.q, 6) : '';
    row.querySelector('.rm').addEventListener('click', function () { row.remove(); if (!box.children.length) addLine(); sync(); });
    row.addEventListener('input', sync);
    box.appendChild(row);
    if (focus) row.querySelector('input').focus();
  }
  function read() {
    return Array.prototype.map.call(box.querySelectorAll('.order-line'), function (r) {
      var i = r.querySelectorAll('input');
      return { p: clean(i[0].value.trim(), 120), s: clean(i[1].value.trim(), 80), q: clean(i[2].value.trim(), 6) };
    });
  }
  function sync() { save(read().filter(function (l) { return l.p || l.s || l.q; })); }

  // Pre-fill from ?item= as well as saved list
  var start = load();
  try { var it = new URLSearchParams(location.search).get('item'); if (it && !start.some(function (l) { return l.p === it; })) start.push({ p: clean(it, 120), s: '', q: '1' }); } catch (e) {}
  if (start.length) start.forEach(function (l) { addLine(l); }); else { addLine(); addLine(); }
  sync();

  document.getElementById('add-line').addEventListener('click', function () { addLine(null, true); });
  document.getElementById('clear-order').addEventListener('click', function () {
    box.innerHTML = ''; addLine(); addLine(); save([]);
  });

  function field(id) { return document.getElementById(id); }
  function check() {
    var ok = true;
    [['o-name', function (v) { return !!v; }],
     ['o-phone', function (v) { return v.replace(/\D/g, '').length >= 9; }],
     ['o-email', function (v) { return !v || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); }]].forEach(function (c) {
      var el = field(c[0]), good = c[1](el.value.trim());
      el.closest('div').classList.toggle('invalid', !good); if (!good) ok = false;
    });
    var lines = read().filter(function (l) { return l.p && parseInt(l.q, 10) > 0; });
    form.classList.toggle('lines-invalid', lines.length === 0);
    if (!lines.length) ok = false;
    if (!ok) { var f = form.querySelector('.invalid input') || (lines.length ? null : box.querySelector('input')); if (f) f.focus(); }
    return ok ? lines : null;
  }
  function message(lines) {
    var out = ['*New order — KwaZulu Plastics website*', ''];
    lines.forEach(function (l, i) { out.push((i + 1) + '. ' + l.p + (l.s ? ' — ' + l.s : '') + ' × ' + l.q); });
    out.push('');
    out.push('Name: ' + field('o-name').value.trim());
    if (field('o-company').value.trim()) out.push('Company: ' + field('o-company').value.trim());
    out.push('Phone: ' + field('o-phone').value.trim());
    if (field('o-email').value.trim()) out.push('Email: ' + field('o-email').value.trim());
    out.push('Collection/delivery: ' + field('o-method').value);
    if (field('o-area').value.trim()) out.push('Address/area: ' + field('o-area').value.trim());
    if (field('o-notes').value.trim()) out.push('Notes: ' + field('o-notes').value.trim());
    out.push(''); out.push('Please confirm stock, price and delivery. Thank you.');
    return out.join('\n');
  }
  function summary(lines) {
    var s = document.getElementById('order-summary');
    s.hidden = false; s.textContent = 'Opening your message with ' + lines.length + ' item' + (lines.length > 1 ? 's' : '') + '. Press send in WhatsApp or your email app to finish.';
  }
  document.getElementById('send-wa').addEventListener('click', function () {
    var lines = check(); if (!lines) return; summary(lines);
    window.open('https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(message(lines)), '_blank', 'noopener');
  });
  document.getElementById('send-email').addEventListener('click', function () {
    var lines = check(); if (!lines) return; summary(lines);
    window.location.href = 'mailto:' + SALES_EMAIL + '?subject=' + encodeURIComponent('Website order — ' + field('o-name').value.trim()) + '&body=' + encodeURIComponent(message(lines));
  });
})();
