// 场景页数字孪生：主屏是示意工厂的三维场景（九个岗位区域），副屏是智能体对话界面。
// 自动巡游九个岗位；点击区域标签或下方岗位按钮可切换。不支持 WebGL 时只显示副屏；开启「减少动态效果」时不自动巡游、不做镜头动画。
import * as THREE from './vendor/three.module.min.js';

const root = document.querySelector('.twin');
const DATA = JSON.parse(document.getElementById('twin-data').textContent);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const side = root.querySelector('.tw-chat');
const chips = Array.from(document.querySelectorAll('.tw-chips button'));
const mainEl = root.querySelector('.tw-main');
let active = 0, timers = [], tourTimer = null, pausedUntil = 0;

// ---------------------------------------------------------------- 副屏：对话回放
function esc(s) { return s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]); }
function play(i) {
  timers.forEach(clearTimeout); timers = [];
  const d = DATA.roles[i];
  side.innerHTML = '';
  const add = (html, delay) => {
    const run = () => { const w = document.createElement('div'); w.innerHTML = html; const el = w.firstElementChild; side.appendChild(el); requestAnimationFrame(() => el.classList.add('in')); };
    reduce ? run() : timers.push(setTimeout(run, delay));
  };
  add(`<div class="msg u"><span class="who">${esc(d.who)}</span>${esc(d.q)}</div>`, 0);
  add(`<div class="msg a"><img src="${DATA.avatar}" alt=""><div><div class="calls">${d.calls.map((c, k) => `<span class="${k ? '' : 'sk'}">${esc(c)}</span>`).join('')}</div><p>${d.a}</p></div></div>`, 700);
  add(`<div class="msg a"><img src="${DATA.avatar}" alt=""><div><div class="card-act"><div class="t"><b>${esc(d.act[0])}</b><span>${esc(d.act[1])}</span></div><span class="st ${d.act[3]}">${esc(d.act[2])}</span></div></div></div>`, 1700);
  chips.forEach((c, k) => c.setAttribute('aria-pressed', k === i ? 'true' : 'false'));
  root.querySelector('.tw-role').textContent = d.name;
}

function select(i, byUser) {
  active = i;
  play(i);
  if (gl) gl.focus(i);
  if (byUser) pausedUntil = performance.now() + 25000;
}
chips.forEach((c, k) => c.addEventListener('click', () => select(k, true)));

function tour() {
  clearInterval(tourTimer);
  if (reduce) return;
  tourTimer = setInterval(() => {
    if (performance.now() < pausedUntil || !visible) return;
    select((active + 1) % DATA.roles.length, false);
  }, 7000);
}

// ---------------------------------------------------------------- 主屏：三维示意工厂
let gl = null, visible = true;
function hasWebGL() { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; } }

function buildScene() {
  const canvas = mainEl.querySelector('canvas');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0x160b3e, 70, 140);
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 400);

  scene.add(new THREE.HemisphereLight(0xc9c2e8, 0x211058, 1.4));
  const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(20, 40, 18); scene.add(sun);

  const C = { violet: 0x5B2BC9, indigo: 0x5B53D9, purple: 0x7232DF, teal: 0x58C1CB, deep: 0x211058, gold: 0xF4C46B, mist: 0xC9C2E8, white: 0xF7F6FB };
  const mat = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .55, metalness: .15 }, o));
  const box = (w, h, d, m, x, y, z, parent) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y + h / 2, z); (parent || scene).add(b); return b; };
  const cyl = (r, h, m, x, y, z, parent) => { const b = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 24), m); b.position.set(x, y + h / 2, z); (parent || scene).add(b); return b; };

  // 地面与网格
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(76, 50), mat(0x24125f, { roughness: .9, metalness: 0 }));
  floor.rotation.x = -Math.PI / 2; scene.add(floor);
  const grid = new THREE.GridHelper(76, 38, 0x5B53D9, 0x3a2590); grid.position.y = .01; grid.material.transparent = true; grid.material.opacity = .45; scene.add(grid);

  const zones = DATA.roles.map(r => { const g = new THREE.Group(); g.position.set(r.pos[0], 0, r.pos[1]); scene.add(g); return g; });
  const anim = [];
  const M = { body: mat(C.mist), dark: mat(0x3a2590), violet: mat(C.violet), indigo: mat(C.indigo), purple: mat(C.purple), teal: mat(C.teal), gold: mat(C.gold, { emissive: C.gold, emissiveIntensity: .25 }), white: mat(C.white), glass: mat(C.teal, { transparent: true, opacity: .35 }) };

  // 0 经营分析：办公楼 + 屏幕
  (g => { box(9, 7, 6, M.body, 0, 0, 0, g); box(9.2, .3, 6.2, M.indigo, 0, 7, 0, g); for (let i = 0; i < 3; i++) box(8.4, .9, .1, M.glass, 0, 1.4 + i * 1.9, 3.05, g);
    const bars = [2, 3.4, 2.6, 4.2]; bars.forEach((h, k) => box(.7, h, .7, M.gold, -2.4 + k * 1.6, 7.3, 0, g)); })(zones[0]);
  // 1 订单交期：发货月台 + 货车
  (g => { box(10, 1.2, 7, M.dark, 0, 0, 0, g); const truck = new THREE.Group(); box(3, 3, 6, M.white, 0, .8, 0, truck); box(2.8, 2.2, 2, M.violet, 0, .8, 4, truck); truck.position.set(3, 0, 2); g.add(truck);
    for (let i = 0; i < 3; i++) box(1.4, 1.4, 1.4, M.gold, -3 + i * 1.8, 1.2, -1.5, g); anim.push(t => { truck.position.z = 2 + Math.sin(t * .5) * 1.2; }); })(zones[1]);
  // 2 生产计划：中控室 + 大屏
  (g => { box(8, 4, 5, M.body, 0, 0, 0, g); box(7, 3, .2, M.purple, 0, 4.4, 0, g); const scr = box(6.4, 2.4, .1, mat(C.teal, { emissive: C.teal, emissiveIntensity: .6 }), 0, 4.7, .15, g);
    anim.push(t => { scr.material.emissiveIntensity = .45 + Math.sin(t * 2) * .2; }); })(zones[2]);
  // 3 物料齐套：料车 + 货架小件
  (g => { for (let i = 0; i < 3; i++) { box(2.4, .3, 1.6, M.dark, -3 + i * 3, .6, 0, g); box(2, 1, 1.3, [M.teal, M.gold, M.indigo][i], -3 + i * 3, .9, 0, g); }
    const agv = box(1.8, .6, 1.2, M.violet, 0, 0, 3, g); anim.push(t => { agv.position.x = Math.sin(t * .7) * 4; }); })(zones[3]);
  // 4 生产执行：产线输送带 + 工位 + 移动的工件
  (g => { box(22, .8, 2.4, M.dark, 0, 0, 0, g); for (let i = 0; i < 4; i++) { box(2.4, 2.8, 2.4, M.indigo, -8 + i * 5.4, 0, -2.8, g); box(1.6, .5, 1.6, M.teal, -8 + i * 5.4, 2.8, -2.8, g); }
    const items = []; for (let i = 0; i < 7; i++) items.push(box(.9, .9, .9, M.gold, 0, .8, 0, g));
    anim.push(t => items.forEach((b, k) => { b.position.x = ((t * 2.2 + k * 3.2) % 22) - 11; })); })(zones[4]);
  // 5 质量管理：检测间（玻璃） + 检测台
  (g => { box(7, 3.4, 5, M.glass, 0, 0, 0, g); box(3, 1, 1.6, M.white, 0, 0, 0, g); const probe = cyl(.25, 1.6, M.purple, 0, 1, 0, g);
    anim.push(t => { probe.position.y = 1.8 + Math.sin(t * 3) * .4; }); })(zones[5]);
  // 6 设备管理：三台加工中心
  (g => { for (let i = 0; i < 3; i++) { box(3, 3.2, 3, M.body, -4 + i * 4, 0, 0, g); box(2.2, 1.2, .1, M.glass, -4 + i * 4, 1.4, 1.55, g); const sp = cyl(.35, 1, M.purple, -4 + i * 4, 3.2, 0, g); anim.push(t => { sp.rotation.y = t * 6; }); } })(zones[6]);
  // 7 采购供应：收货月台 + 进厂货车
  (g => { box(9, 1.2, 6, M.dark, 0, 0, 0, g); const truck = new THREE.Group(); box(3, 3, 6, M.white, 0, .8, 0, truck); box(2.8, 2.2, 2, M.teal, 0, .8, -4, truck); truck.position.set(-2.5, 0, 0); g.add(truck);
    for (let i = 0; i < 4; i++) box(1.3, 1.3, 1.3, M.indigo, 1.5 + (i % 2) * 1.6, 1.2, -1.2 + Math.floor(i / 2) * 1.6, g); })(zones[7]);
  // 8 仓储库存：立体货架
  (g => { for (let r = 0; r < 3; r++) for (let lv = 0; lv < 4; lv++) { box(10, .2, 1.8, M.dark, 0, lv * 1.8, -4 + r * 4, g);
      for (let s = 0; s < 5; s++) if ((r + lv + s) % 3) box(1.4, 1.3, 1.3, [M.teal, M.indigo, M.gold, M.purple][(s + lv) % 4], -4 + s * 2, lv * 1.8 + .2, -4 + r * 4, g); } })(zones[8]);

  // 中央「智能体」核心：悬浮的环 + 连向各区域的数据线
  const hub = new THREE.Group(); hub.position.set(0, 17, -4); hub.scale.setScalar(.8); scene.add(hub);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(2.4, .22, 16, 64, Math.PI * 1.7), mat(C.white, { emissive: C.mist, emissiveIntensity: .35 }));
  hub.add(ring);
  const core = new THREE.Mesh(new THREE.SphereGeometry(.7, 24, 24), mat(C.gold, { emissive: C.gold, emissiveIntensity: 1 })); core.position.set(1.7, 1.7, 0); hub.add(core);
  const lines = zones.map(z => {
    const a = new THREE.Vector3(0, 17, -4), b = new THREE.Vector3(z.position.x, 4, z.position.z);
    const mid = a.clone().lerp(b, .5); mid.y += 4;
    const curve = new THREE.QuadraticBezierCurve3(a, mid, b);
    const line = new THREE.Line(new THREE.BufferGeometry().setFromPoints(curve.getPoints(40)), new THREE.LineBasicMaterial({ color: C.indigo, transparent: true, opacity: .35 }));
    scene.add(line); return { curve, line };
  });
  // 当前岗位的数据流粒子
  const dots = []; for (let i = 0; i < 8; i++) { const d = new THREE.Mesh(new THREE.SphereGeometry(.28, 12, 12), new THREE.MeshBasicMaterial({ color: C.gold })); scene.add(d); dots.push(d); }
  // 当前区域的地面光圈
  const halo = new THREE.Mesh(new THREE.RingGeometry(9, 10, 64), new THREE.MeshBasicMaterial({ color: C.teal, transparent: true, opacity: .7, side: THREE.DoubleSide }));
  halo.rotation.x = -Math.PI / 2; halo.position.y = .05; scene.add(halo);

  // 区域标签（HTML，随相机投影定位）
  const labelBox = mainEl.querySelector('.tw-labels');
  const labels = DATA.roles.map((r, k) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'tw-tag'; b.textContent = r.name; b.addEventListener('click', () => select(k, true)); labelBox.appendChild(b); return b; });

  const overview = { pos: new THREE.Vector3(0, 52, 60), look: new THREE.Vector3(0, 0, 2) };
  const cam = { pos: overview.pos.clone(), look: overview.look.clone() }, goal = { pos: overview.pos.clone(), look: overview.look.clone() };
  camera.position.copy(cam.pos); camera.lookAt(cam.look);

  function focus(i) {
    const z = zones[i].position;
    goal.look.set(z.x * .4, 0, z.z * .4 + 1);
    goal.pos.set(z.x * .4 + 6, 44, z.z * .4 + 50);
    halo.position.x = z.x; halo.position.z = z.z;
    lines.forEach((l, k) => { l.line.material.opacity = k === i ? .95 : .18; l.line.material.color.setHex(k === i ? C.gold : C.indigo); });
    labels.forEach((b, k) => b.classList.toggle('on', k === i));
    if (reduce) { cam.pos.copy(goal.pos); cam.look.copy(goal.look); }
    draw(performance.now() / 1000);
  }

  function resize() {
    const w = mainEl.clientWidth, h = mainEl.clientHeight;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  new ResizeObserver(() => { resize(); draw(performance.now() / 1000); }).observe(mainEl);
  resize();

  const v = new THREE.Vector3();
  function draw(t) {
    if (!reduce) { cam.pos.lerp(goal.pos, .045); cam.look.lerp(goal.look, .045); anim.forEach(f => f(t)); hub.rotation.y = t * .4; }
    camera.position.copy(cam.pos); camera.lookAt(cam.look);
    const l = lines[active];
    dots.forEach((d, k) => { const p = reduce ? k / dots.length : ((t * .35 + k / dots.length) % 1); d.position.copy(l.curve.getPoint(1 - p)); });
    halo.material.opacity = reduce ? .7 : .45 + Math.sin(t * 3) * .25;
    renderer.render(scene, camera);
    const w = mainEl.clientWidth, h = mainEl.clientHeight;
    labels.forEach((b, k) => { const z = zones[k].position; v.set(z.x, 8.5, z.z).project(camera);
      b.style.transform = `translate(-50%,-50%) translate(${(v.x * .5 + .5) * w}px,${(-v.y * .5 + .5) * h}px)`; });
  }
  function loop(ms) { if (visible) draw(ms / 1000); if (!reduce) requestAnimationFrame(loop); }
  requestAnimationFrame(loop);
  return { focus };
}

if (hasWebGL()) {
  try { gl = buildScene(); } catch (e) { gl = null; }
}
if (!gl) root.classList.add('nogl');
new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(root);
select(0, false);
tour();
