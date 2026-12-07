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
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var company = form.company.value.trim();
    var contact = form.contact.value.trim();
    var needs = Array.prototype.map.call(form.querySelectorAll('input[name=need]:checked'), function (i) { return i.value; });
    var msg = form.dataset;
    if (!company) { err.textContent = msg.errCompany; form.company.focus(); return; }
    if (!/[0-9]{6,}/.test(contact.replace(/[\s-]/g, '')) && contact.indexOf('@') < 0) { err.textContent = msg.errContact; form.contact.focus(); return; }
    if (!needs.length) { err.textContent = msg.errNeed; return; }
    err.textContent = '';
    var payload = { company: company, contact: contact, needs: needs, page: location.pathname, time: new Date().toISOString() };
    if (form.dataset.endpoint) {
      fetch(form.dataset.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) }).catch(function () {});
    }
    form.hidden = true;
    done.classList.add('show');
    done.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
});

// ---------------------------------------------------------------- 演示画面（原生网页，影子 DOM 隔离样式）
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hover = matchMedia('(hover: hover)').matches;

  // 不支持声明式影子 DOM 的浏览器：手动挂上
  document.querySelectorAll('.dk > template[shadowrootmode]').forEach(function (tp) {
    var h = tp.parentNode; if (h.shadowRoot) return;
    h.attachShadow({ mode: 'open' }).appendChild(tp.content); tp.remove();
  });

  // 把 1920×1080 的页面缩放、平移，让画面区域刚好铺满容器宽度
  function fit(host) {
    var sr = host.shadowRoot; if (!sr) return;
    var sec = sr.querySelector('section'), tg = sr.querySelector(host.dataset.t || '.stage');
    if (!sec || !tg) return;
    sec.style.transform = 'none';
    var s = host.getBoundingClientRect().width / host.offsetWidth || 1;   // 外层可能正处在放大效果中，量出的尺寸先还原
    var a = sec.getBoundingClientRect(), r = tg.getBoundingClientRect();
    if (!r.width) return;
    var w = r.width / s, k = host.clientWidth / w;
    sec.style.transform = 'scale(' + k + ') translate(' + (a.left - r.left) / s + 'px,' + (a.top - r.top) / s + 'px)';
    host.style.aspectRatio = 'auto'; host.style.height = r.height / s * k + 'px';
  }
  function whenStyled(host, cb) {
    var l = host.shadowRoot && host.shadowRoot.querySelector('link');
    if (!l || l.sheet) cb(); else l.addEventListener('load', cb);
  }
  function play(host) { var s = host.shadowRoot.querySelector('section'); s.classList.remove('active'); void s.offsetWidth; s.classList.add('active'); }

  var ro = window.ResizeObserver ? new ResizeObserver(function (es) { es.forEach(function (e) { fit(e.target); }); }) : null;
  document.querySelectorAll('.fig .dk').forEach(function (host) {
    whenStyled(host, function () { fit(host); ro && ro.observe(host); });
    var fig = host.closest('.fig'), box = host.parentNode, fx = fig.dataset.fx, vis = false, last = 0;
    if (reduce) { host.shadowRoot.querySelector('section').classList.add('active'); fig.classList.add('shown'); }
    else new IntersectionObserver(function (es) {
      vis = es[0].isIntersecting;
      if (vis && !last) { play(host); last = Date.now(); if (fx === 'focus') setTimeout(function () { fig.classList.add('shown'); }, 1400); }
    }, { threshold: .4 }).observe(host);
    if (host.hasAttribute('data-loop') && !reduce) setInterval(function () { if (vis && Date.now() - last > 14000) { play(host); last = Date.now(); } }, 1000);

    if (fx === 'pan' && hover && !reduce) {
      box.addEventListener('mousemove', function (e) {
        var r = box.getBoundingClientRect();
        host.style.transformOrigin = ((e.clientX - r.left) / r.width * 100) + '% ' + ((e.clientY - r.top) / r.height * 100) + '%';
        box.classList.add('on');
      });
      box.addEventListener('mouseleave', function () { box.classList.remove('on'); });
    }
    // 点击放大：同一页面画面，放大到接近全屏（仍是网页，可选中文字）
    box.addEventListener('click', function () {
      if (getSelection && String(getSelection()).length) return;
      var lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
      lb.innerHTML = '<button type="button" aria-label="关闭">×</button>';
      var big = document.createElement('div'); big.className = 'dk'; big.dataset.t = host.dataset.t;
      big.attachShadow({ mode: 'open' }).innerHTML = host.shadowRoot.innerHTML;
      lb.appendChild(big); document.body.appendChild(lb);
      function close() { lb.classList.remove('on'); setTimeout(function () { lb.remove(); }, 250); removeEventListener('keydown', key); }
      function key(e) { if (e.key === 'Escape') close(); }
      lb.addEventListener('click', function (e) { if (!big.contains(e.target)) close(); }); lb.querySelector('button').onclick = close; addEventListener('keydown', key);
      whenStyled(big, function () { fit(big); big.shadowRoot.querySelector('section').classList.add('active'); });
      requestAnimationFrame(function () { lb.classList.add('on'); });
    });
  });

  // 信创分层：进入视野时逐层出现；数字滚动
  document.querySelectorAll('.xc').forEach(function (s) {
    new IntersectionObserver(function (es, o) {
      if (!es[0].isIntersecting) return; o.disconnect(); s.classList.add('in');
      if (reduce) return;
      s.querySelectorAll('.cnt').forEach(function (c) {
        var to = +c.dataset.to, t0 = performance.now();
        (function f(t) { var p = Math.min(1, (t - t0) / 1400); c.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(f); })(t0);
      });
    }, { threshold: .3 }).observe(s);
  });
})();
