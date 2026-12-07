// 场景页实景孪生：主屏是车间实景照片，叠加示例数据热点，镜头推近当前场景；副屏是智能体对话回放。
// 自动轮播；点击热点或下方按钮切换。开启「减少动态效果」时不自动轮播、不推镜头。
(function () {
  var root = document.querySelector('.twin');
  if (!root) return;
  var D = JSON.parse(document.getElementById('twin-data').textContent);
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var main = root.querySelector('.tw-main'), stage = root.querySelector('.tw-stage');
  var chat = root.querySelector('.tw-chat'), roleEl = root.querySelector('.tw-role');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.tw-chips button'));
  var hots = Array.prototype.slice.call(root.querySelectorAll('.tw-hot'));
  var active = 0, timers = [], pausedUntil = 0, visible = true, iw = 0, ih = 0;

  // 舞台按照片 3:2 铺满主屏（cover），热点按照片百分比定位，随舞台一起缩放
  function layout() {
    var W = main.clientWidth, H = main.clientHeight, r = 1.5;
    if (W / H > r) { iw = W; ih = W / r; } else { ih = H; iw = H * r; }
    stage.style.width = iw + 'px'; stage.style.height = ih + 'px';
    stage.style.left = (W - iw) / 2 + 'px'; stage.style.top = (H - ih) / 2 + 'px';
    stage.style.inset = 'auto';
    focus(active, true);
  }
  function focus(i, instant) {
    var s = D.scenes[i], W = main.clientWidth, H = main.clientHeight;
    var z = reduce ? 1 : (s.zoom || 1), tx = 0, ty = 0;
    if (s.pos && z > 1) {
      var ox = (W - iw) / 2, oy = (H - ih) / 2;
      var px = ox + iw * s.pos[0] / 100, py = oy + ih * s.pos[1] / 100;   // 热点在主屏中的位置
      tx = W * 0.45 - px * z; ty = H * 0.5 - py * z;
      tx = Math.min(-ox * z + 0, Math.max(W - (ox + iw) * z, tx)) ; ty = Math.min(-oy * z, Math.max(H - (oy + ih) * z, ty));
      tx += ox * z - ox; ty += oy * z - oy;
    }
    if (instant) { stage.style.transition = 'none'; requestAnimationFrame(function () { stage.style.transition = ''; }); }
    stage.style.transformOrigin = '0 0';
    stage.style.transform = z > 1 ? 'translate(' + (tx - 0) + 'px,' + ty + 'px) scale(' + z + ')' : 'none';
    hots.forEach(function (h) { var on = +h.dataset.i === i; h.classList.toggle('on', on); h.querySelector('.tw-tag').style.transform = on && z > 1 ? 'scale(' + (1 / z) + ')' : ''; });
  }

  function esc(t) { return t.replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; }); }
  function play(i) {
    timers.forEach(clearTimeout); timers = [];
    var s = D.scenes[i];
    chat.innerHTML = '';
    function add(html, delay, after) {
      function run() { var w = document.createElement('div'); w.innerHTML = html; var el = w.firstElementChild; chat.appendChild(el); requestAnimationFrame(function () { el.classList.add('in'); }); if (after) after(el); }
      reduce ? run() : timers.push(setTimeout(run, delay));
    }
    var av = '<img src="' + D.avatar + '" alt="">';
    add('<div class="msg u"><span class="who">' + esc(s.who) + '</span>' + esc(s.q) + '</div>', 0);
    if (!reduce) add('<div class="msg a typingrow">' + av + '<div><span class="typing"><span></span><span></span><span></span></span></div></div>', 500);
    add('<div class="msg a">' + av + '<div><div class="calls">' + s.calls.map(function (c, k) { return '<span class="' + (k ? '' : 'sk') + '">' + esc(c) + '</span>'; }).join('') + '</div><p>' + s.a + '</p></div></div>', 1500,
        function () { var t = chat.querySelector('.typingrow'); if (t) t.remove(); });
    add('<div class="msg a">' + av + '<div><div class="card-act"><div class="t"><b>' + esc(s.act[0]) + '</b><span>' + esc(s.act[1]) + '</span></div><span class="st ' + s.act[3] + '">' + esc(s.act[2]) + '</span></div></div></div>', 2500);
    chips.forEach(function (c, k) { c.setAttribute('aria-pressed', k === i ? 'true' : 'false'); });
    roleEl.textContent = s.name;
  }
  function select(i, byUser) {
    active = i; play(i); focus(i);
    if (byUser) pausedUntil = Date.now() + 25000;
  }
  chips.forEach(function (c, k) { c.addEventListener('click', function () { select(k, true); }); });
  hots.forEach(function (h) { h.addEventListener('click', function () { select(+h.dataset.i, true); }); });

  // 抬头时钟与底部指标（示例数据，轻微跳动）
  var clock = root.querySelector('.tw-clock'), kb = root.querySelectorAll('.tw-kpi b'), base = [78.4, 136, 42, 3];
  function tick() {
    var d = new Date(); clock.textContent = d.toTimeString().slice(0, 8);
    if (!reduce && Math.random() < .35) {
      var oee = (base[0] + (Math.random() - .5) * .6).toFixed(1); kb[0].textContent = oee + '%';
      if (Math.random() < .3) { base[2] += 1; base[1] = Math.max(120, base[1] - 1); }
      kb[1].textContent = base[1]; kb[2].textContent = base[2];
    }
  }
  tick(); setInterval(tick, 1000);

  new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(root);
  if (window.ResizeObserver) new ResizeObserver(layout).observe(main); else addEventListener('resize', layout);
  layout();
  select(0, false);
  if (!reduce) setInterval(function () { if (Date.now() > pausedUntil && visible) select((active + 1) % D.scenes.length, false); }, 7000);
})();
