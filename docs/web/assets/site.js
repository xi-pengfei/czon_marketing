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

// ---------------------------------------------------------------- 看图效果
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hover = matchMedia('(hover: hover)').matches;

  // 点击看大图（毛玻璃遮罩）
  function lightbox(src, alt) {
    var lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
    lb.innerHTML = '<button type="button" aria-label="关闭">×</button>';
    var im = new Image(); im.src = src; im.alt = alt; lb.appendChild(im);
    function close() { lb.classList.remove('on'); setTimeout(function () { lb.remove(); }, 250); removeEventListener('keydown', key); }
    function key(e) { if (e.key === 'Escape') close(); }
    lb.addEventListener('click', close); addEventListener('keydown', key);
    document.body.appendChild(lb); requestAnimationFrame(function () { lb.classList.add('on'); }); lb.querySelector('button').focus();
  }
  document.querySelectorAll('.fig .fig-in').forEach(function (box) {
    var img = box.querySelector('img'), fig = box.parentNode, fx = fig.dataset.fx;
    box.addEventListener('click', function () { lightbox(img.currentSrc || img.src, img.alt); });

    if (fx === 'pan' && hover && !reduce) {
      box.addEventListener('mousemove', function (e) {
        var r = box.getBoundingClientRect();
        img.style.transformOrigin = ((e.clientX - r.left) / r.width * 100) + '% ' + ((e.clientY - r.top) / r.height * 100) + '%';
        box.classList.add('on');
      });
      box.addEventListener('mouseleave', function () { box.classList.remove('on'); });
    }

    if (fx === 'focus') {
      if (reduce) { fig.classList.add('shown'); return; }
      new IntersectionObserver(function (es, o) {
        if (es[0].isIntersecting) { o.disconnect(); setTimeout(function () { fig.classList.add('shown'); }, 1400); }
      }, { threshold: .55 }).observe(fig);
    }

    if (fx === 'loupe') {
      var L = document.createElement('div'), Z = 2.3; L.className = 'loupe'; box.appendChild(L);
      L.style.backgroundImage = 'url("' + img.src + '")';
      var tour = [[46, 12], [36, 29], [30, 47], [70, 28]], k = 0, following = false, idle;
      function at(px, py) {   // px, py 为图上的百分比位置
        var w = box.clientWidth, h = box.clientHeight;
        L.style.left = px / 100 * w + 'px'; L.style.top = py / 100 * h + 'px';
        L.style.backgroundSize = w * Z + 'px ' + h * Z + 'px';
        L.style.backgroundPosition = (125 - px / 100 * w * Z) + 'px ' + (125 - py / 100 * h * Z) + 'px';
      }
      function step() { if (!following) { at(tour[k][0], tour[k][1]); k = (k + 1) % tour.length; } }
      at(tour[0][0], tour[0][1]);
      if (!reduce) setInterval(step, 2600);
      if (hover) {
        box.addEventListener('mousemove', function (e) {
          var r = box.getBoundingClientRect(); following = true; L.classList.add('follow'); clearTimeout(idle);
          at((e.clientX - r.left) / r.width * 100, (e.clientY - r.top) / r.height * 100);
        });
        box.addEventListener('mouseleave', function () { L.classList.remove('follow'); idle = setTimeout(function () { following = false; }, 800); });
      }
    }
  });

  // 动态演示：进入视野时播放，停留时每 14 秒重播一次
  document.querySelectorAll('.fig.live iframe').forEach(function (f) {
    var vis = false, last = 0;
    function play() { if (f.contentWindow) { f.contentWindow.postMessage('play', '*'); last = Date.now(); } }
    new IntersectionObserver(function (es) { vis = es[0].isIntersecting; if (vis && Date.now() - last > 4000) play(); }, { threshold: .45 }).observe(f);
    if (!reduce) setInterval(function () { if (vis && Date.now() - last > 14000) play(); }, 1000);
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
