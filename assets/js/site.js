// Shaya-Tech — small, dependency-free behaviour: mobile menu + inquiry form.
(function () {
  var head = document.querySelector('.site-head');
  var btn = document.querySelector('.menu-btn');
  if (head && btn) {
    btn.addEventListener('click', function () {
      var open = head.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  var form = document.querySelector('form.inquiry');
  if (!form) return;
  var status = form.querySelector('.form-status');
  var t = form.dataset;

  function say(msg, kind) {
    status.textContent = msg;
    status.className = 'form-status ' + (kind || '');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (form.querySelector('.hp input').value) return; // bot
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var data = new FormData(form);
    var key = t.key || '';

    if (!key) {
      // No form service configured yet: hand the message to the visitor's mail app.
      var lines = ['name', 'company', 'email', 'phone', 'topic'].map(function (k) {
        var v = data.get(k); return v ? (form.querySelector('[name="' + k + '"]').dataset.label + ': ' + v) : null;
      }).filter(Boolean);
      var body = lines.join('\n') + '\n\n' + (data.get('message') || '');
      window.location.href = 'mailto:' + t.to + '?subject=' + encodeURIComponent(t.subject + ' - ' + (data.get('company') || data.get('name'))) +
        '&body=' + encodeURIComponent(body);
      say(t.msgMail, 'ok');
      return;
    }

    data.append('access_key', key);
    data.append('subject', t.subject + ' - ' + (data.get('company') || data.get('name')));
    data.append('from_name', 'shaya-tech.com');
    var submit = form.querySelector('button[type="submit"]');
    submit.disabled = true; say(t.msgSending);
    fetch('https://api.web3forms.com/submit', { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok && j.success, j: j }; }); })
      .then(function (res) {
        if (res.ok) { form.reset(); say(t.msgOk, 'ok'); }
        else { say(t.msgErr, 'err'); }
      })
      .catch(function () { say(t.msgErr, 'err'); })
      .finally(function () { submit.disabled = false; });
  });
})();
