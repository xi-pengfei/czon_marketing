// 语言下拉：点击别处或按 Esc 收起
document.addEventListener('click', function (e) {
  document.querySelectorAll('details.langsel[open]').forEach(function (d) { if (!d.contains(e.target)) d.open = false; });
});
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') document.querySelectorAll('details.langsel[open]').forEach(function (d) { d.open = false; });
});

// Persist first; only show success after the API acknowledges the booking.
document.addEventListener('DOMContentLoaded', function () {
  var form = document.querySelector('form.book');
  if (!form) return;
  var done = document.querySelector('.done'), err = form.querySelector('.err');
  var button = form.querySelector('button[type="submit"]'), original = button.textContent;
  var lang = document.documentElement.lang, en = lang === 'en', hant = lang === 'zh-Hant';
  var words = en ? {
    busy: 'Submitting…', consent: 'Please agree to be contacted about this request.',
    failure: 'Submission could not be confirmed. Your information is still here; please retry or call 400 029 3718.',
    rate: 'Too many requests. Please wait 10 minutes or call 400 029 3718.', ref: 'Request ID: '
  } : hant ? {
    busy: '正在提交…', consent: '請同意我們使用上述資料聯絡本次預約。',
    failure: '尚未確認提交成功，內容已保留。請重試或致電 400 029 3718。',
    rate: '提交過於頻繁，請稍後 10 分鐘再試或致電 400 029 3718。', ref: '預約編號：'
  } : {
    busy: '正在提交…', consent: '请同意我们使用上述资料联系本次预约。',
    failure: '尚未确认提交成功，内容已保留。请重试或致电 400 029 3718。',
    rate: '提交过于频繁，请稍后 10 分钟再试或致电 400 029 3718。', ref: '预约编号：'
  };
  var q0 = new URLSearchParams(location.search).get('q');
  if (q0) form.elements.q.value = q0.trim().slice(0, 300);
  var key = '', lastPayload = '', busy = false;
  function error(text, field) {
    err.textContent = text;
    if (field) { field.setAttribute('aria-invalid', 'true'); field.focus(); }
    else { err.focus(); }
  }
  form.addEventListener('input', function (e) { e.target.removeAttribute('aria-invalid'); err.textContent = ''; });
  form.addEventListener('submit', async function (e) {
    e.preventDefault(); if (busy) return;
    var company = form.elements.company.value.trim(), contact = form.elements.contact.value.trim();
    var needs = Array.from(form.querySelectorAll('input[name=need]:checked'), function(i){return i.value;});
    var q = form.elements.q.value.trim();
    if (!company) return error(form.dataset.errCompany, form.elements.company);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(contact) && !(/^[+\d() .-]{6,40}$/.test(contact) && contact.replace(/\D/g,'').length >= 6)) return error(form.dataset.errContact, form.elements.contact);
    if (!needs.length && !q) return error(form.dataset.errNeed, form.elements.q);
    if (!form.elements.consent.checked) return error(words.consent, form.elements.consent);
    var payload = {company:company,contact:contact,needs:needs,question:q,page:location.pathname,consent:true,website:form.elements.website.value};
    var fingerprint = JSON.stringify(payload);
    if (fingerprint !== lastPayload) { key = Array.from(crypto.getRandomValues(new Uint8Array(16)), function(v){return v.toString(16).padStart(2,'0');}).join(''); lastPayload = fingerprint; }
    payload.requestId = key;
    busy = true; button.disabled = true; button.textContent = words.busy; form.setAttribute('aria-busy','true'); err.textContent = '';
    var controller = new AbortController(), timer = setTimeout(function(){controller.abort();}, 15000);
    try {
      var t = await fetch('/api/booking-token', {credentials:'same-origin',signal:controller.signal,cache:'no-store'});
      if (!t.ok) throw new Error('token');
      var token = await t.json();
      var r = await fetch(form.dataset.endpoint, {method:'POST',credentials:'same-origin',signal:controller.signal,headers:{'Content-Type':'application/json','X-CSRF-Token':token.token},body:JSON.stringify(payload)});
      if (r.status === 429) { error(words.rate); return; }
      if (!r.ok) throw new Error('http');
      var result = await r.json(); if (result.ok !== true || result.id !== key) throw new Error('ack');
      form.hidden = true; done.classList.add('show');
      var receipt = document.createElement('p'); receipt.textContent = words.ref + result.id; done.appendChild(receipt);
      done.setAttribute('tabindex','-1'); done.focus(); done.scrollIntoView({behavior:'smooth',block:'center'});
    } catch (_) { error(words.failure); }
    finally { clearTimeout(timer); busy = false; button.disabled = false; button.textContent = original; form.removeAttribute('aria-busy'); }
  });
});

// ---------------------------------------------------------------- 图示组件：进入视野时播放（柱条生长、数字滚动、对话逐条出现等）
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function count(c) {
    var raw = c.dataset.to, to = parseFloat(raw.replace(/,/g, '')), dec = (raw.split('.')[1] || '').length, comma = raw.indexOf(',') > -1, t0 = performance.now();
    if (isNaN(to)) return;
    (function f(t) {
      var p = Math.min(1, (t - t0) / 1300), v = to * (1 - Math.pow(1 - p, 3));
      var s = v.toFixed(dec); if (comma) s = Number(s).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
      c.textContent = p < 1 ? s : raw; if (p < 1) requestAnimationFrame(f);
    })(t0);
  }
  function reveal(el) { el.classList.add('in'); if (!reduce) el.querySelectorAll('.cnt').forEach(count); }
  var els = document.querySelectorAll('.vfig, .xc');
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); reveal(e.target); } }); }, { threshold: .18 });
  els.forEach(function (e) { io.observe(e); });

  // 任务墙、图纸墙：停留时状态轮换，像真的在跑
  document.querySelectorAll('.vwall .wt, .cadg .pc').forEach(function (n, i) { n.dataset.k = i; });
  setInterval(function () {
    document.querySelectorAll('.vfig.in .vwall').forEach(function (w) {
      var ts = w.querySelectorAll('.wt'), n = ts[Math.floor(Math.random() * ts.length)]; if (!n) return;
      var s = n.querySelector('.ws'), em = n.querySelector('.wp em');
      if (n.classList.contains('s-run')) { n.classList.remove('s-run'); n.classList.add('s-done'); s.textContent = s.dataset.done || '已完成'; em.style.width = '100%'; }
      else if (n.classList.contains('s-done')) { n.classList.remove('s-done'); n.classList.add('s-run'); s.dataset.done = s.textContent; s.textContent = document.documentElement.lang === 'en' ? 'Running' : (document.documentElement.lang === 'zh-Hant' ? '運行中' : '运行中'); em.style.width = (20 + Math.random() * 60) + '%'; }
    });
  }, 1600);
})();

// 首页预览：点常见问题填入输入框
document.querySelectorAll(".kchip").forEach(function (b) {
  b.addEventListener("click", function () { var i = document.querySelector(".kbox input"); if (i) { i.value = b.textContent; i.focus(); } });
});

