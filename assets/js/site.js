// Shaya-Tech 3.0 — dependency-free behaviour: header, menu, practice router, AI estimate, sample tabs, quote tool, inquiry form.
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // header: border on scroll + mobile menu
  var head = document.querySelector('.site-head');
  var btn = document.querySelector('.menu-btn');
  if (head) {
    var onScroll = function () { head.classList.toggle('scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
  if (head && btn) {
    btn.addEventListener('click', function () {
      var open = head.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    head.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () { head.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); });
    });
  }

  // hero sheet: values fill in once
  var sheet = document.querySelector('[data-sheet]');
  if (sheet) {
    setTimeout(function () { sheet.classList.add('go'); }, reduce ? 0 : 300);
  }


  // practice router (hero): WAI-ARIA tabs + highlighted node on the route
  document.querySelectorAll('[data-router]').forEach(function (root) {
    var tabs = Array.prototype.slice.call(root.querySelectorAll('[role=tab]'));
    var nodes = root.querySelectorAll('.nd');
    function pick(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      nodes.forEach(function (n) { n.classList.toggle('on', n.getAttribute('data-n') === tab.getAttribute('data-node')); });
      if (focus) tab.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { pick(t, false); });
      t.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        else if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (e.key === 'Home') n = tabs[0];
        else if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); pick(n, true); }
      });
    });
    nodes.forEach(function (n) {
      n.style.cursor = 'pointer';
      n.addEventListener('click', function () { pick(tabs[+n.getAttribute('data-n')], false); });
    });
    pick(tabs[0], false);
  });

  // AI time-saving estimate (local only, indicative)
  var calc = document.querySelector('[data-calc]');
  if (calc) {
    var cl = document.documentElement.lang === 'en' ? 'en-GB' : 'it-IT';
    var eur = new Intl.NumberFormat(cl, { style: 'currency', currency: 'EUR', maximumFractionDigits: 0, useGrouping: 'always' });
    var n0 = new Intl.NumberFormat(cl, { maximumFractionDigits: 0, useGrouping: 'always' });
    var n1 = new Intl.NumberFormat(cl, { minimumFractionDigits: 1, maximumFractionDigits: 1 });
    var inp = {}; calc.querySelectorAll('[data-i]').forEach(function (el) { inp[el.getAttribute('data-i')] = el; });
    var out = function (k) { return calc.querySelector('[data-o="' + k + '"]'); };
    var res = function (k) { return calc.querySelector('[data-r="' + k + '"]'); };
    var upd = function () {
      var h = +inp.h.value, p = +inp.p.value, sh = +inp.s.value / 100, r = +inp.r.value;
      out('h').textContent = h; out('p').textContent = p; out('s').textContent = Math.round(sh * 100) + '%'; out('r').textContent = r;
      var hours = h * p * sh * 46;
      res('hours').textContent = n0.format(hours);
      res('value').textContent = eur.format(hours * r);
      res('weeks').textContent = n1.format(hours / 40);
    };
    calc.addEventListener('input', upd); upd();
  }

  // sample tabs (WAI-ARIA tabs, URL hash reflects the open tab)
  document.querySelectorAll('[data-tabs]').forEach(function (root) {
    var tabs = Array.prototype.slice.call(root.querySelectorAll('[role=tab]'));
    function select(tab, focus, push) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
      if (push && history.replaceState) history.replaceState(null, '', '#' + tab.dataset.hash);
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t, false, true); });
      t.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        else if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (e.key === 'Home') n = tabs[0];
        else if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true, true); }
      });
    });
    var h = location.hash.replace('#', '');
    var start = tabs.filter(function (t) { return t.dataset.hash === h; })[0];
    if (start) { select(start, false, false); root.closest('section').scrollIntoView(); }
  });

  // quote comparison tool (runs locally; nothing is sent anywhere)
  var tool = document.querySelector('[data-tool]');
  if (tool) {
    var T = JSON.parse(tool.querySelector('[data-i18n]').textContent);
    var form = tool.querySelector('form');
    var out = tool.querySelector('[data-out]');
    var fields = ['name', 'price', 'tooling', 'lead', 'exc', 'mat', 'cert', 'dim', 'inc', 'pay'];
    var blank = function () { return { name: '', price: '', tooling: '', lead: '', exc: '', mat: 'u', cert: 'u', dim: 'u', inc: '', pay: '' }; };
    var store = null;
    try { store = JSON.parse(localStorage.getItem('st-quotes') || 'null'); } catch (e) { store = null; }
    var demo = [
      { name: 'A', price: '12.40', tooling: '350', lead: '4', exc: '1', mat: 'y', cert: 'u', dim: 'y', inc: 'EXW', pay: '' },
      { name: 'B', price: '13.10', tooling: '0', lead: '5', exc: '0', mat: 'y', cert: 'y', dim: 'y', inc: 'FCA', pay: (document.documentElement.lang === 'it' ? '30 gg fine mese' : '30 days end of month') },
      { name: 'C', price: '10.90', tooling: '900', lead: '', exc: '3', mat: 'n', cert: 'n', dim: 'u', inc: '', pay: '' }];
    var isDemo = !(store && store.q && store.q.length === 3);
    var Q = isDemo ? demo.map(function (d) { return Object.assign({}, d); }) : store.q;
    var demoNote = tool.querySelector('[data-demo]');
    if (!isDemo && demoNote) demoNote.hidden = true;
    if (store && store.qty) form.qty.value = store.qty;
    var cur = 0;
    var lang = document.documentElement.lang || 'it';
    var money = new Intl.NumberFormat(lang === 'it' ? 'it-IT' : 'en-GB', { style: 'currency', currency: 'EUR', maximumFractionDigits: 2 });
    var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

    function load(i) {
      cur = i;
      fields.forEach(function (f) { form.elements[f].value = Q[i][f]; });
      tool.querySelectorAll('.q-tabs button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.q == i ? 'true' : 'false'); });
      tool.querySelector('[data-qlabel]').textContent = T.q + ' ' + (i + 1);
    }
    function save() {
      fields.forEach(function (f) { Q[cur][f] = form.elements[f].value.trim(); });
      try { localStorage.setItem('st-quotes', JSON.stringify({ q: Q, qty: form.qty.value })); } catch (e) {}
    }
    function num(v) { var n = parseFloat(String(v).replace(',', '.')); return isNaN(n) ? null : n; }
    function render() {
      var qty = num(form.qty.value) || 0;
      var used = Q.map(function (q, i) { return { q: q, i: i }; }).filter(function (x) { return num(x.q.price) !== null; });
      if (used.length < 2) { out.innerHTML = '<p class="muted">' + esc(T.empty) + '</p>'; return; }
      var name = function (x) { return x.q.name ? esc(x.q.name) : (T.q + ' ' + (x.i + 1)); };
      var gapsOf = function (q) {
        var g = [];
        ['mat', 'cert', 'dim'].forEach(function (k) { if (q[k] !== 'y') g.push(k); });
        if (num(q.exc) === null) g.push('exc');
        if (!q.inc) g.push('inc');
        if (!q.pay) g.push('pay');
        if (num(q.lead) === null) g.push('lead');
        return g;
      };
      var cell = function (v, bad) { return '<div class="' + (bad ? 'gap' : '') + '">' + v + '</div>'; };
      var yn = function (v) { return v === 'y' ? '<span class="okc">' + esc(T.yes) + '</span>' : (v === 'n' ? '<span class="gap">' + esc(T.no) + '</span>' : '<span class="gap">' + esc(T.unk) + '</span>'); };
      var cols = used.length;
      var row = function (label, fn) {
        var s = '<div class="score-row" style="grid-template-columns:minmax(0,1.2fr) repeat(' + cols + ',minmax(0,1fr))"><div>' + esc(label) + '</div>';
        used.forEach(function (x) { s += fn(x); }); return s + '</div>';
      };
      var totals = used.map(function (x) { return (num(x.q.price) || 0) * qty + (num(x.q.tooling) || 0); });
      var best = Math.min.apply(null, totals);
      var html = '<div class="score">';
      html += row(T.h_row, function (x) { return '<div><strong>' + name(x) + '</strong></div>'; }).replace('score-row"', 'score-row h"');
      html += row(T.price, function (x) { return cell(money.format(num(x.q.price))); });
      html += row(T.tooling, function (x) { return cell(num(x.q.tooling) !== null ? money.format(num(x.q.tooling)) : esc(T.unk), num(x.q.tooling) === null); });
      html += row(T.total + ' (' + qty + ')', function (x, k) { var t = (num(x.q.price) || 0) * qty + (num(x.q.tooling) || 0); return '<div><strong class="' + (t === best ? 'okc' : '') + '">' + money.format(t) + '</strong></div>'; });
      html += row(T.per, function (x) { return cell(qty ? money.format(((num(x.q.price) || 0) * qty + (num(x.q.tooling) || 0)) / qty) : '—'); });
      html += row(T.lead, function (x) { return cell(num(x.q.lead) !== null ? esc(x.q.lead) : esc(T.unk), num(x.q.lead) === null); });
      html += row(T.mat, function (x) { return '<div>' + yn(x.q.mat) + '</div>'; });
      html += row(T.cert, function (x) { return '<div>' + yn(x.q.cert) + '</div>'; });
      html += row(T.dim, function (x) { return '<div>' + yn(x.q.dim) + '</div>'; });
      html += row(T.exc, function (x) { var n = num(x.q.exc); return cell(n === null ? esc(T.unk) : esc(n), n === null || n > 0); });
      html += row(T.inc, function (x) { return cell(x.q.inc ? esc(x.q.inc) : esc(T.unk), !x.q.inc); });
      html += row(T.pay, function (x) { return cell(x.q.pay ? esc(x.q.pay) : esc(T.unk), !x.q.pay); });
      html += '</div><div class="tool-sum" style="margin-top:12px"><p><strong>' + esc(T.sum_h) + '</strong></p><ul>';
      used.forEach(function (x) {
        var g = gapsOf(x.q);
        html += '<li><strong>' + name(x) + ':</strong> ' + (g.length ? g.map(function (k) { return esc(T.gap_msg[k]); }).join(', ') : esc(T.none)) + '</li>';
      });
      out.innerHTML = html + '</ul></div>';
    }
    tool.querySelectorAll('.q-tabs button').forEach(function (b) {
      b.addEventListener('click', function () { save(); load(+b.dataset.q); });
    });
    form.addEventListener('input', function () { if (demoNote) demoNote.hidden = true; save(); render(); });
    form.addEventListener('change', function () { save(); render(); });
    tool.querySelector('[data-reset]').addEventListener('click', function () {
      Q = [blank(), blank(), blank()]; try { localStorage.removeItem('st-quotes'); } catch (e) {} if (demoNote) demoNote.hidden = true;
      load(0); render();
    });
    tool.querySelector('[data-print]').addEventListener('click', function () { window.print(); });
    load(0); render();
  }

  // inquiry form (unchanged logic: mail app until the form service is approved)
  var iform = document.querySelector('form.inquiry');
  if (!iform) return;
  var status = iform.querySelector('.form-status');
  var t = iform.dataset;
  function say(msg, kind) { status.textContent = msg; status.className = 'form-status ' + (kind || ''); }
  iform.addEventListener('submit', function (e) {
    e.preventDefault();
    if (iform.querySelector('.hp input').value) return; // honeypot
    if (!iform.checkValidity()) {
      iform.reportValidity();
      var bad = iform.querySelector(':invalid'); if (bad) bad.focus();
      return;
    }
    var data = new FormData(iform);
    var fs = t.fs || '';
    if (!fs) {
      var lines = ['name', 'company', 'email', 'phone', 'topic'].map(function (k) {
        var v = data.get(k); return v ? (iform.querySelector('[name="' + k + '"]').dataset.label + ': ' + String(v).trim()) : null;
      }).filter(Boolean);
      var body = lines.join('\n') + '\n\n' + (data.get('message') || '');
      window.location.href = 'mailto:' + t.to + '?subject=' + encodeURIComponent(t.subject + ' - ' + (data.get('company') || data.get('name'))) + '&body=' + encodeURIComponent(body);
      say(t.msgMail, 'ok');
      return;
    }
    data.delete('privacy');
    data.append('_subject', t.subject + ' - ' + (data.get('company') || data.get('name')));
    data.append('privacy_notice_read', 'yes');
    var submit = iform.querySelector('button[type="submit"]');
    submit.disabled = true; say(t.msgSending);
    fetch('https://formspree.io/f/' + encodeURIComponent(fs), { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (r) { if (r.ok) { iform.reset(); say(t.msgOk, 'ok'); } else { say(t.msgErr, 'err'); } })
      .catch(function () { say(t.msgErr, 'err'); })
      .finally(function () { submit.disabled = false; });
  });
})();
