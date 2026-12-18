#!/usr/bin/env python3
"""官网第二版（整站预览）：版式规范按 OpenAI 商业页实测数值复刻，内容全部为 czon 自有材料。

python3 scripts/web_v2.py  → docs/web/v2/*.html
版式规范（实测，1440 宽）：
  标题 h1 64/64 字重 500 字距 -0.03em；区块标题 30/39.6；收尾标题 48/55.7；卡片标题 22/27.7；
  正文 17/28；卡片正文 14/23；按钮 40 高、14 号 500、圆角 40；导航 64 高；页面边距 32；
  卡片描边 1px rgba(0,0,0,.12) 圆角 6 内边距 24；灰卡 rgba(0,0,0,.04) 内边距 32；区块间距 120。
字体：OpenAI Sans 为专有字体，换成系统字体（苹方等）。
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import web_home_preview3 as h3  # noqa: E402
import web_home_preview5 as h5  # noqa: E402
import web_pages_preview as wp  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "web" / "v2"
GH = "https://github.com/xi-pengfei/czon_agent"
BOOK = "../book-fde/"
CAPS, PANELS = h3.CAPS, h3.PANELS

ARR = '<svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
EXT = '<svg viewBox="0 0 16 16" width="11" height="11" aria-hidden="true"><path d="M5 3h8v8M13 3L3 13" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
PLUS = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M8 2v12M2 8h12" stroke="currentColor" stroke-width="1.4"/></svg>'

PAGES = [("index", "首页"), ("enterprise", "企业版"), ("lite", "轻量版"), ("capabilities", "六项基础能力"),
         ("scenarios", "典型场景"), ("fde", "驻场工程"), ("xinchuang", "信创与开源")]
NAVITEMS = [("enterprise", "企业版"), ("lite", "轻量版"), ("capabilities", "六项基础能力"), ("scenarios", "典型场景"), ("fde", "驻场工程"), ("xinchuang", "信创与开源")]

# ---------------- 版式规范 ----------------
CSS = r"""
*{ box-sizing:border-box; margin:0; padding:0; }
:root{ --g:rgba(0,0,0,.6); --bd:rgba(0,0,0,.12); --gy:rgba(0,0,0,.04); --v:#5B2BC9;
  --violet:#5B2BC9; --line:#ECEAF2; --grey:#6B6782; --ink:#1B1630; --deep:#211058; --mist:#C9C3DF;
  --font:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei","Helvetica Neue",Arial,sans-serif;
  --h1:clamp(2rem, calc(2rem + 2 * ((100vw - 23.4375rem) / 66.5625)), 4rem);
  --h2:clamp(2rem, calc(2rem + 1 * ((100vw - 23.4375rem) / 66.5625)), 3rem);
  --h3:clamp(1.5rem, calc(1.5rem + .375 * ((100vw - 23.4375rem) / 66.5625)), 1.875rem);
  --h4:clamp(1.25rem, calc(1.25rem + .125 * ((100vw - 23.4375rem) / 66.5625)), 1.375rem);
  --h25:clamp(1.5rem, calc(1.5rem + .88 * ((100vw - 23.4375rem) / 66.5625)), 2.38rem); }
html{ scroll-behavior:smooth; }
body{ font-family:var(--font); font-size:17px; line-height:1.647; letter-spacing:-.01em; color:#000; background:#fff; -webkit-font-smoothing:antialiased; }
a{ color:inherit; text-decoration:none; } img{ max-width:100%; display:block; } ul,ol{ list-style:none; }
.skip{ position:absolute; left:-999px; } .skip:focus{ left:16px; top:8px; z-index:99; background:#fff; padding:8px; }
.gut{ padding:0 32px; } .ct{ max-width:68rem; margin:0 auto; }
.h1{ font-size:var(--h1); line-height:1; font-weight:500; letter-spacing:-.03em; text-wrap:balance; }
.h2{ font-size:var(--h2); line-height:1.16; font-weight:500; letter-spacing:-.02em; text-wrap:balance; }
.h3{ font-size:var(--h3); line-height:1.32; font-weight:500; letter-spacing:-.01em; text-wrap:balance; }
.h4{ font-size:var(--h4); line-height:1.26; font-weight:500; letter-spacing:-.01em; }
.p2{ font-size:14px; line-height:1.64; } .cap{ font-size:14px; line-height:1.64; color:var(--g); }
.mut{ color:var(--g); }
/* 按钮 */
.btn{ display:inline-flex; align-items:center; justify-content:center; gap:4px; min-height:40px; padding:0 20px; border-radius:40px; font-size:14px; line-height:1; font-weight:500; letter-spacing:0; white-space:nowrap; transition:background .2s, opacity .2s; }
.btn.k{ background:#000; color:#fff; } .btn.k:hover{ opacity:.8; }
.btn.s{ background:var(--gy); color:#000; } .btn.s:hover{ background:rgba(0,0,0,.08); }
.btn.t{ padding:0; } .btn.t:hover{ opacity:.6; }
.btn.sm{ min-height:36px; }
.lnk{ display:inline-flex; align-items:center; gap:4px; font-size:14px; font-weight:500; letter-spacing:0; } .lnk:hover{ opacity:.6; }
.row{ display:flex; gap:20px; flex-wrap:wrap; align-items:center; }
.row.c{ justify-content:center; }
/* 导航 */
.nav{ position:sticky; top:0; z-index:40; background:rgba(255,255,255,.94); backdrop-filter:saturate(1.8) blur(16px); }
.nav .in{ height:64px; display:flex; align-items:center; gap:32px; padding:0 32px; }
.nav .logo{ display:flex; align-items:center; gap:8px; font-size:17px; font-weight:600; letter-spacing:-.01em; }
.nav .logo img{ width:26px; height:26px; }
.nav nav{ display:flex; gap:4px; }
.nav nav a{ font-size:14px; font-weight:500; letter-spacing:0; padding:8px 12px; border-radius:40px; }
.nav nav a:hover{ background:var(--gy); } .nav nav a[aria-current]{ background:var(--gy); }
.nav .r{ margin-left:auto; display:flex; align-items:center; gap:8px; }
.klang{ position:relative; display:flex; align-items:center; height:64px; margin-left:4px; }
.klang button{ display:block; width:24px; height:24px; padding:0; border:0; border-radius:50%; background:none; cursor:pointer; }
.klang button svg{ display:block; width:24px; height:24px; border-radius:50%; }
.kl-m{ position:absolute; top:100%; right:-12px; width:168px; padding:6px; background:#fff; border-radius:8px; box-shadow:0 12px 32px -8px rgba(0,0,0,.18), 0 0 0 1px var(--bd); display:none; }
.klang:hover .kl-m, .klang:focus-within .kl-m{ display:block; }
.kl-m a{ display:block; padding:8px 12px; border-radius:6px; font-size:14px; } .kl-m a:hover{ background:var(--gy); } .kl-m a[aria-current]{ font-weight:600; }
/* 公告条 */
.ann{ margin:0 32px; }
.ann a{ display:flex; align-items:center; gap:12px; padding:8px 12px; border-radius:6px; border:1px solid rgba(91,43,201,.35); background:#F8F6FD; font-size:13px; letter-spacing:0; }
.ann em{ font-style:normal; font-size:12px; color:#fff; background:#8E6BF0; padding:2px 8px; border-radius:4px; }
.ann b{ font-weight:600; white-space:nowrap; } .ann em{ white-space:nowrap; } .ann span{ margin-left:auto; display:inline-flex; align-items:center; gap:4px; font-weight:500; border-bottom:1px solid #000; }
/* 区块 */
.sec{ margin-top:120px; } .sec.first{ margin-top:0; }
.hero{ text-align:center; padding:136px 32px 0; }
.hero .h1{ max-width:1000px; margin:0 auto; }
.hero p{ max-width:600px; margin:24px auto 0; }
.hero .row{ margin-top:32px; justify-content:center; }
.band{ margin:56px 32px 0; height:420px; border-radius:6px; background:linear-gradient(180deg,#fff 0%,#F4F1FE 55%,#EEF3FB 100%); display:flex; align-items:flex-end; justify-content:center; overflow:hidden; }
.band .ui{ margin-bottom:-24px; max-width:720px; box-shadow:0 30px 80px -30px rgba(33,16,88,.35), 0 0 0 1px var(--bd); }
.band.plain{ height:260px; }
.band .photo{ width:100%; height:100%; margin:0; }
.band .photo img{ width:100%; height:100%; object-fit:cover; object-position:50% 35%; filter:grayscale(1); }
.ch{ text-align:center; max-width:909px; margin:0 auto; padding:0 32px; }
.ch .h3, .ch .h2{ max-width:1000px; margin:0 auto; }
.ch p{ margin-top:24px; text-wrap:balance; } .ch .row{ margin-top:32px; justify-content:center; }
/* 左文右图 */
.duo{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:64px; align-items:center; max-width:940px; margin:0 auto; padding:0 32px; box-sizing:content-box; }
.duo.wide{ max-width:1180px; }
.duo .h3{ margin-bottom:20px; }
.bul{ list-style:disc; padding-left:22px; display:grid; gap:12px; } .bul b{ font-weight:600; }
.fig{ border-radius:6px; background:var(--gy); padding:32px; display:flex; align-items:center; justify-content:center; min-height:360px; }
.fig > .shot{ width:100%; background:#fff; border-radius:6px; padding:20px; box-shadow:0 0 0 1px var(--bd); font-size:14px; letter-spacing:0; }
/* 描边卡片 */
.cards{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:24px; margin-top:64px; padding:0 32px; }
.cards.c3{ grid-template-columns:repeat(3,minmax(0,1fr)); } .cards.c2{ grid-template-columns:repeat(2,minmax(0,1fr)); }
.card{ border:1px solid var(--bd); border-radius:6px; padding:24px; display:flex; flex-direction:column; gap:20px; min-height:234px; }
.card .p2{ color:#000; } .card .cap{ margin-top:auto; }
.card{ gap:12px; } .card h4 + .p2{ margin-top:8px; }
.card em{ font-style:normal; font-size:14px; color:var(--g); letter-spacing:0; }
.card code{ display:block; font-family:"SF Mono",Menlo,monospace; font-size:13px; background:var(--gy); border-radius:6px; padding:10px 12px; letter-spacing:0; }
a.card:hover{ background:rgba(0,0,0,.02); }
/* 标签切换（左列表右图） */
.tabs{ display:grid; grid-template-columns:330px minmax(0,1fr); gap:64px; margin-top:64px; padding:0 32px; align-items:start; }
.tl{ border-top:1px solid var(--bd); }
.tl button{ display:block; width:100%; text-align:left; font:inherit; background:none; border:0; border-bottom:1px solid var(--bd); padding:16px 0; cursor:pointer; color:#000; }
.tl button b{ display:block; font-size:14px; font-weight:500; letter-spacing:0; }
.tl button span{ display:none; font-size:14px; line-height:1.64; color:var(--g); margin-top:8px; }
.tl button[aria-selected=true]{ padding:20px 0; } .tl button[aria-selected=true] b{ font-size:var(--h4); line-height:1.26; letter-spacing:-.01em; }
.tl button[aria-selected=true] span{ display:block; }
.tp{ border-radius:6px; background:var(--gy); padding:40px; min-height:460px; display:flex; align-items:center; justify-content:center; }
.tp[hidden]{ display:none; }
.tp > div{ width:100%; max-width:640px; background:#fff; border-radius:6px; padding:20px; box-shadow:0 0 0 1px var(--bd); font-size:14px; letter-spacing:0; }
.tp > .ui{ padding:0; }
/* 灰色便当格 */
.bento{ display:grid; grid-template-columns:2fr 1fr 1fr; gap:16px; margin-top:64px; padding:0 32px; }
.bx{ background:var(--gy); border-radius:6px; padding:32px; display:flex; flex-direction:column; min-height:290px; transition:background .2s; }
a.bx:hover{ background:rgba(0,0,0,.06); }
.bx.big{ grid-row:span 2; }
.bx .q{ font-size:var(--h3); line-height:1.32; font-weight:500; letter-spacing:-.01em; margin-top:auto; }
.bx .q + small{ font-size:14px; font-weight:500; margin-top:8px; letter-spacing:0; }
.bx b{ font-size:var(--h25); line-height:1.15; font-weight:400; letter-spacing:-.02em; margin-top:auto; }
.bx.big b{ margin-top:48px; }
.bx p{ font-size:20px; line-height:1.3; color:var(--g); margin-top:8px; letter-spacing:-.01em; }
.bx .lnk{ margin-top:24px; }
.bx small.k{ font-size:14px; color:var(--g); letter-spacing:0; }
.logos{ display:flex; flex-wrap:wrap; justify-content:center; gap:16px 48px; margin-top:48px; padding:0 32px; }
.logos span{ display:flex; align-items:center; gap:8px; font-size:14px; font-weight:500; letter-spacing:0; color:rgba(0,0,0,.75); }
.logos img{ height:24px; width:auto; filter:brightness(0); opacity:.7; }
/* 推荐 */
.guide{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:64px; align-items:center; padding:0 32px; }
.guide figure{ margin:0; aspect-ratio:4/3; border-radius:6px; overflow:hidden; background:var(--gy); }
.guide figure img{ width:100%; height:100%; object-fit:cover; filter:grayscale(1); }
.guide > div{ max-width:340px; } .guide .h3{ margin:16px 0; } .guide .lnk{ margin-top:24px; border-bottom:1px solid #000; padding-bottom:2px; }
/* 探索更多 */
.more{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:24px 32px; max-width:1160px; margin:64px auto 0; padding:0 32px; box-sizing:content-box; }
.mi{ display:grid; grid-template-columns:120px minmax(0,1fr); gap:32px; align-items:center; }
.mi i{ display:block; aspect-ratio:1; border-radius:6px; background:var(--gy) center/cover; }
.mi h3{ font-size:18px; line-height:1.32; font-weight:500; letter-spacing:-.01em; } .mi small{ display:block; font-size:12px; margin-top:8px; letter-spacing:0; }
.mi:hover h3{ text-decoration:underline; text-underline-offset:3px; }
.t0{ background:radial-gradient(80% 80% at 70% 20%,#B9A3F5,transparent 70%),#EFEAFD!important; } .t1{ background:radial-gradient(80% 80% at 30% 80%,#9FD8DE,transparent 70%),#ECF3F6!important; }
.t2{ background:linear-gradient(135deg,#E9E4FB,#F6F5F9)!important; } .t3{ background:radial-gradient(70% 70% at 50% 50%,#CFC2F8,transparent 72%),#F5F3FA!important; }
/* 常见问题 */
.faq{ max-width:680px; margin:48px auto 0; padding:0 32px; box-sizing:content-box; }
.faq details{ border-top:1px solid rgba(0,0,0,.08); } .faq details:last-child{ border-bottom:1px solid rgba(0,0,0,.08); }
.faq summary{ list-style:none; cursor:pointer; display:flex; justify-content:space-between; align-items:center; gap:24px; padding:14px 0; font-size:17px; }
.faq summary::-webkit-details-marker{ display:none; }
.faq summary svg{ flex:none; transition:transform .2s; } .faq details[open] summary svg{ transform:rotate(45deg); }
.faq details p{ padding:0 40px 20px 0; color:var(--g); }
/* 收尾 */
.end{ margin:120px 32px 0; border-radius:6px; background:var(--gy); min-height:408px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:64px 32px; gap:24px; }
.end p{ margin-top:-12px; }
/* 表格 */
.tbl{ width:calc(100% - 64px); max-width:1000px; margin:64px auto 0; border-collapse:collapse; font-size:14px; letter-spacing:0; }
.tbl th, .tbl td{ text-align:left; padding:16px 12px; border-bottom:1px solid rgba(0,0,0,.08); vertical-align:top; }
.tbl thead th{ font-size:var(--h4); font-weight:500; letter-spacing:-.01em; padding-bottom:20px; }
.tbl thead small{ display:block; font-size:14px; font-weight:400; color:var(--g); margin-top:4px; letter-spacing:0; }
.tbl tbody th{ font-weight:400; color:var(--g); width:22%; }
/* 层级图 */
.stack{ display:grid; gap:6px; width:100%; }
.stack li{ display:grid; grid-template-columns:120px 1fr; gap:16px; padding:12px 16px; border-radius:6px; background:#fff; box-shadow:0 0 0 1px var(--bd); font-size:14px; letter-spacing:0; }
.stack li span{ color:var(--g); } .stack li.on{ background:#000; color:#fff; box-shadow:none; } .stack li.on span{ color:rgba(255,255,255,.7); }
.layers{ display:grid; gap:8px; width:100%; font-size:14px; letter-spacing:0; }
.layers div{ background:#fff; border-radius:6px; padding:14px 16px; box-shadow:0 0 0 1px var(--bd); }
.layers div b{ display:block; font-weight:600; margin-bottom:8px; }
.layers div span{ display:inline-block; margin:0 6px 6px 0; padding:4px 10px; border-radius:40px; background:var(--gy); font-size:13px; }
.layers div.on{ background:#000; color:#fff; box-shadow:none; } .layers div.on span{ background:rgba(255,255,255,.14); }
.layers i{ font-style:normal; text-align:center; color:var(--g); font-size:13px; }
/* 能力详情 */
.capd{ display:grid; grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr); gap:64px; align-items:center; margin-top:64px; padding:0 32px; }
.capd dl{ display:grid; gap:24px; } .capd dt{ font-size:14px; color:var(--g); letter-spacing:0; } .capd dd{ margin-top:6px; }
.capd .bul{ gap:8px; } .capd .val{ font-weight:600; }
/* 页脚 */
.ft{ padding:48px 32px 32px; margin-top:120px; font-size:13px; line-height:1.5; font-weight:500; letter-spacing:0; }
.ft .cols{ display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:32px; }
.ft h4{ font-size:13px; font-weight:500; color:var(--g); margin-bottom:16px; } .ft li{ margin-bottom:14px; } .ft a:hover{ opacity:.6; }
.ft .bot{ display:flex; align-items:center; justify-content:space-between; gap:16px; margin-top:56px; color:var(--g); }
.ft .bot a{ text-decoration:underline; text-underline-offset:2px; color:#000; }
/* 产品界面（复用） */
.num{ font-family:var(--font); font-variant-numeric:tabular-nums; font-style:normal; font-weight:500; }
@media (max-width:1100px){ .cards{ grid-template-columns:repeat(2,minmax(0,1fr)); } .bento{ grid-template-columns:1fr 1fr; } .bx.big{ grid-column:1 / -1; grid-row:auto; } }
@media (max-width:900px){
  .nav nav{ display:none; } .nav .btn.s{ display:none; }
  .duo, .tabs, .guide, .capd{ grid-template-columns:1fr; gap:32px; } .duo{ box-sizing:border-box; }
  .more{ grid-template-columns:1fr; box-sizing:border-box; } .faq{ box-sizing:border-box; }
  .ft .cols{ grid-template-columns:repeat(2,minmax(0,1fr)); } .hero{ padding-top:88px; }
  .cards.c3{ grid-template-columns:1fr; } .tp{ padding:16px; min-height:0; }
}
@media (max-width:600px){
  .gut, .hero, .ch, .duo, .cards, .tabs, .bento, .guide, .more, .faq, .capd{ padding-left:20px; padding-right:20px; }
  .ann, .band, .end{ margin-left:20px; margin-right:20px; } .band{ height:auto; padding:24px 12px 0; align-items:flex-start; } .band.plain{ height:160px; padding:0; } .band .ui{ margin-bottom:0; }
  .cards, .cards.c2, .bento{ grid-template-columns:1fr; } .mi{ grid-template-columns:88px 1fr; gap:16px; }
  .ann span{ display:none; } .tbl{ width:calc(100% - 40px); } .tbl th, .tbl td{ padding:12px 6px; }
  .stack li{ grid-template-columns:1fr; gap:2px; } .ft .bot{ flex-direction:column; align-items:flex-start; }
}
"""
UICSS = h5.CSS[h5.CSS.index("/* 产品界面 */"):h5.CSS.index("/* 智能助手 */")]
CSS = CSS + UICSS + wp.PANEL_CSS + wp.MX_CSS + r"""
.ui{ font-size:14px; letter-spacing:0; } .ui .ui-act span.go, .ui-act span.go{ background:#000; border-color:#000; }
.pm-roles button[aria-pressed=true]{ background:#000; border-color:#000; }
.tp .ui, .fig .ui{ box-shadow:0 0 0 1px var(--bd); max-width:none; }
.mx3 .hb{ --p:var(--f); } .mx3 .hb.on{ border-color:#000; background:conic-gradient(#000 calc(var(--p) * 1turn),transparent 0); } .mx3 > .on{ background:var(--gy); } .mx3 > .h.on{ color:#000; } .mx3{ border-top-color:#000; }
.arch{ width:100%; display:grid; gap:6px; font-size:13px; letter-spacing:0; }
.arch .r{ display:grid; grid-template-columns:84px 1fr; gap:8px; }
.arch .r > span{ display:grid; place-items:center; border-radius:6px; background:#fff; box-shadow:0 0 0 1px var(--bd); color:var(--g); text-align:center; padding:6px; }
.arch .c{ display:grid; grid-template-columns:repeat(auto-fit,minmax(70px,1fr)); gap:6px; }
.arch .c i{ font-style:normal; display:grid; place-items:center; text-align:center; padding:8px 4px; border-radius:6px; background:#fff; box-shadow:0 0 0 1px var(--bd); }
.arch .r.core > span, .arch .r.core .c i{ background:#000; color:#fff; box-shadow:none; }
"""

JS = r"""
document.querySelectorAll('[data-tabs]').forEach(function(w){
  var bs = w.querySelectorAll('.tl button'), ps = w.querySelectorAll('.tp');
  bs.forEach(function(b,j){ b.addEventListener('click', function(){ bs.forEach(function(x,k){ x.setAttribute('aria-selected', k===j); }); ps.forEach(function(p,k){ p.hidden = k!==j; }); }); });
});
document.querySelectorAll('.pn-perm').forEach(function(p){ var R = [
  ['你负责的 6 位客户，本季度回款 82%。客户 D 逾期 12 天，金额 18.6 万，建议本周跟进。','6 / 186'],
  ['华东部 23 位客户回款 76%，逾期 4 家，最长 31 天，集中在 2 名销售名下。','23 / 186'],
  ['全公司 186 位客户回款 71%，逾期 412 万，其中华南占 46%。建议优先清理华南 90 天以上账龄。','186 / 186']];
  var bs = p.querySelectorAll('button'), i = 0, t;
  function show(k){ i = k; p.dataset.r = k; bs.forEach(function(b,j){ b.setAttribute('aria-pressed', j===k); });
    p.querySelector('.pm-t').textContent = R[k][0]; p.querySelector('.pm-v b').textContent = R[k][1]; }
  bs.forEach(function(b,j){ b.addEventListener('click', function(){ clearInterval(t); show(j); }); });
  show(0); t = setInterval(function(){ show((i+1)%3); }, 3000); });
"""

# ---------------- 组件 ----------------
FLAG = wp.KLANG.split('<button')[1].split('</button>')[0]
KLANG = ('<div class="klang"><button' + FLAG + '</button><div class="kl-m"><a href="index.html" aria-current="true">简体中文</a>'
         '<a href="../zh-hant/">繁體中文</a><a href="../en/">English</a></div></div>')


def nav(cur):
    links = "".join(f'<a href="{k}.html"{" aria-current=page" if k == cur else ""}>{n}</a>' for k, n in NAVITEMS)
    return (f'<header class="nav"><div class="in"><a class="logo" href="index.html"><img src="../assets/badge.svg" alt="" width="26" height="26">czon</a>'
            f'<nav aria-label="主导航">{links}</nav><div class="r"><a class="btn s sm" href="lite.html">下载轻量版</a>'
            f'<a class="btn k sm" href="{BOOK}">预约演示</a>{KLANG}</div></div></header>')


ANN = f'<div class="ann"><a href="../deck-org/"><em>新</em><b>产品理念</b>AI Native 组织：从个体使用 AI，走向组织的能力<span>阅读 {EXT}</span></a></div>'


def hero(h, p, a, b=None, band=""):
    btns = f'<a class="btn k" href="{a[1]}">{a[0]}</a>' + (f'<a class="btn t" href="{b[1]}">{b[0]} {EXT if b[1].startswith("http") or b[1].startswith("../deck") else ARR}</a>' if b else "")
    return f'<section class="hero"><h1 class="h1">{h}</h1><p>{p}</p><div class="row">{btns}</div></section>' + (f'<div class="band{" plain" if not band else ""}">{band}</div>' if band is not None else "")


def ch(h, p=None, btn=None, big=False):
    return (f'<div class="ch"><h2 class="{"h2" if big else "h3"}">{h}</h2>' + (f'<p>{p}</p>' if p else "")
            + (f'<div class="row"><a class="btn {btn[2] if len(btn) > 2 else "s"}" href="{btn[1]}">{btn[0]}</a></div>' if btn else "") + '</div>')


def duo(h, items, fig, wide=False):
    lis = "".join(f'<li><b>{a}：</b>{b}</li>' if b else f'<li>{a}</li>' for a, b in items)
    return f'<div class="duo{" wide" if wide else ""}"><div><h3 class="h3">{h}</h3><ul class="bul">{lis}</ul></div><div class="fig">{fig}</div></div>'


def cards(items, cols=4, link=None):
    cl = {4: "", 3: " c3", 2: " c2"}[cols]
    out = []
    for it in items:
        t, body = it[0], it[1]
        extra = it[2] if len(it) > 2 else ""
        href = it[3] if len(it) > 3 else None
        tag = "a" if href else "div"
        top = extra if extra.startswith("<em>") else ""
        bot = "" if top else extra
        out.append(f'<{tag} class="card"{f" href={chr(34)}{href}{chr(34)}" if href else ""}>{top}<h4 class="h4">{t}</h4><p class="p2">{body}</p>{bot}</{tag}>')
    return f'<div class="cards{cl}">{"".join(out)}</div>'


def tabs(items):
    tl = "".join(f'<button type="button" role="tab" aria-selected="{"true" if k == 0 else "false"}"><b>{a}</b><span>{b}</span></button>' for k, (a, b, _) in enumerate(items))
    tp = "".join(f'<div class="tp" role="tabpanel"{"" if k == 0 else " hidden"}>{c}</div>' for k, (_, _, c) in enumerate(items))
    return f'<div class="tabs" data-tabs><div class="tl" role="tablist">{tl}</div><div>{tp}</div></div>'


def bento(big, smalls):
    q, who, b, p, href = big
    out = f'<a class="bx big" href="{href}"><p class="q" style="color:#000;font-size:var(--h3)">{q}</p><small>{who}</small><b>{b}</b><p>{p}</p><span class="lnk">了解更多 {ARR}</span></a>'
    out += "".join(f'<a class="bx" href="{h}"><small class="k">{k}</small><b>{n}</b><p>{d}</p><span class="lnk">了解更多 {ARR}</span></a>' for k, n, d, h in smalls)
    return f'<div class="bento">{out}</div>'


LOGOS = '<div class="logos">' + "".join(f'<span><img src="../assets/clients/{f}" alt="" loading="lazy">{n}</span>' for f, n in [
    ("avic.svg", "中航庆安"), ("hollysys.svg", "和利时"), ("xjtu.png", "西安交通大学"), ("china-railway.svg", "中国铁路西安局集团"), ("china-railway.svg", "中国铁路乌鲁木齐局集团")]) + '</div>'


def guide(cap, h, p, link, img="../assets/photo-switch.jpg"):
    return (f'<div class="guide"><figure><img src="{img}" alt="" loading="lazy"></figure><div><p class="cap" style="color:#000">{cap}</p>'
            f'<h3 class="h3">{h}</h3><p>{p}</p><a class="lnk" href="{link[1]}">{link[0]}</a></div></div>')


def more(items):
    out = "".join(f'<a class="mi" href="{h}"><i class="{c}"{f" style={chr(34)}background-image:url({img});filter:grayscale(1){chr(34)}" if img else ""}></i>'
                  f'<div><h3>{t}{" " + EXT if h.startswith("http") or h.startswith("../deck") else ""}</h3><small class="mut">{s}</small></div></a>'
                  for t, s, h, c, img in items)
    return f'<div class="more">{out}</div>'


def faq(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}{PLUS}</summary><p>{a}</p></details>' for q, a in items) + '</div>'


def end(h, p, a, b=None):
    return (f'<section class="end"><h2 class="h2">{h}</h2>' + (f'<p>{p}</p>' if p else "")
            + f'<div class="row c"><a class="btn k" href="{a[1]}">{a[0]}</a>' + (f'<a class="btn t" href="{b[1]}">{b[0]} {ARR}</a>' if b else "") + '</div></section>')


FOOT = f"""<footer class="ft"><div class="cols">
  <div><h4>产品</h4><ul><li><a href="enterprise.html">czon 企业版</a></li><li><a href="lite.html">czon 轻量版</a></li><li><a href="{GH}">GitHub 源码 ↗</a></li></ul></div>
  <div><h4>六项基础能力</h4><ul>{"".join(f'<li><a href="capabilities.html#cap{k + 1}">{c[0]}</a></li>' for k, c in enumerate(CAPS))}</ul></div>
  <div><h4>方案</h4><ul><li><a href="scenarios.html">典型场景</a></li><li><a href="fde.html">驻场工程</a></li><li><a href="xinchuang.html">信创与开源</a></li></ul></div>
  <div><h4>资源</h4><ul><li><a href="../deck-org/">产品理念 ↗</a></li><li><a href="../glossary/">术语</a></li></ul></div>
  <div><h4>联系</h4><ul><li><a href="{BOOK}">预约演示</a></li><li><a href="tel:4000293718">400 029 3718</a></li><li>工作日 9:00–18:00</li></ul></div>
</div><div class="bot"><span>知远驭盛 © 2026　<a href="https://beian.miit.gov.cn/" rel="noopener">陕ICP备14003332号-1</a></span><span>czon.cn</span></div></footer>"""


def page(key, title, desc, body):
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="../assets/mark.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">跳到正文</a>
{nav(key)}
{ANN}
<main id="main">
{body}
</main>
{FOOT}
<script>{JS}</script>
</body>
</html>
"""
    return html.replace('src="assets/', 'src="../assets/')


def shot(html):
    return f'<div class="shot">{html}</div>'


# ---------------- 共用内容 ----------------
ARCH_ENT = wp.ARCH
ARCH_LITE = wp.LITE_ARCH
LAYERS = """<div class="layers"><div><b>业务与创新　企业自己做</b><span>业务流程</span><span>技能</span><span>网页应用</span><span>自动任务</span><span>知识库</span></div>
<i>↑ 放心地编排与开发</i><div class="on"><b>组织底座　知远驭盛负责</b><span>数据主权</span><span>身份与权限</span><span>系统连接</span><span>决策支持</span><span>能力沉淀</span><span>组织洞察</span></div>
<i>↓ 以本人身份、标准方式接入</i><div><b>现有系统　照常运转</b><span>钉钉</span><span>企业微信</span><span>飞书</span><span>ERP</span><span>CRM</span><span>OA</span></div></div>"""
STACK = '<ul class="stack">' + "".join(f'<li{" class=on" if k == 1 else ""}><b>{a}</b><span>{b}</span></li>' for k, (a, b, _) in enumerate(h3.STACK)) + '</ul>'

BENTO = bento(("“AI 预读合同、入库记录与资金日报，管理者只做最后的判断。”", "付款审批　决策简报", "40 → 2", "分钟，每笔付款审批所需时间", "scenarios.html#s1"),
              [("例外管理", "27 → 5", "夜间事项由 AI 先处理，只有 5 件需要本人决定", "scenarios.html#s1"),
               ("供应链早报", "07:30", "四项技能串联，交期风险每天送达", "scenarios.html#s2"),
               ("项目周会", "3 / 3", "会上的承诺到期核验闭环", "scenarios.html#s3"),
               ("应收提醒", "42 人", "各用本人账号运行，只看本人负责的客户", "scenarios.html#s6")])

ROLE_TABS = [(r[0], r[1] + "。" + r[2], r[4] if r[4].startswith('<div class="ui') else f'<div>{r[4]}</div>') for r in wp.ROLES]
ROLE_TABS = [(a, b, c if c.startswith('<div class="ui') else c) for a, b, c in ROLE_TABS]

MORE_ALL = [("AI Native 组织：从个体使用 AI，走向组织的能力", "产品理念", "../deck-org/", "", "../assets/photo-switch.jpg"),
            ("czon 企业版：成长型组织的 AI Native 企业平台", "产品", "enterprise.html", "t0", None),
            ("czon 轻量版：10 人以下团队的 AI 工作台", "产品", "lite.html", "t1", None),
            ("AI Native 组织的六项基础能力", "能力", "capabilities.html", "t2", None),
            ("从一线到管理层的典型场景", "场景", "scenarios.html", "t3", None),
            ("驻场工程：把一件具体的事做进生产环境", "服务", "fde.html", "t0", None),
            ("信创与开源：每一层都可以选国产", "信创", "xinchuang.html", "t1", None),
            ("czon 轻量版源码", "GitHub", GH, "t2", None)]

# ================= 首页 =================
HOME = (hero("把个人手里的 AI，变成组织的能力", "知远驭盛为成长型组织搭建 AI Native 的组织底座：数据归企业，AI 以员工本人身份办事，现有系统照常运转，经验沉淀为组织资产。",
             ("预约演示", BOOK), ("免费下载轻量版", "lite.html"), h5.UI)
        + '<section class="sec">' + duo("AI 放大个人的能力，<br>组织的能力需要整体架构",
                                        [("谁可以使用", "个人做的报价工具，开放给哪些部门"), ("以谁的权限", "读取 ERP 价格时，用谁的账号"),
                                         ("出错如何追溯", "每一步操作能否还原"), ("人走了谁维护", "作者调岗以后，能力是否还在")], LAYERS) + '</section>'
        + '<section class="sec">' + ch("两个版本，覆盖各种规模的组织", "从 10 人的小团队到成长型组织，都有合适的起点；企业版另配驻场工程团队。", ("查看版本对比", "lite.html#compare"))
        + cards([("czon 企业版", "成长型及以上组织。六项基础能力齐备：以员工本人身份连接钉钉、ERP、CRM，决策简报，技能审核发布，业务审计。私有部署，信创适配，源码随部署向企业开放。",
                  f'<span class="lnk" style="margin-top:auto">了解企业版 {ARR}</span>', "enterprise.html"),
                 ("czon 轻量版", "10 人以下小团队。一台服务器装好即用：账号与角色权限、模型统一管理、团队共享技能、用量额度与操作日志。免费使用，源码在 GitHub 公开。",
                  f'<span class="lnk" style="margin-top:auto">了解轻量版 {ARR}</span>', "lite.html")], 2) + '</section>'
        + '<section class="sec">' + ch("AI Native 组织的六项基础能力", "每一项对应一个管理问题，都有对应的产品机制，并可在试点中逐条验收。", ("了解六项基础能力", "capabilities.html", "k"))
        + cards([(c[0], c[3] + "。", f'<em>{k + 1:02d}　{c[1]}</em>', f"capabilities.html#cap{k + 1}") for k, c in enumerate(CAPS)], 3) + '</section>'
        + '<section class="sec">' + ch("从一线到管理层，每个岗位都用得上", "同一个平台，不同岗位看到的是各自的工作。") + tabs(ROLE_TABS) + '</section>'
        + '<section class="sec">' + ch("和知远驭盛一起，开发并交付") + BENTO + LOGOS + '</section>'
        + '<section class="sec">' + guide("产品理念", "AI Native 组织", "AI 进入企业以后，工作如何发起、由谁执行、谁来负责、如何管理。从个体使用 AI，走向组织的能力。", ("阅读产品理念", "../deck-org/")) + '</section>'
        + '<section class="sec">' + ch("探索更多") + more(MORE_ALL) + '</section>'
        + '<section class="sec">' + ch("常见问题", big=False) + faq([
            ("czon 企业版和轻量版怎么选？", "10 人以下、只需要团队一起使用 AI 的，选轻量版，免费下载。需要以员工本人身份连接 ERP、CRM，或需要决策简报、技能审核发布、业务审计的成长型组织，选企业版。"),
            ("需要替换现有的 ERP、OA 吗？", "不需要。czon 以标准方式连接现有系统，现有系统照常运转。"),
            ("数据会不会离开企业？", "平台与大模型可以部署在企业自有环境，是否对外联网由企业决定，每次变更记入审计。"),
            ("从启动到上线需要多久？", "就绪度评估约 1 周，首个场景从启动到上线约 3 个月。"),
            ("支持信创环境吗？", "芯片、操作系统、数据库与大模型都可以选国产，适配版本在评估阶段逐项验证。")]) + '</section>'
        + end("选定一件事，从这里开始", "从一个场景开始，约 3 个月上线。", ("预约演示", BOOK), ("了解驻场工程", "fde.html")))

# ================= 企业版 =================
ENT = (hero("czon 企业版", "成长型组织的 AI Native 企业平台。六项基础能力齐备：数据归企业，AI 以员工本人身份办事，现有系统照常运转，经验沉淀为组织资产，工作状况看得清。",
            ("预约演示", BOOK), ("了解六项基础能力", "capabilities.html"), h5.UI)
       + '<section class="sec">' + duo("成长型组织为什么选择 czon 企业版", [
           ("AI 以员工本人身份办事", "可见范围与本人在 ERP、钉钉中的权限一致，离职即停用"),
           ("现有系统照常运转", "以标准方式接入钉钉、ERP、CRM，上线快、扰动小"),
           ("经验沉淀为组织资产", "技能与应用审核后按范围发布，人员流动不带走能力"),
           ("数据与源码向企业开放", "私有部署、离线安装，源码随部署向企业开放")], ARCH_ENT, True) + '</section>'
       + '<section class="sec">' + ch("一个平台，覆盖 AI 进入组织的全过程", "员工使用、经验沉淀、系统连接与管理审计，在同一个平台里完成。")
       + cards([("首页", "此刻、需要我做、与我有关：变化与待办主动送达，不用到处找。"), ("我的搭档", "每位员工的 AI 搭档，以本人身份办事，记得本人的工作上下文。"),
                ("技能", "把好用的方法做成技能，团队共享调用，可回退、可下架。"), ("网页应用", "用自然语言生成报价、对账等小应用，审核后按范围发布。"),
                ("自动任务", "按时间或事件触发，串联多项技能跨系统核查，结果主动送达。"), ("知识库", "制度、合同与项目资料统一管理，回答附出处，按权限可见。"),
                ("连接管理", "钉钉、ERP、CRM 等系统的接入方式、权限与状态集中管理。"), ("管理后台", "用户、部门、角色、模型与额度，以及业务审计与工作洞察。")]) + '</section>'
       + '<section class="sec">' + ch("从一线到管理层，每个岗位都用得上", "同一个平台，不同岗位看到的是各自的工作。") + tabs(ROLE_TABS) + '</section>'
       + '<section class="sec">' + ch("典型场景") + BENTO + LOGOS + '</section>'
       + '<section class="sec">' + ch("部署、信创与交付", "从一个场景做起，平台与成果都留在企业。")
       + cards([("私有部署", "平台与大模型部署在企业自有环境，支持离线安装；是否对外联网由企业决定，每次变更记入审计。", f'<span class="lnk" style="margin-top:auto">了解数据主权 {ARR}</span>', "capabilities.html#cap1"),
                ("信创适配", "芯片、操作系统、数据库与大模型逐层可选国产；适配版本在评估阶段逐项验证。", f'<span class="lnk" style="margin-top:auto">了解信创与开源 {ARR}</span>', "xinchuang.html"),
                ("驻场工程", "驻场工程师带着平台进驻现场，评估、接入、试点、推广四步，约 3 个月首个场景上线。", f'<span class="lnk" style="margin-top:auto">了解驻场工程 {ARR}</span>', "fde.html")], 3) + '</section>'
       + '<section class="sec">' + ch("常见问题") + faq([
           ("czon 企业版适合多大规模的组织？", "面向成长型及以上组织，通常从一个部门、一个场景开始试点，再按范围推广到相邻部门。10 人以下的小团队可以先使用 czon 轻量版。"),
           ("需要替换现有的 ERP、OA 吗？", "不需要。czon 企业版以标准方式连接现有系统，以员工本人账号读取与写回，现有系统照常运转。"),
           ("AI 会不会看到员工无权查看的数据？", "不会。AI 以员工本人身份办事，展示、搜索、导出、执行分别校验权限；越权请求按本人真实权限作答并记入审计。"),
           ("员工自己做的技能，怎样变成团队可用的能力？", "技能经 AI 审查、沙箱测试和负责人审核后按范围发布，可回退、可下架、可转交维护。"),
           ("源码向企业开放是什么意思？", "czon 企业版随部署向企业开放源码，企业可以逐行审计；技能、口径与连接器归企业所有。"),
           ("支持手机使用吗？", "支持。员工可以在钉钉、企业微信、飞书、网页和手机上使用。")]) + '</section>'
       + end("看六项基础能力在真实业务中如何运行", "预约一次产品演示，用企业自己的流程和数据验证。", ("预约演示", BOOK), ("了解驻场工程", "fde.html")))

# ================= 轻量版 =================
LITE_TBL = ('<table class="tbl" id="compare"><thead><tr><th></th><th>czon 轻量版<small>Lite　简单、轻便</small></th><th>czon 企业版<small>Enterprise　六项基础能力齐备</small></th></tr></thead><tbody>'
            + "".join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in wp.VT) + '</tbody></table>')
LITE = (hero("czon 轻量版", "10 人以下团队的 AI 工作台。简单、轻便：一台服务器装好即用，同一局域网内打开浏览器就能用。免费使用，源码在 GitHub 公开。",
             ("免费下载", GH), ("查看源码", GH), h5.CHAT)
        + '<section class="sec">' + duo("小团队为什么选择 czon 轻量版", [
            ("装好即用", "首次打开网页为管理员设置密码，成员用浏览器登录"), ("账号与权限", "按部门和角色分配可用的技能与模型"),
            ("模型统一管理", "密钥加密保存在本地，成员看不到明文"), ("团队共享技能", "输入“/”即可调用，团队成员共享")], ARCH_LITE, True) + '</section>'
        + '<section class="sec">' + ch("小团队需要的，都在里面", "功能精简，管理不少。")
        + cards([("对话与历史会话", "回答实时输出，可随时停止；历史会话保存，本人可见。"), ("技能", "输入“/”选择本人角色允许的技能，后端再次校验权限。"),
                 ("账号、部门与角色", "创建与停用账号，按任意层级部门和角色分配权限。"), ("模型配置", "添加模型与密钥，测试连接，按角色限制可用的模型。"),
                 ("附件与成果下载", "上传附件；生成的成果文件绑定本人和会话，可直接下载。"), ("用量额度", "按人、按部门设置每月用量额度，回答记录真实用量。"),
                 ("操作日志", "用户、角色与模型的管理操作留痕，运行日志脱敏保存。"), ("语音助手接入", "可选接入语音助手，沿用同一套账号、技能与模型。")]) + '</section>'
        + '<section class="sec">' + ch("三步开始使用", "十分钟让团队用上自己的 AI 工作台。", ("在 GitHub 查看安装说明", GH))
        + cards([("下载", "从 GitHub 获取 czon 轻量版。", '<code>github.com/xi-pengfei/czon_agent</code>'),
                 ("安装", "Ubuntu 直接运行；Windows 和 macOS 使用安装包。", '<code>python main.py webui</code>'),
                 ("打开浏览器", "为管理员设置密码，添加模型，创建团队成员账号。", '<code>http://服务器地址:8000</code>')], 3) + '</section>'
        + '<section class="sec">' + ch("轻量版与企业版", "从小团队起步，组织变大以后平滑过渡。") + LITE_TBL
        + '<div class="row c" style="margin-top:32px"><a class="btn s" href="' + GH + '">免费下载轻量版</a><a class="btn k" href="' + BOOK + '">预约企业版演示</a></div></section>'
        + '<section class="sec">' + ch("常见问题") + faq(wp.LITE_FAQ) + '</section>'
        + end("现在就开始使用", "下载 czon 轻量版，十分钟让团队用上自己的 AI 工作台。", ("免费下载", GH), ("了解企业版", "enterprise.html")))

# ================= 六项基础能力 =================
capsecs = ""
for k, c in enumerate(CAPS):
    capsecs += (f'<section class="sec" id="cap{k + 1}" style="scroll-margin-top:96px">' + ch(f'{k + 1:02d}　{c[0]}', c[1] + "。")
                + f'<div class="capd"><dl><div><dt>管理问题</dt><dd>{c[2]}</dd></div><div><dt>产品机制</dt><dd><ul class="bul">{"".join(f"<li>{x}</li>" for x in c[4])}</ul></dd></div>'
                f'<div><dt>管理价值</dt><dd class="val">{c[3]}</dd></div></dl><div class="fig">{shot(PANELS[k])}</div></div></section>')
mx = "".join(f'<div class="mx-k">{k + 1:02d}　{c[0]}</div><div>{h3.hb(a, 0)}</div><div>{h3.hb(b, 0)}</div><div class="on">{h3.hb(4, 0, True)}</div>'
             for k, (c, (a, b)) in enumerate(zip(CAPS, h3.PATHS)))
CAPP = (hero("六项基础能力", "AI 放大个人的能力，组织的能力需要一套整体架构。六项基础能力各对应一个管理问题，都有对应的产品机制，并可在试点中逐条验收。",
             ("预约演示", BOOK), ("了解企业版", "enterprise.html"), None)
        + cards([(c[0], c[3] + "。", f'<em>{k + 1:02d}　{c[1]}</em>', f"#cap{k + 1}") for k, c in enumerate(CAPS)], 3)
        + '<section class="sec">' + duo("个人用 AI 做出的东西，<br>进入组织之前要回答四个问题", [(a, b) for a, b in h3.GAP], LAYERS) + '</section>'
        + capsecs
        + '<section class="sec">' + ch("三种做法，六项能力的对照", "个体自发使用与全面限制，都难以让六项同时成立。")
        + f'<div class="duo wide" style="margin-top:64px"><div><ul class="bul"><li><b>自发使用：</b>效率在个人，风险在企业</li><li><b>全面限制：</b>风险未消除，能力已落后</li><li><b>纳入统一的企业平台：</b>安全、效率与沉淀同时成立</li></ul></div>'
          f'<div class="mx3"><div class="h">基础能力</div><div class="h">自发使用</div><div class="h">全面限制</div><div class="h on">统一平台</div>{mx}</div></div></section>'
        + '<section class="sec">' + ch("常见问题") + faq([
            ("六项基础能力都要一次建好吗？", "不需要。从一个场景开始试点，六项能力随平台一起部署，在试点中逐条验收，再按范围推广。"),
            ("六项能力和现有的信息化系统是什么关系？", "现有系统照常运转。六项能力是 AI 进入组织的底座，以员工本人身份、标准方式连接现有系统。"),
            ("企业自己还需要做什么？", "企业在底座之上编排流程、开发技能与应用；知远驭盛负责底座，驻场团队协助第一个场景落地，并培养企业自己的维护人员。")]) + '</section>'
        + end("看六项基础能力在真实业务中如何运行", "预约一次产品演示，用企业自己的流程和数据验证。", ("预约演示", BOOK)))

# ================= 典型场景 =================
SCN = [("决策简报", "中层管理者", "付款审批：2 分钟做决定", "AI 预读合同、入库记录与资金日报，把依据整理成决策简报；管理者同意、退回或追问，一步完成。", PANELS[3]),
       ("自动任务", "供应链", "供应链早报：交期风险提前送达", "每天 07:30，自动任务串联四项技能：读供应商群、核采购订单、查生产工单与客户订单，受影响的工单与客户一并列出。",
        '<div class="arch"><div class="r core"><span>07:30</span><div class="c"><i>钉钉 供应商群</i><i>ERP 采购订单</i><i>ERP 生产工单</i><i>CRM 客户订单</i></div></div><div class="r"><span>送达</span><div class="c"><i>交期推迟 5 天，影响下周 3 张工单</i></div></div></div>'),
       ("业务闭环", "项目管理", "项目周会：承诺有人跟到底", "会上的承诺自动分派到责任人，到期核验完成情况，结果回到发起人，3 项承诺全部按期核验。",
        '<div class="arch"><div class="r"><span>周会</span><div class="c"><i>承诺 1</i><i>承诺 2</i><i>承诺 3</i></div></div><div class="r"><span>分派</span><div class="c"><i>责任人</i><i>到期日</i></div></div><div class="r core"><span>核验</span><div class="c"><i>3 / 3 完成</i></div></div></div>'),
       ("知识与技能", "销售", "客户动态：提前发现商机", "按 CRM 客户名单检索公开信息，214 条筛到 33 条与业务相关，再到 4 条值得跟进，附推进思路。",
        '<div class="fun" style="grid-template-columns:1fr auto 1fr auto 1fr"><div><b class="num">214</b>条公开信息</div><i>→</i><div><b class="num">33</b>条与业务相关</div><i>→</i><div class="hl"><b class="num">4</b>条值得跟进</div></div>'),
       ("知识与技能", "财务", "报销预检：制度、审批、预算一次核对", "同时核对差旅费管理办法、钉钉出差审批与 ERP 部门预算，结论写回报销应用，审批人收到决策简报。",
        '<div class="arch"><div class="r"><span>核对</span><div class="c"><i>知识库 差旅费管理办法</i><i>钉钉 出差审批</i><i>ERP 部门预算</i></div></div><div class="r core"><span>写回</span><div class="c"><i>报销应用</i><i>决策简报</i></div></div></div>'),
       ("自动任务", "一线员工", "应收提醒：每周为每个人运行", "每周一 08:30，以 42 位销售各自的身份运行同一项技能，每人只看到本人负责的客户。", PANELS[1])]
SCNP = (hero("典型场景", "每个场景由技能、自动任务或网页应用组成，在 czon 企业版上运行；能做什么，由企业自己的流程和数据决定。", ("预约演示", BOOK), ("了解驻场工程", "fde.html"), None)
        + BENTO
        + '<section class="sec">' + ch("按岗位查看", "从一线员工到管理层，每个场景都附产品界面。")
        + cards([(t, f'{r}。{d}', f'<em>{kind}</em>', f"#s{k + 1}") for k, (kind, r, t, d, _) in enumerate(SCN)], 3) + '</section>'
        + "".join(f'<section class="sec" id="s{k + 1}" style="scroll-margin-top:96px">' + ch(t, d)
                  + f'<div class="duo wide" style="margin-top:64px"><div><ul class="bul"><li><b>适用岗位：</b>{r}</li><li><b>组成方式：</b>{kind}</li><li><b>运行方式：</b>以员工本人身份调用系统，操作全程留痕</li></ul>'
                    f'<div class="row" style="margin-top:32px"><a class="btn s" href="{BOOK}">预约演示</a></div></div><div class="fig">{shot(v)}</div></div></section>'
                  for k, (kind, r, t, d, v) in enumerate(SCN))
        + '<section class="sec">' + ch("一个场景由什么组成", "四种组件，企业可以在平台上自己组合。")
        + tabs([("技能", "把一段工作方法写成可复用的技能，经审查、测试、审核后按范围发布。", shot(PANELS[4])),
                ("自动任务", "按时间或事件触发，串联多项技能，结果主动送达。", shot(SCN[1][4])),
                ("网页应用", "用自然语言生成报价、对账等小应用，审核后按范围发布。", shot(PANELS[3])),
                ("知识库", "制度、合同与项目资料统一管理，回答附出处，按权限可见。", shot(SCN[4][4]))]) + '</section>'
        + end("选一个场景，用真实数据验证", "驻场团队进驻现场，约 3 个月上线首个场景。", ("预约演示", BOOK), ("了解驻场工程", "fde.html")))

# ================= 驻场工程（按 OpenAI FDE 页逐块复刻） =================
FDE_TEAM = [("业务顾问", "访谈岗位、梳理流程、确定口径　0.5 人"), ("智能体工程师", "编写技能、对接系统、设定边界　1 人全程驻场"),
            ("数据工程师", "评估就绪度、整理主数据、建知识卡　0.5 人"), ("业务骨干", "提供经验与判断规则，参与验收　每周约 4 小时")]
FDE_TEAM_FIG = '<div class="arch">' + "".join(f'<div class="r{" core" if k == 1 else ""}"><span>{a}</span><div class="c"><i>{b}</i></div></div>' for k, (a, b) in enumerate(FDE_TEAM)) + '</div>'
FDE_PH = [("评估", "访谈岗位、梳理系统与数据，对照六项基础能力评估就绪度，选定值得先做的一件事。交付：就绪度评估报告、场景清单。",
           '<div class="arch"><div class="r core"><span>第 1–2 周</span><div class="c"><i>岗位访谈</i><i>系统与数据梳理</i><i>就绪度评估</i></div></div><div class="r"><span>交付</span><div class="c"><i>就绪度评估报告</i><i>场景清单</i></div></div></div>'),
          ("接入", "私有部署平台，以员工本人账号连接现有系统；和业务骨干一起把规则、口径与边界写成技能。交付：技能卡、指标卡、测试集。", shot(PANELS[2])),
          ("试点", "在一个岗位上用真实数据运行，按约定指标逐项验收，六项基础能力逐条核对。交付：运行记录、效果对比。", shot(PANELS[5])),
          ("上线", "技能经 AI 审查、沙箱测试、负责人审核后按范围发布，各用本人账号运行。", shot(PANELS[4])),
          ("推广", "把验证有效的做法发布到相邻岗位，培训企业自己的维护人员，成果全部交给企业。交付：推广计划、维护手册、培训。",
           '<div class="arch"><div class="r"><span>第 10–12 周</span><div class="c"><i>相邻岗位</i><i>维护人员培训</i></div></div><div class="r core"><span>交付</span><div class="c"><i>推广计划</i><i>维护手册</i><i>培训</i></div></div></div>')]
FDEP = (hero("驻场工程", "驻场工程师带着 czon 平台进驻企业现场，观察工作流程，和业务骨干一起，把一件具体的事做进生产环境，并把做成它的能力留给企业。",
             ("联系驻场工程师", BOOK), ("阅读产品理念", "../deck-org/"), "")
        + '<section class="sec">' + duo("AI 已经可用，<br>关键是让它在组织里见效", [
            ("驻场共建", "驻场工程师和业务骨干一起把 AI 做进生产环境，同时设好权限、测试与审计"),
            ("平台托底", "现场遇到平台尚未覆盖的需求，直接带回产品研发，在 czon 企业版里补齐"),
            ("留下能力", "技能、口径与知识卡全部归企业所有，培养企业自己的维护人员")],
            FDE_TEAM_FIG) + '</section>'
        + '<section class="sec">' + ch("从要解决的事出发，直到把它做成", "驻场从一件具体的事开始：哪项工作最耗时、最容易出错、最依赖少数几个人。先约定怎样才算做成，再用真实数据验证，把有效的做法变成可复用的能力。", ("说说你的第一个场景", BOOK))
        + cards([("梳理工作流程", "从企业今天的工作方式出发。驻场工程师和业务骨干坐在一起，找出最值得改变的那件事。"),
                 ("约定成功标准", "事先约定用什么验收：节省的工时、差错率、响应时间，或者客户体验。"),
                 ("在生产中验证", "尽快把可用的系统交到员工手里，用真实数据运行，每一轮迭代都根据实际使用改进。"),
                 ("推广有效做法", "把验证有效的流程、经验与系统连接，做成团队共享的技能与应用。")]) + '</section>'
        + '<section class="sec">' + ch("和知远驭盛一起，开发并交付", "从结果出发，一起搭建实现路径。") + tabs(FDE_PH) + '</section>'
        + '<section class="sec">' + ch("典型场景") + BENTO + LOGOS + '</section>'
        + '<section class="sec">' + ch("支撑驻场交付的平台", "czon 企业版把六项基础能力做成平台。驻场团队在平台上交付，企业在平台上继续扩展。", ("联系驻场团队", BOOK, "k"))
        + cards([("工作流程自动化", "系统之间靠人工衔接，拖慢了审批与交付。自动任务按时间或事件触发，以员工本人身份连接钉钉、ERP、CRM，全程留痕、关键动作人工确认。"),
                 ("企业上下文", "业务知识分散在制度、合同与各个系统里。知识库与口径定义统一管理，回答附出处，按权限可见。"),
                 ("流程梳理", "先看清工作在各个系统之间如何流转，再决定哪些步骤可以简化、哪些交给 AI。"),
                 ("能力沉淀", "一线用自然语言把方法做成技能与应用，经 AI 审查、沙箱测试、负责人审核后按范围发布。")]) + '</section>'
        + '<section class="sec">' + guide("产品理念", "AI Native 组织", "AI 进入企业以后，工作如何发起、由谁执行、谁来负责、如何管理。", ("阅读产品理念", "../deck-org/")) + '</section>'
        + '<section class="sec">' + ch("探索更多") + more([m for m in MORE_ALL if m[2] != "fde.html"] + [("AI Native 组织常用术语", "术语", "../glossary/", "t3", None)]) + '</section>'
        + '<section class="sec">' + ch("常见问题") + faq([
            ("驻场工程师（FDE）是做什么的？", "驻场工程师带着 czon 平台进驻企业现场，和业务骨干一起把一件具体的事做进生产环境：梳理流程、接入系统、写技能、用真实数据验证，直到它按约定指标运行。"),
            ("驻场工程是人力外包吗？", "驻场团队按场景交付，目标是让一个场景在平台上稳定运行，并把技能、口径与维护能力留给企业；平台没有覆盖的需求，回到产品里解决。"),
            ("驻场小组由哪些人组成？", "一个试点通常由一名全程驻场的智能体工程师牵头，业务顾问与数据工程师各约半人，企业业务骨干每周投入约 4 小时。"),
            ("什么样的事适合从驻场开始？", "规则明确、频次高、依赖多个系统的工作最适合：付款与报销审批、供应链交期核查、应收跟进、会议承诺跟踪等。"),
            ("怎样衡量是否成功？", "开始前约定验收指标，例如节省的工时、差错率、响应时间；试点期间按指标逐项验收，六项基础能力逐条核对。"),
            ("智能体在企业里答错，通常错在哪里？", "驻场中反复遇到四类错误：资料没取全、叫法对不上、版本用错、口径没定。驻场的很大一部分工作，就是把这些上下文整理清楚。"),
            ("上线以后怎么办？", "技能、口径与知识卡全部归企业所有，企业自己的维护人员已经完成培训；后续按范围推广到相邻岗位，驻场团队按需支持。"),
            ("需要多长时间？", "就绪度评估约 1 周，首个场景从启动到上线约 3 个月。")]) + '</section>'
        + end("选定一件事，驻场团队来搭建实现路径", "把最难的那件事交给驻场团队。", ("联系驻场工程师", BOOK)))

# ================= 信创与开源 =================
XCP = (hero("信创与开源", "每一层都可以选国产，代码看得见、可审计。平台与模型私有部署，支持离线安装；技能、口径与连接器归企业所有。", ("预约演示", BOOK), ("GitHub 源码", GH), None)
       + '<section class="sec">' + duo("信创：逐层可选国产", [
           ("芯片与算力", "鲲鹏、海光、飞腾、昇腾"), ("操作系统", "openEuler 系、银河麒麟、统信 UOS"), ("数据库", "达梦、人大金仓、OceanBase、GaussDB"),
           ("大模型", "DeepSeek、通义千问、智谱 GLM，本地推理"), ("适配验证", "适配版本在评估阶段逐项验证")], STACK, True) + '</section>'
       + '<section class="sec">' + ch("开源：代码看得见", "接触企业核心数据的软件，应当让企业看得见。")
       + cards([("可审计", "源码可以逐行审计，权限、边界与数据流向看得清。"), ("数据自主", "私有部署，数据保留在企业环境中。"),
                ("不被锁定", "模型网关兼容 OpenAI 接口，模型可以按任务更换。"), ("信创适配", "国产芯片、操作系统、数据库和大模型按层接入。"),
                ("持续升级", "平台随版本升级，企业的技能与口径保持可用。"), ("成本看得清", "投入集中在可度量的场景上，用量按人、按部门统计。")], 3) + '</section>'
       + '<section class="sec">' + ch("两个版本的源码")
       + cards([("czon 轻量版", "源码在 GitHub 公开，免费使用。", f'<span class="lnk" style="margin-top:auto">前往 GitHub {EXT}</span>', GH),
                ("czon 企业版", "源码随部署向企业开放，企业可以逐行审计；技能、口径与连接器归企业所有。", f'<span class="lnk" style="margin-top:auto">预约演示 {ARR}</span>', BOOK)], 2) + '</section>'
       + '<section class="sec">' + ch("常见问题") + faq([
           ("必须全部使用国产软硬件吗？", "不必。每一层都可以按企业要求选择，适配版本在评估阶段逐项验证。"),
           ("可以完全离线运行吗？", "可以。平台与大模型都可以部署在企业自有环境，支持离线安装；是否对外联网由企业决定。"),
           ("企业版的源码怎样获取？", "czon 企业版随部署向企业开放源码。")]) + '</section>'
       + end("从一个场景开始验证信创环境", "驻场团队在评估阶段逐项验证适配版本。", ("预约演示", BOOK)))

CONTENT = {
    "index": ("czon：把个人手里的 AI，变成组织的能力 | 知远驭盛", "知远驭盛为成长型组织搭建 AI Native 的组织底座。产品分 czon 企业版与 czon 轻量版。", HOME),
    "enterprise": ("czon 企业版：成长型组织的 AI Native 企业平台 | 知远驭盛", "czon 企业版面向成长型及以上组织，六项基础能力齐备。", ENT),
    "lite": ("czon 轻量版：10 人以下团队的 AI 工作台 | 知远驭盛", "czon 轻量版简单、轻便，一台服务器装好即用，免费使用，源码在 GitHub 公开。", LITE),
    "capabilities": ("AI Native 组织的六项基础能力 | czon", "数据主权、身份与权限、系统连接、决策支持、能力沉淀、组织洞察。", CAPP),
    "scenarios": ("典型场景 | czon", "付款审批、供应链早报、项目周会、客户动态、报销预检、应收提醒。", SCNP),
    "fde": ("驻场工程（FDE）| 知远驭盛", "驻场工程师带着 czon 平台进驻企业现场，约 3 个月上线首个场景。", FDEP),
    "xinchuang": ("信创与开源 | czon", "每一层都可以选国产，代码看得见、可审计。", XCP),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for key, (title, desc, body) in CONTENT.items():
        (OUT / f"{key}.html").write_text(page(key, title, desc, body))
        print(OUT / f"{key}.html")
