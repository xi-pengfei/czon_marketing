// 语言下拉：点击别处或按 Esc 收起
document.addEventListener('click', function (e) {
  document.querySelectorAll('details.langsel[open]').forEach(function (d) { if (!d.contains(e.target)) d.open = false; });
});
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') document.querySelectorAll('details.langsel[open]').forEach(function (d) { d.open = false; });
});

// 预约 FDE 表单：校验后显示公司电话，客户可以直接打过来，不必干等回电。
// 表单数据要真正送达，需在 <form data-endpoint="..."> 填写接收地址（企业微信机器人、表单服务或自有接口）。
document.addEventListener('DOMContentLoaded', function () {
  var form = document.querySelector('form.book');
  if (!form) return;
  var done = document.querySelector('.done');
  var err = form.querySelector('.err');
  var q0 = new URLSearchParams(location.search).get('q');
  if (q0 && form.q) form.q.value = q0.trim().slice(0, 300);
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var company = form.company.value.trim();
    var contact = form.contact.value.trim();
    var needs = Array.prototype.map.call(form.querySelectorAll('input[name=need]:checked'), function (i) { return i.value; });
    var msg = form.dataset;
    if (!company) { err.textContent = msg.errCompany; form.company.focus(); return; }
    if (!/[0-9]{6,}/.test(contact.replace(/[\s-]/g, '')) && contact.indexOf('@') < 0) { err.textContent = msg.errContact; form.contact.focus(); return; }
    var q = form.q ? form.q.value.trim() : '';
    if (!needs.length && !q) { err.textContent = msg.errNeed; return; }
    err.textContent = '';
    var payload = { company: company, contact: contact, needs: needs, question: q, page: location.pathname, time: new Date().toISOString() };
    if (form.dataset.endpoint) {
      fetch(form.dataset.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) }).catch(function () {});
    }
    form.hidden = true;
    done.classList.add('show');
    done.scrollIntoView({ behavior: 'smooth', block: 'center' });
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
