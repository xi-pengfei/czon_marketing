#!/usr/bin/env python3
"""产品页与六项基础能力页预览（第一轮），按金蝶产品页骨架：
首屏横幅，客户标识，为什么选择（架构图加要点，荣誉条），功能模块网格，按岗位标签页，
深色案例轮播，常见问题，收尾带，多栏页脚。标题一律居中。

python3 scripts/web_pages_preview.py  → docs/web/e1.html（企业版）、l1.html（轻量版）、c1.html（六项基础能力）
沿用首页第五轮（web_home_preview5）的导航、页脚与基础样式，复用第三轮的六个能力产品界面。
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import web_home_preview3 as h3  # noqa: E402
import web_home_preview5 as h5  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
WEB = ROOT / "docs" / "web"
NAMES = dict(ent="e1.html", lite="l1.html", caps="c1.html", home="h6.html")
GH = h5.GH
TICK, ARR, KLANG = h5.TICK, h5.ARR, h5.KLANG
CHECK = h3.CHECK
CAPS, PANELS = h3.CAPS, h3.PANELS


def cut(src, a, b):
    i = src.index(a)
    return src[i:src.index(b, i)]


PANEL_CSS = cut(h3.CSS, ".pn{ font-size:14px; }", "\n/* 典型场景 */").replace(".st{", ".pn .st{").replace(".st.wait{", ".pn .st.wait{").replace(".st.bk{", ".pn .st.bk{")
MX_CSS = cut(h3.CSS, ".mx3{", "\n.verdict{")

# ---------- 导航与页脚 ----------
def nav(cur):
    def a(key, href, text):
        return f'<a href="{href}"{" aria-current=page" if cur == key else ""}>{text}</a>'
    return f"""<header class="nav"><div class="wrap">
  <a class="brand" href="{NAMES['home']}" aria-label="czon 首页"><img src="assets/badge.svg" alt="czon" width="40" height="40"></a>
  <nav class="links" aria-label="主导航">
    <div class="pd"><a class="pd-t{" on" if cur in ("ent", "lite") else ""}" href="{NAMES['ent']}">产品<svg viewBox="0 0 12 8" width="10" height="7" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a>
      <div class="pd-m"><a href="{NAMES['ent']}"><b>czon 企业版<small>Enterprise</small></b><span>成长型及以上组织，六项基础能力齐备</span></a><a href="{NAMES['lite']}"><b>czon 轻量版<small>Lite</small></b><span>10 人以下小团队，免费下载，装好即用</span></a></div></div>
    {a("caps", NAMES['caps'], "六项基础能力")}<a href="scenarios/">典型场景</a><a href="fde/">交付服务</a><a href="open-source/">信创与开源</a></nav>
  <div class="right"><a class="tel" href="tel:4000293718">400 029 3718</a><a class="b1" href="book-fde/">预约演示</a>{KLANG}</div>
</div></header>"""


FOOT = h5.FOOT.replace('href="#products">czon 企业版', f'href="{NAMES["ent"]}">czon 企业版').replace('href="#products">czon 轻量版', f'href="{NAMES["lite"]}">czon 轻量版') \
    .replace('<li>数据主权</li><li>身份与权限</li><li>系统连接</li><li>决策支持</li><li>能力沉淀</li><li>组织洞察</li>',
             "".join(f'<li><a href="{NAMES["caps"]}#cap{k + 1}">{c[0]}</a></li>' for k, c in enumerate(CAPS))) \
    .replace('href="#delivery"', 'href="fde/"').replace('href="#xinchuang"', 'href="open-source/"')

LOGOS = "".join(f'<li><img class="{c}" src="assets/clients/{f}" alt="" loading="lazy"><span>{n}</span></li>' for f, c, n in
                [("avic.svg", "", "中航庆安"), ("hollysys.svg", "wide", "和利时"), ("xjtu.png", "wide", "西安交通大学"),
                 ("china-railway.svg", "", "中国铁路西安局集团"), ("china-railway.svg", "", "中国铁路乌鲁木齐局集团")])

# 图标（线性，品牌紫）
def ico(path):
    return f'<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'


I = {
    "home": ico('<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>'),
    "mate": ico('<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/><path d="M18 4l1 2 2 .5-1.5 1.5.3 2-1.8-1-1.8 1 .3-2L15 6.5l2-.5z"/>'),
    "skill": ico('<path d="M14 3l7 7-11 11H3v-7z"/><path d="M12 5l7 7"/>'),
    "app": ico('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 13h4M8 16h8"/>'),
    "auto": ico('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>'),
    "kb": ico('<path d="M4 4h10a4 4 0 0 1 4 4v12H8a4 4 0 0 1-4-4z"/><path d="M4 16a4 4 0 0 1 4-4h10"/>'),
    "conn": ico('<path d="M9 7H6a4 4 0 0 0 0 8h3M15 7h3a4 4 0 0 1 0 8h-3M8 11h8"/>'),
    "admin": ico('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>'),
    "user": ico('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c1-3.5 3.5-5.5 6.5-5.5s5.5 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.5c2 .8 3.2 2.8 3.5 5.5"/>'),
    "chat": ico('<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'),
    "model": ico('<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'),
    "file": ico('<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M12 11v6M9 14l3 3 3-3"/>'),
    "stop": ico('<circle cx="12" cy="12" r="9"/><rect x="9" y="9" width="6" height="6" rx="1"/>'),
    "quota": ico('<path d="M3 20h18M6 20V10M11 20V4M16 20v-7M21 20v-3"/>'),
    "log": ico('<path d="M5 3h11l3 3v15H5z"/><path d="M9 9h6M9 13h6M9 17h4"/>'),
    "voice": ico('<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>'),
}

# ---------- 公共样式 ----------
CSS = h5.CSS + PANEL_CSS + MX_CSS + r"""
/* 导航：产品下拉 */
.nav .links{ align-items:center; }
.nav .links a[aria-current], .pd-t.on{ color:var(--v); }
.pd{ position:relative; display:flex; align-items:center; height:72px; }
.pd-t{ display:inline-flex; align-items:center; gap:6px; }
.pd-m{ position:absolute; top:100%; left:-24px; width:340px; background:#fff; padding:12px; box-shadow:0 16px 40px -12px rgba(27,22,48,.3); border-top:2px solid var(--v); display:none; z-index:20; }
.pd:hover .pd-m, .pd:focus-within .pd-m{ display:grid; gap:4px; }
.nav .links .pd-m a{ display:block; padding:12px 14px; border-radius:6px; }
.nav .links .pd-m a:hover{ background:#F5F1FE; }
.pd-m b{ display:block; font-size:16px; color:var(--ink); } .pd-m b small{ font-size:12px; color:var(--v); margin-left:8px; font-weight:400; }
.pd-m span{ display:block; font-size:13px; color:var(--grey); margin-top:2px; }

/* 首屏横幅 */
.pb{ position:relative; overflow:hidden; color:#fff; background:radial-gradient(60% 80% at 85% 20%,rgba(142,107,240,.55),transparent 70%), radial-gradient(40% 60% at 10% 100%,rgba(63,169,181,.25),transparent 70%), linear-gradient(120deg,#1C0E52 0%,#2B1678 55%,#3A1C99 100%); }
.pb.lt{ color:var(--ink); background:linear-gradient(115deg,#F4F1FF 0%,#EEF0FF 45%,#F6EAFB 100%); }
.pb .wrap{ display:grid; grid-template-columns:1fr 1.05fr; gap:56px; align-items:center; min-height:520px; padding:56px 0; }
.pb .eb{ font-size:18px; opacity:.85; } .pb .eb small{ font-size:14px; margin-left:8px; opacity:.8; }
.pb h1{ font-size:44px; line-height:1.3; margin-top:12px; font-weight:700; }
.pb h1 em{ font-style:normal; background:linear-gradient(90deg,#C9B3FF,#7FD3DB); -webkit-background-clip:text; background-clip:text; color:transparent; }
.pb.lt h1 em{ background:linear-gradient(90deg,#5B2BC9,#8E6BF0 60%,#3FA9B5); -webkit-background-clip:text; background-clip:text; }
.pb p.d{ font-size:17px; line-height:1.85; margin-top:18px; opacity:.85; max-width:31em; }
.pb .cta{ display:flex; gap:16px; margin-top:34px; flex-wrap:wrap; }
.pb .v{ position:relative; display:flex; justify-content:center; }
.pb .v .ui{ max-width:580px; color:var(--ink); text-align:left; }
.shot{ color:var(--ink); }

/* 客户标识条 */
.lg{ padding:48px 0 40px; text-align:center; border-bottom:1px solid var(--line); }
.lg h2{ font-size:26px; }
.lg ul{ list-style:none; display:flex; justify-content:center; flex-wrap:wrap; gap:20px 56px; margin-top:28px; }
.lg li{ display:flex; align-items:center; gap:10px; font-size:15px; font-weight:700; color:#3B3654; }
.lg img{ height:32px; width:auto; filter:brightness(0); opacity:.7; } .lg img.wide{ height:26px; }

/* 为什么选择 */
.why{ display:grid; grid-template-columns:1.15fr 1fr; gap:48px; align-items:center; }
.why-pts{ display:grid; gap:26px; }
.why-pts b{ display:block; font-size:20px; } .why-pts p{ font-size:15px; color:var(--grey); margin-top:6px; line-height:1.75; }
.why-pts b::before{ content:""; display:inline-block; width:4px; height:16px; border-radius:2px; background:var(--v); margin-right:10px; vertical-align:-1px; }
.arch{ border-radius:12px; background:#fff; box-shadow:0 24px 60px -36px rgba(33,16,88,.45), 0 0 0 1px var(--line); padding:18px; font-size:13px; display:grid; gap:8px; }
.arch .r{ display:grid; grid-template-columns:86px 1fr; gap:10px; align-items:stretch; }
.arch .r > span{ display:grid; place-items:center; border-radius:6px; background:#F3F1F8; color:var(--grey); font-weight:700; font-size:12px; text-align:center; padding:6px; }
.arch .c{ display:grid; grid-template-columns:repeat(auto-fit,minmax(78px,1fr)); gap:6px; }
.arch .c i{ font-style:normal; display:grid; place-items:center; text-align:center; padding:9px 4px; border-radius:6px; border:1px solid var(--line); background:#FBFAFE; }
.arch .r.core > span{ background:var(--v); color:#fff; }
.arch .r.core .c i{ background:linear-gradient(135deg,#5B53D9,#7232DF); color:#fff; border:0; font-weight:700; }
.arch .r.sys .c i{ border-style:dashed; }
.honor{ display:grid; grid-template-columns:repeat(4,1fr); gap:24px; margin-top:56px; }
.honor div{ position:relative; text-align:center; padding:6px 34px; }
.honor div::before, .honor div::after{ content:""; position:absolute; top:0; bottom:0; width:22px; border:2px solid #CFC5F2; border-radius:50%; }
.honor div::before{ left:4px; border-right-color:transparent; border-top-color:transparent; } .honor div::after{ right:4px; border-left-color:transparent; border-top-color:transparent; }
.honor b{ display:block; font-size:24px; color:var(--v); } .honor span{ display:block; font-size:14px; color:#4A4560; margin-top:4px; }

/* 功能模块网格 */
.mods{ display:grid; grid-template-columns:repeat(4,1fr); gap:20px; }
.mod{ background:#fff; border-radius:8px; padding:28px 24px; box-shadow:0 8px 24px -16px rgba(33,16,88,.25); border:1px solid transparent; transition:border-color .2s, transform .2s; }
.mod:hover{ border-color:#CFC5F2; transform:translateY(-3px); }
.mod > svg{ color:var(--v); } .mod b{ display:block; font-size:20px; margin-top:14px; }
.mod p{ font-size:14px; color:var(--grey); margin-top:8px; line-height:1.75; }

/* 按岗位标签页 */
.rtabs{ display:flex; justify-content:center; gap:40px; border-bottom:1px solid var(--line); margin-bottom:40px; }
.rtabs button{ font:inherit; font-size:17px; background:none; border:0; border-bottom:3px solid transparent; padding:0 4px 14px; cursor:pointer; color:#4A4560; }
.rtabs button[aria-selected=true]{ color:var(--v); border-color:var(--v); font-weight:700; }
.rp{ display:grid; grid-template-columns:1fr 1.1fr; gap:56px; align-items:center; }
.rp[hidden]{ display:none; }
.rp h3{ font-size:30px; line-height:1.4; } .rp > div > p{ font-size:15px; color:var(--grey); margin-top:14px; line-height:1.8; }
.rp ul{ list-style:none; display:grid; gap:12px; margin:22px 0 30px; } .rp li{ display:flex; gap:10px; font-size:15px; } .rp li svg{ flex:none; margin-top:3px; }
.rp .shot{ border-radius:12px; background:#fff; padding:20px; box-shadow:0 30px 70px -40px rgba(33,16,88,.55), 0 0 0 1px var(--line); }

/* 深色案例轮播 */
.cs{ position:relative; color:#fff; background:radial-gradient(50% 80% at 80% 30%,rgba(114,50,223,.45),transparent 70%), #120A36; overflow:hidden; }
.cs .wrap{ position:relative; min-height:420px; padding:64px 0; }
.cs h2{ text-align:center; font-size:32px; }
.csl{ position:absolute; left:0; right:0; top:150px; display:grid; grid-template-columns:1fr 1fr; gap:48px; align-items:center; opacity:0; transition:opacity .8s; pointer-events:none; }
.csl.on{ opacity:1; pointer-events:auto; }
.csl small{ font-size:14px; color:#C9B3FF; } .csl h3{ font-size:28px; margin-top:10px; } .csl p{ font-size:15px; color:rgba(255,255,255,.7); margin-top:12px; line-height:1.8; max-width:30em; }
.csl a{ margin-top:26px; }
.csl .big{ text-align:center; font-family:Georgia,serif; } .csl .big b{ font-size:96px; font-weight:400; line-height:1; } .csl .big b i{ font-style:normal; font-size:40px; color:#C9B3FF; margin:0 14px; }
.csl .big span{ display:block; font-family:var(--font); font-size:15px; color:rgba(255,255,255,.65); margin-top:14px; }
.cs .cdots{ position:absolute; left:50%; bottom:32px; transform:translateX(-50%); display:flex; gap:8px; }
.cs .cdots button{ width:24px; height:4px; border:0; padding:0; border-radius:2px; background:rgba(255,255,255,.25); cursor:pointer; } .cs .cdots button.on{ background:#fff; width:36px; }

/* 三栏卡片 */
.c3{ display:grid; grid-template-columns:repeat(3,1fr); gap:24px; }
.c3 > div{ background:#fff; border-radius:8px; padding:28px; box-shadow:0 8px 24px -16px rgba(33,16,88,.25); display:flex; flex-direction:column; }
.c3 b{ font-size:20px; } .c3 p{ font-size:14px; color:var(--grey); margin-top:10px; line-height:1.8; flex:1; }
.c3 a{ margin-top:20px; align-self:flex-start; height:40px; padding:0 22px; font-size:14px; }

/* 版本对比 */
.vt{ width:100%; max-width:1000px; margin:0 auto; border-collapse:collapse; background:#fff; font-size:15px; box-shadow:0 8px 24px -16px rgba(33,16,88,.25); }
.vt th, .vt td{ padding:16px 22px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; }
.vt thead th{ font-size:18px; background:#FBFAFE; } .vt thead th small{ display:block; font-size:13px; font-weight:400; color:var(--grey); margin-top:2px; }
.vt tbody th{ font-weight:400; color:var(--grey); width:20%; }
.vt .on{ background:#F7F3FF; } .vt thead th.on{ color:var(--v); background:#F1EBFE; }
.vt tfoot td{ border:0; padding-top:22px; }

/* 三步开始 */
.go3{ display:grid; grid-template-columns:repeat(3,1fr); gap:24px; counter-reset:g; }
.go3 > div{ position:relative; background:#fff; border-radius:8px; padding:30px 26px; box-shadow:0 8px 24px -16px rgba(33,16,88,.25); }
.go3 > div::before{ counter-increment:g; content:"0" counter(g); display:block; font-family:Georgia,serif; font-size:40px; color:#C9B3FF; line-height:1; }
.go3 b{ display:block; font-size:20px; margin-top:14px; } .go3 p{ font-size:14px; color:var(--grey); margin-top:8px; line-height:1.8; }
.go3 code{ display:block; margin-top:14px; font-family:ui-monospace,Menlo,monospace; font-size:13px; background:#1B1630; color:#E6E0FF; border-radius:6px; padding:10px 12px; }

/* 常见问题 */
.faq{ max-width:1000px; margin:0 auto; }
.faq details{ border-bottom:1px solid var(--line); }
.faq summary{ list-style:none; cursor:pointer; display:flex; gap:14px; align-items:center; padding:20px 4px; font-size:17px; font-weight:700; }
.faq summary::-webkit-details-marker{ display:none; }
.faq summary::before{ content:"+"; flex:none; width:20px; font-size:24px; font-weight:300; color:var(--grey); line-height:1; }
.faq details[open] summary::before{ content:"−"; color:var(--v); }
.faq details p{ padding:0 4px 22px 38px; font-size:15px; color:var(--grey); line-height:1.85; }

/* 能力页 */
.capnav{ position:sticky; top:72px; z-index:15; background:rgba(255,255,255,.96); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); }
.capnav .wrap{ display:flex; justify-content:center; gap:36px; }
.capnav a{ display:block; padding:16px 2px 14px; font-size:15px; color:#4A4560; border-bottom:2px solid transparent; }
.capnav a em{ font-style:normal; color:var(--v); margin-right:6px; font-weight:700; }
.capnav a.on{ color:var(--v); border-color:var(--v); }
.capsec{ scroll-margin-top:140px; }
.capsec .st em.no{ display:block; font-style:normal; font-family:Georgia,serif; font-size:48px; line-height:1; color:#C9B3FF; margin-bottom:8px; }
.capbody{ display:grid; grid-template-columns:.85fr 1.15fr; gap:56px; align-items:center; }
.capbody .q, .capbody .vv{ font-size:16px; line-height:1.75; }
.capbody .q small, .capbody .vv small{ display:block; font-size:13px; color:var(--grey); margin-bottom:6px; }
.capbody .q{ padding:18px 20px; border-radius:8px; background:#F4F3F8; }
.capbody .q small{ color:var(--grey); }
.capbody ul{ list-style:none; display:grid; gap:14px; margin:26px 0; } .capbody li{ display:flex; gap:10px; font-size:16px; } .capbody li svg{ flex:none; margin-top:4px; }
.capbody .vv{ padding:18px 20px; border-radius:8px; background:#F3EEFD; font-weight:700; color:var(--v); }
.capbody .vv small{ color:var(--v); font-weight:400; }
.capbody .shot{ border-radius:12px; background:#fff; padding:20px; box-shadow:0 30px 70px -40px rgba(33,16,88,.55), 0 0 0 1px var(--line); }
.caphero .chips6{ display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
.chips6 a{ display:block; padding:18px 18px; border-radius:8px; background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.14); transition:background .2s; }
.chips6 a:hover{ background:rgba(255,255,255,.16); }
.chips6 em{ font-style:normal; font-family:Georgia,serif; font-size:22px; color:#C9B3FF; } .chips6 b{ display:block; font-size:17px; margin-top:4px; } .chips6 span{ display:block; font-size:13px; color:rgba(255,255,255,.65); margin-top:2px; }
.q4{ display:grid; grid-template-columns:repeat(4,1fr); gap:20px; margin-top:40px; }
.q4 div{ background:#fff; border-radius:8px; padding:22px; box-shadow:0 8px 24px -16px rgba(33,16,88,.25); }
.q4 small{ font-size:13px; color:var(--grey); } .q4 b{ display:block; font-size:17px; margin-top:6px; line-height:1.5; }
.paths2{ display:grid; grid-template-columns:1fr 1.1fr; gap:56px; align-items:center; }
.paths2 .vd{ display:grid; gap:18px; }
.paths2 .vd div{ border-left:3px solid #CFCADF; padding:6px 0 6px 18px; } .paths2 .vd div.on{ border-color:var(--v); }
.paths2 .vd b{ display:block; font-size:18px; } .paths2 .vd div.on b{ color:var(--v); } .paths2 .vd span{ font-size:14px; color:var(--grey); }
.mx3 .hb{ --p:var(--f); }

@media (max-width:960px){
  .pb .wrap, .why, .rp, .capbody, .paths2{ grid-template-columns:1fr; gap:36px; }
  .mods, .honor, .q4{ grid-template-columns:1fr 1fr; } .c3, .go3{ grid-template-columns:1fr; }
  .csl{ position:relative; top:auto; grid-template-columns:1fr; display:none; } .csl.on{ display:grid; margin-top:32px; } .cs .wrap{ padding-bottom:80px; }
  .capnav .wrap{ justify-content:flex-start; overflow-x:auto; gap:24px; } .capnav a{ white-space:nowrap; }
  .caphero .chips6{ grid-template-columns:1fr 1fr; } .rtabs{ gap:18px; overflow-x:auto; justify-content:flex-start; } .rtabs button{ white-space:nowrap; }
}
@media (max-width:600px){
  .pb h1{ font-size:32px; } .q4{ grid-template-columns:1fr; } .mods, .honor{ gap:12px; } .mod{ padding:18px 16px; } .mod b{ font-size:17px; } .honor div{ padding:6px 22px; } .honor b{ font-size:20px; } .vt th, .vt td{ padding:12px 10px; font-size:14px; }
  .arch .r{ grid-template-columns:1fr; } .csl .big b{ font-size:64px; } .rp h3{ font-size:24px; }
}
"""

JS = r"""
(function(){
  // 岗位标签页
  var rt = document.querySelectorAll('.rtabs button'), rp = document.querySelectorAll('.rp');
  rt.forEach(function(b,j){ b.addEventListener('click', function(){ rt.forEach(function(x,k){ x.setAttribute('aria-selected', k===j); }); rp.forEach(function(p,k){ p.hidden = k!==j; }); }); });
  // 案例轮播
  var cs = document.querySelectorAll('.csl'), cd = document.querySelectorAll('.cdots button'), ci = 0, ct;
  function cgo(k){ ci = k; cs.forEach(function(e,j){ e.classList.toggle('on', j===k); }); cd.forEach(function(e,j){ e.classList.toggle('on', j===k); }); }
  cd.forEach(function(d,j){ d.addEventListener('click', function(){ clearInterval(ct); cgo(j); }); });
  if (cs.length) ct = setInterval(function(){ cgo((ci+1)%cs.length); }, 6000);
  // 权限面板：同一问题，不同角色
  document.querySelectorAll('.pn-perm').forEach(function(p){ var R = [
    ['你负责的 6 位客户，本季度回款 82%。客户 D 逾期 12 天，金额 18.6 万，建议本周跟进。','6 / 186'],
    ['华东部 23 位客户回款 76%，逾期 4 家，最长 31 天，集中在 2 名销售名下。','23 / 186'],
    ['全公司 186 位客户回款 71%，逾期 412 万，其中华南占 46%。建议优先清理华南 90 天以上账龄。','186 / 186']];
    var bs = p.querySelectorAll('button'), i = 0, t2;
    function show(k){ i = k; p.dataset.r = k; bs.forEach(function(b,j){ b.setAttribute('aria-pressed', j===k); });
      p.querySelector('.pm-t').textContent = R[k][0]; p.querySelector('.pm-v b').textContent = R[k][1]; }
    bs.forEach(function(b,j){ b.addEventListener('click', function(){ clearInterval(t2); show(j); }); });
    show(0); t2 = setInterval(function(){ show((i+1)%3); }, 3000); });
  // 能力页：滚动时高亮当前能力
  var cn = document.querySelectorAll('.capnav a');
  if (cn.length){ var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){
      cn.forEach(function(a){ a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id); }); } }); }, {rootMargin:'-45% 0px -50% 0px'});
    document.querySelectorAll('.capsec').forEach(function(s){ io.observe(s); }); }
})();
"""


def page(cur, title, desc, body):
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">跳到正文</a>
{nav(cur)}
<main id="main">
{body}
</main>
{FOOT}
<script src="assets/site.js" defer></script>
<script>{JS}</script>
</body>
</html>
"""


def faq(items):
    return '<div class="faq">' + "".join(f'<details{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(items)) + '</div>'


def band(h, p, a, b, note):
    return f"""<section class="cta-band"><div class="wrap"><h2>{h}</h2><p>{p}</p>
  <div class="cta"><a class="b1" href="{a[1]}">{a[0]}</a><a class="b2" href="{b[1]}">{b[0]}</a></div><small>{note}</small></div></section>"""


def mods(items):
    return '<div class="mods">' + "".join(f'<div class="mod">{I[i]}<b>{n}</b><p>{t}</p></div>' for i, n, t in items) + '</div>'


LOGOSEC = f'<section class="lg"><div class="wrap"><h2>服务过的部分客户</h2><ul>{LOGOS}</ul></div></section>'

# ======================= 企业版 =======================
ARCH = """<div class="arch" aria-label="czon 企业版产品架构">
  <div class="r"><span>使用入口</span><div class="c"><i>钉钉</i><i>企业微信</i><i>飞书</i><i>网页</i><i>手机</i></div></div>
  <div class="r"><span>工作界面</span><div class="c"><i>首页</i><i>我的搭档</i><i>技能</i><i>网页应用</i><i>自动任务</i><i>知识库</i></div></div>
  <div class="r core"><span>六项基础能力</span><div class="c"><i>数据主权</i><i>身份与权限</i><i>系统连接</i><i>决策支持</i><i>能力沉淀</i><i>组织洞察</i></div></div>
  <div class="r"><span>运行支撑</span><div class="c"><i>大模型推理</i><i>独立执行环境</i><i>连接器</i><i>审核与审计</i></div></div>
  <div class="r sys"><span>现有系统</span><div class="c"><i>ERP</i><i>CRM</i><i>OA</i><i>MES</i><i>数据库</i><i>文档</i></div></div>
</div>"""

ROLES = [
    ("一线员工", "AI 搭档按本人权限，把重复的事做完",
     "用钉钉或网页直接交代工作。查数据、写周报、整理客户记录，AI 以员工本人的账号和权限去办，结果回到对话里。",
     ["以本人身份连接钉钉、ERP、CRM", "调用团队共享的技能，不必从头写提示词", "成果文件归本人，可直接下载转发"], h5.CHAT),
    ("中层管理者", "该定的事送到面前，附依据和 AI 看法",
     "夜间先由 AI 处理例行事项，常规的自动办完，需要本人决定的整理成决策简报，依据可逐条回溯原文。",
     ["首页：此刻、需要我做、与我有关", "决策简报附 AI 建议与可回溯依据", "同意、退回、追问一步完成"], PANELS[3]),
    ("高层管理者", "工作状况与 AI 成效，看得清",
     "AI 先处理了多少、直接完成多少、建议采纳率与人工改判，统一呈现；每一次操作都能按请求还原。",
     ["个人与部门工作洞察", "AI 建议的采纳与改判统计", "业务审计：谁、何时、用谁的权限、做了什么"], PANELS[5]),
    ("信息部门", "连接、权限、发布，集中管理",
     "系统连接、模型、额度与技能发布在一处管理。系统凭证由平台保管，技能与应用拿不到明文。",
     ["官方连接器优先，数据库默认只读", "技能经 AI 审查、沙箱测试、负责人审核后发布", "私有部署、离线安装，信创适配"], PANELS[2]),
]
rtabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if k == 0 else "false"}">{r[0]}</button>' for k, r in enumerate(ROLES))
rpanes = "".join(
    f'<div class="rp" role="tabpanel"{"" if k == 0 else " hidden"}><div><h3>{h}</h3><p>{p}</p><ul>{"".join(f"<li>{CHECK}{x}</li>" for x in pts)}</ul>'
    f'<a class="b1" href="book-fde/">预约演示</a></div><div class="shot">{ui}</div></div>'
    for k, (_, h, p, pts, ui) in enumerate(ROLES))

CASES = [("决策简报　付款审批", "付款审批，2 分钟做决定", "AI 预读合同、入库记录与资金日报，把依据整理成决策简报，管理者只做最后的判断。",
          '<b>40<i>→</i>2</b><span>每笔付款审批所需时间（分钟）</span>'),
         ("自动任务　供应链早报", "交期风险，每天 07:30 送达", "自动任务串联四项技能，跨钉钉、ERP、CRM 核查交期，受影响的工单与客户一并列出。",
          '<b>4</b><span>项技能串联，跨三个系统自动核查</span>'),
         ("业务闭环　项目周会", "会上的承诺，有人跟到底", "会上的承诺自动分派给责任人，到期核验完成情况，结果回到发起人。",
          '<b>3/3</b><span>项承诺按期核验闭环</span>')]
csl = "".join(f'<div class="csl{" on" if k == 0 else ""}"><div><small>{a}</small><h3>{b}</h3><p>{c}</p><a class="b2 w" href="scenarios/">查看场景 {ARR}</a></div><div class="big">{d}</div></div>' for k, (a, b, c, d) in enumerate(CASES))
cdots = "".join(f'<button type="button" aria-label="第 {k + 1} 个"{" class=on" if k == 0 else ""}></button>' for k in range(len(CASES)))

ENT = f"""
<section class="pb"><div class="wrap">
  <div><p class="eb">czon 企业版<small>Enterprise</small></p><h1>成长型组织的<br><em>AI Native 企业平台</em></h1>
    <p class="d">六项基础能力齐备：数据归企业，AI 以员工本人身份办事，现有系统照常运转，经验沉淀为组织资产，工作状况看得清。</p>
    <div class="cta"><a class="b1" href="book-fde/">预约演示</a><a class="b2 w" href="{NAMES['caps']}">了解六项基础能力</a></div></div>
  <div class="v">{h5.UI}</div>
</div></section>

{LOGOSEC}

<section class="sec"><div class="wrap">
  <div class="st"><h2>成长型组织为什么选择 czon 企业版？</h2><p>知远驭盛负责组织底座，企业在上面放心地编排流程、开发应用</p></div>
  <div class="why">{ARCH}
    <div class="why-pts">
      <div><b>AI 以员工本人身份办事</b><p>可见范围与本人在 ERP、钉钉中的权限一致，离职即停用，沿用现有授权体系。</p></div>
      <div><b>现有系统照常运转</b><p>以标准方式接入钉钉、ERP、CRM，保护既有信息化投入，上线快、扰动小。</p></div>
      <div><b>经验沉淀为组织资产</b><p>一线用自然语言把方法做成技能与应用，审核后按范围发布，人员流动不带走能力。</p></div>
      <div><b>数据与源码向企业开放</b><p>私有部署、离线安装；源码随部署向企业开放，可逐行审计。</p></div>
    </div></div>
  <div class="honor"><div><b>6 项</b><span>基础能力，试点中逐条验收</span></div><div><b>约 3 个月</b><span>从启动到首个场景上线</span></div><div><b>全栈信创</b><span>芯片到大模型均可选国产</span></div><div><b>源码开放</b><span>随部署向企业开放</span></div></div>
</div></section>

<section class="sec g"><div class="wrap">
  <div class="st"><h2>一个平台，覆盖 AI 进入组织的全过程</h2><p>员工使用、经验沉淀、系统连接与管理审计，在同一个平台里完成</p></div>
  {mods([("home", "首页", "此刻、需要我做、与我有关：变化与待办主动送达，不用到处找。"),
         ("mate", "我的搭档", "每位员工的 AI 搭档，以本人身份办事，记得本人的工作上下文。"),
         ("skill", "技能", "把好用的方法做成技能，团队共享调用，可回退、可下架。"),
         ("app", "网页应用", "用自然语言生成报价、对账等小应用，审核后按范围发布。"),
         ("auto", "自动任务", "按时间或事件触发，串联多项技能跨系统核查，结果主动送达。"),
         ("kb", "知识库", "制度、合同与项目资料统一管理，回答附出处，按权限可见。"),
         ("conn", "连接管理", "钉钉、ERP、CRM 等系统的接入方式、权限与状态集中管理。"),
         ("admin", "管理后台", "用户、部门、角色、模型与额度，以及业务审计与工作洞察。")])}
</div></section>

<section class="sec"><div class="wrap">
  <div class="st"><h2>从一线到管理层，每个岗位都用得上</h2><p>同一个平台，不同岗位看到的是各自的工作</p></div>
  <div class="rtabs" role="tablist">{rtabs}</div>{rpanes}
</div></section>

<section class="cs"><div class="wrap"><h2>典型场景</h2>{csl}<div class="cdots">{cdots}</div></div></section>

<section class="sec g"><div class="wrap">
  <div class="st"><h2>部署、信创与交付</h2><p>从一个场景做起，平台与成果都留在企业</p></div>
  <div class="c3">
    <div><b>私有部署</b><p>平台与大模型部署在企业自有环境，支持离线安装；是否对外联网由企业决定，每次变更记入审计。</p><a class="b2" href="{NAMES['caps']}#cap1">了解数据主权</a></div>
    <div><b>信创适配</b><p>芯片、操作系统、数据库与大模型逐层可选国产；适配版本在评估阶段逐项验证。</p><a class="b2" href="open-source/">了解信创与开源</a></div>
    <div><b>驻场交付</b><p>驻场工程师（FDE）带着平台进驻现场，评估、接入、试点、推广四步，约 3 个月首个场景上线。</p><a class="b2" href="fde/">了解交付服务</a></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="st"><h2>常见问题</h2></div>
  {faq([("czon 企业版适合多大规模的组织？", "面向成长型及以上组织，通常从一个部门、一个场景开始试点，再按范围推广到相邻部门。10 人以下的小团队可以先使用 czon 轻量版。"),
        ("需要替换现有的 ERP、OA 吗？", "不需要。czon 企业版以标准方式连接现有系统，以员工本人账号读取与写回，现有系统照常运转。"),
        ("AI 会不会看到员工无权查看的数据？", "不会。AI 以员工本人身份办事，展示、搜索、导出、执行分别校验权限；越权请求按本人真实权限作答并记入审计。"),
        ("员工自己做的技能，怎样变成团队可用的能力？", "技能经 AI 审查、沙箱测试和负责人审核后按范围发布，可回退、可下架、可转交维护，作者调岗后能力仍然保留。"),
        ("源码向企业开放是什么意思？", "czon 企业版随部署向企业开放源码，企业可以逐行审计；技能、口径与连接器归企业所有。"),
        ("从启动到上线需要多久？", "评估约 1 周，首个场景从启动到上线约 3 个月，期间六项基础能力在试点中逐条验收。")])}
</div></section>

{band("开启 AI Native 组织之旅", "预约一次产品演示，看六项基础能力在真实业务中如何运行", ("预约演示", "book-fde/"), ("了解交付服务", "fde/"), "预约后，驻场团队将与您联系，安排一次产品演示")}
"""

# ======================= 轻量版 =======================
LITE_ARCH = """<div class="arch" aria-label="czon 轻量版部署结构">
  <div class="r"><span>团队成员</span><div class="c"><i>浏览器</i><i>同一局域网</i><i>本人账号登录</i></div></div>
  <div class="r core"><span>czon 轻量版</span><div class="c"><i>对话与历史会话</i><i>技能</i><i>账号与角色</i><i>模型配置</i><i>额度与日志</i></div></div>
  <div class="r"><span>一台服务器</span><div class="c"><i>Ubuntu</i><i>Windows</i><i>macOS</i></div></div>
  <div class="r sys"><span>大模型</span><div class="c"><i>DeepSeek</i><i>通义千问</i><i>其他兼容接口</i></div></div>
</div>"""

VT = [("适用组织", "10 人以下小团队", "成长型及以上组织"), ("部署", "一台服务器，局域网内使用", "私有部署、离线安装、信创适配"),
      ("账号与权限", "账号、部门、角色权限", "钉钉、企业微信、飞书统一登录，按本人业务系统权限办事"),
      ("技能", "团队共享技能，按角色开放", "AI 审查、沙箱测试、负责人审核后按范围发布"),
      ("系统连接", "按需在技能中接入", "连接管理：钉钉、ERP、CRM 等，本人授权"), ("决策支持", "—", "首页与决策简报，例外管理"),
      ("管理", "额度与操作日志", "业务审计与组织洞察"), ("源码", "GitHub 公开", "随部署向企业开放"), ("获取方式", "免费下载", "预约演示")]
vt = "".join(f'<tr><th>{a}</th><td>{b}</td><td class="on">{c}</td></tr>' for a, b, c in VT)

LITE_FAQ = [("czon 轻量版收费吗？", "免费使用，源码在 GitHub 公开。"),
            ("需要什么样的服务器？", "一台能运行 Python 的服务器或电脑即可。Ubuntu 可直接运行，Windows 和 macOS 提供安装包；同一局域网内的成员用浏览器访问。"),
            ("模型怎么接入？", "管理员登录后在模型配置页面添加模型和密钥，支持兼容 OpenAI 接口的模型服务。密钥加密保存在本地，页面只显示“已配置”。"),
            ("团队成员之间能看到彼此的会话吗？", "不能。普通用户只能访问自己的会话；成果文件绑定到本人和会话，其他账号无法下载。"),
            ("团队变大以后怎么办？", "当需要以本人身份连接 ERP、CRM，或需要决策简报、技能审核发布、业务审计时，可以预约 czon 企业版演示。")]

LITE = f"""
<section class="pb lt"><div class="wrap">
  <div><p class="eb">czon 轻量版<small>Lite</small></p><h1>10 人以下团队的<br><em>AI 工作台</em></h1>
    <p class="d">简单、轻便：一台服务器装好即用，同一局域网内打开浏览器就能用。账号权限、模型管理、共享技能与操作日志一应俱全，免费使用。</p>
    <div class="cta"><a class="b1" href="{GH}">免费下载</a><a class="b2" href="{GH}">查看源码</a></div></div>
  <div class="v">{h5.CHAT}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="st"><h2>小团队为什么选择 czon 轻量版？</h2><p>不用为每个人分别开通 AI 账号，团队在一处使用、一处管理</p></div>
  <div class="why">{LITE_ARCH}
    <div class="why-pts">
      <div><b>装好即用</b><p>一台服务器装好，首次打开网页为管理员设置密码，团队成员用浏览器登录即可。</p></div>
      <div><b>账号与权限</b><p>按部门和角色分配可用的技能与模型，离开团队即停用账号。</p></div>
      <div><b>模型统一管理</b><p>模型与密钥由管理员统一配置，密钥加密保存在本地，成员看不到明文。</p></div>
      <div><b>团队共享技能</b><p>好用的方法做成技能，输入“/”即可调用，团队成员共享。</p></div>
    </div></div>
</div></section>

<section class="sec g"><div class="wrap">
  <div class="st"><h2>小团队需要的，都在里面</h2><p>功能精简，管理不少</p></div>
  {mods([("chat", "对话与历史会话", "回答实时输出，可随时停止；历史会话保存，本人可见。"),
         ("skill", "技能", "输入“/”选择本人角色允许的技能，后端再次校验权限。"),
         ("user", "账号、部门与角色", "创建与停用账号，按任意层级部门和角色分配权限。"),
         ("model", "模型配置", "添加模型与密钥，测试连接，按角色限制可用的模型。"),
         ("file", "附件与成果下载", "上传附件；生成的成果文件绑定本人和会话，可直接下载。"),
         ("quota", "用量额度", "按人、按部门设置每月用量额度，回答记录真实用量。"),
         ("log", "操作日志", "用户、角色与模型的管理操作留痕，运行日志脱敏保存。"),
         ("voice", "语音助手接入", "可选接入语音助手，沿用同一套账号、技能与模型。")])}
</div></section>

<section class="sec"><div class="wrap">
  <div class="st"><h2>三步开始使用</h2><p>按 GitHub 上的说明完成安装</p></div>
  <div class="go3">
    <div><b>下载</b><p>从 GitHub 获取 czon 轻量版。</p><code>github.com/xi-pengfei/czon_agent</code></div>
    <div><b>安装</b><p>Ubuntu 直接运行；Windows 和 macOS 使用安装包。</p><code>python main.py webui</code></div>
    <div><b>打开浏览器</b><p>为管理员设置密码，添加模型，创建团队成员账号。</p><code>http://服务器地址:8000</code></div>
  </div>
</div></section>

<section class="sec g"><div class="wrap">
  <div class="st"><h2>轻量版与企业版</h2><p>从小团队起步，组织变大以后平滑过渡</p></div>
  <table class="vt"><thead><tr><th></th><th>czon 轻量版 Lite<small>简单、轻便</small></th><th class="on">czon 企业版 Enterprise<small>六项基础能力齐备</small></th></tr></thead>
  <tbody>{vt}</tbody><tfoot><tr><td></td><td><a class="b2" href="{GH}">免费下载</a></td><td><a class="b1" href="book-fde/">预约演示</a></td></tr></tfoot></table>
</div></section>

<section class="sec"><div class="wrap"><div class="st"><h2>常见问题</h2></div>{faq(LITE_FAQ)}</div></section>

{band("现在就开始使用", "下载 czon 轻量版，十分钟让团队用上自己的 AI 工作台", ("免费下载", GH), ("了解企业版", NAMES['ent']), "源码在 GitHub 公开，免费使用")}
"""

# ======================= 六项基础能力 =======================
chips6 = "".join(f'<a href="#cap{k + 1}"><em>{k + 1:02d}</em><b>{c[0]}</b><span>{c[1]}</span></a>' for k, c in enumerate(CAPS))
capnav = "".join(f'<a href="#cap{k + 1}"><em>{k + 1:02d}</em>{c[0]}</a>' for k, c in enumerate(CAPS))
capsecs = "".join(
    f'<section class="sec capsec{" g" if k % 2 else ""}" id="cap{k + 1}"><div class="wrap">'
    f'<div class="st"><em class="no">{k + 1:02d}</em><h2>{c[0]}</h2><p>{c[1]}</p></div>'
    f'<div class="capbody"><div><p class="q"><small>管理问题</small>{c[2]}</p><ul>{"".join(f"<li>{CHECK}{x}</li>" for x in c[4])}</ul>'
    f'<p class="vv"><small>管理价值</small>{c[3]}</p></div><div class="shot">{PANELS[k]}</div></div></div></section>'
    for k, c in enumerate(CAPS))
mx = "".join(f'<div class="mx-k">{k + 1:02d}　{c[0]}</div><div>{h3.hb(a, 0)}</div><div>{h3.hb(b, 0)}</div><div class="on">{h3.hb(4, 0, True)}</div>'
             for k, (c, (a, b)) in enumerate(zip(CAPS, h3.PATHS)))

CAPS_PAGE = f"""
<section class="pb caphero"><div class="wrap">
  <div><p class="eb">czon 企业版</p><h1>AI Native 组织的<br><em>六项基础能力</em></h1>
    <p class="d">AI 放大个人的能力，组织的能力需要一套整体架构。六项基础能力各对应一个管理问题，都有对应的产品机制，并可在试点中逐条验收。</p>
    <div class="cta"><a class="b1 w" href="book-fde/">预约演示</a><a class="b2 w" href="{NAMES['ent']}">了解企业版</a></div></div>
  <div class="chips6">{chips6}</div>
</div></section>

<nav class="capnav" aria-label="六项基础能力"><div class="wrap">{capnav}</div></nav>

<section class="sec"><div class="wrap">
  <div class="st"><h2>个人用 AI 做出的东西，进入组织之前要回答四个问题</h2><p>身份、权限、系统连接、发布审核与审计需要统一设计，这正是组织底座的工作</p></div>
  <div class="q4">{"".join(f'<div><small>{a}</small><b>{b}</b></div>' for a, b in h3.GAP)}</div>
</div></section>

{capsecs}

<section class="sec g"><div class="wrap">
  <div class="st"><h2>三种做法，六项能力的对照</h2><p>个体自发使用与全面限制，都难以让六项同时成立</p></div>
  <div class="paths2">
    <div class="vd"><div><b>自发使用：不可持续</b><span>效率在个人，风险在企业</span></div><div><b>全面限制：不可持续</b><span>风险未消除，能力已落后</span></div><div class="on"><b>纳入统一的企业平台</b><span>安全、效率与沉淀同时成立</span></div></div>
    <div class="mx3"><div class="h">基础能力</div><div class="h">自发使用</div><div class="h">全面限制</div><div class="h on">统一平台</div>{mx}</div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="st"><h2>常见问题</h2></div>
  {faq([("六项基础能力都要一次建好吗？", "不需要。从一个场景开始试点，六项能力随平台一起部署，在试点中逐条验收，再按范围推广。"),
        ("六项能力和现有的信息化系统是什么关系？", "现有系统照常运转。六项能力是 AI 进入组织的底座，以员工本人身份、标准方式连接现有系统。"),
        ("企业自己还需要做什么？", "企业在底座之上编排流程、开发技能与应用；知远驭盛负责底座，驻场团队协助第一个场景落地，并培养企业自己的维护人员。")])}
</div></section>

{band("看六项基础能力在真实业务中如何运行", "预约一次产品演示，用企业自己的流程和数据验证", ("预约演示", "book-fde/"), ("了解交付服务", "fde/"), "预约后，驻场团队将与您联系，安排一次产品演示")}
"""

PAGES = [
    ("ent", "czon 企业版：成长型组织的 AI Native 企业平台 | 知远驭盛", "czon 企业版面向成长型及以上组织，六项基础能力齐备：数据主权、身份与权限、系统连接、决策支持、能力沉淀、组织洞察。", ENT),
    ("lite", "czon 轻量版：10 人以下团队的 AI 工作台 | 知远驭盛", "czon 轻量版简单、轻便：一台服务器装好即用，账号权限、模型管理、共享技能与操作日志一应俱全，免费使用，源码在 GitHub 公开。", LITE),
    ("caps", "AI Native 组织的六项基础能力 | czon", "数据主权、身份与权限、系统连接、决策支持、能力沉淀、组织洞察：AI Native 组织的六项基础能力。", CAPS_PAGE),
]

if __name__ == "__main__":
    for key, title, desc, body in PAGES:
        out = WEB / NAMES[key]
        out.write_text(page(key, title, desc, body))
        print(out)
