#!/usr/bin/env python3
"""首页预览第五轮：按金蝶官网的视觉骨架重排（轮播首屏、智能助手、数字卡、展开式产品卡、
深色理念带、能力拼图、场景卡、浅色收尾带、多栏页脚），标题一律居中。

python3 scripts/web_home_preview5.py [文件名]  → docs/web/<文件名>（默认 h5.html）
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "web" / (sys.argv[1] if len(sys.argv) > 1 else "h5.html")
cur = (ROOT / "docs" / "web" / "index.html").read_text()
LANGSEL = re.search(r'<details class="langsel">.*?</details>', cur, re.S).group(0)
GH = "https://github.com/xi-pengfei/czon_agent"
# 语言切换：与金蝶一致，圆形国旗图标，悬停展开白色列表
CNFLAG = ('<svg viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><defs><clipPath id="fc"><circle cx="14" cy="14" r="14"/></clipPath></defs>'
          '<g clip-path="url(#fc)"><rect width="28" height="28" fill="#EE1C25"/>'
          '<polygon fill="#FFFF00" points="7.6,4.2 8.9,8.1 13,8.1 9.7,10.5 10.9,14.4 7.6,12 4.3,14.4 5.5,10.5 2.2,8.1 6.3,8.1"/>'
          '<g fill="#FFFF00"><circle cx="14.6" cy="4.4" r="1.1"/><circle cx="17" cy="7" r="1.1"/><circle cx="17" cy="10.6" r="1.1"/><circle cx="14.6" cy="13.2" r="1.1"/></g></g></svg>')
KLANG = ('<div class="klang"><button type="button" aria-label="切换语言" aria-haspopup="true">' + CNFLAG + '</button>'
         '<div class="kl-m"><a href="./" lang="zh-CN" aria-current="true">简体中文</a><a href="zh-hant/" lang="zh-Hant">繁體中文</a><a href="en/" lang="en">English</a></div></div>')
TICK = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M3 8.5l3 3 7-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARR = '<svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'

# ---------- 首屏轮播 ----------
UI = """<div class="ui"><div class="ui-top"><i></i><i></i><i></i><span>czon 企业版　首页</span></div>
<div class="ui-body"><div class="ui-nav"><b>czon</b><span class="on">首页</span><span>我的搭档</span><span>技能</span><span>应用</span><span>自动任务</span><span>知识库</span></div>
<div class="ui-main"><div class="ui-h">此刻<small>今晨 07:30</small></div>
<div class="ui-now"><p>供应商 B 交期推迟 5 天，影响下周 3 张工单</p><em>钉钉、ERP、CRM</em></div>
<div class="ui-h">需要我做<small>3 项待决策</small></div>
<div class="ui-card"><small>决策简报　付款审批</small><h4>付华信精密货款，是否按时付？<b>18.4 万</b></h4>
<div class="ui-ev"><span>合同第 6 条：11 月 30 日前付清</span><span>入库 3 批，全部质检合格</span><span class="risk">近 12 个月平均晚付 9 天</span></div>
<p class="ui-ai"><b>AI 建议：</b>按时付款，依据均可回溯原文</p><div class="ui-act"><span class="go">同意</span><span>退回</span><span>追问</span></div></div></div></div></div>"""

CHAT = """<div class="ui chat"><div class="ui-top"><i></i><i></i><i></i><span>czon 轻量版</span></div>
<div class="cbody"><p class="q">把这周的客户拜访记录整理成周报</p>
<div class="a"><img src="assets/avatar.png" alt="" width="30" height="30"><p>已按客户汇总 12 次拜访：3 位客户需要跟进，2 份报价待发送。周报已生成，可直接发到钉钉群。</p></div>
<p class="q">用“报价整理”技能，把待发报价也列出来</p>
<div class="a"><img src="assets/avatar.png" alt="" width="30" height="30"><p>已调用团队共享技能“报价整理”，2 份报价合计 38.6 万，明细见附件。</p></div></div></div>"""

PHOTO = """<figure class="photo"><img src="assets/photo-switch.jpg" alt="20 世纪上半叶的电话交换台" width="1300" height="1754">
<figcaption><b>交换台</b>每一次连接，都由接线员人工完成。<br>今天，系统之间由 AI 连接，人专注判断。</figcaption></figure>"""

SLIDES = [
    ("把个人手里的 AI，<br>变成<em>组织的能力</em>", "知远驭盛为成长型组织搭建 AI Native 的组织底座：数据归企业，AI 按员工本人权限办事，现有系统照常运转，经验沉淀为组织资产。",
     ('预约演示', 'book-fde/'), ('了解企业版', '#products'), UI),
    ("czon 轻量版<br><em>简单、轻便，免费使用</em>", "面向 10 人以下的小团队：一台服务器装好即用，账号权限、模型管理、共享技能与审计记录一应俱全，源码在 GitHub 公开。",
     ('免费下载', GH), ('查看详情', '#products'), CHAT),
    ("下一个路口：<br><em>AI Native</em>", "从科学管理到 AI Native。AI 进入企业以后，工作如何发起、由谁执行、谁来负责、如何管理，需要一套新的管理体系。",
     ('了解六项基础能力', '#capabilities'), ('预约演示', 'book-fde/'), PHOTO),
]
slides = "".join(
    f'<div class="sl{" on" if k == 0 else ""}"><div class="wrap"><div class="sl-t"><h1>{h}</h1><p>{p}</p>'
    f'<div class="cta"><a class="b1" href="{a[1]}">{a[0]}</a><a class="b2" href="{b[1]}">{b[0]}</a></div></div><div class="sl-v">{v}<i class="pedestal"></i></div></div></div>'
    for k, (h, p, a, b, v) in enumerate(SLIDES))
dots = "".join(f'<button type="button" aria-label="第 {k + 1} 屏"{" class=on" if k == 0 else ""}></button>' for k in range(len(SLIDES)))
bars = "".join(f'<i style="--h:{h}%;--x:{x}%"></i>' for x, h in [(52, 70), (58, 88), (64, 62), (70, 96), (76, 74), (82, 90), (88, 58), (94, 80)])

# ---------- 产品卡（展开式） ----------
ART = {
    "lite": '<div class="pc-art a-lite"><p>整理本周拜访周报</p><div><img src="assets/avatar.png" alt="" width="28" height="28"><span>已汇总 12 次拜访，3 位客户需跟进</span></div></div>',
    "ent": '<div class="pc-art a-ent"><small>决策简报</small><b>付华信精密货款，是否按时付？</b><i></i><i></i><i></i><em>同意</em></div>',
    "fde": '<div class="pc-art a-fde"><span>评估</span><span>接入</span><span>试点</span><span>推广</span></div>',
    "xc": '<div class="pc-art a-xc"><i>业务系统</i><i class="on">czon 企业版</i><i>大模型</i><i>数据库</i><i>操作系统</i><i>芯片与算力</i></div>',
}
PRODS = [
    ("lite", "10 人以下小团队", "czon 轻量版", ["一台服务器装好即用", "账号、部门与角色权限", "模型与密钥统一管理", "团队共享技能，操作留痕"], "源码公开，免费使用", ("免费下载", GH), ("查看详情", "l1.html")),
    ("ent", "成长型及以上组织", "czon 企业版", ["六项基础能力齐备", "以员工本人身份连接钉钉、ERP、CRM", "决策简报，例外管理", "技能、网页应用、自动任务审核后发布"], "私有部署，信创适配", ("预约演示", "book-fde/"), ("查看详情", "e1.html")),
    ("fde", "驻场交付服务", "FDE 驻场团队", ["业务顾问、智能体工程师、数据工程师", "评估、接入、试点、推广四步", "约 3 个月首个场景上线", "技能与成果归企业所有"], "从一个场景做起", ("预约演示", "book-fde/"), ("了解交付", "#delivery")),
    ("xc", "信创与开源", "自主可控方案", ["国产芯片、操作系统、数据库", "国产大模型本地推理", "私有部署、离线安装", "代码看得见，可审计"], "每一层都可选国产", ("了解方案", "#xinchuang"), ("预约演示", "book-fde/")),
]
pcards = "".join(
    f'<article class="pc pc-{c}{" on" if c == "ent" else ""}" tabindex="0"><div class="pc-bg"></div>{ART[c]}<div class="pc-in"><span class="tag">{t}</span><h3>{n}</h3>'
    f'<div class="pc-more"><ul>{"".join(f"<li>{TICK}{x}</li>" for x in pts)}</ul><p class="badge">{TICK}{bd}</p>'
    f'<div class="cta"><a class="b1" href="{a[1]}">{a[0]}</a><a class="b2 w" href="{b[1]}">{b[0]}</a></div></div></div></article>'
    for c, t, n, pts, bd, a, b in PRODS)

# ---------- 六项基础能力（拼图） ----------
CAPS = [
    ("数据主权", "数据、模型与密钥由企业掌控", "平台与模型部署在企业自有环境，是否对外联网由企业决定；经营数据始终归企业所有。", "v1"),
    ("身份与权限", "AI 以员工本人身份办事", "可见范围与本人在 ERP、钉钉中的权限一致，离职即停用；沿用现有授权体系。", "v2"),
    ("系统连接", "现有系统照常运转", "以标准方式接入钉钉、ERP、CRM，不推倒重来；保护既有信息化投入，上线快、扰动小。", "v3"),
    ("决策支持", "该定的事送到面前", "变化与待办主动送达，决策简报附 AI 看法与可回溯依据；时间从找信息转向做决策。", "v4"),
    ("能力沉淀", "个人经验成为组织资产", "一线用自然语言把经验做成技能与应用，审核后按范围发布；人员流动不带走能力。", "v5"),
    ("组织洞察", "工作状况与 AI 成效看得清", "工作重心、承诺兑现、AI 建议的采纳与改判统一呈现，操作全程留痕；经得起内控与审计。", "v6"),
]
VIS = {
    "v1": '<div class="cv cv1"><span>企业自有环境</span><b>平台</b><b>大模型</b><b>执行环境</b><b>数据库</b></div>',
    "v2": '<div class="cv cv2">' + "".join(f'<i class="{"z" if k < 6 else "c" if k < 23 else ""}"></i>' for k in range(124)) + '</div>',
    "v3": '<div class="cv cv3"><span>钉钉</span><span>ERP</span><span>CRM</span><span>企业微信</span><span>飞书</span><span>OA</span></div>',
    "v4": '<div class="cv cv4"><small>决策简报</small><b>付华信精密货款，是否按时付？</b><i></i><i></i><i></i><em>同意</em></div>',
    "v5": '<div class="cv cv5"><span>描述</span><span>生成</span><span class="bk">审查</span><span>测试</span><span>审核</span><span>发布</span></div>',
    "v6": '<div class="cv cv6"><i style="--h:40%"></i><i style="--h:62%"></i><i style="--h:48%"></i><i style="--h:80%"></i><i style="--h:66%"></i><i style="--h:92%"></i></div>',
}


def tile(k, c, on):
    n, sub, txt, v = c
    return (f'<article class="ct{" on" if on else ""}" tabindex="0">{VIS[v]}<div class="ct-in"><em>{k + 1:02d}</em><h3>{n}</h3><p class="sub">{sub}</p>'
            f'<div class="ct-more"><p>{txt}</p><div class="cta"><a class="b1 w" href="c1.html#cap{k + 1}">了解详情</a><a class="b2 w" href="book-fde/">预约演示 {ARR}</a></div></div></div></article>')


row1 = "".join(tile(k, CAPS[k], k == 0) for k in range(3))
row2 = "".join(tile(k, CAPS[k], k == 5) for k in range(3, 6))

# ---------- 场景卡 ----------
SCN = [("决策简报", "付款审批：2 分钟做决定", "AI 预读合同、入库与资金日报，管理者只做最后的判断。", '<div class="sv sv1"><b>40</b><i>→</i><b class="on">2</b><small>分钟</small></div>'),
       ("自动任务", "供应链早报：交期风险提前送达", "每天 07:30 串联四项技能，跨钉钉、ERP、CRM 核查。", '<div class="sv sv2"><span>钉钉</span><span>ERP</span><span>ERP</span><span>CRM</span></div>'),
       ("业务闭环", "项目周会：承诺有人跟到底", "会上的承诺自动分派，到期核验，结果回到发起人。", '<div class="sv sv3"><b>3/3</b></div>'),
       ("知识与技能", "报销预检：制度、审批、预算一次核对", "结论写回报销应用，审批人收到决策简报。", '<div class="sv sv4"><span>制度</span><span>审批</span><span>预算</span></div>')]
scn = "".join(f'<a class="sc" href="scenarios/">{v}<div class="sc-t"><small>{t}</small><h3>{h}</h3><p>{p}</p><span>查看场景 {ARR}</span></div></a>' for t, h, p, v in SCN)

LOGOS = [("avic.svg", "", "中航庆安"), ("hollysys.svg", "wide", "和利时"), ("xjtu.png", "wide", "西安交通大学"),
         ("china-railway.svg", "", "中国铁路西安局集团"), ("china-railway.svg", "", "中国铁路乌鲁木齐局集团")]
logos = "".join(f'<li><img class="{c}" src="assets/clients/{f}" alt="" loading="lazy">{n}</li>' for f, c, n in LOGOS)

QUOTES = [("AI 放大个人的能力，组织的能力需要一套整体架构。", "身份、权限、系统连接、发布审核与审计需要统一设计；知远驭盛把这层组织底座搭好，企业在上面放心地编排流程、开发应用。"),
          ("自发使用，效率在个人，风险在企业；全面限制，风险未消除，能力已落后。", "把 AI 纳入统一的企业平台，安全、效率与沉淀才能同时成立。"),
          ("AI 做事，人判断。", "注意力留给值得的事，每项决策权责明确，身份、边界与审计保障组织可控。")]
quotes = "".join(f'<div class="qt{" on" if k == 0 else ""}"><p class="q">{a}</p><p class="s">{b}</p></div>' for k, (a, b) in enumerate(QUOTES))
qdots = "".join(f'<button type="button" aria-label="第 {k + 1} 条"{" class=on" if k == 0 else ""}></button>' for k in range(len(QUOTES)))

STEPS = [("评估", "第 1–2 周", "访谈岗位、梳理系统与数据，对照六项基础能力评估就绪度。"), ("接入", "第 2–5 周", "私有部署平台，以本人账号连接现有系统，把骨干经验写成技能。"),
         ("试点", "第 5–10 周", "在一个场景用真实数据运行，六项基础能力逐条验收。"), ("推广", "第 10–12 周", "按范围发布到相邻部门，培养企业自己的维护人员。")]
steps = "".join(f'<li><i>{k + 1:02d}</i><b>{a}</b><em>{w}</em><p>{p}</p></li>' for k, (a, w, p) in enumerate(STEPS))

STACK = [("业务系统", "国产 ERP、MES、OA、CRM"), ("czon 企业版", "私有部署、离线安装"), ("大模型", "DeepSeek、通义千问、智谱 GLM"),
         ("数据库", "达梦、人大金仓、OceanBase、GaussDB"), ("操作系统", "openEuler 系、银河麒麟、统信 UOS"), ("芯片与算力", "鲲鹏、海光、飞腾、昇腾")]
stack = "".join(f'<li{" class=ag" if k == 1 else ""}><b>{a}</b><span>{b}</span></li>' for k, (a, b) in enumerate(STACK))

CSS = r"""
:root{ --v:#5B2BC9; --v2:#7232DF; --deep:#211058; --ink:#1B1630; --grey:#6B6782; --line:#ECEAF2; --bg2:#F7F7FA; }
body{ background:#fff; }
body::before{ display:none; }
.wrap{ width:min(1200px,100% - 48px); }
a.b1, a.b2{ display:inline-flex; align-items:center; justify-content:center; gap:6px; height:44px; padding:0 26px; border-radius:6px; font-size:16px; white-space:nowrap; transition:background .2s, box-shadow .2s; }
a.b1{ background:var(--v); color:#fff; } a.b1:hover{ background:var(--v2); box-shadow:0 10px 24px -10px rgba(91,43,201,.6); }
a.b2{ border:1px solid var(--v); color:var(--v); background:#fff; }
a.b1.w{ background:#fff; color:var(--ink); } a.b2.w{ background:transparent; border-color:rgba(255,255,255,.6); color:#fff; }
.sec{ padding:80px 0; } .sec.g{ background:var(--bg2); }
.st{ text-align:center; margin-bottom:48px; }
.st h2{ font-size:32px; line-height:1.4; font-weight:700; color:var(--ink); }
.st h2 em{ font-style:normal; color:var(--v); }
.st p{ font-size:16px; color:var(--grey); margin-top:10px; }
.more{ text-align:center; margin-top:40px; } .more a{ display:inline-flex; align-items:center; justify-content:center; height:48px; padding:0 40px; border:1px solid var(--v); border-radius:6px; color:var(--v); font-size:16px; }

/* 导航 */
.nav{ background:#fff; border-bottom:1px solid var(--line); backdrop-filter:none; }
.nav .wrap{ height:72px; gap:48px; }
.nav .links{ gap:32px; font-size:16px; font-weight:400; color:var(--ink); }
.nav .links a{ border:0; }
.nav .right{ gap:20px; }
.nav .tel{ font-size:16px; }
.nav a.b1{ height:40px; padding:0 20px; font-size:14px; }

.klang{ position:relative; display:flex; align-items:center; height:72px; margin-left:4px; }
.klang button{ display:block; width:28px; height:28px; padding:0; border:0; border-radius:50%; background:none; cursor:pointer; box-shadow:0 0 0 1px rgba(27,22,48,.08); }
.klang button svg{ display:block; border-radius:50%; }
.kl-m{ position:absolute; top:100%; right:-20px; width:175px; padding:10px 0; background:#fff; box-shadow:0 6px 16px -2px rgba(27,22,48,.25); display:none; z-index:20; }
.klang:hover .kl-m, .klang:focus-within .kl-m{ display:block; }
.kl-m a{ display:block; padding:10px 22px; font-size:16px; line-height:1; color:var(--ink); }
.kl-m a:hover{ background:var(--v); color:#fff; }
.kl-m a[aria-current]{ color:var(--v); } .kl-m a[aria-current]:hover{ color:#fff; }

/* 首屏轮播 */
.hero{ position:relative; height:560px; overflow:hidden; background:linear-gradient(115deg,#F4F1FF 0%,#EEF0FF 45%,#F6EAFB 100%); }
.hero .bars i{ position:absolute; bottom:0; left:var(--x); width:6%; height:var(--h); background:linear-gradient(180deg,rgba(114,50,223,0) 0%,rgba(114,50,223,.10) 60%,rgba(88,193,203,.12) 100%); }
.sl{ position:absolute; inset:0; opacity:0; visibility:hidden; transition:opacity .8s, visibility .8s; }
.sl.on{ opacity:1; visibility:visible; }
.sl .wrap{ height:100%; display:grid; grid-template-columns:1fr 1.05fr; gap:48px; align-items:center; }
.sl-t h1{ font-size:48px; line-height:1.25; font-weight:700; color:var(--ink); }
.sl-t h1 em{ font-style:normal; background:linear-gradient(90deg,#5B2BC9,#8E6BF0 60%,#3FA9B5); -webkit-background-clip:text; background-clip:text; color:transparent; }
.sl-t p{ font-size:18px; line-height:1.8; color:#4A4560; margin-top:20px; max-width:30em; }
.sl-t .cta{ display:flex; gap:16px; margin-top:36px; }
.sl-v{ position:relative; display:flex; justify-content:center; align-items:center; }
.pedestal{ position:absolute; left:8%; right:8%; bottom:-34px; height:60px; border-radius:50%; background:radial-gradient(closest-side,rgba(114,50,223,.28),rgba(114,50,223,0)); filter:blur(2px); }
.sl.on .sl-v > *:first-child{ animation:rise .9s ease-out both; }
@keyframes rise{ from{ transform:translateY(24px); opacity:0; } }
.hero .dots{ position:absolute; left:50%; bottom:22px; transform:translateX(-50%); display:flex; gap:8px; z-index:3; }
.hero .dots button{ width:28px; height:4px; border-radius:2px; border:0; background:rgba(27,22,48,.15); cursor:pointer; padding:0; }
.hero .dots button.on{ background:var(--v); width:44px; }
/* 产品界面 */
.ui{ width:100%; max-width:560px; border-radius:14px; background:#fff; box-shadow:0 40px 80px -36px rgba(33,16,88,.45), 0 0 0 1px rgba(27,22,48,.06); overflow:hidden; font-size:14px; position:relative; z-index:1; }
.ui-top{ display:flex; align-items:center; gap:8px; padding:9px 14px; border-bottom:1px solid var(--line); font-size:12px; color:var(--grey); }
.ui-top i{ width:8px; height:8px; border-radius:50%; background:#DCD7EC; } .ui-top span{ margin-left:8px; padding:2px 10px; border-radius:6px; background:#F6F4FB; }
.ui-body{ display:grid; grid-template-columns:104px 1fr; }
.ui-nav{ background:#F8F7FC; border-right:1px solid var(--line); padding:12px 8px; display:grid; gap:2px; align-content:start; font-size:12px; }
.ui-nav b{ padding:0 8px 8px; font-size:14px; } .ui-nav span{ padding:6px 8px; border-radius:6px; color:var(--grey); } .ui-nav span.on{ background:#EEE7FD; color:var(--v); font-weight:700; }
.ui-main{ padding:14px 16px; display:grid; gap:10px; }
.ui-h{ display:flex; justify-content:space-between; font-weight:700; } .ui-h small{ font-weight:400; color:var(--grey); font-size:12px; }
.ui-now{ display:flex; gap:8px; align-items:center; padding:8px 10px; border-radius:8px; background:#F6F4FB; font-size:12px; }
.ui-now::before{ content:""; width:7px; height:7px; border-radius:50%; background:var(--v); flex:none; animation:blink 1.6s infinite; }
@keyframes blink{ 50%{ opacity:.25; } }
.ui-now p{ flex:1; } .ui-now em{ font-style:normal; color:var(--v); white-space:nowrap; }
.ui-card{ border:1px solid var(--line); border-radius:10px; padding:12px; }
.ui-card small{ font-size:12px; color:var(--v); font-weight:700; }
.ui-card h4{ font-size:14px; margin:4px 0 8px; display:flex; justify-content:space-between; } .ui-card h4 b{ color:var(--v); }
.ui-ev{ display:grid; gap:5px; } .ui-ev span{ font-size:12px; padding:5px 8px; border-radius:6px; background:#F6F4FB; } .ui-ev span.risk{ background:#FBF0F3; }
.ui-ai{ font-size:12px; margin-top:8px; } .ui-ai b{ color:var(--v); }
.ui-act{ display:flex; gap:6px; margin-top:8px; } .ui-act span{ font-size:12px; padding:4px 12px; border-radius:6px; border:1px solid var(--line); } .ui-act span.go{ background:var(--v); color:#fff; border-color:var(--v); }
.chat .cbody{ padding:16px; display:grid; gap:12px; background:#FBFAFE; }
.chat .q{ justify-self:end; max-width:80%; padding:10px 14px; border-radius:12px 12px 2px 12px; background:var(--v); color:#fff; }
.chat .a{ display:flex; gap:8px; max-width:88%; } .chat .a img{ width:30px; height:30px; border-radius:50%; object-fit:cover; }
.chat .a p{ padding:10px 14px; border-radius:2px 12px 12px 12px; background:#fff; border:1px solid var(--line); line-height:1.7; }
.photo{ position:relative; margin:0; width:100%; max-width:520px; height:420px; border-radius:14px; overflow:hidden; box-shadow:0 40px 80px -36px rgba(33,16,88,.5); z-index:1; }
.photo img{ width:100%; height:100%; object-fit:cover; object-position:50% 30%; filter:grayscale(1) contrast(1.05); }
.photo::after{ content:""; position:absolute; inset:0; background:linear-gradient(0deg,rgba(33,16,88,.9) 0%,rgba(33,16,88,0) 55%); }
.photo figcaption{ position:absolute; left:24px; right:24px; bottom:22px; z-index:1; color:rgba(255,255,255,.85); font-size:14px; line-height:1.7; }
.photo figcaption b{ display:block; font-family:Georgia,serif; font-weight:400; font-size:32px; color:#fff; margin-bottom:6px; }

/* 智能助手 */
.ask{ background:linear-gradient(180deg,#EFEAFE 0%,#FFFFFF 100%); padding:56px 0 48px; text-align:center; }
.ask h2{ font-size:28px; } .ask > .wrap > p{ font-size:16px; color:var(--grey); margin-top:8px; }
.askbox{ max-width:1000px; margin:28px auto 0; display:flex; align-items:center; gap:12px; padding:8px 8px 8px 24px; border-radius:99px; background:#fff; box-shadow:0 16px 40px -20px rgba(91,43,201,.35), 0 0 0 1px rgba(91,43,201,.12); }
.askbox svg{ flex:none; } .askbox input{ flex:1; min-width:0; border:0; outline:0; font:inherit; font-size:16px; color:var(--ink); background:transparent; }
.askbox button{ display:flex; align-items:center; gap:8px; height:48px; padding:0 22px 0 6px; border:0; border-radius:99px; cursor:pointer; color:#fff; font:inherit; font-size:16px; background:linear-gradient(120deg,#5B53D9,#7232DF); }
.askbox button img{ width:38px; height:38px; border-radius:50%; object-fit:cover; border:2px solid rgba(255,255,255,.6); }
.chips{ display:flex; flex-wrap:wrap; justify-content:center; gap:12px; margin-top:20px; }
.chips button{ font:inherit; font-size:14px; color:#4A4560; background:#F3F1F8; border:0; border-radius:99px; padding:10px 20px; cursor:pointer; } .chips button:hover{ color:var(--v); background:#ECE6FB; }

/* 数字卡 */
.nums{ padding:16px 0 72px; }
.nums ul{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:24px; }
.nums li{ text-align:center; padding:32px 16px; border:1px solid var(--line); border-radius:12px; background:#fff; }
.nums b{ display:block; font-size:40px; line-height:1.2; color:var(--v); font-weight:700; }
.nums span{ display:block; font-size:14px; color:#4A4560; margin-top:10px; }

/* 产品卡：展开式 */
.pcs{ display:flex; gap:20px; height:500px; }
.pc{ position:relative; flex:1; border-radius:16px; overflow:hidden; color:#fff; cursor:pointer; transition:flex .5s cubic-bezier(.3,.7,.3,1); outline:0; }
.pc.on{ flex:2.3; cursor:default; }
.pc-bg{ position:absolute; inset:0; }
.pc-lite .pc-bg{ background:radial-gradient(80% 60% at 80% 20%,rgba(88,193,203,.5),transparent 70%), linear-gradient(160deg,#4F5BD5,#2B1C78); }
.pc-ent .pc-bg{ background:radial-gradient(70% 60% at 85% 15%,rgba(142,107,240,.65),transparent 70%), linear-gradient(160deg,#3A1C99,#1A0C4A); }
.pc-fde .pc-bg{ background:linear-gradient(0deg,rgba(20,10,60,.92) 0%,rgba(20,10,60,.35) 100%), url('assets/twin/factory-1200.webp') center/cover; }
.pc-xc .pc-bg{ background:repeating-linear-gradient(90deg,rgba(255,255,255,.05) 0 1px,transparent 1px 28px), repeating-linear-gradient(0deg,rgba(255,255,255,.05) 0 1px,transparent 1px 28px), linear-gradient(160deg,#2A2468,#120B33); }
.pc-ent .pc-bg::after{ content:""; position:absolute; right:-40px; bottom:-30px; width:62%; height:62%; border-radius:14px; background:#fff; opacity:.1; transform:rotate(-8deg); }
.pc-in{ position:relative; height:100%; padding:28px; display:flex; flex-direction:column; }
.pc .tag{ align-self:flex-start; font-size:14px; padding:4px 12px; border-radius:6px; background:rgba(255,255,255,.18); backdrop-filter:blur(6px); }
.pc h3{ font-size:32px; margin-top:16px; white-space:nowrap; }
.pc-more{ margin-top:auto; opacity:0; transform:translateY(12px); transition:opacity .4s, transform .4s; pointer-events:none; }
.pc.on .pc-more{ opacity:1; transform:none; pointer-events:auto; transition-delay:.25s; }
.pc ul{ list-style:none; display:grid; gap:10px; font-size:16px; } .pc li{ display:flex; gap:10px; align-items:center; white-space:nowrap; }
.pc .badge{ display:flex; gap:8px; align-items:center; font-size:14px; margin:28px 0 20px; color:#D9CCFF; }
.pc .cta{ display:flex; gap:12px; } .pc .cta a{ flex:1; max-width:200px; }
.pc:not(.on) h3{ font-size:28px; }

/* 深色理念带 */
.dark{ background:radial-gradient(60% 90% at 80% 0%,rgba(114,50,223,.35),transparent 70%), #120A36; color:#fff; padding:72px 0 0; overflow:hidden; }
.dark .st h2{ color:#fff; } .dark .st h2 em{ background:linear-gradient(90deg,#B9A3F5,#7FD3DB); -webkit-background-clip:text; background-clip:text; color:transparent; }
.qts{ position:relative; min-height:200px; max-width:900px; margin:0 auto; text-align:center; }
.qt{ position:absolute; inset:0; opacity:0; transition:opacity .8s; } .qt.on{ opacity:1; }
.qt .q{ font-size:28px; line-height:1.6; } .qt .s{ font-size:16px; color:rgba(255,255,255,.6); margin-top:20px; line-height:1.8; }
.qdots{ display:flex; justify-content:center; gap:8px; margin-top:8px; }
.qdots button{ width:24px; height:4px; border-radius:2px; border:0; background:rgba(255,255,255,.25); cursor:pointer; padding:0; } .qdots button.on{ background:#fff; width:36px; }
.lw{ border-top:1px solid rgba(255,255,255,.1); margin-top:48px; padding:32px 0 40px; text-align:center; }
.lw p{ font-size:22px; color:rgba(255,255,255,.65); }
.lw ul{ list-style:none; display:flex; justify-content:center; flex-wrap:wrap; gap:24px 56px; margin-top:28px; }
.lw li{ display:flex; align-items:center; gap:10px; font-size:16px; font-weight:700; color:rgba(255,255,255,.85); }
.lw img{ height:30px; width:auto; filter:brightness(0) invert(1); opacity:.85; } .lw img.wide{ height:26px; }

/* 六项基础能力：拼图 */
.mosaic{ display:grid; gap:16px; }
.mrow{ display:flex; gap:16px; height:240px; }
.ct{ position:relative; flex:1; border-radius:14px; overflow:hidden; color:#fff; cursor:pointer; background:linear-gradient(160deg,#3A2496,#160B45); transition:flex .5s cubic-bezier(.3,.7,.3,1); outline:0; }
.ct.on{ flex:2.4; cursor:default; }
.mrow:nth-child(2) .ct{ background:linear-gradient(160deg,#2C2A7A,#0F0B36); }
.ct-in{ position:relative; z-index:1; height:100%; padding:24px 26px; display:flex; flex-direction:column; justify-content:flex-end; background:linear-gradient(0deg,rgba(14,8,44,.85) 0%,rgba(14,8,44,0) 70%); }
.ct.on .ct-in{ justify-content:flex-start; background:linear-gradient(90deg,rgba(14,8,44,.9) 0%,rgba(14,8,44,.55) 55%,rgba(14,8,44,0) 100%); }
.ct em{ font-style:normal; font-size:14px; color:#B9A3F5; font-weight:700; }
.ct h3{ font-size:22px; margin-top:4px; } .ct .sub{ font-size:14px; color:rgba(255,255,255,.7); margin-top:2px; }
.ct-more{ display:none; margin-top:12px; max-width:420px; }
.ct.on .ct-more{ display:block; animation:fade .5s .15s both; } @keyframes fade{ from{ opacity:0; transform:translateY(8px); } }
.ct-more p{ font-size:14px; line-height:1.8; color:rgba(255,255,255,.88); }
.ct-more .cta{ display:flex; gap:12px; margin-top:18px; } .ct-more a{ height:38px; padding:0 18px; font-size:14px; }
.cv{ position:absolute; right:18px; top:18px; width:46%; max-width:300px; opacity:.55; transition:opacity .4s; }
.ct.on .cv{ opacity:1; }
.cv1{ border:1.5px dashed rgba(201,179,255,.7); border-radius:10px; padding:22px 10px 10px; display:grid; grid-template-columns:1fr 1fr; gap:6px; }
.cv1 span{ position:absolute; top:-10px; left:10px; font-size:12px; background:#2A1A78; padding:0 6px; color:#D9CCFF; }
.cv1 b{ font-size:12px; text-align:center; padding:10px 4px; border-radius:6px; background:rgba(255,255,255,.12); }
.cv2{ display:grid; grid-template-columns:repeat(20,1fr); gap:3px; }
.cv2 i{ aspect-ratio:1; border-radius:2px; background:rgba(255,255,255,.1); } .cv2 i.z{ background:#fff; } .cv2 i.c{ background:#8E6BF0; }
.cv3{ display:grid; grid-template-columns:1fr 1fr; gap:6px; } .cv3 span{ font-size:12px; padding:8px 10px; border-radius:6px; background:rgba(255,255,255,.12); display:flex; justify-content:space-between; }
.cv3 span::after{ content:"已连接"; font-size:12px; color:#7FD3DB; }
.cv4{ background:#fff; color:var(--ink); border-radius:10px; padding:12px; font-size:12px; display:grid; gap:6px; }
.cv4 small{ color:var(--v); font-weight:700; } .cv4 i{ height:8px; border-radius:4px; background:#EEEAF6; } .cv4 i:nth-of-type(2){ width:80%; } .cv4 i:nth-of-type(3){ width:60%; background:#FBE9EE; }
.cv4 em{ font-style:normal; justify-self:start; padding:3px 12px; border-radius:6px; background:var(--v); color:#fff; }
.cv5{ display:grid; gap:5px; } .cv5 span{ font-size:12px; padding:5px 10px; border-radius:6px; background:rgba(255,255,255,.12); animation:pp 6s infinite; } .cv5 span.bk{ background:rgba(180,54,90,.55); }
.cv5 span:nth-child(2){ animation-delay:.8s; } .cv5 span:nth-child(3){ animation-delay:1.6s; } .cv5 span:nth-child(4){ animation-delay:2.4s; } .cv5 span:nth-child(5){ animation-delay:3.2s; } .cv5 span:nth-child(6){ animation-delay:4s; }
@keyframes pp{ 0%,100%{ opacity:.45; } 10%,80%{ opacity:1; } }
.cv6{ height:120px; display:flex; align-items:flex-end; gap:10px; border-bottom:1px solid rgba(255,255,255,.3); } .cv6 i{ flex:1; height:var(--h); border-radius:4px 4px 0 0; background:linear-gradient(180deg,#B9A3F5,#5B2BC9); }

/* 组织底座 */
.base{ max-width:960px; margin:0 auto; display:grid; gap:10px; }
.lay{ display:grid; grid-template-columns:180px 1fr; align-items:center; gap:20px; padding:20px 28px; border-radius:12px; }
.lay b{ font-size:18px; } .lay small{ display:block; font-size:14px; color:var(--grey); }
.lay .chips2{ display:flex; flex-wrap:wrap; gap:10px; } .lay .chips2 span{ font-size:14px; padding:8px 16px; border-radius:6px; background:#fff; border:1px solid var(--line); }
.lay.t{ background:#fff; border:1px solid var(--line); }
.lay.m{ background:linear-gradient(120deg,#5B53D9,#7232DF); color:#fff; box-shadow:0 24px 48px -24px rgba(91,43,201,.7); } .lay.m small{ color:#E3D9FF; }
.lay.m .chips2 span{ background:rgba(255,255,255,.15); border-color:rgba(255,255,255,.25); color:#fff; font-weight:700; }
.lay.b{ background:#fff; border:1px dashed #CFCADF; }
.arrow{ text-align:center; font-size:14px; color:var(--grey); }
.gapq{ max-width:960px; margin:32px auto 0; display:grid; grid-template-columns:repeat(4,1fr); gap:16px; }
.gapq div{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:18px; font-size:14px; color:var(--grey); }
.gapq b{ display:block; font-size:16px; color:var(--ink); margin-bottom:6px; }

/* 场景卡 */
.scs{ display:grid; grid-template-columns:repeat(4,1fr); gap:20px; }
.sc{ border-radius:12px; overflow:hidden; background:#fff; box-shadow:0 12px 32px -20px rgba(33,16,88,.35); display:flex; flex-direction:column; transition:transform .2s, box-shadow .2s; }
.sc:hover{ transform:translateY(-4px); box-shadow:0 24px 48px -24px rgba(33,16,88,.45); }
.sv{ height:148px; background:linear-gradient(135deg,#E6E0FF 0%,#D9E4FF 55%,#F1E2FA 100%); display:flex; align-items:center; justify-content:center; gap:10px; color:var(--ink); }
.sv1 b{ font-family:Georgia,serif; font-weight:400; font-size:48px; color:#A39CC2; } .sv1 b.on{ color:var(--v); } .sv1 i{ font-style:normal; color:var(--v); font-size:22px; } .sv1 small{ align-self:flex-end; margin-bottom:34px; color:var(--grey); }
.sv2 span, .sv4 span{ font-size:12px; padding:6px 10px; border-radius:6px; background:#fff; box-shadow:0 6px 14px -8px rgba(33,16,88,.4); }
.sv2 span + span::before{ content:"→ "; color:var(--v); }
.sv3 b{ width:96px; height:96px; border-radius:50%; display:grid; place-items:center; font-family:Georgia,serif; font-weight:400; font-size:28px; color:var(--v); background:#fff; box-shadow:0 0 0 8px rgba(255,255,255,.5); }
.sv4 span::before{ content:"✓ "; color:var(--v); }
.sc-t{ padding:20px 22px 22px; display:flex; flex-direction:column; flex:1; }
.sc-t small{ font-size:12px; color:var(--v); font-weight:700; } .sc-t h3{ font-size:18px; margin:6px 0 8px; line-height:1.45; }
.sc-t p{ font-size:14px; color:var(--grey); flex:1; } .sc-t span{ display:inline-flex; align-items:center; gap:4px; margin-top:16px; font-size:14px; color:var(--v); }

/* 交付 */
.steps{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:20px; counter-reset:s; }
.steps li{ position:relative; background:#fff; border:1px solid var(--line); border-radius:12px; padding:28px 24px; }
.steps li:not(:last-child)::after{ content:""; position:absolute; right:-16px; top:44px; width:12px; height:12px; border-top:2px solid #CFC5F2; border-right:2px solid #CFC5F2; transform:rotate(45deg); }
.steps i{ font-style:normal; display:grid; place-items:center; width:40px; height:40px; border-radius:10px; background:#F0EBFD; color:var(--v); font-weight:700; }
.steps b{ display:block; font-size:22px; margin-top:16px; } .steps em{ font-style:normal; font-size:14px; color:var(--v); }
.steps p{ font-size:14px; color:var(--grey); margin-top:10px; line-height:1.75; }

/* 信创与开源 */
.xc{ display:grid; grid-template-columns:1.25fr 1fr; gap:24px; }
.xc > div{ border-radius:16px; padding:32px; background:#fff; border:1px solid var(--line); }
.xc h3{ font-size:22px; } .xc h3 + p{ font-size:14px; color:var(--grey); margin-top:6px; }
.xc ul{ list-style:none; margin-top:20px; display:grid; gap:6px; }
.xstack li{ display:grid; grid-template-columns:110px 1fr; gap:16px; padding:11px 16px; border-radius:8px; background:var(--bg2); font-size:14px; }
.xstack li span{ color:var(--grey); } .xstack li.ag{ background:linear-gradient(120deg,#5B53D9,#7232DF); color:#fff; } .xstack li.ag span{ color:#EDE6FF; }
.osl li{ display:flex; gap:10px; align-items:center; font-size:16px; padding:8px 0; } .osl li svg{ color:var(--v); flex:none; }
.xc .cta{ display:flex; gap:12px; margin-top:24px; }

/* 收尾带 */
.cta-band{ background:linear-gradient(115deg,#EEE9FF 0%,#E7EEFF 50%,#F5E9FB 100%); padding:72px 0; text-align:center; position:relative; overflow:hidden; }
.cta-band h2{ font-size:32px; } .cta-band p{ font-size:16px; color:#4A4560; margin-top:14px; }
.cta-band .cta{ display:flex; justify-content:center; gap:16px; margin-top:32px; }
.cta-band small{ display:block; margin-top:18px; font-size:14px; color:var(--grey); }

/* 页脚：多栏 */
.ft{ background:#16112E; color:rgba(255,255,255,.65); padding:56px 0 28px; font-size:14px; }
.ft .cols{ display:grid; grid-template-columns:1.4fr repeat(4,1fr); gap:32px; }
.ft .brand img{ height:56px; width:auto; }
.ft .brand p{ margin-top:18px; font-size:22px; color:#fff; font-weight:700; } .ft .brand small{ display:block; margin-top:4px; }
.ft h4{ color:#fff; font-size:16px; margin-bottom:14px; } .ft ul{ list-style:none; display:grid; gap:10px; } .ft a:hover{ color:#fff; }
.ft .legal{ display:flex; justify-content:space-between; border-top:1px solid rgba(255,255,255,.1); margin-top:40px; padding-top:20px; font-size:12px; }

@media (max-width:960px){
  .nav .links{ display:none; }
  .hero{ height:auto; } .sl{ position:relative; display:none; } .sl.on{ display:block; }
  .sl .wrap{ grid-template-columns:1fr; padding:48px 0 64px; gap:32px; } .sl-t h1{ font-size:40px; }
  .nums ul, .scs, .steps{ grid-template-columns:1fr 1fr; } .steps li::after{ display:none; }
  .pcs{ flex-direction:column; height:auto; } .pc, .pc.on{ flex:none; min-height:420px; } .pc .pc-more{ opacity:1; transform:none; pointer-events:auto; }
  .mrow{ flex-direction:column; height:auto; } .ct, .ct.on{ flex:none; min-height:260px; } .ct .ct-more{ display:block; }
  .ct-in, .ct.on .ct-in{ justify-content:flex-end; background:linear-gradient(0deg,rgba(14,8,44,.92) 0%,rgba(14,8,44,.3) 100%); } .cv{ opacity:.5; }
  .xc, .gapq{ grid-template-columns:1fr 1fr; } .xc{ grid-template-columns:1fr; }
  .ft .cols{ grid-template-columns:1fr 1fr; }
}
@media (max-width:600px){
  .sl-t h1{ font-size:32px; } .sl-t p{ font-size:16px; } .sl-t .cta{ flex-wrap:wrap; }
  .ui-body{ grid-template-columns:1fr; } .ui-nav{ display:none; } .photo{ height:320px; }
  .askbox{ padding-left:16px; } .askbox button span{ display:none; } .askbox button{ padding:0 5px; }
  .nums ul, .scs, .steps, .gapq{ grid-template-columns:1fr; } .nums ul{ grid-template-columns:1fr 1fr; gap:12px; } .nums b{ font-size:28px; } .nums li{ padding:20px 8px; }
  .st h2{ font-size:28px; } .qt .q{ font-size:22px; } .qts{ min-height:300px; }
  .pc h3, .pc:not(.on) h3{ font-size:28px; } .pc li{ white-space:normal; }
  .lay{ grid-template-columns:1fr; gap:10px; padding:18px; }
  .xstack li{ grid-template-columns:1fr; gap:2px; } .xc > div{ padding:22px; }
  .cv{ width:60%; } .ft .cols{ grid-template-columns:1fr; } .ft .legal{ flex-direction:column; gap:6px; }
  .cta-band .cta{ flex-direction:column; align-items:center; }
}

.pc .tag{ color:#fff; font-weight:400; }
.pc-art{ position:absolute; left:24px; right:24px; bottom:28px; transition:opacity .35s; }
.pc.on .pc-art{ opacity:0; pointer-events:none; }
.a-lite p{ margin-left:auto; width:max-content; max-width:100%; font-size:12px; padding:8px 12px; border-radius:10px 10px 2px 10px; background:rgba(255,255,255,.92); color:var(--v); }
.a-lite div{ display:flex; gap:6px; margin-top:10px; } .a-lite img{ width:28px; height:28px; border-radius:50%; object-fit:cover; flex:none; }
.a-lite span{ font-size:12px; line-height:1.6; padding:8px 12px; border-radius:2px 10px 10px 10px; background:rgba(255,255,255,.16); }
.a-fde{ display:grid; gap:6px; } .a-fde span{ font-size:13px; padding:8px 12px; border-radius:6px; background:rgba(255,255,255,.14); backdrop-filter:blur(6px); }
.a-fde span::before{ content:"0" counter(f) "　"; counter-increment:f; color:#C9B3FF; } .a-fde{ counter-reset:f; }
.a-xc{ display:grid; gap:4px; } .a-xc i{ font-style:normal; font-size:12px; text-align:center; padding:7px; border-radius:5px; background:rgba(255,255,255,.1); }
.a-xc i.on{ background:linear-gradient(120deg,#5B53D9,#7232DF); font-weight:700; }
.a-ent{ display:none; }
/* 能力拼图修正 */
.mrow{ height:280px; }
.ct.on .ct-in{ max-width:56%; }
.ct.on .cv{ top:50%; transform:translateY(-50%); right:28px; width:38%; max-width:330px; }
.ct:not(.on) .cv{ left:24px; right:24px; top:20px; width:auto; max-width:none; max-height:100px; overflow:hidden; }
.ct:not(.on) .cv3{ grid-template-columns:repeat(3,1fr); } .ct:not(.on) .cv3 span::after{ display:none; }
.ct:not(.on) .cv5{ display:flex; flex-wrap:wrap; } .ct:not(.on) .cv4 i{ display:none; }
.ct:not(.on) .cv6{ height:90px; } .ct:not(.on) .cv1{ padding-top:16px; }
/* 交付步骤 */
.fst{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:20px; }
.fst li{ position:relative; background:#fff; border:1px solid var(--line); border-radius:12px; padding:28px 24px; transition:border-color .2s, box-shadow .2s; }
.fst li:hover{ border-color:#CFC5F2; box-shadow:0 16px 36px -24px rgba(91,43,201,.5); }
.fst li:not(:last-child)::after{ content:""; position:absolute; right:-15px; top:46px; width:10px; height:10px; border-top:2px solid #CFC5F2; border-right:2px solid #CFC5F2; transform:rotate(45deg); }
.fst i{ font-style:normal; display:grid; place-items:center; width:40px; height:40px; border-radius:10px; background:#F0EBFD; color:var(--v); font-weight:700; }
.fst b{ display:block; font-size:22px; margin-top:16px; } .fst em{ font-style:normal; font-size:14px; color:var(--v); }
.fst p{ font-size:14px; color:var(--grey); margin-top:10px; line-height:1.75; }
/* 页脚 */
.kft{ background:#16112E; color:rgba(255,255,255,.65); padding:56px 0 28px; font-size:14px; }
.kft .cols{ display:grid; grid-template-columns:1.4fr repeat(4,1fr); gap:32px; }
.kft .brand{ display:block; } .kft .brand img{ height:44px; width:auto; display:block; }
.kft .brand p{ margin-top:20px; font-size:22px; color:#fff; font-weight:700; } .kft .brand small{ display:block; margin-top:4px; }
.kft h4{ color:#fff; font-size:16px; margin-bottom:14px; } .kft ul{ list-style:none; display:grid; gap:10px; } .kft a:hover{ color:#fff; }
.kft .legal{ display:flex; justify-content:space-between; border-top:1px solid rgba(255,255,255,.1); margin-top:40px; padding-top:20px; font-size:12px; }
.qts{ min-height:170px; } .lw{ margin-top:32px; }
@media (max-width:960px){ .fst{ grid-template-columns:1fr 1fr; } .fst li::after{ display:none; } .kft .cols{ grid-template-columns:1fr 1fr; }
  .mrow{ height:auto; } .ct, .ct.on{ min-height:300px; } .ct-in, .ct.on .ct-in{ padding-top:140px; }
  .ct.on .ct-in{ max-width:none; } .ct .cv, .ct.on .cv{ top:20px; transform:none; left:24px; right:24px; width:auto; max-width:none; max-height:100px; overflow:hidden; }
  .pc-art{ display:none; } }
@media (max-width:600px){ .fst{ grid-template-columns:1fr; } .kft .cols{ grid-template-columns:1fr; } .kft .legal{ flex-direction:column; gap:6px; } }
"""

JS = r"""
(function(){
  function rotate(items, dots, ms){ var i = 0, t;
    function go(k){ i = k; items.forEach(function(e,j){ e.classList.toggle('on', j===k); }); dots.forEach(function(d,j){ d.classList.toggle('on', j===k); }); }
    dots.forEach(function(d,j){ d.addEventListener('click', function(){ clearInterval(t); go(j); t = setInterval(function(){ go((i+1)%items.length); }, ms); }); });
    t = setInterval(function(){ go((i+1)%items.length); }, ms); }
  rotate(document.querySelectorAll('.sl'), document.querySelectorAll('.hero .dots button'), 7000);
  rotate(document.querySelectorAll('.qt'), document.querySelectorAll('.qdots button'), 6000);
  // 展开式卡片：悬停或点击展开
  function accordion(sel, group){ document.querySelectorAll(group).forEach(function(g){
    var cs = g.querySelectorAll(sel);
    cs.forEach(function(c){ function on(){ cs.forEach(function(x){ x.classList.toggle('on', x===c); }); }
      c.addEventListener('mouseenter', on); c.addEventListener('focus', on); c.addEventListener('click', on); }); }); }
  accordion('.pc', '.pcs'); accordion('.ct', '.mrow');
  document.querySelectorAll('.chips button').forEach(function(b){ b.addEventListener('click', function(){ var i = document.querySelector('.askbox input'); i.value = b.textContent; i.focus(); }); });
})();
"""

NAV = f"""<header class="nav"><div class="wrap">
  <a class="brand" href="./" aria-label="czon 首页"><img src="assets/badge.svg" alt="czon" width="40" height="40"></a>
  <nav class="links" aria-label="主导航"><a href="e1.html">产品</a><a href="c1.html">六项基础能力</a><a href="#scenarios">典型场景</a><a href="#delivery">交付服务</a><a href="#xinchuang">信创与开源</a></nav>
  <div class="right"><a class="tel" href="tel:4000293718">400 029 3718</a><a class="b1" href="book-fde/">预约演示</a>{KLANG}</div>
</div></header>"""

FOOT = f"""<footer class="kft"><div class="wrap">
  <div class="cols">
    <div class="brand"><img src="assets/lockup-wall-dark.svg" alt="czon AI Native 先行一步" width="240" height="56"><p>400 029 3718</p><small>工作日 9:00–18:00</small></div>
    <div><h4>产品</h4><ul><li><a href="#products">czon 企业版</a></li><li><a href="#products">czon 轻量版</a></li><li><a href="{GH}">GitHub 源码</a></li></ul></div>
    <div><h4>六项基础能力</h4><ul><li>数据主权</li><li>身份与权限</li><li>系统连接</li><li>决策支持</li><li>能力沉淀</li><li>组织洞察</li></ul></div>
    <div><h4>服务</h4><ul><li><a href="#delivery">交付服务</a></li><li><a href="scenarios/">典型场景</a></li><li><a href="book-fde/">预约演示</a></li></ul></div>
    <div><h4>信创与开源</h4><ul><li><a href="#xinchuang">信创适配</a></li><li><a href="open-source/">开源</a></li><li><a href="glossary/">术语</a></li></ul></div>
  </div>
  <div class="legal"><span>© 2026 知远驭盛 版权所有</span><span><a href="https://beian.miit.gov.cn/" rel="noopener">陕ICP备2026038840号</a>　czon.cn</span></div>
</div></footer>"""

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

<section class="hero"><div class="bars" aria-hidden="true">{bars}</div>{slides}<div class="dots">{dots}</div></section>

<section class="ask"><div class="wrap">
  <h2>有什么想交给 AI 的事？</h2><p>说一个具体的工作，看看在企业平台里怎样完成</p>
  <form class="askbox" action="book-fde/" method="get"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 2l2.2 6.3L20.5 10l-6.3 2.2L12 18.5l-2.2-6.3L3.5 10l6.3-1.7z" fill="#7232DF"/></svg>
    <input type="text" name="q" aria-label="想交给 AI 的事" placeholder="描述您的需求，例如：200 人的制造企业，希望付款审批附上合同与入库依据">
    <button type="submit"><img src="assets/avatar.png" alt="" width="38" height="38"><span>智能助手</span></button></form>
  <div class="chips"><button type="button">小团队适合哪个版本？</button><button type="button">AI 能按员工本人权限办事吗？</button><button type="button">能接入钉钉和现有 ERP 吗？</button><button type="button">支持信创环境部署吗？</button></div>
</div></section>

<section class="nums"><div class="wrap"><ul>
  <li><b>6 项</b><span>基础能力，试点中逐条验收</span></li><li><b>约 3 个月</b><span>从启动到首个场景上线</span></li>
  <li><b>1 周</b><span>完成就绪度评估</span></li><li><b>全栈信创</b><span>芯片、操作系统、数据库、大模型均可选国产</span></li></ul></div></section>

<section class="sec g" id="products"><div class="wrap">
  <div class="st"><h2>覆盖各种规模的组织，助力 AI Native 转型</h2><p>两个产品版本，加上驻场交付与信创方案</p></div>
  <div class="pcs">{pcards}</div>
</div></section>

<section class="dark"><div class="wrap">
  <div class="st"><h2>从个体使用 AI，走向 <em>AI Native 组织</em></h2></div>
  <div class="qts">{quotes}</div><div class="qdots">{qdots}</div>
  <div class="lw"><p>服务过的部分客户</p><ul>{logos}</ul></div>
</div></section>

<section class="sec" id="capabilities"><div class="wrap">
  <div class="st"><h2>AI Native 组织的六项基础能力</h2><p>每一项对应一个管理问题，都可在试点中逐条验收</p></div>
  <div class="mosaic"><div class="mrow">{row1}</div><div class="mrow">{row2}</div></div>
</div></section>

<section class="sec g" id="foundation"><div class="wrap">
  <div class="st"><h2>AI 放大个人的能力，组织的能力需要<em>整体架构</em></h2><p>知远驭盛负责组织底座，企业在上面放心地编排流程、开发应用</p></div>
  <div class="base">
    <div class="lay t"><div><b>业务与创新</b><small>企业自己做</small></div><div class="chips2"><span>业务流程</span><span>技能</span><span>网页应用</span><span>自动任务</span><span>知识库</span></div></div>
    <p class="arrow">↑　放心地编排与开发</p>
    <div class="lay m"><div><b>组织底座</b><small>知远驭盛负责</small></div><div class="chips2"><span>数据主权</span><span>身份与权限</span><span>系统连接</span><span>决策支持</span><span>能力沉淀</span><span>组织洞察</span></div></div>
    <p class="arrow">↓　以本人身份、标准方式接入</p>
    <div class="lay b"><div><b>现有系统</b><small>照常运转</small></div><div class="chips2"><span>钉钉</span><span>企业微信</span><span>飞书</span><span>ERP</span><span>CRM</span><span>OA</span><span>国产大模型</span></div></div>
  </div>
  <div class="gapq"><div><b>谁可以使用</b>个人做的报价工具，开放给哪些部门</div><div><b>以谁的权限</b>读取 ERP 价格时，用谁的账号</div><div><b>出错如何追溯</b>每一步操作能否还原</div><div><b>人走了谁维护</b>作者调岗以后，能力是否还在</div></div>
</div></section>

<section class="sec" id="scenarios"><div class="wrap">
  <div class="st"><h2>从一线到管理层的典型场景</h2><p>每个场景由技能、自动任务或网页应用组成，能做什么由企业自己的流程和数据决定</p></div>
  <div class="scs">{scn}</div>
  <div class="more"><a href="scenarios/">更多场景</a></div>
</div></section>

<section class="sec g" id="delivery"><div class="wrap">
  <div class="st"><h2>驻场工程团队，从一个场景做起</h2><p>驻场工程师（FDE）带着平台进驻现场，用企业自己的数据验证；技能与成果归企业所有</p></div>
  <ol class="fst">{steps}</ol>
  <div class="more"><a href="fde/">了解交付服务</a></div>
</div></section>

<section class="sec" id="xinchuang"><div class="wrap">
  <div class="st"><h2>信创与开源</h2><p>每一层都可以选国产，代码看得见、可审计</p></div>
  <div class="xc">
    <div><h3>信创：逐层可选国产</h3><p>平台与模型私有部署，支持离线安装；适配版本在评估阶段逐项验证</p><ul class="xstack">{stack}</ul></div>
    <div><h3>开源：代码看得见</h3><p>接触企业核心数据的软件，应当让企业看得见</p>
      <ul class="osl"><li>{TICK}czon 轻量版源码在 GitHub 公开</li><li>{TICK}czon 企业版随部署向企业开放源码</li><li>{TICK}技能、口径与连接器归企业所有</li><li>{TICK}可逐行审计，可迁移</li></ul>
      <div class="cta"><a class="b2" href="open-source/">了解信创与开源</a><a class="b2" href="{GH}">GitHub 源码</a></div></div>
  </div>
</div></section>

<section class="cta-band"><div class="wrap">
  <h2>开启 AI Native 组织之旅</h2><p>无论是 10 人的小团队还是成长型组织，都有适合的起点</p>
  <div class="cta"><a class="b1" href="book-fde/">预约演示</a><a class="b2" href="{GH}">免费下载轻量版</a></div>
  <small>预约后，驻场团队将与您联系，安排一次产品演示</small>
</div></section>
</main>
{FOOT}
<script src="assets/site.js" defer></script>
<script>{JS}</script>
</body>
</html>
"""
if __name__ == "__main__":
    OUT.write_text(PAGE)
    print(OUT, len(PAGE))
