#!/usr/bin/env python3
"""驻场工程（FDE）页预览：沿用 OpenAI「前线部署工程」页的区块结构与极简版式，内容全部为 czon 自己的材料。

python3 scripts/web_fde_preview.py [文件名]  → docs/web/<文件名>（默认 f1.html）
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import web_pages_preview as wp  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "web" / (sys.argv[1] if len(sys.argv) > 1 else "f1.html")
GH, KLANG, CAPS = wp.GH, wp.KLANG, wp.CAPS
ARR = '<svg viewBox="0 0 16 16" width="13" height="13" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
EXT = '<svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><path d="M6 3h7v7M13 3L4 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'

NAV = f"""<header class="on-nav"><div class="ow">
  <a class="brand" href="h6.html" aria-label="czon 首页"><img src="assets/badge.svg" alt="czon" width="32" height="32"><b>czon</b></a>
  <nav aria-label="主导航"><a href="e1.html">产品</a><a href="c1.html">六项基础能力</a><a href="scenarios/">典型场景</a><a href="f1.html" aria-current="page">驻场工程</a><a href="open-source/">信创与开源</a></nav>
  <div class="r"><a class="pill ghost" href="book-fde/">联系驻场团队</a><a class="pill" href="{GH}">下载轻量版</a>{KLANG}</div>
</div></header>"""

VALUES = [("驻场共建", "驻场工程师进入现场，和业务骨干一起把一件具体的事做进生产环境，同时把权限、测试与审计一并设好。"),
          ("平台托底", "遇到平台尚未覆盖的需求，驻场团队直接把问题带回产品研发，在 czon 企业版里补齐，现场不留临时代码。"),
          ("留下能力", "技能、口径与知识卡全部归企业所有；驻场结束前培养企业自己的维护人员，让团队能继续扩展 AI 的应用。")]

STEPS = [("评估就绪度", "第 1–2 周", "访谈岗位、梳理系统与数据，对照六项基础能力评估就绪度，选定值得先做的一件事。", "就绪度评估报告、场景清单"),
         ("约定成功标准", "第 2–5 周", "事先约定用什么验收：节省的工时、差错率、响应时间；和业务骨干一起把规则、口径与边界写成技能。", "技能卡、指标卡、测试集"),
         ("真实数据试点", "第 5–10 周", "在一个岗位上用真实数据运行，按约定指标逐项验收，六项基础能力逐条核对。", "运行记录、效果对比"),
         ("推广有效做法", "第 10–12 周", "把验证有效的做法按范围发布到相邻岗位，培训企业自己的维护人员，成果全部交给企业。", "推广计划、维护手册、培训")]

CASES = [("付款审批", "40 → 2", "分钟", "AI 预读合同、入库记录与资金日报，整理成决策简报，管理者只做最后的判断。"),
         ("例外管理", "27 → 5", "件", "夜间 27 件事项由 AI 先处理，22 件自动办完，只有 5 件需要本人决定。"),
         ("供应链早报", "07:30", "每天送达", "自动任务串联四项技能，跨钉钉、ERP、CRM 核查交期风险，受影响的工单一并列出。"),
         ("项目周会", "3 / 3", "承诺闭环", "会上的承诺自动分派给责任人，到期核验完成情况，结果回到发起人。"),
         ("应收提醒", "42", "人按本人权限", "销售部 42 人各用本人账号运行同一项技能，每人只看到自己负责的客户。")]

TEAM = [("业务顾问", "懂行业", "访谈岗位、梳理流程、确定口径", "0.5 人"),
        ("智能体工程师", "懂产品", "编写技能、对接系统、设定边界", "1 人，全程驻场"),
        ("数据工程师", "懂数据", "评估就绪度、整理主数据、建知识卡", "0.5 人"),
        ("企业业务骨干", "懂现场", "提供经验与判断规则，参与验收", "每周约 4 小时")]

MORE = [("产品理念", "AI Native 组织：从个体使用 AI 到组织能力", "deck-org/", "assets/photo-switch.jpg", True),
        ("产品", "czon 企业版：成长型组织的 AI Native 企业平台", "e1.html", None, False),
        ("产品", "czon 轻量版：10 人以下团队的 AI 工作台", "l1.html", None, False),
        ("能力", "AI Native 组织的六项基础能力", "c1.html", None, False),
        ("场景", "从一线到管理层的典型场景", "scenarios/", None, False),
        ("信创", "信创与开源：每一层都可选国产", "open-source/", None, False),
        ("开源", "czon 轻量版源码", GH, None, True),
        ("术语", "AI Native 组织常用术语", "glossary/", None, False)]

FAQ = [("驻场工程师（FDE）是做什么的？", "驻场工程师带着 czon 平台进驻企业现场，和业务骨干一起把一件具体的事做进生产环境：梳理流程、接入系统、写技能、用真实数据验证，直到它按约定指标运行。"),
       ("驻场工程是人力外包吗？", "驻场团队按场景交付，目标是让一个场景在平台上稳定运行，并把技能、口径与维护能力留给企业；平台没有覆盖的需求，回到产品里解决。"),
       ("驻场小组由哪些人组成？", "一个试点通常由一名全程驻场的智能体工程师牵头，业务顾问与数据工程师各约半人，企业业务骨干每周投入约 4 小时。"),
       ("什么样的事适合从驻场开始？", "规则明确、频次高、依赖多个系统的工作最适合：付款与报销审批、供应链交期核查、应收跟进、会议承诺跟踪等。"),
       ("怎样衡量是否成功？", "开始前约定验收指标，例如节省的工时、差错率、响应时间；试点期间按指标逐项验收，六项基础能力逐条核对。"),
       ("智能体在企业里答错，通常错在哪里？", "驻场中反复遇到四类错误：资料没取全、叫法对不上、版本用错、口径没定。驻场的很大一部分工作，就是把这些上下文整理清楚。"),
       ("驻场结束以后怎么办？", "技能、口径与知识卡全部归企业所有，企业自己的维护人员已经完成培训；后续可以按范围推广到相邻岗位，驻场团队按需支持。"),
       ("需要多长时间？", "就绪度评估约 1 周，首个场景从启动到上线约 3 个月。")]

values = "".join(f'<li><b>{a}</b><p>{b}</p></li>' for a, b in VALUES)
steps = "".join(f'<li><em>第 {k + 1} 步　{w}</em><h4>{a}</h4><p>{b}</p><small>交付物：{d}</small></li>' for k, (a, w, b, d) in enumerate(STEPS))
cases = "".join(f'<a class="case{" big" if k == 0 else ""}" href="scenarios/"><small>{a}</small><b>{n}</b><i>{u}</i><p>{d}</p><span>了解更多 {ARR}</span></a>' for k, (a, n, u, d) in enumerate(CASES))
caps = "".join(f'<li><em>{k + 1:02d}</em><h4>{c[0]}</h4><p>{c[1]}。{c[3]}。</p></li>' for k, c in enumerate(CAPS))
team = "".join(f'<li><small>{b}</small><h4>{a}</h4><p>{c}</p><b>{d}</b></li>' for a, b, c, d in TEAM)
more = "".join(
    f'<a class="mc" href="{h}"{" rel=noopener" if h.startswith("http") else ""}>'
    + (f'<img src="{img}" alt="" loading="lazy">' if img else f'<div class="ph ph{k % 4}"></div>')
    + f'<small>{t}</small><h4>{n}{" " + EXT if ext else ""}</h4></a>'
    for k, (t, n, h, img, ext) in enumerate(MORE))
faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)

CSS = r"""
:root{ --ink:#0D0D12; --g:#5D5D6B; --l:#ECECF1; --bg2:#F7F7F8; --v:#5B2BC9; }
body{ background:#fff; color:var(--ink); }
body::before{ display:none; }
.ow{ width:min(1200px,100% - 48px); margin:0 auto; }
.pill{ display:inline-flex; align-items:center; gap:8px; height:40px; padding:0 18px; border-radius:99px; background:var(--ink); color:#fff; font-size:15px; white-space:nowrap; transition:opacity .2s; }
.pill:hover{ opacity:.82; } .pill.ghost{ background:transparent; color:var(--ink); box-shadow:inset 0 0 0 1px #D4D4DC; }
.pill.lg{ height:48px; padding:0 24px; font-size:16px; }
/* 导航 */
.on-nav{ position:sticky; top:0; z-index:30; background:rgba(255,255,255,.92); backdrop-filter:blur(12px); }
.on-nav .ow{ display:flex; align-items:center; gap:40px; height:64px; }
.on-nav .brand{ display:flex; align-items:center; gap:10px; } .on-nav .brand b{ font-size:18px; }
.on-nav nav{ display:flex; gap:28px; font-size:15px; color:var(--g); } .on-nav nav a:hover, .on-nav nav a[aria-current]{ color:var(--ink); }
.on-nav .r{ margin-left:auto; display:flex; align-items:center; gap:10px; }
.klang{ position:relative; display:flex; align-items:center; height:64px; margin-left:6px; }
.klang button{ display:block; width:24px; height:24px; padding:0; border:0; border-radius:50%; background:none; cursor:pointer; }
.klang button svg{ display:block; width:24px; height:24px; border-radius:50%; }
.kl-m{ position:absolute; top:100%; right:-16px; width:160px; padding:8px; background:#fff; border-radius:12px; box-shadow:0 12px 32px -8px rgba(0,0,0,.2), 0 0 0 1px var(--l); display:none; }
.klang:hover .kl-m, .klang:focus-within .kl-m{ display:block; }
.kl-m a{ display:block; padding:9px 12px; border-radius:8px; font-size:14px; } .kl-m a:hover{ background:var(--bg2); } .kl-m a[aria-current]{ font-weight:700; }
/* 公告条 */
.ann{ border-bottom:1px solid var(--l); }
.ann a{ display:flex; justify-content:center; align-items:center; gap:12px; padding:12px 0; font-size:14px; color:var(--g); }
.ann em{ font-style:normal; font-size:12px; font-weight:700; color:#fff; background:var(--v); padding:2px 8px; border-radius:99px; }
.ann b{ color:var(--ink); } .ann span{ display:inline-flex; align-items:center; gap:4px; color:var(--ink); }
/* 版式 */
.s{ padding:112px 0; } .s.t{ padding-top:0; } .s.g{ background:var(--bg2); }
.hero{ padding:136px 0 96px; }
.hero h1{ font-size:72px; line-height:1.1; font-weight:600; letter-spacing:-.02em; max-width:12em; }
.hero p{ font-size:22px; line-height:1.6; color:var(--g); margin-top:28px; max-width:34em; }
.hero .cta, .s .cta{ display:flex; gap:12px; margin-top:40px; flex-wrap:wrap; }
h2.h{ font-size:44px; line-height:1.2; font-weight:600; letter-spacing:-.01em; max-width:16em; }
h3.h{ font-size:32px; line-height:1.3; font-weight:600; }
p.lead{ font-size:20px; line-height:1.7; color:var(--g); margin-top:20px; max-width:36em; }
.split{ display:grid; grid-template-columns:1fr 1.4fr; gap:64px; align-items:start; }
/* 三点 */
.vals{ list-style:none; display:grid; gap:0; border-top:1px solid var(--l); }
.vals li{ display:grid; grid-template-columns:160px 1fr; gap:24px; padding:28px 0; border-bottom:1px solid var(--l); }
.vals b{ font-size:20px; font-weight:600; } .vals p{ font-size:17px; line-height:1.75; color:var(--g); }
/* 四步 */
.steps4{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:24px; margin-top:64px; }
.steps4 li{ border-top:2px solid var(--ink); padding-top:20px; }
.steps4 em{ font-style:normal; font-size:13px; color:var(--g); } .steps4 h4{ font-size:22px; font-weight:600; margin-top:10px; }
.steps4 p{ font-size:15px; line-height:1.75; color:var(--g); margin-top:10px; } .steps4 small{ display:block; font-size:13px; color:var(--v); margin-top:14px; }
/* 场景卡 */
.cases{ display:grid; grid-template-columns:1.3fr 1fr 1fr; gap:16px; margin-top:56px; }
.case{ display:flex; flex-direction:column; border-radius:16px; background:var(--bg2); padding:28px; min-height:280px; transition:background .2s; }
.case:hover{ background:#EFEFF2; }
.case.big{ grid-row:span 2; background:var(--ink); color:#fff; } .case.big:hover{ background:#1E1E28; }
.case small{ font-size:14px; color:var(--g); } .case.big small{ color:#A9A6B8; }
.case b{ font-size:56px; line-height:1; font-weight:600; margin-top:auto; letter-spacing:-.02em; } .case.big b{ font-size:80px; white-space:nowrap; }
.case i{ font-style:normal; font-size:15px; color:var(--g); margin-top:8px; } .case.big i{ color:#C9B3FF; }
.case p{ font-size:15px; line-height:1.7; color:var(--g); margin-top:16px; } .case.big p{ color:#D6D3E2; font-size:17px; }
.case span{ display:inline-flex; align-items:center; gap:6px; font-size:14px; margin-top:20px; }
.cases .case:nth-child(2), .cases .case:nth-child(3){ grid-column:span 1; }
.logos{ display:flex; flex-wrap:wrap; gap:16px 48px; align-items:center; margin-top:48px; padding-top:32px; border-top:1px solid var(--l); }
.logos small{ font-size:14px; color:var(--g); margin-right:8px; }
.logos span{ display:flex; align-items:center; gap:8px; font-size:15px; font-weight:600; color:#3B3B46; }
.logos img{ height:26px; width:auto; filter:brightness(0); opacity:.75; }
/* 平台 */
.caps6{ list-style:none; display:grid; grid-template-columns:repeat(3,1fr); gap:0; margin-top:56px; border-top:1px solid var(--l); }
.caps6 li{ padding:28px 28px 32px 0; border-bottom:1px solid var(--l); }
.caps6 em{ font-style:normal; font-size:13px; color:var(--v); font-weight:700; } .caps6 h4{ font-size:22px; font-weight:600; margin-top:8px; }
.caps6 p{ font-size:15px; line-height:1.75; color:var(--g); margin-top:8px; padding-right:12px; }
/* 理念推荐 */
.guide{ display:grid; grid-template-columns:1fr 1fr; gap:0; border-radius:20px; overflow:hidden; background:var(--bg2); }
.guide > div{ padding:56px; display:flex; flex-direction:column; justify-content:center; }
.guide small{ font-size:14px; color:var(--g); } .guide h3{ font-size:36px; font-weight:600; margin-top:10px; }
.guide p{ font-size:17px; line-height:1.75; color:var(--g); margin-top:14px; } .guide .pill{ align-self:flex-start; margin-top:28px; }
.guide figure{ margin:0; min-height:380px; background:url('assets/photo-switch.jpg') 50% 30%/cover; filter:grayscale(1); }
/* 探索更多 */
.more{ display:grid; grid-template-columns:repeat(4,1fr); gap:32px 20px; margin-top:48px; }
.mc img, .mc .ph{ display:block; width:100%; aspect-ratio:16/10; object-fit:cover; border-radius:14px; filter:grayscale(1); }
.mc .ph{ filter:none; }
.ph0{ background:radial-gradient(70% 90% at 80% 10%,#8E6BF0,transparent 70%), #2B1678; } .ph1{ background:radial-gradient(70% 90% at 20% 90%,#58C1CB,transparent 70%), #1D1145; }
.ph2{ background:linear-gradient(135deg,#EDE7FF,#D9E8F5); } .ph3{ background:radial-gradient(60% 80% at 50% 50%,#B9A3F5,transparent 70%), #F1EEF9; }
.mc small{ display:block; font-size:13px; color:var(--g); margin-top:14px; } .mc h4{ font-size:17px; font-weight:600; line-height:1.5; margin-top:4px; }
.mc:hover h4{ text-decoration:underline; text-underline-offset:3px; }
/* 驻场小组 */
.team{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin-top:56px; }
.team li{ border-radius:16px; background:#fff; padding:28px; box-shadow:0 0 0 1px var(--l); display:flex; flex-direction:column; }
.team small{ font-size:13px; color:var(--v); font-weight:700; } .team h4{ font-size:22px; font-weight:600; margin-top:8px; }
.team p{ font-size:15px; line-height:1.7; color:var(--g); margin-top:8px; flex:1; } .team b{ font-size:15px; margin-top:20px; padding-top:16px; border-top:1px solid var(--l); }
/* 常见问题 */
.faqs{ border-top:1px solid var(--l); }
.faqs details{ border-bottom:1px solid var(--l); }
.faqs summary{ list-style:none; cursor:pointer; display:flex; justify-content:space-between; gap:24px; padding:24px 0; font-size:19px; font-weight:600; }
.faqs summary::-webkit-details-marker{ display:none; }
.faqs summary::after{ content:"+"; font-size:26px; font-weight:300; line-height:1; color:var(--g); transition:transform .2s; }
.faqs details[open] summary::after{ transform:rotate(45deg); }
.faqs details p{ font-size:17px; line-height:1.8; color:var(--g); padding:0 48px 26px 0; }
/* 收尾 */
.end{ text-align:center; padding:128px 0; }
.end h2{ font-size:52px; line-height:1.2; font-weight:600; letter-spacing:-.01em; } .end p{ font-size:20px; color:var(--g); margin-top:18px; }
.end .cta{ justify-content:center; }
@media (max-width:960px){
  .on-nav nav{ display:none; } .on-nav .pill.ghost{ display:none; }
  .hero h1{ font-size:48px; } .hero p{ font-size:18px; } h2.h{ font-size:34px; } .end h2{ font-size:38px; }
  .split, .guide{ grid-template-columns:1fr; gap:32px; } .steps4, .team, .more{ grid-template-columns:1fr 1fr; }
  .cases{ grid-template-columns:1fr 1fr; } .case.big{ grid-row:auto; grid-column:1 / -1; } .caps6{ grid-template-columns:1fr 1fr; }
  .s{ padding:80px 0; } .hero{ padding:88px 0 64px; } .guide > div{ padding:36px; } .guide figure{ min-height:260px; }
}
@media (max-width:600px){
  .hero h1{ font-size:40px; } .steps4, .team, .cases, .caps6{ grid-template-columns:1fr; } .more{ grid-template-columns:1fr 1fr; gap:24px 12px; }
  .vals li{ grid-template-columns:1fr; gap:8px; } .ann a{ font-size:13px; flex-wrap:wrap; padding:10px 16px; } .ann b{ display:none; }
  .faqs details p{ padding-right:0; } .case.big b{ font-size:64px; }
}
"""

CSS2 = r"""
/* 第二轮：向 OpenAI 版式收紧（中等字重、较小字号、更紧的字距） */
body{ font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei",sans-serif; font-size:16px; -webkit-font-smoothing:antialiased; }
.on-nav .ow{ height:56px; } .on-nav nav{ font-size:14px; gap:24px; } .on-nav .brand b{ font-size:16px; font-weight:500; }
.pill{ height:36px; padding:0 16px; font-size:14px; font-weight:500; } .pill.lg{ height:40px; padding:0 18px; font-size:14px; }
.ann a{ font-size:13px; padding:10px 0; } .ann b{ font-weight:500; }
.hero{ padding:120px 0 88px; }
.hero h1{ font-size:56px; font-weight:500; letter-spacing:-.025em; line-height:1.08; }
.hero p{ font-size:18px; line-height:1.55; color:rgba(13,13,18,.62); margin-top:20px; max-width:38em; }
.hero .cta, .s .cta{ margin-top:32px; gap:8px; }
h2.h{ font-size:36px; font-weight:500; letter-spacing:-.02em; line-height:1.15; }
h3.h{ font-size:28px; font-weight:500; letter-spacing:-.015em; }
p.lead{ font-size:17px; line-height:1.6; color:rgba(13,13,18,.62); margin-top:16px; }
.s{ padding:96px 0; }
.vals b, .steps4 h4, .caps6 h4, .team h4, .mc h4, .guide h3, .end h2, .case b, .faqs summary{ font-weight:500; }
.vals b{ font-size:17px; } .vals p, .steps4 p, .caps6 p, .team p, .case p{ font-size:15px; line-height:1.6; }
.steps4 h4, .caps6 h4, .team h4{ font-size:18px; }
.case b{ font-size:48px; letter-spacing:-.03em; } .case.big b{ font-size:72px; }
.guide h3{ font-size:28px; } .guide p{ font-size:16px; }
.faqs summary{ font-size:17px; padding:22px 0; } .faqs details p{ font-size:15px; line-height:1.65; }
.end h2{ font-size:40px; letter-spacing:-.02em; } .end p{ font-size:17px; }
.mc h4{ font-size:16px; } .steps4 li{ border-top-width:1px; }
@media (max-width:960px){ .hero h1{ font-size:40px; } h2.h{ font-size:28px; } .end h2{ font-size:30px; } }
"""
FOOTCSS = wp.cut(wp.CSS, ".kft{", ".qts{")

LOGOS = "".join(f'<span><img src="assets/clients/{f}" alt="" loading="lazy">{n}</span>' for f, n in
                [("avic.svg", "中航庆安"), ("hollysys.svg", "和利时"), ("xjtu.png", "西安交通大学"), ("china-railway.svg", "中国铁路西安局集团"), ("china-railway.svg", "中国铁路乌鲁木齐局集团")])

PAGE = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>驻场工程（FDE）：让 AI 在组织里见效 | 知远驭盛</title>
<meta name="description" content="驻场工程师带着 czon 平台进驻企业现场，评估、约定成功标准、真实数据试点、推广有效做法，约 3 个月上线首个场景；技能、口径与知识卡全部归企业所有。">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
<style>{CSS}{FOOTCSS}{CSS2}</style>
</head>
<body>
<a class="skip" href="#main">跳到正文</a>
{NAV}
<div class="ann"><a href="deck-org/"><em>新</em><b>AI Native 组织产品理念发布</b>六项基础能力，从个体使用 AI 走向组织能力<span>了解更多 {ARR}</span></a></div>
<main id="main">

<section class="hero"><div class="ow">
  <h1>驻场工程</h1>
  <p>驻场工程师（FDE）带着 czon 平台进驻企业现场，和业务骨干一起，把一件具体的事做进生产环境，并把做成它的能力留给企业。</p>
  <div class="cta"><a class="pill lg" href="book-fde/">联系驻场工程师</a><a class="pill lg ghost" href="deck-org/">阅读产品理念 {EXT}</a></div>
</div></section>

<section class="s t"><div class="ow split">
  <h3 class="h">AI 已经可用，<br>关键是让它在组织里见效</h3>
  <ul class="vals">{values}</ul>
</div></section>

<section class="s g"><div class="ow">
  <h2 class="h">从要解决的事出发，直到把它做成</h2>
  <p class="lead">驻场从一件具体的事开始：哪项工作最耗时、最容易出错、最依赖少数几个人。先约定怎样才算做成，再用真实数据去验证。</p>
  <div class="cta"><a class="pill" href="book-fde/">说说你的第一个场景</a></div>
  <ol class="steps4">{steps}</ol>
</div></section>

<section class="s"><div class="ow">
  <h2 class="h">和知远驭盛一起，开发并交付</h2>
  <p class="lead">每个场景都由技能、自动任务或网页应用组成，在 czon 企业版上运行。</p>
  <div class="cases">{cases}</div>
  <div class="logos"><small>服务过的部分客户</small>{LOGOS}</div>
</div></section>

<section class="s g"><div class="ow">
  <div class="split"><h2 class="h">支撑驻场交付的平台</h2>
    <div><p class="lead" style="margin-top:0">AI 放大个人的能力，组织的能力需要一套整体架构。czon 企业版把六项基础能力做成平台，驻场团队在平台上交付，企业在平台上继续扩展。</p>
    <div class="cta"><a class="pill" href="c1.html">了解六项基础能力</a></div></div></div>
  <ul class="caps6">{caps}</ul>
</div></section>

<section class="s"><div class="ow">
  <div class="guide"><div><small>产品理念</small><h3>AI Native 组织</h3><p>AI 进入企业以后，工作如何发起、由谁执行、谁来负责、如何管理。从个体使用 AI，走向组织的能力。</p><a class="pill" href="deck-org/">阅读产品理念</a></div><figure aria-hidden="true"></figure></div>
</div></section>

<section class="s t"><div class="ow">
  <h2 class="h">探索更多</h2>
  <div class="more">{more}</div>
</div></section>

<section class="s g"><div class="ow">
  <h2 class="h">一个驻场小组，从评估跟到上线</h2>
  <p class="lead">同一组人从第一次访谈一直跟到推广交接。</p>
  <ul class="team">{team}</ul>
</div></section>

<section class="s"><div class="ow split">
  <h2 class="h">常见问题</h2>
  <div class="faqs">{faq}</div>
</div></section>

<section class="end g s"><div class="ow">
  <h2>选定一件事，驻场团队来搭建实现路径</h2>
  <p>从一个场景开始，约 3 个月上线</p>
  <div class="cta"><a class="pill lg" href="book-fde/">联系驻场工程师</a></div>
</div></section>
</main>
{wp.FOOT}
<script src="assets/site.js" defer></script>
</body>
</html>
"""

if __name__ == "__main__":
    OUT.write_text(PAGE)
    print(OUT, len(PAGE))
