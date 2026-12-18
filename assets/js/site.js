// Shaya-Tech 3.0 "Night route" — dependency-free: header, menu, 3D route hero, live word, scroll reveals,
// lit statement, sticky practice chapters, stage tilt, price filter, AI estimate, sample tabs, quote tool, inquiry form.
(function () {
  var mq = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  var reduce = mq.matches;
  var hasHero = !!document.querySelector('.hero');

  // header: solid after scroll (always solid on inner pages) + mobile menu
  var head = document.querySelector('.site-head');
  var btn = document.querySelector('.menu-btn');
  if (head) {
    if (!hasHero) head.classList.add('solid');
    var onScroll = function () { head.classList.toggle('scrolled', window.scrollY > 24); };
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

  // ---------- 3D route (canvas 2D, perspective projection; poster shown until ready) ----------
  var activeNode = 0;
  var cv = document.querySelector('[data-route3d]');
  if (cv && cv.getContext) {
    var ctx = cv.getContext('2d');
    var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 1.5), small = false;
    var N = 180, pts = [], nodesT = [0.1, 0.3, 0.5, 0.7, 0.9], parts = [];
    var px = 0, py = 0, tx = 0, ty = 0, scrollK = 0, running = false, visible = true, raf = 0;
    function curve(t) {
      var x = -2.1 + 4.2 * t;
      var y = 0.62 * Math.sin(t * Math.PI * 1.55 + 0.35) * (1 - 0.25 * t) - 0.05;
      var z = 0.7 * Math.cos(t * Math.PI * 2.1 + 0.2);
      return [x, y, z];
    }
    for (var i = 0; i <= N; i++) pts.push(curve(i / N));
    function seedParts() {
      parts = [];
      var n = small ? 60 : 280;
      for (var k = 0; k < n; k++) parts.push({ t: Math.random(), s: 0.00018 + Math.random() * 0.00045, ox: (Math.random() - 0.5) * 0.22, oy: (Math.random() - 0.5) * 0.22, oz: (Math.random() - 0.5) * 0.22 });
    }
    function size() {
      var r = cv.getBoundingClientRect(); W = r.width; H = r.height; small = W < 700;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      seedParts();
    }
    function proj(p, ay, ax) {
      var x = p[0], y = p[1], z = p[2];
      var cy = Math.cos(ay), sy = Math.sin(ay), cx = Math.cos(ax), sx = Math.sin(ax);
      var x1 = x * cy + z * sy, z1 = -x * sy + z * cy;
      var y1 = y * cx - z1 * sx, z2 = y * sx + z1 * cx;
      var d = 3.4 + z2, f = (small ? 1.25 : 0.9) * W / d;
      var ox = W * (small ? 0.5 : 0.52), oy = H * (small ? 0.24 : 0.25);
      return [ox + x1 * f, oy + y1 * f, d];
    }
    function mix(a, b, k) { return Math.round(a + (b - a) * k); }
    function col(t, al) { // teal -> amber along the route
      var k = Math.max(0, (t - 0.55) / 0.45);
      return 'rgba(' + mix(47, 240, k) + ',' + mix(191, 194, k) + ',' + mix(174, 59, k) + ',' + al + ')';
    }
    function frame(time) {
      px += (tx - px) * 0.05; py += (ty - py) * 0.05;
      var ay = -0.28 + 0.22 * Math.sin(time * 0.00011) + px * 0.28 + scrollK * 0.5;
      var ax = -0.32 + py * 0.14 - scrollK * 0.15;
      ctx.clearRect(0, 0, W, H);
      // floor grid for depth
      ctx.lineWidth = 1;
      for (var g = -6; g <= 6; g++) {
        var a1 = proj([g * 0.5, 1.05, -3], ay, ax), b1 = proj([g * 0.5, 1.05, 3], ay, ax);
        var a2 = proj([-3, 1.05, g * 0.5], ay, ax), b2 = proj([3, 1.05, g * 0.5], ay, ax);
        ctx.strokeStyle = 'rgba(47,191,174,0.055)';
        ctx.beginPath(); ctx.moveTo(a1[0], a1[1]); ctx.lineTo(b1[0], b1[1]); ctx.moveTo(a2[0], a2[1]); ctx.lineTo(b2[0], b2[1]); ctx.stroke();
      }
      var P = pts.map(function (p) { return proj(p, ay, ax); });
      var mid = P[Math.round(N * 0.5)], bl = ctx.createRadialGradient(mid[0], mid[1], 0, mid[0], mid[1], W * 0.45);
      bl.addColorStop(0, 'rgba(47,191,174,0.10)'); bl.addColorStop(1, 'rgba(7,13,24,0)');
      ctx.fillStyle = bl; ctx.fillRect(0, 0, W, H);
      ctx.globalCompositeOperation = 'lighter';
      ctx.lineCap = 'round';
      // glow passes + core
      (small ? [[12, 0.07], [4, 0.85]] : [[34, 0.03], [13, 0.06], [4.2, 0.85]]).forEach(function (pass) {
        for (var j = 0; j < N; j++) {
          var p0 = P[j], p1 = P[j + 1], depth = 3.4 / p0[2];
          ctx.lineWidth = pass[0] * depth;
          ctx.strokeStyle = col(j / N, pass[1] * Math.min(1, depth * depth));
          ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.stroke();
        }
      });
      // two thin strands spiralling around the route (volume)
      for (var sk = 0; sk < (small ? 0 : 2); sk++) {
        ctx.lineWidth = 1.1; ctx.beginPath();
        for (var j2 = 0; j2 <= N; j2++) {
          var tt = j2 / N, cc = pts[j2], ph = tt * 26 + sk * 3.14 + time * 0.0006;
          var sp = proj([cc[0], cc[1] + 0.09 * Math.sin(ph), cc[2] + 0.09 * Math.cos(ph)], ay, ax);
          j2 ? ctx.lineTo(sp[0], sp[1]) : ctx.moveTo(sp[0], sp[1]);
        }
        ctx.strokeStyle = sk ? 'rgba(240,194,59,0.28)' : 'rgba(127,227,214,0.32)'; ctx.stroke();
      }
      // particles flowing along the route
      for (var q = 0; q < parts.length; q++) {
        var pa = parts[q];
        if (!reduce) { pa.t += pa.s; if (pa.t > 1) pa.t -= 1; }
        var c = curve(pa.t), pp = proj([c[0] + pa.ox, c[1] + pa.oy, c[2] + pa.oz], ay, ax), dd = 3.4 / pp[2];
        ctx.fillStyle = col(pa.t, 0.55 * dd * dd);
        ctx.beginPath(); ctx.arc(pp[0], pp[1], 1.3 * dd, 0, 6.283); ctx.fill();
      }
      // five practice nodes; the live word's node glows amber
      for (var n = 0; n < nodesT.length; n++) {
        var cn = curve(nodesT[n]), pn = proj(cn, ay, ax), sc = 3.4 / pn[2], on = n === activeNode;
        var r = (on ? 38 : 22) * sc;
        var gr = ctx.createRadialGradient(pn[0], pn[1], 0, pn[0], pn[1], r);
        gr.addColorStop(0, on ? 'rgba(240,194,59,.55)' : 'rgba(47,191,174,.35)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(pn[0], pn[1], r, 0, 6.283); ctx.fill();
        ctx.fillStyle = on ? '#F0C23B' : '#BFF3EC';
        ctx.beginPath(); ctx.arc(pn[0], pn[1], (on ? 6 : 4) * sc, 0, 6.283); ctx.fill();
      }
      ctx.globalCompositeOperation = 'source-over';
      if (running) raf = requestAnimationFrame(frame);
    }
    function start() { if (!booted || running || reduce || !visible || document.hidden) return; running = true; raf = requestAnimationFrame(frame); }
    function stop() { running = false; cancelAnimationFrame(raf); }
    var booted = false;
    function boot() { if (booted) return; booted = true; size(); frame(0); cv.classList.add('ready'); start(); }
    window.addEventListener('resize', function () { if (!booted) return; size(); if (!running) frame(0); });
    window.addEventListener('pointermove', function (e) { tx = e.clientX / window.innerWidth - 0.5; ty = e.clientY / window.innerHeight - 0.5; }, { passive: true });
    window.addEventListener('scroll', function () { scrollK = Math.min(1, window.scrollY / (H || 1)); if (booted && !running && visible) frame(0); }, { passive: true });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; visible ? start() : stop(); }).observe(cv);
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
    if (mq.addEventListener) mq.addEventListener('change', function (e) { reduce = e.matches; reduce ? (stop(), booted && frame(0)) : start(); });
    // first paint shows the static poster; the canvas starts once the page is idle
    var idle = window.requestIdleCallback || function (f) { return setTimeout(f, 200); };
    var go = function () { setTimeout(function () { idle(boot, { timeout: 2500 }); }, 900); };
    document.readyState === 'complete' ? go() : window.addEventListener('load', go);
    window.__routeNode = function (i) { activeNode = i; if (booted && !running) frame(0); };
  }

  // ---------- hero nodes: the five practices light up in turn, two rounds then rest ----------
  if (window.__routeNode && !reduce) {
    var ni = 0, nt = 0;
    var ntick = setInterval(function () { ni = (ni + 1) % 5; if (ni === 0) nt++; window.__routeNode(ni); if (nt >= 2 && ni === 0) clearInterval(ntick); }, 2600);
  }

  // ---------- contact topic preset from 'free first call' links ----------
  document.querySelectorAll('[data-topic]').forEach(function (a) {
    a.addEventListener('click', function () {
      var sel = document.getElementById('f-topic'); if (sel) sel.selectedIndex = +a.getAttribute('data-topic') || 0;
    });
  });

  // ---------- mobile action bar: appears after the hero ----------
  var bar = document.querySelector('.actionbar'), heroEl = document.querySelector('.hero');
  if (bar && heroEl && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { bar.classList.toggle('on', !es[0].isIntersecting); }, { threshold: 0.15 }).observe(heroEl);
  }

  // ---------- mobile: the quote tool opens on demand to keep the page short ----------
  var tsec = document.querySelector('[data-collapse]');
  if (tsec && window.matchMedia('(max-width: 640px)').matches && location.hash.indexOf('quote') < 0 && location.hash.indexOf('confronto') < 0) {
    tsec.classList.add('collapsed');
    var ob = document.createElement('button'); ob.type = 'button'; ob.className = 'btn tool-open'; ob.textContent = tsec.getAttribute('data-collapse');
    ob.setAttribute('aria-expanded', 'false');
    ob.addEventListener('click', function () { tsec.classList.remove('collapsed'); ob.setAttribute('aria-expanded', 'true'); });
    tsec.querySelector('.sec-head').appendChild(ob);
  }

  // ---------- live word: the five practices, two rounds then rest ----------
  var lw = document.querySelector('.live-word');
  if (lw) {
    var words = []; try { words = JSON.parse(lw.getAttribute('data-words')); } catch (e) {}
    // reserve the tallest word's height so nothing below moves
    var h1 = lw.parentNode, keep = lw.textContent, hmax = 0;
    var measure = function () {
      h1.style.minHeight = ''; hmax = 0;
      words.forEach(function (w) { lw.textContent = w; hmax = Math.max(hmax, h1.offsetHeight); });
      lw.textContent = keep; h1.style.minHeight = hmax + 'px';
    };
    measure(); window.addEventListener('resize', measure);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
    if (!reduce && words.length > 1) {
      var idx = 0, turns = 0;
      var tick = setInterval(function () {
        idx = (idx + 1) % words.length;
        if (idx === 0) turns++;
        lw.classList.remove('swap'); void lw.offsetWidth; keep = lw.textContent = words[idx]; lw.classList.add('swap');
        if (window.__routeNode) window.__routeNode(idx);
        if (turns >= 2 && idx === 0) clearInterval(tick);
      }, 2600);
    }
  }

  // ---------- scroll reveals (one entrance per block) ----------
  var rvSel = '.sec-head,.flow,.cases li,.calc,.msteps li,.chips,.price-list li,.terms li,.pt-who li,.win,.tool,.mlist li,.routes,.timeline li,.posts li,.facts div,.inquiry,.lines li,.bg-grid>*,.method h2,.partner h2,.ai-top';
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    document.querySelectorAll('main ' + rvSel.split(',').join(',main ')).forEach(function (el) {
      if (el.closest('.hero')) return;
      var sib = el.parentNode ? Array.prototype.indexOf.call(el.parentNode.children, el) : 0;
      el.classList.add('rv'); el.style.transitionDelay = Math.min(sib, 5) * 70 + 'ms';
      io.observe(el);
    });
  }

  // ---------- statement: words light up as it crosses the screen ----------
  var lit = document.querySelector('[data-lit]');
  if (lit) {
    var ws = lit.querySelectorAll('.w');
    var litUp = function () {
      var r = lit.getBoundingClientRect(), vh = window.innerHeight;
      var k = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
      var n = Math.round(k * ws.length);
      for (var i = 0; i < ws.length; i++) ws[i].classList.toggle('on', i < n);
    };
    if (reduce) ws.forEach(function (w) { w.classList.add('on'); });
    else { window.addEventListener('scroll', litUp, { passive: true }); litUp(); }
  }

  // ---------- practices: sticky stage follows the chapter in view ----------
  var stage = document.querySelector('[data-stage]');
  if (stage && 'IntersectionObserver' in window) {
    var arts = stage.querySelectorAll('[data-art]'), dots = stage.querySelectorAll('[data-dot]');
    var setCh = function (k) {
      arts.forEach(function (a) { a.hidden = a.getAttribute('data-art') !== String(k); });
      dots.forEach(function (d) { d.classList.toggle('on', d.getAttribute('data-dot') === String(k)); });
    };
    setCh(0);
    var cio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) setCh(e.target.getAttribute('data-ch')); });
    }, { rootMargin: '-45% 0px -45% 0px' });
    document.querySelectorAll('[data-ch]').forEach(function (c) { cio.observe(c); });
    // pointer tilt (micro-interaction)
    var card = stage.querySelector('[data-tilt]');
    if (card && !reduce && window.matchMedia('(pointer: fine)').matches) {
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        card.style.transform = 'rotateY(' + (x * 10).toFixed(2) + 'deg) rotateX(' + (-y * 8).toFixed(2) + 'deg)';
      });
      card.addEventListener('pointerleave', function () { card.style.transform = ''; });
    }
  }

  // ---------- price list filter by practice ----------
  var fl = document.querySelector('[data-filter]'), list = document.querySelector('[data-list]');
  if (fl && list) {
    fl.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var f = b.getAttribute('data-f');
      fl.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      list.querySelectorAll('li').forEach(function (li) {
        var show = f === 'all' || li.getAttribute('data-p') === f;
        li.hidden = !show; li.classList.remove('show');
        if (show && !reduce) { void li.offsetWidth; li.classList.add('show'); }
      });
    });
  }

  // ---------- hero sheet values fill in once (evaluation sheet sample) ----------
  var sheet = document.querySelector('[data-sheet]');
  if (sheet) {
    if ('IntersectionObserver' in window) {
      var so = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { sheet.classList.add('go'); so.disconnect(); } });
      so.observe(sheet);
    } else sheet.classList.add('go');
  }

  // ---------- AI time-saving estimate (local only, indicative) ----------
  var calc = document.querySelector('[data-calc]');
  if (calc) {
    var cl = document.documentElement.lang === 'en' ? 'en-GB' : 'it-IT';
    var eur = new Intl.NumberFormat(cl, { style: 'currency', currency: 'EUR', maximumFractionDigits: 0, useGrouping: 'always' });
    var n0 = new Intl.NumberFormat(cl, { maximumFractionDigits: 0, useGrouping: 'always' });
    var n1 = new Intl.NumberFormat(cl, { minimumFractionDigits: 1, maximumFractionDigits: 1 });
    var inp = {}; calc.querySelectorAll('[data-i]').forEach(function (el) { inp[el.getAttribute('data-i')] = el; });
    var calcOut = function (k) { return calc.querySelector('[data-o="' + k + '"]'); };
    var calcRes = function (k) { return calc.querySelector('[data-r="' + k + '"]'); };
    var upd = function () {
      Object.keys(inp).forEach(function (k) { var el = inp[k]; el.style.setProperty('--p', ((el.value - el.min) / (el.max - el.min) * 100) + '%'); });
      var h = +inp.h.value, p = +inp.p.value, sh = +inp.s.value / 100, r = +inp.r.value;
      calcOut('h').textContent = h; calcOut('p').textContent = p; calcOut('s').textContent = Math.round(sh * 100) + '%'; calcOut('r').textContent = r;
      var hours = h * p * sh * 46;
      calcRes('hours').textContent = n0.format(hours);
      calcRes('value').textContent = eur.format(hours * r);
      calcRes('weeks').textContent = n1.format(hours / 40);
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
