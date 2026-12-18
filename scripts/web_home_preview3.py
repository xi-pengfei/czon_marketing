#!/usr/bin/env python3
"""首页新版预览第三轮：企业感（金蝶）+ 技术深度（产品界面）+ 演示稿素材组件化。

python3 scripts/web_home_preview3.py [文件名]  → docs/web/<文件名>（默认 h2.html）
沿用现有官网的页脚、site.css；本页新增样式与脚本内联，定稿后并入 build_web.py。
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "web" / (sys.argv[1] if len(sys.argv) > 1 else "h3.html")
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
        <a href="#products"><b>czon 企业版</b><span>成长型及以上组织</span></a>
        <a href="#products"><b>czon 轻量版</b><span>10 人以下小团队</span></a></div>
        <div class="dd-g"><small>了解更多</small><a href="#capabilities"><b>六项基础能力</b><span>AI Native 组织的底座</span></a><a href="#products"><b>版本对比</b><span>按六项能力逐项对照</span></a></div></div></div>
    <a href="#capabilities">六项基础能力</a><a href="#scenarios">典型场景</a><a href="#delivery">交付服务</a><a href="#xinchuang">信创与开源</a></nav>
  <div class="right"><a class="tel" href="tel:4000293718">{TELSVG}400 029 3718</a>
  {LANGSEL}
  <a class="btn book sm" href="book-fde/">{CAL}<span>预约演示</span></a></div>
</div></header>"""

foot = re.search(r'<footer class="foot">.*?</footer>', cur, re.S).group(0)
foot = re.sub(r'<nav class="flinks".*?</nav>',
    '<nav class="flinks" aria-label="页脚导航"><a href="#products">czon 企业版</a><a href="#products">czon 轻量版</a>'
    '<a href="#capabilities">六项基础能力</a><a href="#delivery">交付服务</a><a href="#xinchuang">信创与开源</a><a href="book-fde/">预约演示</a></nav>',
    foot, flags=re.S)
foot = foot.replace('alt="czon · AI Native 先行一步"', 'alt="czon AI Native 先行一步"').replace('</a> · czon.cn', '</a>　czon.cn')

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

# ---------- 内容 ----------
import math

CAPS = [  # 名称, 一句定位, 管理问题, 管理价值, 子能力
    ("数据主权", "数据、模型与密钥由企业掌控", "合同、报价贴进外部 AI，数据流向无从掌握", "经营数据始终归企业所有，保密与合规风险可控",
     ["私有部署与离线安装", "国产大模型本地推理", "执行环境与平台密钥隔离", "联网搜索由企业开关"]),
    ("身份与权限", "AI 以员工本人身份办事", "AI 账号散落个人手中，权限过大，离职难以收回", "沿用现有授权体系，无需另建一套 AI 管控规则",
     ["钉钉、企业微信、飞书统一登录", "展示、搜索、导出、执行分别校验", "离职即停用，调岗按当前权限", "越权请求按真实权限作答并记审计"]),
    ("系统连接", "现有系统照常运转", "AI 与业务系统脱节，信息靠复制粘贴、口头追问", "保护既有信息化投入，上线快、扰动小",
     ["官方连接器优先", "专有接口经系统集成配置", "数据库默认只读、按表授权", "每次调用以本人账号进行"]),
    ("决策支持", "该定的事送到面前", "管理者时间耗在找信息、追进度，例外发现滞后", "时间从找信息转向做决策，例外及时发现",
     ["首页：此刻、需要我做、与我有关", "决策简报附 AI 看法与依据", "依据逐条回溯原文", "常规事项自动闭环"]),
    ("能力沉淀", "个人经验成为组织资产", "好用的方法留在个人手里，人一走经验就断", "个人经验沉淀为组织资产，人员流动不带走能力",
     ["自然语言生成技能与网页应用", "AI 审查与沙箱测试", "负责人审核后按范围发布", "可回退、可下架、可转交维护"]),
    ("组织洞察", "工作状况与 AI 成效看得清", "AI 用得怎样、工作重心是否偏移，管理者说不清", "问题及时暴露，投入产出看得清，经得起内控与审计",
     ["个人工作洞察", "AI 建议的采纳与改判", "额度按人、按部门分配", "业务审计按请求还原"]),
]

# 六个能力面板：产品界面
P1 = """<div class="pn pn-dep"><div class="dep-box"><span class="dep-t">企业自有环境</span>
  <div class="dep-g"><div class="dep-n main"><b>czon 企业版平台</b><small>身份、权限、技能、审计</small></div>
  <div class="dep-n"><b>大模型推理</b><small>DeepSeek、通义千问，本地部署</small></div>
  <div class="dep-n"><b>独立执行环境</b><small>每个任务一间，读不到平台密钥</small></div>
  <div class="dep-n"><b>企业数据库</b><small>达梦、人大金仓、PostgreSQL</small></div></div></div>
  <div class="dep-out"><div class="dep-sw"><span>联网搜索</span><i class="sw"></i><em class="sw-t"></em></div><div class="dep-sw"><span>外部模型</span><i class="sw off"></i><em>未启用</em></div><p>是否对外联网由企业决定，每次变更记入审计</p></div></div>"""

DOTS = "".join(f'<i class="{"z" if k < 6 else "c" if k < 23 else ""}"></i>' for k in range(186))
P2 = f"""<div class="pn pn-perm" data-r="0"><div class="pm-q">同一句提问：<b>这个季度，各客户回款怎么样？</b></div>
  <div class="pm-roles"><button type="button">销售　张</button><button type="button">销售主管　陈</button><button type="button">财务总监　周</button></div>
  <div class="pm-dots">{DOTS}</div>
  <div class="pm-a"><p class="pm-t"></p><div class="pm-v"><span>可见范围</span><b class="num"></b></div></div></div>"""

CONN = [("钉", "钉钉", "官方连接器", "本人授权", "已连接"), ("E", "ERP 应收", "系统集成", "只读，按表授权", "已连接"),
        ("C", "CRM 客户档案", "系统集成", "只读", "已连接"), ("企", "企业微信", "官方连接器", "本人授权", "已连接"),
        ("飞", "飞书", "官方连接器", "本人授权", "已连接"), ("腾", "腾讯会议", "官方连接器", "纪要与转写", "待授权")]
conn = "".join(f'<tr class="rv" style="--d:{.1 + k * .08:.2f}s"><td><i>{a}</i>{b}</td><td>{c}</td><td>{d}</td><td><span class="st{" wait" if e == "待授权" else ""}">{e}</span></td></tr>' for k, (a, b, c, d, e) in enumerate(CONN))
P3 = f"""<div class="pn pn-conn"><div class="pn-h"><b>连接管理</b><small>销售运营　林</small></div>
  <table><thead><tr><th>系统</th><th>接入方式</th><th>权限</th><th>状态</th></tr></thead><tbody>{conn}</tbody></table>
  <p class="pn-f">系统凭证由平台保管、运行时注入，技能与应用拿不到明文</p></div>"""

P4 = """<div class="pn pn-dec"><div class="fun"><div><b class="num">27</b>件 AI 夜间处理</div><i>→</i><div><b class="num">22</b>件自动办完</div><i>→</i><div class="hl"><b class="num">5</b>件需要本人</div></div>
  <div class="ui-card"><small>决策简报　采购申请 CG-0412</small><h4>王工的轴承采购，是否批准？<b>6.2 万</b></h4>
  <div class="ui-ev"><span>报价比近 3 次采购均价高 8%</span><span>合格供应商名录中另有 2 家可供货</span><span>当前库存可支撑 11 天生产</span></div>
  <p class="ui-ai"><b>AI 建议：</b>先比价，3 天内可完成，不影响生产</p><div class="ui-act"><span class="go">转比价</span><span>同意</span><span>追问</span></div></div></div>"""

PIPE = [("描述需求", "引用 ERP 应收、钉钉，一句话说明", "ok"), ("AI 生成", "技能文件与测试用例", "ok"),
        ("AI 审查", "拦下 3 处：第 12 行明文密码、日志写入催款原文、未确认即调用核销接口", "bk"),
        ("沙箱测试", "无密钥、无外网，18 项测试通过", "ok"), ("负责人审核", "销售部负责人　赵", "ok"), ("按范围发布", "销售部 42 人，各用本人账号", "ok")]
pipe = "".join(f'<li class="{c}" style="--k:{k}"><i></i><div><b>{a}</b><span>{b}</span></div></li>' for k, (a, b, c) in enumerate(PIPE))
P5 = f"""<div class="pn pn-pipe"><div class="pn-h"><b>应收逾期分析</b><small>技能　作者：销售运营　林</small></div><ol>{pipe}</ol></div>"""

AUD = [("08:31", "销售　张", "本人", "自动任务读取 ERP 应收", "成功"), ("09:02", "财务总监　周", "本人", "同意付款 FK-1203，写回 ERP", "成功"),
       ("10:15", "销售　张", "本人", "请求全公司回款数据", "已拦截"), ("10:40", "销售运营　林", "本人", "提交技能新版本", "待审核")]
aud = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td><span class="st{" bk" if e == "已拦截" else " wait" if e == "待审核" else ""}">{e}</span></td></tr>' for a, b, c, d, e in AUD)
P6 = f"""<div class="pn pn-ins"><div class="ins-k"><div><small>本月 AI 先处理</small><b class="num">1,284</b></div><div><small>AI 直接完成</small><b class="num">972</b></div><div><small>建议采纳率</small><b class="num">86%</b></div><div><small>人工改判</small><b class="num bk">44</b></div></div>
  <div class="ins-bar"><i style="--w:75.7%"></i><i style="--w:20.9%"></i><i style="--w:3.4%"></i></div>
  <div class="pn-h"><b>业务审计</b><small>谁、何时、用谁的权限、做了什么</small></div><table><tbody>{aud}</tbody></table></div>"""
PANELS = [P1, P2, P3, P4, P5, P6]

tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if k == 0 else "false"}"><em class="num">{k + 1:02d}</em><b>{c[0]}</b><span>{c[1]}</span></button>' for k, c in enumerate(CAPS))
panes = "".join(
    f'<div class="cp" role="tabpanel"{"" if k == 0 else " hidden"}><div class="cp-t"><p class="cp-q"><small>管理问题</small>{c[2]}</p>'
    f'<ul>{"".join(f"<li>{CHECK}{x}</li>" for x in c[4])}</ul><p class="cp-v"><small>管理价值</small>{c[3]}</p></div><div class="cp-ui">{PANELS[k]}</div></div>'
    for k, c in enumerate(CAPS))

# 三种路径对比（哈维球）
PATHS = [(1, 2), (1, 2), (2, 2), (1, 1), (1, 1), (1, 1)]


def hb(n, d, on=False):
    return f'<i class="hb{" on" if on else ""}" style="--f:{n / 4};--d:{d:.2f}s"></i>'


mx = "".join(f'<div class="mx-k">{k + 1:02d}　{c[0]}</div><div>{hb(a, .2 + k * .15)}</div><div>{hb(b, .25 + k * .15)}</div><div class="on">{hb(4, .3 + k * .15, True)}</div>'
             for k, (c, (a, b)) in enumerate(zip(CAPS, PATHS)))

GAP = [("做一个报价计算器", "谁可以使用，以谁的权限读取 ERP 价格"), ("写一段对账脚本", "系统密钥放在哪里，出了差错如何追溯"),
       ("整理一份客户分析", "数据是否流出企业，结论依据能否回溯"), ("搭一个自动提醒", "作者调岗以后，由谁维护、谁来审批变更")]
gap = "".join(f'<tr class="rv" style="--d:{.15 + k * .12:.2f}s"><td>{a}</td><td><i>→</i>{b}</td></tr>' for k, (a, b) in enumerate(GAP))

# 典型场景
SCN = [("中层管理者", "付款审批：决策简报", "AI 预读合同、入库与资金日报，管理者 2 分钟做决定。",
        '<div class="sv sv-cmp"><div><b class="num">40</b><small>分钟，跨 4 个系统</small></div><i>→</i><div class="on"><b class="num">2</b><small>分钟，读决策简报</small></div></div>'),
       ("供应链", "供应链早报：四项技能串联", "每天 07:30 读供应商群、核采购单、查工单与客户订单，交期风险提前送达。",
        '<div class="sv sv-chain">' + "".join(f'<span style="--k:{k}">{t}</span>' for k, t in enumerate(["钉钉 供应商群", "ERP 采购订单", "ERP 生产工单", "CRM 客户订单"])) + '</div>'),
       ("项目管理", "项目周会：承诺闭环", "会上的承诺自动分派到人，到期核验，结果回到发起人。",
        '<div class="sv"><div class="sv-ring"><b class="num">3/3</b><small>到期核验完成</small></div></div>'),
       ("销售", "客户动态：提前发现商机", "按 CRM 名单检索公开信息，214 条筛到 4 条值得跟进，附推进思路。",
        '<div class="sv sv-fun"><span style="--w:100%">214 条公开信息</span><span style="--w:42%">33 条与业务相关</span><span style="--w:14%">4 条值得跟进</span></div>'),
       ("财务", "报销预检：知识与技能贯通", "同时核对差旅制度、出差审批与部门预算，结论写回报销应用。",
        '<div class="sv sv-chk"><span>知识库 差旅费管理办法</span><span>钉钉 出差审批</span><span>ERP 部门预算</span></div>'),
       ("一线员工", "应收提醒：每周为每个人运行", "每周一 08:30，以 42 位销售各自的身份运行，只含本人负责的客户。",
        '<div class="sv sv-grid">' + "".join(f'<i style="--k:{k % 14};--l:{(k * 7) % 4}"></i>' for k in range(42)) + '</div>')]
scn = "".join(f'<a class="scn rv" style="--d:{.05 + k * .07:.2f}s" href="scenarios/">{v}<div class="scn-t"><small>{r}</small><h3>{t}</h3><p>{p}</p><span>查看场景 →</span></div></a>'
              for k, (r, t, p, v) in enumerate(SCN))

STEPS = [("评估", "第 1–2 周", "访谈岗位、梳理系统与数据，对照六项基础能力评估就绪度，选定第一个场景。"),
         ("接入", "第 2–5 周", "私有部署平台，以员工本人账号连接钉钉、ERP、CRM，把骨干经验写成技能。"),
         ("试点", "第 5–10 周", "在一个场景中用真实数据运行，六项基础能力逐条验收。"),
         ("推广", "第 10–12 周", "按范围发布到相邻部门，培养企业自己的维护人员。")]
steps = "".join(f'<li><i class="num">{k + 1:02d}</i><b>{a}</b><em>{w}</em><p>{p}</p></li>' for k, (a, w, p) in enumerate(STEPS))

STACK = [("业务系统", "国产 ERP、MES、OA、CRM", "开放接口，本人授权"), ("czon 企业版", "身份、权限、技能、审计，私有部署", "源码对企业开放"),
         ("大模型", "DeepSeek、通义千问、智谱 GLM", "兼容 OpenAI 接口"), ("推理服务", "vLLM Ascend、MindIE", "本地推理"),
         ("数据库", "达梦、人大金仓、OceanBase、GaussDB", "只读账号取数"), ("操作系统", "openEuler 系、银河麒麟、统信 UOS", "Linux 服务部署"),
         ("芯片与算力", "鲲鹏、海光、飞腾、昇腾", "数据不出企业")]
stack = "".join(f'<li class="{"ag " if k == 1 else ""}rv" style="--d:{.05 + k * .08:.2f}s"><b>{a}</b><span>{b}</span><em>{c}</em></li>' for k, (a, b, c) in enumerate(STACK))

CMP = [("适用组织", "10 人以下小团队", "成长型及以上组织"), ("部署", "一台服务器，局域网部署", "私有部署、离线安装、信创适配"),
       ("数据主权", "本地部署，数据留在团队服务器", "私有部署，国产大模型本地推理，联网可关"), ("身份与权限", "账号、部门、角色", "本人身份调用系统，离职即停"),
       ("系统连接", "—", "官方连接器与系统集成"), ("决策支持", "—", "此刻、需要我做、决策简报"),
       ("能力沉淀", "团队共享技能", "技能、网页应用、自动任务审核发布"), ("组织洞察", "额度与操作日志", "工作洞察、采纳与改判、业务审计"),
       ("获取方式", "免费下载", "预约演示")]
cmp_rows = "".join(f'<tr><th>{a}</th><td>{b}</td><td class="on">{c}</td></tr>' for a, b, c in CMP)

LOGOS = [("avic.svg", "", "中航庆安"), ("hollysys.svg", "wide", "和利时"), ("xjtu.png", "wide", "西安交通大学"),
         ("china-railway.svg", "", "中国铁路西安局集团"), ("china-railway.svg", "", "中国铁路乌鲁木齐局集团")]
logos = "".join(f'<li class="lg"><img class="{c}" src="assets/clients/{f}" alt="" loading="lazy">{n}</li>' for f, c, n in LOGOS)

OLD = [("查找信息", 3.5, "g1"), ("追问进度", 2, "g2"), ("决策", 1.5, "v1"), ("分派与跟进", 1.5, "v2"), ("客户与团队", 1, "v3")]
NEW = [("查找与追问", .7, "g1"), ("决策", 2.8, "v1"), ("分派与跟进", 2.2, "v2"), ("客户与团队", 3.3, "v3"), ("复盘", 1, "v4")]


def bar(segs, d0):
    tot = sum(h for _, h, _ in segs)
    return "".join(f'<span class="{c}" style="--w:{h / tot * 100:.2f}%;--d:{d0 + k * .12:.2f}s"><b>{n}</b><em>{h:g} 小时</em></span>' for k, (n, h, c) in enumerate(segs))


CSS += r"""
/* ===== 第三轮新增 ===== */
.h2hero .stage{ position:relative; }
.float{ position:absolute; border-radius:12px; background:#fff; box-shadow:0 24px 50px -20px rgba(33,16,88,.45), 0 0 0 1px var(--line); padding:12px 14px; font-size:12px; }
.float b{ display:block; font-size:14px; }
.float.toast{ right:-18px; top:-22px; display:flex; gap:10px; align-items:center; animation:bob 5s ease-in-out infinite; }
.float.toast i{ width:26px; height:26px; border-radius:50%; background:var(--violet); color:#fff; display:grid; place-items:center; font-style:normal; font-weight:700; flex:none; }
.float.conn{ left:-28px; bottom:34px; animation:bob 5s 1.2s ease-in-out infinite; }
.float.conn span{ display:inline-block; margin:6px 4px 0 0; padding:2px 8px; border-radius:6px; background:#EAF7F8; color:#2E8E97; }
@keyframes bob{ 50%{ transform:translateY(-6px); } }
.trust{ background:#fff; padding:0 0 64px; }
.trust .logos{ justify-content:center; margin-top:32px; }
.trust .h2nums{ padding:0; }
.trust > .wrap > p{ text-align:center; font-size:14px; color:var(--grey); margin-top:40px; }

.prod .pv{ margin:-32px -32px 24px; padding:24px 32px; background:rgba(255,255,255,.06); border-bottom:1px solid rgba(255,255,255,.1); display:flex; flex-wrap:wrap; gap:8px; }
.prod .pv span{ font-size:12px; padding:5px 10px; border-radius:6px; background:rgba(255,255,255,.12); color:#fff; font-weight:700; }
.prod .pv span em{ font-style:normal; font-family:Georgia,serif; font-weight:400; opacity:.7; margin-right:4px; }
.prod:not(.flag) .pv{ background:#F6F4FB; border-color:var(--line); }
.prod .pv .chat{ width:100%; display:grid; gap:6px; }
.prod .pv .chat p{ font-size:12px; padding:8px 10px; border-radius:10px; max-width:86%; }
.prod .pv .chat p.q{ justify-self:end; background:linear-gradient(135deg,#5B53D9,#7232DF); color:#fff; }
.prod .pv .chat p.a{ background:#fff; color:var(--ink); border:1px solid var(--line); }
.vcmp{ width:100%; border-collapse:collapse; margin-top:40px; font-size:14px; background:#fff; border-top:3px solid var(--ink); }
.vcmp th, .vcmp td{ padding:12px 16px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; }
.vcmp thead th{ font-size:16px; } .vcmp thead th small{ display:block; font-size:12px; color:var(--grey); font-weight:400; }
.vcmp tbody th{ color:var(--grey); font-weight:400; width:18%; }
.vcmp td.on, .vcmp thead th.on{ background:#F6F2FE; color:var(--ink); }
.vcmp thead th.on{ color:var(--violet); }

/* 三种路径 */
.paths{ display:grid; grid-template-columns:1.1fr 1fr; gap:56px; align-items:center; }
.mx3{ display:grid; grid-template-columns:1.3fr repeat(3,.7fr); border-top:3px solid var(--ink); background:#fff; }
.mx3 > div{ padding:12px 14px; border-bottom:1px solid var(--line); display:flex; align-items:center; justify-content:center; font-size:14px; }
.mx3 > .mx-k{ justify-content:flex-start; font-weight:700; }
.mx3 > .h{ font-weight:700; color:var(--grey); font-size:14px; } .mx3 > .h:first-child{ justify-content:flex-start; }
.mx3 > .on{ background:#F3EEFD; } .mx3 > .h.on{ color:var(--violet); }
@property --p{ syntax:'<number>'; inherits:false; initial-value:0; }
.hb{ display:inline-block; width:24px; height:24px; border-radius:50%; border:1.6px solid #9D96B8; --p:0; background:conic-gradient(#9D96B8 calc(var(--p) * 1turn),transparent 0); transition:--p 1s var(--d,0s) ease-out; }
.hb.on{ border-color:var(--violet); background:conic-gradient(var(--violet) calc(var(--p) * 1turn),transparent 0); }
.in .hb{ --p:var(--f); }
.verdict{ display:grid; gap:16px; }
.verdict div{ border-left:3px solid #B9B3CF; padding:4px 0 4px 18px; }
.verdict div.on{ border-color:var(--violet); }
.verdict b{ display:block; font-size:18px; } .verdict span{ font-size:14px; color:var(--grey); }
.verdict div.on b{ color:var(--violet); }

/* 六项能力：标签页 + 产品界面 */
.ctabs{ display:grid; grid-template-columns:repeat(6,1fr); gap:0; border-bottom:1px solid var(--line); }
.ctabs button{ font:inherit; text-align:left; background:none; border:0; border-bottom:3px solid transparent; padding:14px 14px 16px; cursor:pointer; color:var(--ink); }
.ctabs button em{ display:block; font-size:22px; color:#B5AFCB; }
.ctabs button b{ display:block; font-size:16px; } .ctabs button span{ display:block; font-size:12px; color:var(--grey); margin-top:2px; }
.ctabs button[aria-selected=true]{ border-color:var(--violet); background:#fff; }
.ctabs button[aria-selected=true] em{ color:var(--violet); }
.ctabs button .pg{ display:block; height:2px; margin-top:10px; background:#E4E0F0; overflow:hidden; }
.cp{ display:grid; grid-template-columns:.85fr 1.15fr; gap:48px; padding:40px 0 0; align-items:start; }
.cp[hidden]{ display:none; }
.cp-q, .cp-v{ font-size:16px; line-height:1.7; } .cp-q small, .cp-v small{ display:block; font-size:12px; color:var(--grey); margin-bottom:4px; }
.cp-v{ font-weight:700; color:var(--violet); border-top:1px solid var(--line); padding-top:16px; }
.cp ul{ list-style:none; display:grid; gap:12px; margin:24px 0; }
.cp li{ display:flex; gap:10px; font-size:16px; } .cp li svg{ flex:none; margin-top:4px; }
.cp-ui{ border-radius:16px; background:#fff; box-shadow:0 40px 80px -46px rgba(33,16,88,.5), 0 0 0 1px var(--line); padding:20px; min-height:360px; }
.pn{ font-size:14px; }
.pn-h{ display:flex; justify-content:space-between; align-items:baseline; margin-bottom:12px; } .pn-h small{ color:var(--grey); font-size:12px; }
.pn table{ width:100%; border-collapse:collapse; font-size:14px; }
.pn th{ text-align:left; font-size:12px; color:var(--grey); font-weight:400; padding:8px 6px; border-bottom:1px solid var(--line); }
.pn td{ padding:10px 6px; border-bottom:1px solid var(--line); }
.pn td i{ display:inline-grid; place-items:center; width:24px; height:24px; border-radius:6px; background:#EEE7FD; color:var(--violet); font-style:normal; font-weight:700; font-size:12px; margin-right:8px; }
.st{ font-size:12px; padding:2px 8px; border-radius:99px; background:#E7F6F0; color:#1D8A5F; white-space:nowrap; }
.st.wait{ background:#FFF4E0; color:#9A6A12; } .st.bk{ background:#FBE9EE; color:#B4365A; }
.pn-f{ margin-top:12px; font-size:12px; color:var(--grey); }
/* 01 部署 */
.dep-box{ position:relative; border:1.5px dashed var(--violet); border-radius:14px; padding:28px 14px 14px; }
.dep-t{ position:absolute; top:-11px; left:14px; background:#fff; padding:0 8px; font-size:12px; font-weight:700; color:var(--violet); }
.dep-g{ display:grid; grid-template-columns:1fr 1fr; gap:10px; }
.dep-n{ border-radius:10px; background:#F6F4FB; padding:12px; } .dep-n b{ display:block; } .dep-n small{ font-size:12px; color:var(--grey); }
.dep-n.main{ grid-column:1 / -1; background:linear-gradient(135deg,#5B53D9,#7232DF); color:#fff; } .dep-n.main small{ color:#E3D9FF; }
.dep-out{ margin-top:16px; display:grid; gap:8px; }
.dep-sw{ display:flex; align-items:center; gap:10px; padding:8px 12px; border-radius:10px; border:1px solid var(--line); }
.dep-sw span{ flex:1; } .dep-sw em{ font-style:normal; font-size:12px; color:var(--grey); width:48px; }
.sw{ width:36px; height:20px; border-radius:99px; background:#CFCADF; position:relative; animation:swbg 6s infinite; }
.sw::after{ content:""; position:absolute; top:2px; left:2px; width:16px; height:16px; border-radius:50%; background:#fff; animation:swk 6s infinite; }
.sw.off{ animation:none; } .sw.off::after{ animation:none; }
@keyframes swbg{ 0%,45%{ background:var(--violet); } 55%,100%{ background:#CFCADF; } }
@keyframes swk{ 0%,45%{ left:18px; } 55%,100%{ left:2px; } }
.sw-t::after{ content:"已开启"; animation:swt 6s infinite; } @keyframes swt{ 0%,45%{ content:"已开启"; } 55%,100%{ content:"已关闭"; } }
.dep-out p{ font-size:12px; color:var(--grey); }
/* 02 权限 */
.pm-q{ color:var(--grey); } .pm-q b{ color:var(--ink); }
.pm-roles{ display:flex; gap:8px; margin:12px 0; flex-wrap:wrap; }
.pm-roles button{ font:inherit; font-size:12px; padding:6px 12px; border-radius:99px; border:1px solid var(--line); background:#fff; cursor:pointer; color:var(--grey); }
.pm-roles button[aria-pressed=true]{ background:var(--violet); color:#fff; border-color:var(--violet); }
.pm-dots{ display:grid; grid-template-columns:repeat(31,1fr); gap:3px; }
.pm-dots i{ aspect-ratio:1; border-radius:2px; background:#E4E0F0; transition:background .5s; }
.pn-perm[data-r="0"] .pm-dots i.z, .pn-perm[data-r="1"] .pm-dots i.z, .pn-perm[data-r="1"] .pm-dots i.c, .pn-perm[data-r="2"] .pm-dots i{ background:var(--violet); }
.pn-perm[data-r="2"] .pm-dots i:not(.z):not(.c){ background:#B9A3F5; } .pn-perm[data-r="1"] .pm-dots i.c{ background:#8E6BF0; }
.pm-a{ margin-top:14px; padding:12px 14px; border-radius:10px; background:#F6F4FB; }
.pm-t{ min-height:3.4em; line-height:1.7; }
.pm-v{ display:flex; justify-content:space-between; align-items:baseline; margin-top:6px; font-size:12px; color:var(--grey); } .pm-v b{ font-size:22px; color:var(--violet); }
/* 04 决策 */
.fun{ display:grid; grid-template-columns:1fr auto 1fr auto 1fr; gap:8px; align-items:center; margin-bottom:14px; text-align:center; }
.fun div{ border-radius:10px; background:#F6F4FB; padding:10px; font-size:12px; color:var(--grey); } .fun div b{ display:block; font-size:28px; color:var(--ink); line-height:1.1; }
.fun div.hl{ background:var(--violet); color:#E8DEFF; } .fun div.hl b{ color:#fff; } .fun > i{ font-style:normal; color:var(--violet); }
/* 05 发布流程 */
.pn-pipe ol{ list-style:none; display:grid; gap:0; }
.pn-pipe li{ display:grid; grid-template-columns:22px 1fr; gap:12px; padding:0 0 14px; position:relative; opacity:.35; animation:pip 9s calc(var(--k) * 1.1s) infinite; }
.pn-pipe li::before{ content:""; position:absolute; left:10px; top:22px; bottom:0; width:2px; background:#E4E0F0; } .pn-pipe li:last-child::before{ display:none; }
.pn-pipe li > i{ width:22px; height:22px; border-radius:50%; border:2px solid var(--violet); background:#fff; position:relative; z-index:1; }
.pn-pipe li.ok > i{ background:var(--violet); } .pn-pipe li.bk > i{ border-color:#B4365A; background:#FBE9EE; }
.pn-pipe li b{ display:block; } .pn-pipe li span{ font-size:12px; color:var(--grey); } .pn-pipe li.bk span{ color:#B4365A; }
@keyframes pip{ 0%{ opacity:.35; } 6%,90%{ opacity:1; } 100%{ opacity:.35; } }
/* 06 洞察 */
.ins-k{ display:grid; grid-template-columns:repeat(4,1fr); gap:8px; }
.ins-k div{ border-top:2px solid var(--ink); padding-top:6px; } .ins-k small{ font-size:12px; color:var(--grey); } .ins-k b{ display:block; font-size:28px; } .ins-k b.bk{ color:#B4365A; }
.ins-bar{ display:flex; height:10px; border-radius:99px; overflow:hidden; margin:14px 0 18px; background:#E4E0F0; }
.ins-bar i{ width:var(--w); } .ins-bar i:nth-child(1){ background:#C9B3FF; } .ins-bar i:nth-child(2){ background:var(--violet); } .ins-bar i:nth-child(3){ background:#B4365A; }
.pn-ins td{ font-size:12px; }

/* 典型场景 */
.scns{ display:grid; grid-template-columns:repeat(3,1fr); gap:24px; }
.scn{ border-radius:16px; background:#fff; border:1px solid var(--line); overflow:hidden; display:flex; flex-direction:column; transition:transform .2s, box-shadow .2s; }
.scn:hover{ transform:translateY(-4px); box-shadow:0 24px 48px -28px rgba(33,16,88,.45); }
.sv{ height:150px; background:linear-gradient(160deg,#2A1670,var(--deep)); color:#fff; display:flex; align-items:center; justify-content:center; gap:12px; padding:20px; }
.scn-t{ padding:20px 22px 22px; display:flex; flex-direction:column; flex:1; }
.scn-t small{ font-size:12px; font-weight:700; color:var(--violet); } .scn-t h3{ font-size:18px; margin:4px 0 6px; }
.scn-t p{ font-size:14px; color:var(--grey); flex:1; } .scn-t span{ margin-top:12px; font-size:14px; font-weight:700; color:var(--violet); }
.sv-cmp div{ text-align:center; } .sv-cmp b{ display:block; font-size:40px; line-height:1; color:#9D96B8; } .sv-cmp .on b{ color:#fff; } .sv-cmp small{ font-size:12px; color:var(--mist); } .sv-cmp > i{ font-style:normal; color:#C9B3FF; font-size:22px; }
.sv-chain{ flex-direction:column; align-items:stretch; gap:4px; padding:14px 20px; }
.sv-chain span{ font-size:12px; padding:4px 10px; border-radius:6px; background:rgba(255,255,255,.1); opacity:.3; animation:chn 6s calc(var(--k) * .8s) infinite; }
@keyframes chn{ 0%{ opacity:.3; } 8%,85%{ opacity:1; background:rgba(201,179,255,.3); } 100%{ opacity:.3; } }
.sv-ring{ display:flex; flex-direction:column; align-items:center; justify-content:center; width:110px; height:110px; border-radius:50%; border:2px solid rgba(201,179,255,.5); position:relative; }
.sv-ring::after{ content:""; position:absolute; inset:-2px; border-radius:50%; border:2px solid transparent; border-top-color:#fff; animation:spin 3s linear infinite; }
@keyframes spin{ to{ transform:rotate(360deg); } }
.sv-ring b{ font-size:28px; } .sv-ring small{ font-size:12px; color:var(--mist); }
.sv-fun{ flex-direction:column; align-items:stretch; gap:6px; }
.sv-fun span{ width:var(--w); min-width:max-content; font-size:12px; padding:5px 10px; border-radius:6px; background:rgba(201,179,255,.25); white-space:nowrap; }
.sv-fun span:last-child{ background:#fff; color:var(--deep); font-weight:700; }
.sv-chk{ flex-direction:column; align-items:stretch; gap:6px; }
.sv-chk span{ font-size:12px; padding:5px 10px 5px 30px; border-radius:6px; background:rgba(255,255,255,.1); position:relative; }
.sv-chk span::before{ content:"✓"; position:absolute; left:10px; color:#C9B3FF; }
.sv-grid{ display:grid; grid-template-columns:repeat(14,14px); gap:4px; }
.sv-grid i{ width:14px; height:14px; border-radius:3px; background:rgba(255,255,255,.12); animation:gd 5s calc(var(--k) * .08s) infinite; }
.sv-grid i[style*="--l:0"]{ --c:rgba(201,179,255,.35); } .sv-grid i[style*="--l:1"]{ --c:#9D7BF2; } .sv-grid i[style*="--l:2"]{ --c:#7232DF; } .sv-grid i[style*="--l:3"]{ --c:#fff; }
@keyframes gd{ 0%,15%{ background:rgba(255,255,255,.12); } 30%,90%{ background:var(--c); } 100%{ background:rgba(255,255,255,.12); } }

/* 管理者的一天 */
.day{ display:grid; grid-template-columns:.8fr 1.2fr; gap:56px; align-items:center; }
.day h2{ font-size:32px; line-height:1.4; margin:10px 0 12px; } .day h2 em{ font-style:normal; color:var(--violet); }
.day > div > p{ font-size:16px; color:var(--grey); }
.day .tk{ display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-top:28px; }
.day .tk div{ border-top:3px solid var(--ink); padding-top:10px; font-size:14px; color:var(--grey); } .day .tk b{ display:block; font-size:40px; color:var(--violet); line-height:1.1; }
.tm{ display:grid; gap:14px; }
.tm-r{ display:grid; grid-template-columns:48px 1fr; gap:12px; align-items:center; } .tm-r small{ font-size:14px; font-weight:700; color:var(--grey); }
.tm-b{ display:flex; height:64px; border-radius:6px; overflow:hidden; background:#EEEBF5; }
.tm-b span{ width:0; transition:width 1s var(--d) cubic-bezier(.2,.7,.2,1); padding:10px; overflow:hidden; white-space:nowrap; color:#fff; font-size:12px; border-right:2px solid #fff; }
.in .tm-b span{ width:var(--w); } .tm-b span b{ display:block; font-size:14px; } .tm-b span em{ font-style:normal; opacity:.8; }
.g1{ background:#9D96B8; } .g2{ background:#B9B3CF; } .v1{ background:var(--deep); } .v2{ background:var(--violet); } .v3{ background:#8E6BF0; } .v4{ background:var(--teal); }
.tm-n{ font-size:12px; color:var(--grey); text-align:right; }

/* 信创层级 */
.xstack{ list-style:none; margin-top:24px; display:grid; gap:6px; }
.xstack li{ display:grid; grid-template-columns:110px 1fr auto; gap:16px; align-items:center; padding:11px 16px; border-radius:8px; background:rgba(255,255,255,.06); font-size:14px; }
.xstack li b{ font-size:14px; } .xstack li span{ color:var(--mist); } .xstack li em{ font-style:normal; font-size:12px; color:#C9B3FF; }
.xstack li.ag{ background:linear-gradient(135deg,#5B53D9,#7232DF); } .xstack li.ag span, .xstack li.ag em{ color:#fff; }

@media (max-width:960px){
  .paths, .cp, .day{ grid-template-columns:1fr; }
  .ctabs{ grid-template-columns:repeat(3,1fr); }
  .scns{ grid-template-columns:1fr 1fr; }
  .float.conn{ left:8px; } .float.toast{ right:8px; }
}
@media (max-width:600px){
  .ctabs{ grid-template-columns:repeat(2,1fr); } .ctabs button span{ display:none; }
  .scns{ grid-template-columns:1fr; }
  .cp-ui{ padding:14px; } .pn td, .pn th{ padding:8px 4px; }
  .pn-ins table td:nth-child(3), .pn-conn table td:nth-child(2), .pn-conn table th:nth-child(2){ display:none; }
  .fun{ grid-template-columns:1fr 1fr 1fr; } .fun > i{ display:none; }
  .ins-k{ grid-template-columns:1fr 1fr; }
  .xstack li{ grid-template-columns:1fr; gap:2px; }
  .vcmp{ font-size:12px; } .vcmp th, .vcmp td{ padding:10px 8px; }
  .tm-b{ height:36px; } .tm-b span b, .tm-b span em{ display:none; } .tm-b span{ padding:0; }
  .day .tk b{ font-size:32px; }
  .float{ display:none; }
}
"""

JS = r"""
(function(){
  var io = new IntersectionObserver(function(es){ es.forEach(function(e){
    if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); }, {threshold:.12});
  document.querySelectorAll('.anim').forEach(function(el){ io.observe(el); });
  // 六项能力标签页：自动轮换，点击后停止
  var tabs = document.querySelectorAll('.ctabs button'), panes = document.querySelectorAll('.cp'), cur = 0, timer;
  function go(k){ cur = k; tabs.forEach(function(t,j){ t.setAttribute('aria-selected', j===k); }); panes.forEach(function(p,j){ p.hidden = j!==k; }); }
  tabs.forEach(function(t,j){ t.addEventListener('click', function(){ clearInterval(timer); go(j); }); });
  timer = setInterval(function(){ go((cur+1)%tabs.length); }, 8000);
  // 同一问题，不同角色
  var p = document.querySelector('.pn-perm');
  if (p){ var R = [
    ['你负责的 6 位客户，本季度回款 82%。客户 D 逾期 12 天，金额 18.6 万，建议本周跟进。','6 / 186'],
    ['华东部 23 位客户回款 76%，逾期 4 家，最长 31 天，集中在 2 名销售名下。','23 / 186'],
    ['全公司 186 位客户回款 71%，逾期 412 万，其中华南占 46%。建议优先清理华南 90 天以上账龄。','186 / 186']];
    var bs = p.querySelectorAll('button'), i = 0, t2;
    function show(k){ i = k; p.dataset.r = k; bs.forEach(function(b,j){ b.setAttribute('aria-pressed', j===k); });
      p.querySelector('.pm-t').textContent = R[k][0]; p.querySelector('.pm-v b').textContent = R[k][1]; }
    bs.forEach(function(b,j){ b.addEventListener('click', function(){ clearInterval(t2); show(j); }); });
    show(0); t2 = setInterval(function(){ show((i+1)%3); }, 3000); }
})();
"""

PAGE = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon：AI Native 组织的企业平台 | 知远驭盛</title>
<meta name="description" content="知远驭盛为成长型组织搭建 AI Native 的组织底座：数据归企业，AI 按员工本人权限办事，现有系统照常运转，经验沉淀为组织资产。产品分 czon 企业版与 czon 轻量版。">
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
    <p class="small">10 人以下的小团队？<a href="{GH}" rel="noopener">免费下载 czon 轻量版 →</a></p>
  </div>
  <div class="stage">
  <div class="ui" aria-label="czon 企业版首页界面">
    <div class="ui-top"><i></i><i></i><i></i><span>czon 企业版　首页</span></div>
    <div class="ui-body">
      <div class="ui-nav"><b>czon 企业版</b><span class="on">首页</span><span>我的搭档</span><span>技能</span><span>应用</span><span>自动任务</span><span>知识库</span></div>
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
    <div class="float toast"><i>✓</i><div><b>刚刚送达</b>自动任务：每周逾期应收提醒</div></div>
    <div class="float conn"><b>以本人身份连接</b><span>钉钉</span><span>ERP</span><span>CRM</span></div>
  </div>
</div></header>

<section class="trust"><div class="wrap">
  <div class="h2nums"><ul>
  <li><b class="num">6<small>项</small></b><span>基础能力，试点中逐条验收</span></li>
  <li><b class="num">约 3<small>个月</small></b><span>从启动到首个场景上线</span></li>
  <li><b class="num">1<small>周</small></b><span>完成就绪度评估</span></li>
  <li><b>全栈<small>信创</small></b><span>芯片、操作系统、数据库、大模型均可选国产</span></li></ul></div>
  <p>服务过的部分客户</p><ul class="logos" style="list-style:none">{logos}</ul>
</div></section>

<section class="ksec alt anim" id="products"><div class="wrap">
  <div class="khead"><p class="eyebrow">产品</p><h2>按组织规模，选择适合的产品</h2><p>两个版本同一套理念：AI 以本人身份办事，数据留在企业自己手里。</p></div>
  <div class="prods">
    <article class="prod flag rv"><div class="pv"><span><em>01</em>数据主权</span><span><em>02</em>身份与权限</span><span><em>03</em>系统连接</span><span><em>04</em>决策支持</span><span><em>05</em>能力沉淀</span><span><em>06</em>组织洞察</span></div>
      <span class="fit">成长型及以上组织</span><h3>czon 企业版<small>Enterprise</small></h3><p>AI Native 组织的企业平台，六项基础能力齐备</p>
      <ul><li>{CHECK}以员工本人身份连接钉钉、ERP、CRM，原系统照常运转</li><li>{CHECK}变化与待办主动送达，决策简报附可回溯依据</li><li>{CHECK}一线用自然语言生成技能、网页应用与自动任务，审核后发布</li><li>{CHECK}额度、审批、审计统一治理，组织洞察一目了然</li></ul>
      <div class="tags"><span>私有部署</span><span>信创适配</span><span>源码对企业开放</span></div>
      <div class="cta"><a class="btn book" href="book-fde/">{CAL}<span>预约演示</span><i class="go">→</i></a><a class="btn line" href="product/">查看详情</a></div></article>
    <article class="prod rv" style="--d:.12s"><div class="pv"><div class="chat"><p class="q">把这周的客户拜访记录整理成周报</p><p class="a">已按客户汇总 12 次拜访，3 位客户需要跟进。</p></div></div>
      <span class="fit">10 人以下小团队</span><h3>czon 轻量版<small>Lite</small></h3><p>简单、轻便，一台服务器装好即用</p>
      <ul><li>{CHECK}账号、部门与角色权限，按角色开放技能与模型</li><li>{CHECK}统一管理模型与密钥，兼容主流国产大模型</li><li>{CHECK}团队共享技能，历史会话随时找回</li><li>{CHECK}按人设置月度额度，操作留有审计记录</li></ul>
      <div class="tags"><span>免费使用</span><span>源码公开</span><span>局域网部署</span></div>
      <div class="cta"><a class="btn book" href="{GH}" rel="noopener"><span>免费下载</span><i class="go">→</i></a><a class="btn line" href="product/">查看详情</a></div></article>
  </div>
  <table class="vcmp"><thead><tr><th>版本对比</th><th>czon 轻量版 Lite<small>简单、轻便</small></th><th class="on">czon 企业版 Enterprise<small>六项基础能力齐备</small></th></tr></thead><tbody>{cmp_rows}</tbody></table>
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

<section class="ksec alt anim" id="paths"><div class="wrap paths">
  <div><div class="khead" style="text-align:left;margin:0 0 28px"><p class="eyebrow">路径选择</p><h2>放任、限制与统一平台：<br>六项能力的对照</h2><p>个体自发使用与全面限制，都难以让六项同时成立。</p></div>
    <div class="verdict"><div><b>自发使用：不可持续</b><span>效率在个人，风险在企业</span></div><div><b>全面限制：不可持续</b><span>风险未消除，能力已落后</span></div><div class="on"><b>纳入统一的企业平台：建议采用</b><span>安全、效率与沉淀同时成立</span></div></div></div>
  <div class="mx3"><div class="h">基础能力</div><div class="h">自发使用</div><div class="h">全面限制</div><div class="h on">统一平台</div>{mx}</div>
</div></section>

<section class="ksec anim" id="capabilities"><div class="wrap">
  <div class="khead"><p class="eyebrow">六项基础能力</p><h2>AI Native 组织的六项基础能力</h2><p>每一项对应一个管理问题，都有对应的产品机制，并可在试点中逐条验收。</p></div>
  <div class="ctabs" role="tablist">{tabs}</div>
  {panes}
</div></section>

<section class="ksec alt anim" id="scenarios"><div class="wrap">
  <div class="khead"><p class="eyebrow">典型场景</p><h2>从一线到管理层的典型场景</h2><p>每个场景都由技能、自动任务或网页应用组成，能做什么由企业自己的流程和数据决定。</p></div>
  <div class="scns">{scn}</div>
  <p class="kmore"><a href="scenarios/">查看更多场景 →</a></p>
</div></section>

<section class="ksec anim" id="day"><div class="wrap day">
  <div><p class="eyebrow" style="font-size:14px;font-weight:700;color:var(--violet)">管理者的一天</p><h2>时间从信息收集，<br>转向<em>决策与跟进</em></h2><p>信息主动送达，查找与追问从 5.5 小时降到 0.7 小时，腾出的时间留给决策、团队与客户。</p>
    <div class="tk"><div><b class="num">3</b>项决策</div><div><b class="num">1</b>句话交代任务</div><div><b class="num">0</b>次为找信息打开 ERP</div></div></div>
  <div class="tm"><div class="tm-r"><small>以往</small><div class="tm-b">{bar(OLD, .2)}</div></div><div class="tm-r"><small>现在</small><div class="tm-b">{bar(NEW, .9)}</div></div><p class="tm-n">一位负责人一天 10 小时的时间构成</p></div>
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
    <p>平台与模型私有部署，支持离线安装；适配版本在评估阶段逐项验证。</p>
    <ul class="xstack">{stack}</ul></div>
  <div class="os"><p class="eyebrow">开源</p><h2>代码看得见，<br>才放心交给它核心数据</h2>
    <ul><li>{CHECK}czon 轻量版源码在 GitHub 公开，可逐行审计</li><li>{CHECK}czon 企业版随部署向企业开放源码</li><li>{CHECK}技能、口径与连接器归企业所有，可迁移</li></ul>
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
if __name__ == "__main__":
    OUT.write_text(PAGE)
    print(OUT, len(PAGE))
