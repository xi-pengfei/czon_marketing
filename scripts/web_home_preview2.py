#!/usr/bin/env python3
"""首页新版预览第二轮：金蝶式信息架构 + 六项基础能力为组织底座 + 两条产品线。

python3 scripts/web_home_preview2.py [文件名]  → docs/web/<文件名>（默认 h2.html）
沿用现有官网的页脚、site.css；本页新增样式与脚本内联，定稿后并入 build_web.py。
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "web" / (sys.argv[1] if len(sys.argv) > 1 else "h2.html")
cur = (ROOT / "docs" / "web" / "index.html").read_text()

LANGSEL = re.search(r'<details class="langsel">.*?</details>', cur, re.S).group(0)
TELSVG = re.search(r'<a class="tel"[^>]*>(<svg.*?</svg>)', cur, re.S).group(1)
CAL = re.search(r'<svg class="ic".*?</svg>', cur, re.S).group(0)
GH = "https://github.com/xi-pengfei/czon_agent"
CHECK = '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="#EFEAFD"/><path d="M6 10.2l2.6 2.6L14 7.4" fill="none" stroke="#5B2BC9" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

NAV = f"""<header class="nav"><div class="wrap">
  <a class="brand" href="./" aria-label="czon 首页"><img src="assets/badge.svg" alt="czon" width="40" height="40"></a>
  <nav class="links" aria-label="主导航">
    <div class="dd"><a href="#products" class="dd-t">产品<svg viewBox="0 0 12 8" width="10" height="7" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></a>
      <div class="dd-m"><div class="dd-g"><small>按组织规模</small>
        <a href="#products"><b>czon 远航</b><span>成长型及以上组织</span></a>
        <a href="#products"><b>czon 轻舟</b><span>10 人以下小团队</span></a></div>
        <div class="dd-g"><small>了解更多</small><a href="#capabilities"><b>六项基础能力</b><span>AI Native 组织的底座</span></a><a href="#products"><b>版本对比</b><span>按六项能力逐项对照</span></a></div></div></div>
    <a href="#capabilities">六项基础能力</a><a href="#delivery">交付服务</a><a href="#xinchuang">信创与开源</a><a href="glossary/">资源</a></nav>
  <div class="right"><a class="tel" href="tel:4000293718">{TELSVG}400 029 3718</a>
  {LANGSEL}
  <a class="btn book sm" href="book-fde/">{CAL}<span>预约演示</span></a></div>
</div></header>"""

foot = re.search(r'<footer class="foot">.*?</footer>', cur, re.S).group(0)
foot = re.sub(r'<nav class="flinks".*?</nav>',
    '<nav class="flinks" aria-label="页脚导航"><a href="#products">czon 远航</a><a href="#products">czon 轻舟</a>'
    '<a href="#capabilities">六项基础能力</a><a href="#delivery">交付服务</a><a href="#xinchuang">信创与开源</a><a href="book-fde/">预约演示</a></nav>',
    foot, flags=re.S)
foot = foot.replace('alt="czon · AI Native 先行一步"', 'alt="czon AI Native 先行一步"').replace('</a> · czon.cn', '</a>　czon.cn')

# ---------- 内容 ----------
CAPS = [
    ("数据主权", "合同、报价贴进外部 AI，数据流向无从掌握", "平台与模型部署在企业自有环境，是否对外联网由企业决定", "经营数据始终归企业所有，保密与合规风险可控"),
    ("身份与权限", "AI 账号散落个人手中，权限过大，离职难以收回", "AI 以员工本人身份办事，可见范围与本人权限一致", "沿用现有授权体系，无需另建一套 AI 管控规则"),
    ("系统连接", "AI 与业务系统脱节，信息靠复制粘贴、口头追问", "以标准方式接入钉钉、ERP、CRM，原系统照常运转", "保护既有信息化投入，上线快、扰动小"),
    ("决策支持", "管理者时间耗在找信息、追进度，例外发现滞后", "变化与待办主动送到负责人面前，附 AI 看法与可回溯依据", "时间从找信息转向做决策，例外及时发现"),
    ("能力沉淀", "好用的方法留在个人手里，人一走经验就断", "一线人员用自然语言把经验做成技能与应用，审核后按范围发布", "个人经验沉淀为组织资产，人员流动不带走能力"),
    ("组织洞察", "AI 用得怎样、工作重心是否偏移，管理者说不清", "工作重心、承诺兑现与 AI 建议的采纳、改判统一呈现，操作全程留痕", "问题及时暴露，投入产出看得清，经得起内控与审计"),
]
caps = "".join(
    f'<article class="cap rv" style="--d:{.1 + k * .08:.2f}s"><header><em class="num">{k + 1:02d}</em><h3>{n}</h3></header>'
    f'<dl><dt>管理问题</dt><dd>{q}</dd><dt>实现方式</dt><dd>{h}</dd><dt>管理价值</dt><dd class="val">{v}</dd></dl></article>'
    for k, (n, q, h, v) in enumerate(CAPS))

GAP = [("做一个报价计算器", "谁可以使用，以谁的权限读取 ERP 价格"),
       ("写一段对账脚本", "系统密钥放在哪里，出了差错如何追溯"),
       ("整理一份客户分析", "数据是否流出企业，结论依据能否回溯"),
       ("搭一个自动提醒", "作者调岗以后，由谁维护、谁来审批变更")]
gap = "".join(f'<tr class="rv" style="--d:{.15 + k * .12:.2f}s"><td>{a}</td><td><i>→</i>{b}</td></tr>' for k, (a, b) in enumerate(GAP))

STEPS = [("评估", "第 1–2 周", "访谈岗位、梳理系统与数据，对照六项基础能力评估就绪度，选定第一个场景。"),
         ("接入", "第 2–5 周", "私有部署平台，以员工本人账号连接钉钉、ERP、CRM，把骨干经验写成技能。"),
         ("试点", "第 5–10 周", "在一个场景中用真实数据运行，六项基础能力逐条验收。"),
         ("推广", "第 10–12 周", "按范围发布到相邻部门，培养企业自己的维护人员。")]
steps = "".join(f'<li><i class="num">{k + 1:02d}</i><b>{a}</b><em>{w}</em><p>{p}</p></li>' for k, (a, w, p) in enumerate(STEPS))

XC = [("芯片与算力", "鲲鹏、海光、飞腾、昇腾"), ("操作系统", "openEuler 系、银河麒麟、统信 UOS"),
      ("数据库", "达梦、人大金仓、OceanBase、GaussDB"), ("大模型", "DeepSeek、通义千问、智谱 GLM")]
xc = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in XC)

CSS = r"""
.rv{ opacity:0; transform:translateY(12px); transition:opacity .6s var(--d,0s), transform .6s var(--d,0s); }
.in .rv{ opacity:1; transform:none; }
.num{ font-family:Georgia,"Times New Roman",serif; font-variant-numeric:lining-nums tabular-nums; font-style:normal; font-weight:400; }
.khead .eyebrow{ margin:0 0 10px; font-size:14px; font-weight:700; color:var(--violet); letter-spacing:.04em; }
.khead h2 em{ font-style:normal; color:var(--violet); }

/* 导航：产品下拉 */
.nav .links{ align-items:center; }
.dd{ position:relative; }
.dd-t{ display:inline-flex; align-items:center; gap:6px; }
.dd-m{ position:absolute; left:-24px; top:100%; padding-top:18px; display:none; }
.dd:hover .dd-m, .dd:focus-within .dd-m{ display:flex; }
.dd-m{ gap:0; }
.dd-m::before{ content:""; position:absolute; inset:18px 0 0; background:#fff; border-radius:14px; box-shadow:0 30px 60px -20px rgba(33,16,88,.35), 0 0 0 1px var(--line); }
.dd-g{ position:relative; width:250px; padding:20px 22px; display:grid; gap:4px; align-content:start; }
.dd-g + .dd-g{ border-left:1px solid var(--line); }
.dd-g small{ font-size:12px; color:var(--grey); font-weight:400; margin-bottom:4px; }
.nav .links .dd-g a{ display:block; padding:8px 10px; margin:0 -10px; border-radius:8px; border:0; }
.nav .links .dd-g a:hover{ background:#F3EEFD; }
.dd-g a b{ display:block; font-size:16px; } .dd-g a span{ font-size:14px; color:var(--grey); font-weight:400; }

/* 首屏 */
.h2hero{ background:linear-gradient(180deg,#F1EDFC 0%,#FFFFFF 100%); padding:80px 0 72px; overflow:hidden; }
.h2hero .wrap{ display:grid; grid-template-columns:1fr 1.08fr; gap:56px; align-items:center; }
.h2hero .kicker{ font-size:14px; font-weight:700; color:var(--violet); letter-spacing:.06em; }
.h2hero h1{ font-size:48px; line-height:1.3; margin:16px 0 20px; }
.h2hero h1 em{ font-style:normal; color:var(--violet); }
.h2hero .lead{ font-size:18px; line-height:1.85; color:var(--grey); max-width:30em; }
.h2hero .cta{ display:flex; gap:14px; flex-wrap:wrap; margin-top:32px; }
.h2hero .small{ margin-top:18px; font-size:14px; color:var(--grey); } .h2hero .small a{ color:var(--violet); font-weight:700; }
/* 产品界面 */
.ui{ border-radius:16px; background:#fff; box-shadow:0 40px 80px -40px rgba(33,16,88,.5), 0 0 0 1px var(--line); overflow:hidden; font-size:14px; }
.ui-top{ display:flex; align-items:center; gap:10px; padding:10px 16px; border-bottom:1px solid var(--line); font-size:12px; color:var(--grey); }
.ui-top i{ width:8px; height:8px; border-radius:50%; background:#DCD7EC; }
.ui-top span{ margin-left:8px; padding:3px 12px; border-radius:6px; background:#F6F4FB; }
.ui-body{ display:grid; grid-template-columns:120px 1fr; min-height:380px; }
.ui-nav{ background:#F8F7FC; border-right:1px solid var(--line); padding:14px 10px; display:grid; gap:4px; align-content:start; }
.ui-nav b{ font-size:14px; padding:0 8px 10px; } .ui-nav span{ padding:7px 10px; border-radius:8px; color:var(--grey); font-size:14px; }
.ui-nav span.on{ background:#EEE7FD; color:var(--violet); font-weight:700; }
.ui-main{ padding:16px 18px; display:grid; gap:12px; align-content:start; }
.ui-h{ display:flex; justify-content:space-between; align-items:center; font-weight:700; }
.ui-h small{ font-weight:400; color:var(--grey); font-size:12px; }
.ui-now{ display:flex; gap:10px; align-items:center; padding:10px 12px; border-radius:10px; background:#F6F4FB; }
.ui-now::before{ content:""; flex:none; width:8px; height:8px; border-radius:50%; background:var(--violet); animation:blink 1.6s infinite; }
@keyframes blink{ 50%{ opacity:.25; } }
.ui-now p{ flex:1; } .ui-now em{ font-style:normal; font-size:12px; color:var(--violet); white-space:nowrap; }
.ui-card{ border:1px solid var(--line); border-radius:12px; padding:14px; box-shadow:0 12px 30px -24px rgba(33,16,88,.5); }
.ui-card small{ font-size:12px; color:var(--violet); font-weight:700; }
.ui-card h4{ font-size:16px; margin:4px 0 8px; display:flex; justify-content:space-between; gap:10px; }
.ui-card h4 b{ color:var(--violet); font-family:Georgia,serif; font-weight:400; }
.ui-ev{ display:grid; gap:6px; }
.ui-ev span{ display:block; font-size:12px; color:#3B3554; padding:6px 8px; border-radius:6px; background:#F6F4FB; }
.ui-ev span.risk{ background:#FBF3F5; }
.ui-ai{ margin-top:10px; font-size:14px; } .ui-ai b{ color:var(--violet); }
.ui-act{ display:flex; gap:8px; margin-top:10px; }
.ui-act span{ font-size:12px; padding:6px 14px; border-radius:8px; border:1px solid var(--line); }
.ui-act span.go{ background:var(--violet); color:#fff; border-color:var(--violet); }
.ui-rel{ font-size:12px; color:var(--grey); }

/* 数字条 */
.h2nums{ background:#fff; padding:0 0 72px; }
.h2nums ul{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); border-top:3px solid var(--ink); }
.h2nums li{ padding:22px 20px 0 0; }
.h2nums li + li{ padding-left:24px; border-left:1px solid var(--line); }
.h2nums b{ display:block; font-size:40px; line-height:1.1; color:var(--violet); }
.h2nums b small{ font-size:18px; margin-left:4px; color:var(--ink); font-family:var(--font); }
.h2nums span{ display:block; margin-top:8px; font-size:14px; color:var(--grey); }

/* 产品卡 */
.prods{ display:grid; grid-template-columns:1.15fr 1fr; gap:24px; }
.prod{ border-radius:16px; background:#fff; border:1px solid var(--line); padding:32px; display:flex; flex-direction:column; position:relative; overflow:hidden; }
.prod.flag{ background:linear-gradient(160deg,#2A1670,var(--deep)); color:#fff; border:0; }
.prod .fit{ display:inline-block; font-size:12px; font-weight:700; padding:4px 12px; border-radius:99px; background:#F0EBFD; color:var(--violet); align-self:flex-start; }
.prod.flag .fit{ background:rgba(255,255,255,.14); color:#fff; }
.prod h3{ font-size:28px; margin:16px 0 4px; } .prod h3 small{ font-size:16px; font-weight:400; margin-left:10px; opacity:.7; }
.prod > p{ font-size:16px; color:var(--grey); } .prod.flag > p{ color:var(--mist); }
.prod ul{ list-style:none; display:grid; gap:12px; margin:24px 0; flex:1; }
.prod li{ display:flex; gap:10px; font-size:16px; } .prod li svg{ flex:none; margin-top:4px; }
.prod.flag li svg circle{ fill:rgba(255,255,255,.14); } .prod.flag li svg path{ stroke:#fff; }
.prod .tags{ display:flex; gap:8px; flex-wrap:wrap; margin-bottom:24px; }
.prod .tags span{ font-size:12px; padding:3px 10px; border-radius:6px; border:1px solid var(--line); color:var(--grey); }
.prod.flag .tags span{ border-color:rgba(255,255,255,.25); color:var(--mist); }
.prod .cta{ display:flex; gap:12px; flex-wrap:wrap; }
.prod.flag .btn.book{ background:#fff; color:var(--deep); }
.prod.flag .btn.line{ border-color:rgba(255,255,255,.35); color:#fff; background:transparent; }
.prod-note{ text-align:center; margin-top:24px; font-size:14px; color:var(--grey); }

/* 组织底座 */
.base{ display:grid; grid-template-columns:1fr 1.05fr; gap:56px; align-items:center; }
.gapt{ width:100%; border-collapse:collapse; font-size:16px; }
.gapt th{ text-align:left; font-size:14px; color:var(--grey); font-weight:700; padding:0 0 12px; border-bottom:3px solid var(--ink); }
.gapt td{ padding:16px 0; border-bottom:1px solid var(--line); vertical-align:top; }
.gapt td:first-child{ width:40%; font-weight:700; padding-right:16px; }
.gapt td:last-child{ color:var(--grey); } .gapt td i{ font-style:normal; color:var(--violet); margin-right:8px; }
.gap-c{ margin-top:20px; font-size:16px; line-height:1.8; }
.gap-c b{ color:var(--violet); }
.stack{ display:grid; gap:10px; }
.lay{ border-radius:14px; padding:18px 20px; display:grid; grid-template-columns:120px 1fr; gap:16px; align-items:center; }
.lay > div:first-child b{ display:block; font-size:16px; } .lay > div:first-child small{ font-size:12px; color:var(--grey); }
.lay .chips{ display:flex; flex-wrap:wrap; gap:8px; }
.lay .chips span{ font-size:14px; padding:6px 12px; border-radius:8px; background:#fff; border:1px solid var(--line); }
.lay.top{ background:#F6F4FB; }
.lay.mid{ background:linear-gradient(135deg,#5B53D9,#7232DF); color:#fff; box-shadow:0 24px 50px -24px rgba(91,43,201,.7); }
.lay.mid > div:first-child small{ color:#E3D9FF; }
.lay.mid .chips span{ background:rgba(255,255,255,.14); border-color:rgba(255,255,255,.25); color:#fff; font-weight:700; }
.lay.mid .chips span em{ font-style:normal; font-family:Georgia,serif; font-weight:400; margin-right:4px; opacity:.8; }
.lay.bot{ background:#fff; border:1px dashed rgba(27,22,48,.2); }
.lay-arr{ text-align:center; font-size:12px; color:var(--grey); }

/* 六项基础能力 */
.caps{ display:grid; grid-template-columns:repeat(3,1fr); gap:24px; }
.cap{ border-top:3px solid var(--ink); padding-top:18px; }
.cap header{ display:flex; align-items:baseline; gap:12px; }
.cap header em{ font-size:28px; color:var(--violet); }
.cap h3{ font-size:22px; }
.cap dl{ margin-top:14px; display:grid; grid-template-columns:64px 1fr; gap:10px 12px; font-size:14px; line-height:1.7; }
.cap dt{ color:var(--grey); font-size:12px; padding-top:2px; }
.cap dd.val{ font-weight:700; color:var(--violet); }
.caps-f{ display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-top:40px; padding:18px 24px; border-radius:12px; background:#F3EEFD; font-size:16px; }
.caps-f b{ color:var(--violet); } .caps-f a{ font-weight:700; color:var(--violet); }

/* 三类角色 */
.roles3{ display:grid; grid-template-columns:repeat(3,1fr); gap:24px; }
.rcard{ border-radius:16px; background:#fff; border:1px solid var(--line); padding:28px; display:flex; flex-direction:column; }
.rcard small{ font-size:14px; font-weight:700; color:var(--violet); }
.rcard h3{ font-size:22px; line-height:1.45; margin:8px 0 16px; }
.rcard ul{ list-style:none; display:grid; gap:10px; flex:1; }
.rcard li{ display:flex; gap:10px; font-size:14px; line-height:1.7; } .rcard li svg{ flex:none; margin-top:3px; }
.rmini{ margin-top:22px; border-radius:12px; background:#F6F4FB; padding:14px; font-size:12px; }
.rmini b{ font-size:14px; }
.rmini .row{ display:flex; justify-content:space-between; align-items:center; gap:8px; margin-top:8px; }
.rmini .pill{ padding:3px 10px; border-radius:99px; background:#fff; color:var(--violet); font-weight:700; }
.rmini .pill.ok{ background:var(--violet); color:#fff; }
.rmini .bar{ display:flex; height:10px; border-radius:99px; overflow:hidden; margin-top:10px; background:#E4E0F0; }
.rmini .bar i{ width:0; transition:width 1.2s .4s; } .in .rmini .bar i{ width:var(--w); }
.rmini .bar i:nth-child(1){ background:#C9B3FF; } .rmini .bar i:nth-child(2){ background:var(--violet); }
.rmini .lg{ display:flex; justify-content:space-between; margin-top:6px; color:var(--grey); }
.rmini .cmp{ display:grid; grid-template-columns:1fr auto 1fr; gap:8px; align-items:center; margin-top:10px; text-align:center; }
.rmini .cmp div{ background:#fff; border-radius:8px; padding:8px; }
.rmini .cmp b{ display:block; font-family:Georgia,serif; font-weight:400; font-size:22px; color:var(--ink); }
.rmini .cmp div:last-child b{ color:var(--violet); } .rmini .cmp > i{ font-style:normal; color:var(--violet); }

/* 交付 */
.dsteps{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:0; border-top:3px solid var(--ink); }
.dsteps li{ padding:20px 20px 0 0; position:relative; }
.dsteps li + li{ padding-left:20px; border-left:1px solid var(--line); }
.dsteps i{ font-size:28px; color:var(--violet); display:block; }
.dsteps b{ font-size:22px; } .dsteps em{ font-style:normal; font-size:14px; color:var(--violet); margin-left:8px; }
.dsteps p{ font-size:14px; color:var(--grey); margin-top:8px; line-height:1.75; }
.dteam{ display:grid; grid-template-columns:auto 1fr 1fr 1fr; gap:24px; align-items:center; margin-top:40px; padding:22px 28px; border-radius:12px; background:#fff; border:1px solid var(--line); }
.dteam > b{ font-size:16px; } .dteam div{ display:flex; gap:10px; } .dteam div svg{ flex:none; margin-top:3px; }
.dteam div b{ display:block; font-size:16px; } .dteam div span{ font-size:14px; color:var(--grey); }

/* 信创与开源 */
.xc{ background:var(--deep); color:#fff; position:relative; overflow:hidden; }
.xc::before{ content:""; position:absolute; inset:0; background:radial-gradient(50% 70% at 15% 20%,rgba(114,50,223,.45),transparent 70%); }
.xc .wrap{ position:relative; padding:88px 0; display:grid; grid-template-columns:1.35fr 1fr; gap:56px; }
.xc .eyebrow{ font-size:14px; font-weight:700; color:#C9B3FF; letter-spacing:.04em; }
.xc h2{ font-size:32px; line-height:1.4; margin:10px 0 12px; }
.xc p{ font-size:16px; color:var(--mist); line-height:1.8; }
.xcl{ list-style:none; margin-top:28px; display:grid; gap:0; border-top:1px solid rgba(255,255,255,.2); }
.xcl li{ display:grid; grid-template-columns:120px 1fr; gap:16px; padding:14px 0; border-bottom:1px solid rgba(255,255,255,.12); font-size:16px; }
.xcl li span{ color:var(--mist); }
.xcl li.ag{ background:rgba(255,255,255,.06); margin:0 -16px; padding:14px 16px; border-radius:8px; border:0; }
.xcl li.ag b{ color:#C9B3FF; }
.os{ border-left:1px solid rgba(255,255,255,.15); padding-left:48px; }
.os ul{ list-style:none; margin:24px 0 28px; display:grid; gap:14px; }
.os li{ display:flex; gap:10px; font-size:16px; } .os li svg{ flex:none; margin-top:4px; }
.os li svg circle{ fill:rgba(255,255,255,.14); } .os li svg path{ stroke:#fff; }
.xc .btn.line{ border-color:rgba(255,255,255,.35); color:#fff; background:transparent; }
.xc .links2{ display:flex; gap:14px; flex-wrap:wrap; }

.close.lt{ background:#F3EEFD; color:var(--ink); } .close.lt::before{ background:radial-gradient(50% 80% at 50% 0%,rgba(114,50,223,.14),transparent 70%); }
.close.lt p{ color:var(--grey); } .close.lt h2 em{ color:var(--violet); }
.close.lt .btn.book{ background:linear-gradient(120deg,#5B53D9,#7232DF); color:#fff; box-shadow:0 12px 30px -12px rgba(91,43,201,.6); }
.close.lt .btn.ghost{ border:1px solid rgba(27,22,48,.2); color:var(--ink); }

@media (max-width:960px){
  .h2hero .wrap, .base, .prods, .xc .wrap{ grid-template-columns:1fr; }
  .caps, .roles3{ grid-template-columns:1fr 1fr; }
  .dsteps{ grid-template-columns:1fr 1fr; } .dsteps li:nth-child(3){ border-left:0; padding-left:0; }
  .dteam{ grid-template-columns:1fr; }
  .os{ border-left:0; padding-left:0; border-top:1px solid rgba(255,255,255,.15); padding-top:32px; }
  .h2nums ul{ grid-template-columns:1fr 1fr; } .h2nums li:nth-child(3){ border-left:0; padding-left:0; }
  .nav .links{ display:none; }
}
@media (max-width:600px){
  .h2hero{ padding:48px 0 56px; } .h2hero h1{ font-size:32px; } .h2hero .lead{ font-size:16px; }
  .ui-body{ grid-template-columns:1fr; } .ui-nav{ display:none; }
  .caps, .roles3, .dsteps{ grid-template-columns:1fr; }
  .dsteps li + li{ border-left:0; padding-left:0; border-top:1px solid var(--line); }
  .prod{ padding:24px; } .prod h3{ font-size:22px; }
  .lay{ grid-template-columns:1fr; gap:10px; }
  .xc .wrap{ padding:64px 0; } .xc h2{ font-size:22px; }
  .xcl li{ grid-template-columns:1fr; gap:2px; } .xcl li.ag{ margin:0; padding:14px 12px; }
  .h2nums b{ font-size:32px; }
}
@media (prefers-reduced-motion:reduce){ .rv, .rmini .bar i{ transition:none; } }
"""

JS = r"""
(function(){
  var io = new IntersectionObserver(function(es){ es.forEach(function(e){
    if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); }, {threshold:.15});
  document.querySelectorAll('.anim').forEach(function(el){ io.observe(el); });
})();
"""

PAGE = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon：AI Native 组织的企业平台 | 知远驭盛</title>
<meta name="description" content="知远驭盛为成长型组织搭建 AI Native 的组织底座：数据归企业，AI 按员工本人权限办事，现有系统照常运转，经验沉淀为组织资产。产品分 czon 远航与 czon 轻舟两条线。">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">跳到正文</a>
{NAV}
<main id="main">

<header class="h2hero"><div class="wrap">
  <div>
    <p class="kicker">AI Native 先行一步</p>
    <h1>把个人手里的 AI，<br>变成<em>组织的能力</em></h1>
    <p class="lead">知远驭盛为企业搭建 AI Native 的组织底座：数据归企业，AI 按员工本人权限办事，现有系统照常运转，经验沉淀为组织资产。一线放心用，管理者看得清。</p>
    <div class="cta"><a class="btn book" href="book-fde/">{CAL}<span>预约演示</span><i class="go">→</i></a><a class="btn line" href="#capabilities">了解六项基础能力</a></div>
    <p class="small">10 人以下的小团队？<a href="{GH}" rel="noopener">免费下载 czon 轻舟 →</a></p>
  </div>
  <div class="ui" aria-label="czon 远航 首页界面">
    <div class="ui-top"><i></i><i></i><i></i><span>czon 远航　首页</span></div>
    <div class="ui-body">
      <div class="ui-nav"><b>czon 远航</b><span class="on">首页</span><span>我的搭档</span><span>技能</span><span>应用</span><span>自动任务</span><span>知识库</span></div>
      <div class="ui-main">
        <div class="ui-h">此刻<small>今晨 07:30 汇总</small></div>
        <div class="ui-now"><p>供应商 B 交期推迟 5 天，影响下周 3 张工单</p><em>钉钉、ERP、CRM</em></div>
        <div class="ui-h">需要我做<small>3 项待决策</small></div>
        <div class="ui-card"><small>决策简报　付款审批 FK-1203</small><h4>付华信精密货款，是否按时付？<b>18.4 万</b></h4>
          <div class="ui-ev"><span>合同第 6 条：11 月 30 日前付清，逾期按日计违约金</span><span>入库单 3 批，全部质检合格</span><span>付款后余额 126 万，不影响月底工资与税款</span><span class="risk">近 12 个月对该供应商平均晚付 9 天</span></div>
          <p class="ui-ai"><b>AI 建议：</b>按时付款，依据 4 条均可回溯原文</p>
          <div class="ui-act"><span class="go">同意</span><span>退回</span><span>追问</span></div></div>
        <p class="ui-rel">与我有关：华东区回款完成 72%，比上月同期快 6 个点</p>
      </div></div></div>
</div></header>

<section class="h2nums"><div class="wrap"><ul>
  <li><b class="num">6<small>项</small></b><span>基础能力，试点中逐条验收</span></li>
  <li><b class="num">约 3<small>个月</small></b><span>从启动到首个场景上线</span></li>
  <li><b class="num">1<small>周</small></b><span>完成就绪度评估</span></li>
  <li><b>全栈<small>信创</small></b><span>芯片、操作系统、数据库、大模型均可选国产</span></li>
</ul></div></section>

<section class="ksec alt anim" id="products"><div class="wrap">
  <div class="khead"><p class="eyebrow">产品</p><h2>按组织规模，选择适合的产品</h2><p>两条产品线同一套理念：AI 以本人身份办事，数据留在企业自己手里。</p></div>
  <div class="prods">
    <article class="prod flag rv"><span class="fit">成长型及以上组织</span><h3>czon 远航</h3><p>AI Native 组织的企业平台，六项基础能力齐备</p>
      <ul><li>{CHECK}以员工本人身份连接钉钉、ERP、CRM，原系统照常运转</li><li>{CHECK}变化与待办主动送达，决策简报附可回溯依据</li><li>{CHECK}一线用自然语言生成技能、网页应用与自动任务，审核后发布</li><li>{CHECK}额度、审批、审计统一治理，组织洞察一目了然</li></ul>
      <div class="tags"><span>私有部署</span><span>信创适配</span><span>源码对企业开放</span></div>
      <div class="cta"><a class="btn book" href="book-fde/">{CAL}<span>预约演示</span><i class="go">→</i></a><a class="btn line" href="product/">查看详情</a></div></article>
    <article class="prod rv" style="--d:.12s"><span class="fit">10 人以下小团队</span><h3>czon 轻舟</h3><p>一台服务器装好即用的团队 AI 工作台</p>
      <ul><li>{CHECK}账号、部门与角色权限，按角色开放技能与模型</li><li>{CHECK}统一管理模型与密钥，兼容主流国产大模型</li><li>{CHECK}团队共享技能，历史会话随时找回</li><li>{CHECK}按人设置月度额度，操作留有审计记录</li></ul>
      <div class="tags"><span>免费使用</span><span>源码公开</span><span>局域网部署</span></div>
      <div class="cta"><a class="btn book" href="{GH}" rel="noopener"><span>免费下载</span><i class="go">→</i></a><a class="btn line" href="product/">查看详情</a></div></article>
  </div>
  <p class="prod-note">团队成长以后，可从 czon 轻舟平滑升级到 czon 远航，技能与经验随之迁移。</p>
</div></section>

<section class="ksec anim" id="foundation"><div class="wrap">
  <div class="khead"><p class="eyebrow">组织底座</p><h2>AI 放大个人的能力，<br>组织的能力需要<em>整体架构</em></h2><p>每一项个人成果进入组织，都要回答同样的问题。答案分布在身份、权限、系统连接、发布审核与审计之间，复杂度来自它们的协同。</p></div>
  <div class="base">
    <div><table class="gapt"><thead><tr><th>个人借助 AI 可以完成</th><th>进入组织，还需要回答</th></tr></thead><tbody>{gap}</tbody></table>
      <p class="gap-c">这些问题需要统一设计，逐个工具各自处理难以收口。<b>知远驭盛把这层组织底座搭好</b>，企业在上面放心地编排流程、开发应用。</p></div>
    <div class="stack" aria-label="三层架构">
      <div class="lay top rv" style="--d:.1s"><div><b>业务与创新</b><small>企业自己做</small></div><div class="chips"><span>业务流程</span><span>技能</span><span>网页应用</span><span>自动任务</span><span>知识库</span></div></div>
      <p class="lay-arr">放心地编排与开发　↑</p>
      <div class="lay mid rv" style="--d:.25s"><div><b>组织底座</b><small>知远驭盛负责</small></div><div class="chips"><span><em>01</em>数据主权</span><span><em>02</em>身份与权限</span><span><em>03</em>系统连接</span><span><em>04</em>决策支持</span><span><em>05</em>能力沉淀</span><span><em>06</em>组织洞察</span></div></div>
      <p class="lay-arr">以本人身份、标准方式接入　↓</p>
      <div class="lay bot rv" style="--d:.4s"><div><b>现有系统</b><small>照常运转</small></div><div class="chips"><span>钉钉</span><span>企业微信</span><span>飞书</span><span>ERP</span><span>CRM</span><span>OA</span><span>国产大模型</span></div></div>
    </div>
  </div>
</div></section>

<section class="ksec alt anim" id="capabilities"><div class="wrap">
  <div class="khead"><p class="eyebrow">六项基础能力</p><h2>AI Native 组织的六项基础能力</h2><p>每一项对应一个管理问题；六项同时具备，个人的 AI 才能成为组织的能力。</p></div>
  <div class="caps">{caps}</div>
  <div class="caps-f"><span>保留现有系统，由统一平台承载六项能力，<b>管理者掌握权限、资产与成效</b>。</span><a href="#delivery">在试点中逐条验收 →</a></div>
</div></section>

<section class="ksec anim" id="roles"><div class="wrap">
  <div class="khead"><p class="eyebrow">各得其所</p><h2>一线、中层、高层，各有所得</h2><p>同一个平台，三种视角：一线把经验变成工具，中层把精力留给判断，高层把握全局与边界。</p></div>
  <div class="roles3">
    <article class="rcard rv"><small>一线员工</small><h3>用一句话，<br>把经验做成技能与应用</h3>
      <ul><li>{CHECK}AI 以本人身份办事，看不到职责以外的数据</li><li>{CHECK}做好的技能审核后发布，同事直接复用</li><li>{CHECK}例行工作交给自动任务，结果按时送到首页</li></ul>
      <div class="rmini"><b>应收逾期分析</b><div class="row"><span>AI 审查：3 处风险已修复</span><span class="pill">复查通过</span></div><div class="row"><span>销售部负责人审核</span><span class="pill ok">已发布 42 人</span></div></div></article>
    <article class="rcard rv" style="--d:.1s"><small>中层管理者</small><h3>待办变成决策题，<br>承诺有人跟到底</h3>
      <ul><li>{CHECK}决策简报附 AI 看法与依据，逐条可回溯</li><li>{CHECK}例外管理：常规事项自动闭环，只看需要本人判断的事</li><li>{CHECK}会上的承诺自动分派，到期核验，结果回到发起人</li></ul>
      <div class="rmini"><b>同一项付款审批</b><div class="cmp"><div><b>约 40</b>分钟，跨 4 个系统</div><i>→</i><div><b>约 2</b>分钟，读决策简报</div></div></div></article>
    <article class="rcard rv" style="--d:.2s"><small>高层管理者</small><h3>看总量，看例外，<br>治理有据可查</h3>
      <ul><li>{CHECK}平台与模型部署在企业自有环境，经营数据归企业</li><li>{CHECK}额度、审批、审计统一治理，无需逐一监督个体</li><li>{CHECK}AI 建议的采纳与改判可回溯，补进规则持续改进</li></ul>
      <div class="rmini"><b>本月事项流向</b><div class="bar"><i style="--w:75.7%"></i><i style="--w:24.3%"></i></div><div class="lg"><span>972 件 AI 直接完成</span><span>312 件由人判断</span></div></div></article>
  </div>
</div></section>

<section class="ksec alt anim" id="delivery"><div class="wrap">
  <div class="khead"><p class="eyebrow">交付服务</p><h2>驻场工程团队，<br>从一个场景做起</h2><p>驻场工程师（FDE）带着平台进驻现场，用企业自己的数据验证；技能与成果归企业所有。</p></div>
  <ol class="dsteps">{steps}</ol>
  <div class="dteam"><b>一个驻场小组，三种能力</b>
    <div>{CHECK}<p><b>业务顾问</b><span>懂行业：访谈岗位、梳理流程、定口径</span></p></div>
    <div>{CHECK}<p><b>智能体工程师</b><span>懂平台：写技能、接系统、设边界</span></p></div>
    <div>{CHECK}<p><b>数据工程师</b><span>懂数据：评估就绪度、整理主数据</span></p></div></div>
  <p class="kmore"><a href="fde/">了解交付服务 →</a></p>
</div></section>

<section class="xc anim" id="xinchuang"><div class="wrap">
  <div><p class="eyebrow">信创</p><h2>每一层都可以选国产，<br>平台这一层留在企业手里</h2>
    <p>平台与模型私有部署，支持离线安装；国产芯片、操作系统、数据库与大模型按层接入，适配版本在评估阶段逐项验证。</p>
    <ul class="xcl">{xc}<li class="ag"><b>czon 平台</b><span>私有部署、离线安装，模型接口兼容 OpenAI 标准</span></li></ul></div>
  <div class="os"><p class="eyebrow">开源</p><h2>代码看得见，<br>才放心交给它核心数据</h2>
    <ul><li>{CHECK}czon 轻舟源码在 GitHub 公开，可逐行审计</li><li>{CHECK}czon 远航随部署向企业开放源码</li><li>{CHECK}技能、口径与连接器归企业所有，可迁移</li></ul>
    <div class="links2"><a class="btn line" href="open-source/">了解信创与开源</a><a class="btn line" href="{GH}" rel="noopener">GitHub 源码</a></div></div>
</div></section>

<section class="close lt"><div class="wrap">
  <h2>AI 做事，<em>人判断。</em></h2>
  <p>现有系统不必推倒，组织底座把它们连成一体。</p>
  <div class="cta"><a class="btn book" href="book-fde/">{CAL}<span>预约演示</span><i class="go">→</i></a><a class="btn ghost" href="tel:4000293718">致电 400 029 3718</a></div>
</div></section>
</main>
{foot}
<script src="assets/site.js" defer></script>
<script>{JS}</script>
</body>
</html>
"""
OUT.write_text(PAGE)
print(OUT, len(PAGE))
