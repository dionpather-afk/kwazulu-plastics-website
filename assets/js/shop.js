/* KwaZulu Plastics — online shop: cart, product pages, shop filters, checkout and order confirmation.
   Preview mode (GitHub Pages): payment is simulated and nothing leaves the browser except a WhatsApp/email the customer sends.
   Live mode (Xneelo): checkout posts to api/order.php, which saves the order and returns the PayFast form. */
(function () {
  'use strict';
  var MODE = document.documentElement.getAttribute('data-mode') || 'preview';
  var CART_KEY = 'kzp-cart-v2', ORDER_KEY = 'kzp-last-order-v2';
  var DATA = null, memCart = [], memOrder = null;

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function money(n) { return 'R' + Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }
  function store(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || 'null'); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { if (v === undefined) return k === CART_KEY ? memCart : memOrder; if (k === CART_KEY) memCart = v; else memOrder = v; } }

  // ---------- data
  function load(cb) {
    if (DATA) return cb(DATA);
    fetch('assets/data/products.json', { cache: 'no-cache' }).then(function (r) { return r.json(); })
      .then(function (d) { DATA = d; cb(d); }).catch(function () { DATA = { items: {}, delivery: [] }; cb(DATA); });
  }

  // ---------- cart model: [{sku, qty}]
  function cart() { var c = store(CART_KEY); return Array.isArray(c) ? c : []; }
  function saveCart(c) { store(CART_KEY, c); renderCount(); renderDrawer(); }
  function lines() {
    return cart().map(function (l) { var it = DATA && DATA.items[l.sku]; return it ? { sku: l.sku, qty: l.qty, it: it, total: it.price * l.qty } : null; })
      .filter(Boolean);
  }
  function subtotal() { return lines().reduce(function (a, l) { return a + l.total; }, 0); }
  function add(sku, qty) {
    qty = Math.max(1, Math.min(999, parseInt(qty, 10) || 1));
    var c = cart(), f = c.filter(function (l) { return l.sku === sku; })[0];
    if (f) f.qty = Math.min(999, f.qty + qty); else c.push({ sku: sku, qty: qty });
    saveCart(c);
  }
  function setQty(sku, qty) {
    var c = cart().map(function (l) { if (l.sku === sku) l.qty = Math.max(0, Math.min(999, qty)); return l; }).filter(function (l) { return l.qty > 0; });
    saveCart(c);
  }
  function renderCount() {
    var n = cart().reduce(function (a, l) { return a + l.qty; }, 0);
    $$('[data-cart-count]').forEach(function (b) { b.textContent = n > 99 ? '99+' : n; b.hidden = n === 0; });
  }

  // ---------- drawer
  var drawer = $('#cart'), bg = $('.drawer-bg'), lastFocus = null;
  function openDrawer() {
    if (!drawer) return; lastFocus = document.activeElement;
    load(function () { renderDrawer(); drawer.classList.add('open'); drawer.setAttribute('aria-hidden', 'false'); bg.hidden = false; document.body.classList.add('no-scroll');
      var b = $('[data-cart-close]', drawer); if (b) b.focus(); });
  }
  function closeDrawer() {
    if (!drawer) return; drawer.classList.remove('open'); drawer.setAttribute('aria-hidden', 'true'); bg.hidden = true; document.body.classList.remove('no-scroll');
    if (lastFocus) lastFocus.focus();
  }
  function renderDrawer() {
    if (!drawer || !DATA) return;
    var L = lines(), body = $('[data-cart-lines]', drawer), foot = $('[data-cart-foot]', drawer);
    if (!L.length) {
      body.innerHTML = '<div class="empty-cart"><p>Your cart is empty.</p><a class="btn btn-primary" href="products.html">Start shopping</a></div>';
      foot.innerHTML = ''; return;
    }
    body.innerHTML = L.map(function (l) {
      return '<div class="cline"><img src="' + esc(l.it.img) + '" alt="" width="80" height="60"><div class="cline-info"><a href="' + esc(l.it.slug) + '.html">' + esc(l.it.name) + '</a>' +
        '<small>' + esc(l.it.size) + ' · ' + esc(l.sku) + '</small><div class="qty sm"><button type="button" data-cq="-1" data-sku="' + esc(l.sku) + '" aria-label="Less">−</button>' +
        '<span>' + l.qty + '</span><button type="button" data-cq="1" data-sku="' + esc(l.sku) + '" aria-label="More">+</button></div></div>' +
        '<div class="cline-r"><b>' + money(l.total) + '</b><button type="button" class="link-rm" data-rm="' + esc(l.sku) + '">Remove</button></div></div>';
    }).join('');
    var st = subtotal();
    foot.innerHTML = '<div class="sum-row"><span>Subtotal</span><b>' + money(st) + '</b></div>' +
      (DATA.freeOver ? '<p class="fine">' + (st >= DATA.freeOver ? '✓ Free Durban delivery unlocked' : 'Spend ' + money(DATA.freeOver - st) + ' more for free Durban delivery') + '</p>' : '') +
      (DATA.demo ? '<p class="fine">Indicative prices. We confirm your final price.</p>' : '') +
      '<a class="btn btn-primary btn-block btn-lg" href="checkout.html">Checkout</a>' +
      '<a class="btn btn-wa btn-block" target="_blank" rel="noopener" href="' + waOrderLink() + '">Send this cart on WhatsApp</a>';
  }
  function waOrderLink(extra) {
    var t = ['*Order enquiry — KwaZulu Plastics website*', ''];
    lines().forEach(function (l, i) { t.push((i + 1) + '. ' + l.it.name + ' ' + l.it.size + ' (' + l.sku + ') × ' + l.qty); });
    if (extra) t.push('', extra);
    return 'https://wa.me/' + ((DATA && DATA.wa) || '27836600466') + '?text=' + encodeURIComponent(t.join('\n'));
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-cart-open],[data-cart-close],[data-cq],[data-rm],[data-add-sku]');
    if (!t) return;
    if (t.hasAttribute('data-cart-open')) { e.preventDefault(); openDrawer(); }
    else if (t.hasAttribute('data-cart-close')) closeDrawer();
    else if (t.hasAttribute('data-cq')) { var s = t.getAttribute('data-sku'), c = cart().filter(function (l) { return l.sku === s; })[0]; if (c) setQty(s, c.qty + parseInt(t.getAttribute('data-cq'), 10)); }
    else if (t.hasAttribute('data-rm')) setQty(t.getAttribute('data-rm'), 0);
    else if (t.hasAttribute('data-add-sku')) { var sku = t.getAttribute('data-add-sku'); load(function () { add(sku, 1); added(t); }); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && drawer && drawer.classList.contains('open')) closeDrawer(); });

  var toast = $('.toast'), tt;
  function added(btn, name) {
    if (btn) { btn.classList.add('pop'); setTimeout(function () { btn.classList.remove('pop'); }, 500); }
    var cb = $('.cart-btn'); if (cb) { cb.classList.remove('bump'); void cb.offsetWidth; cb.classList.add('bump'); }
    if (toast) {
      toast.innerHTML = '✓ Added to cart <button type="button" class="toast-link" data-cart-open>View cart</button>';
      toast.hidden = false; clearTimeout(tt); tt = setTimeout(function () { toast.hidden = true; }, 3500);
    }
  }

  // ---------- product page
  var pinfo = $('[data-product]');
  if (pinfo) load(function (d) {
    var price = $('[data-price]', pinfo), skuEl = $('[data-sku]', pinfo), qty = $('[data-qty-input]', pinfo);
    function sel() { var r = $('input[name=size]:checked', pinfo); return r ? r.value : null; }
    function upd() { var it = d.items[sel()]; if (it) { price.textContent = money(it.price); } skuEl.textContent = sel() || ''; }
    $$('input[name=size]', pinfo).forEach(function (r) { r.addEventListener('change', upd); });
    $$('[data-step]', pinfo).forEach(function (b) { b.addEventListener('click', function () { qty.value = Math.max(1, Math.min(999, (parseInt(qty.value, 10) || 1) + parseInt(b.getAttribute('data-step'), 10))); }); });
    var addBtn = $('[data-add-selected]', pinfo), buy = $('[data-buy-now]', pinfo);
    if (addBtn) addBtn.addEventListener('click', function () { add(sel(), qty.value); added(addBtn); });
    if (buy) buy.addEventListener('click', function () { add(sel(), qty.value); window.location.href = 'checkout.html'; });
    upd();
  });

  // ---------- shop: filter, search, sort
  var grid = $('[data-shop-grid]');
  if (grid) {
    var cards = $$('.pcard', grid), q = $('[data-shop-search]'), sortSel = $('[data-shop-sort]'), cat = 'all';
    try { var pc = new URLSearchParams(location.search).get('cat'); if (pc && $('[data-filter="' + pc + '"]')) cat = pc; var pq = new URLSearchParams(location.search).get('q'); if (pq) q.value = pq; } catch (e) {}
    function apply() {
      var term = (q.value || '').trim().toLowerCase().replace(/\s+/g, ' '), n = 0;
      var t2 = term.replace(/\s/g, '');
      cards.forEach(function (c) {
        var hay = c.getAttribute('data-name') + ' ' + c.getAttribute('data-skus');
        var ok = (cat === 'all' || c.getAttribute('data-cat') === cat) && (!term || hay.indexOf(term) > -1 || hay.replace(/\s/g, '').indexOf(t2) > -1);
        c.hidden = !ok; if (ok) { n++; c.classList.add('in'); }
      });
      $('[data-shop-count]').textContent = n + ' product' + (n === 1 ? '' : 's');
      $('[data-shop-empty]').hidden = n > 0;
      $$('[data-filter]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-filter') === cat ? 'true' : 'false'); });
    }
    $$('[data-filter]').forEach(function (b) { b.addEventListener('click', function () { cat = b.getAttribute('data-filter'); apply();
      try { history.replaceState(null, '', cat === 'all' ? 'products.html' : 'products.html?cat=' + cat); } catch (e) {} }); });
    q.addEventListener('input', apply);
    sortSel.addEventListener('change', function () {
      var v = sortSel.value, arr = cards.slice();
      if (v === 'low' || v === 'high') arr.sort(function (a, b) { var pa = +a.getAttribute('data-price') || 1e9, pb = +b.getAttribute('data-price') || 1e9; return v === 'low' ? pa - pb : pb - pa; });
      if (v === 'az') arr.sort(function (a, b) { return a.getAttribute('data-name').localeCompare(b.getAttribute('data-name')); });
      arr.forEach(function (c) { grid.appendChild(c); });
    });
    apply();
  }

  // ---------- checkout
  var co = $('[data-checkout]');
  if (co) load(function (d) {
    if (!lines().length) { co.hidden = true; $('[data-co-empty]').hidden = false; return; }
    var step = 1;
    function ship() { var r = $('input[name=ship]:checked', co); return d.delivery.filter(function (x) { return x.id === (r ? r.value : 'collect'); })[0] || d.delivery[0]; }
    function fee() { var s = ship(); if (s.fee === null) return null; if (s.id === 'durban' && d.freeOver && subtotal() >= d.freeOver) return 0; return s.fee; }
    function totals() {
      var st = subtotal(), f = fee();
      return { sub: st, fee: f, total: st + (f || 0), quote: f === null };
    }
    function summary() {
      $('[data-sum-lines]', co).innerHTML = lines().map(function (l) {
        return '<div class="sline"><img src="' + esc(l.it.img) + '" alt="" width="64" height="48"><span>' + esc(l.it.name) + '<small>' + esc(l.it.size) + ' × ' + l.qty + '</small></span><b>' + money(l.total) + '</b></div>';
      }).join('');
      var t = totals();
      $('[data-sum-totals]', co).innerHTML = '<div class="sum-row"><span>Subtotal</span><b>' + money(t.sub) + '</b></div>' +
        '<div class="sum-row"><span>' + esc(ship().name.replace('Delivery — ', 'Delivery: ')) + '</span><b>' + (t.quote ? 'To be quoted' : (t.fee ? money(t.fee) : 'Free')) + '</b></div>' +
        '<div class="sum-row total"><span>Total' + (t.quote ? ' (excl. delivery)' : '') + '</span><b>' + money(t.total) + '</b></div>';
      $('[data-quote-note]', co).hidden = !t.quote;
      var pf = $('input[name=pay][value=payfast]', co), eft = $('input[name=pay][value=eft]', co);
      [pf, eft].forEach(function (x) { x.disabled = t.quote; x.closest('label').classList.toggle('off', t.quote); });
      if (t.quote) $('input[name=pay][value=whatsapp]', co).checked = true;
      $('[data-address]', co).hidden = ship().id === 'collect';
      var pay = ($('input[name=pay]:checked', co) || {}).value;
      $('[data-place]', co).textContent = pay === 'payfast' ? 'Pay ' + money(t.total) + ' securely' : (pay === 'whatsapp' ? 'Send order on WhatsApp' : 'Place order');
    }
    function check(n) {
      var ok = true;
      function req(id, test) { var el = $('#' + id, co), good = test((el.value || '').trim()); el.closest('div').classList.toggle('invalid', !good); if (!good && ok) { ok = false; el.focus(); } }
      if (n === 1) {
        req('c-name', function (v) { return v.length > 1; });
        req('c-phone', function (v) { return v.replace(/\D/g, '').length >= 9; });
        req('c-email', function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); });
      }
      if (n === 2 && ship().id !== 'collect') { req('c-street', function (v) { return v.length > 3; }); req('c-city', function (v) { return v.length > 1; }); }
      if (n === 3) { var a = $('[data-agree]', co).checked; $('[data-agree-err]', co).style.display = a ? 'none' : 'block'; if (!a) ok = false; }
      return ok;
    }
    function go(n) {
      if (n > step && !check(step)) return;
      step = n;
      $$('[data-panel]', co).forEach(function (p) { p.hidden = +p.getAttribute('data-panel') !== n; });
      $$('[data-steps] li', co).forEach(function (li, i) { li.classList.toggle('on', i < n); });
      var p = $('[data-panel="' + n + '"]', co); p.scrollIntoView({ behavior: 'smooth', block: 'start' });
      var f = p.querySelector('input:not([type=radio]):not([type=checkbox])'); if (f && n === 1) f.focus();
    }
    $$('[data-next]', co).forEach(function (b) { b.addEventListener('click', function () { go(+b.getAttribute('data-next')); }); });
    co.addEventListener('change', summary);
    summary();

    function val(id) { return ($('#' + id, co).value || '').trim(); }
    function buildOrder(status) {
      var now = new Date(), ref = 'KZP-' + now.toISOString().slice(2, 10).replace(/-/g, '') + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
      var t = totals(), s = ship();
      return { ref: ref, at: now.toISOString(), status: status, pay: ($('input[name=pay]:checked', co) || {}).value,
        ship: { id: s.id, name: s.name }, fee: t.fee, sub: t.sub, total: t.total, quote: t.quote,
        cust: { name: val('c-name'), company: val('c-company'), phone: val('c-phone'), email: val('c-email'), vat: val('c-vat'),
          street: val('c-street'), suburb: val('c-suburb'), city: val('c-city'), postal: val('c-postal'), notes: val('c-notes') },
        lines: lines().map(function (l) { return { sku: l.sku, name: l.it.name, size: l.it.size, qty: l.qty, price: l.it.price, total: l.total, img: l.it.img }; }) };
    }
    function orderText(o) {
      var t = ['*New website order ' + o.ref + '*', ''];
      o.lines.forEach(function (l, i) { t.push((i + 1) + '. ' + l.name + ' ' + l.size + ' (' + l.sku + ') × ' + l.qty + ' = ' + money(l.total)); });
      t.push('', 'Subtotal: ' + money(o.sub), o.ship.name + ': ' + (o.quote ? 'please quote' : (o.fee ? money(o.fee) : 'Free')), 'Total: ' + money(o.total) + (o.quote ? ' + delivery' : ''), '');
      t.push('Name: ' + o.cust.name); if (o.cust.company) t.push('Company: ' + o.cust.company);
      t.push('Mobile: ' + o.cust.phone, 'Email: ' + o.cust.email); if (o.cust.vat) t.push('VAT no: ' + o.cust.vat);
      if (o.ship.id !== 'collect') t.push('Address: ' + [o.cust.street, o.cust.suburb, o.cust.city, o.cust.postal].filter(Boolean).join(', '));
      if (o.cust.notes) t.push('Notes: ' + o.cust.notes);
      t.push('Payment: ' + ({ payfast: 'PayFast (card / Instant EFT)', eft: 'Bank transfer (EFT)', whatsapp: 'To be arranged' })[o.pay]);
      return t.join('\n');
    }
    function finish(o) { store(ORDER_KEY, o); saveCart([]); window.location.href = 'order-complete.html'; }

    var modal = $('[data-modal]'), pending = null;
    if (modal) {
      $('[data-modal-close]', modal).addEventListener('click', function () { modal.hidden = true; });
      $('[data-modal-ok]', modal).addEventListener('click', function () { if (pending) { pending.status = 'paid'; finish(pending); } });
    }
    co.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!check(1)) return go(1);
      if (!check(2)) return go(2);
      if (!check(3)) return;
      var pay = ($('input[name=pay]:checked', co) || {}).value;
      var o = buildOrder(pay === 'payfast' ? 'awaiting_payment' : (pay === 'eft' ? 'awaiting_eft' : (totals().quote ? 'awaiting_quote' : 'awaiting_confirmation')));
      if (MODE === 'live') {
        // Live (Xneelo): the server saves the order and returns PayFast fields to post. Built in phase 2.
        fetch('api/order.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(o) })
          .then(function (r) { return r.json(); }).then(function (res) {
            if (res.payfast) { var f = document.createElement('form'); f.method = 'post'; f.action = res.payfast.url;
              Object.keys(res.payfast.fields).forEach(function (k) { var i = document.createElement('input'); i.type = 'hidden'; i.name = k; i.value = res.payfast.fields[k]; f.appendChild(i); });
              document.body.appendChild(f); store(ORDER_KEY, Object.assign(o, { ref: res.ref })); saveCart([]); f.submit(); }
            else finish(Object.assign(o, { ref: res.ref || o.ref }));
          }).catch(function () { alert('Sorry, something went wrong. Please WhatsApp us your order.'); });
        return;
      }
      if (pay === 'payfast') { pending = o; modal.hidden = false; $('[data-modal-ok]', modal).focus(); return; }
      if (pay === 'whatsapp') { window.open('https://wa.me/' + d.wa + '?text=' + encodeURIComponent(orderText(o)), '_blank', 'noopener'); }
      finish(o);
    });
  });

  // ---------- order complete
  var done = $('[data-done]');
  if (done) {
    var o = store(ORDER_KEY);
    if (!o || !o.ref) { $('[data-done-empty]').hidden = false; }
    else {
      done.hidden = false;
      $('[data-ref]', done).textContent = o.ref;
      var st = { paid: 'Paid — thank you', awaiting_eft: 'Awaiting bank transfer', awaiting_quote: 'Awaiting delivery quote', awaiting_confirmation: 'Sent to our sales team', awaiting_payment: 'Awaiting payment' }[o.status] || 'Received';
      $('[data-status]', done).textContent = st;
      $('[data-done-lines]', done).innerHTML = o.lines.map(function (l) { return '<div class="sline"><img src="' + esc(l.img) + '" alt="" width="64" height="48"><span>' + esc(l.name) + '<small>' + esc(l.size) + ' · ' + esc(l.sku) + ' × ' + l.qty + '</small></span><b>' + money(l.total) + '</b></div>'; }).join('');
      $('[data-done-totals]', done).innerHTML = '<div class="sum-row"><span>' + esc(o.ship.name) + '</span><b>' + (o.quote ? 'To be quoted' : (o.fee ? money(o.fee) : 'Free')) + '</b></div><div class="sum-row total"><span>Total</span><b>' + money(o.total) + '</b></div>';
      var steps = [];
      if (o.status === 'paid') steps.push('Your payment was received. A receipt is emailed to ' + esc(o.cust.email) + '.');
      if (o.status === 'awaiting_eft') steps.push('We email our banking details to ' + esc(o.cust.email) + '. Use <b>' + esc(o.ref) + '</b> as your payment reference.');
      if (o.status === 'awaiting_quote') steps.push('We work out the courier cost for long lengths to ' + esc(o.cust.city || 'you') + ' and WhatsApp you a final total.');
      if (o.status === 'awaiting_confirmation') steps.push('Our sales team checks stock and confirms your order with you on WhatsApp.');
      steps.push(o.ship.id === 'collect' ? 'We WhatsApp you on ' + esc(o.cust.phone) + ' when your order is ready to collect at 81 Sphiwe Zuma Avenue, Umbilo.' : 'We confirm a delivery day with you on ' + esc(o.cust.phone) + '.');
      $('[data-next-steps]', done).innerHTML = steps.map(function (x) { return '<li>' + x + '</li>'; }).join('');
      load(function (d) { $('[data-done-wa]', done).href = 'https://wa.me/' + d.wa + '?text=' + encodeURIComponent('Hi KwaZulu Plastics, about my website order ' + o.ref + ':'); });
    }
  }

  load(function () { renderCount(); renderDrawer(); });
  renderCount();
})();
