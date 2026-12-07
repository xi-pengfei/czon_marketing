#!/usr/bin/env python3
"""czon.cn 官网生成器：中英双语、多页面、静态 HTML，为生成式引擎优化（GEO）准备。

$S/venv/bin/python -I scripts/build_web.py   → docs/web/（繁体版需要 opencc-python-reimplemented）（GitHub Pages 预览；上线时整个目录部署到 czon.cn 根目录）

GEO 相关：每页独立的标题与描述、canonical 与 hreflang、JSON-LD 结构化数据、面包屑；
正文全部是静态 HTML（不依赖脚本渲染）；首段即定义句；另生成 sitemap.xml、robots.txt、llms.txt、llms-full.txt。
"""
import html
import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "web"
OUT = ROOT / "docs" / "web"
SITE = "https://czon.cn"
UPDATED = "2026-12-07"
TEL, TEL_HREF = "400 029 3718", "tel:4000293718"
LEGAL = "知远驭盛"   # 版权署名；ICP 备案主体如与此不一致，上线前需按备案信息核对
ICP = "陕ICP备14003332号-1"
REPO = "https://github.com/xi-pengfei/czon_agent"

LANG = "zh"
LANGS = ("zh", "hant", "en")                      # 简体、繁体（由简体整页转换）、英文
PREFIX = {"zh": "", "hant": "zh-hant/", "en": "en/"}
HREFLANG = {"zh": "zh-CN", "hant": "zh-Hant", "en": "en"}
LANG_NAME = {"zh": "简体中文", "hant": "繁體中文", "en": "English"}   # 以占位符写入，繁体转换后再替换，保证各自字形
SLOGAN_ZH, SLOGAN_EN = "AI Native 先行一步", "AI Native, one step ahead"


def x(zh, en):
    return en if LANG == "en" else zh


def star(cx, cy, r, rot=0):
    import math
    pts = []
    for i in range(10):
        a = math.radians(-90 + rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.382
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return '<polygon points="' + " ".join(pts) + '"/>'


_FLAG_N = [0]


def flag(lang):
    """国旗小图标：简体中文用中国国旗，繁体中文用新加坡国旗，英文用英国国旗。"""
    _FLAG_N[0] += 1
    n = _FLAG_N[0]
    if lang == "zh":
        import math
        small = ""
        for sx, sy in ((10, 2), (12, 4), (12, 7), (10, 9)):
            rot = math.degrees(math.atan2(5 - sy, 5 - sx)) + 90
            small += star(sx, sy, 1, rot)
        body = f'<rect width="30" height="20" fill="#DE2910"/><g fill="#FFDE00">{star(5, 5, 3)}{small}</g>'
    elif lang == "hant":
        import math
        stars = "".join(star(9.6 + 1.7 * math.cos(math.radians(-90 + i * 72)), 5.2 + 1.7 * math.sin(math.radians(-90 + i * 72)), .62) for i in range(5))
        body = (f'<rect width="30" height="20" fill="#fff"/><rect width="30" height="10" fill="#EF3340"/>'
                f'<circle cx="6.4" cy="5.2" r="3.7" fill="#fff"/><circle cx="7.8" cy="5.2" r="3.5" fill="#EF3340"/><g fill="#fff">{stars}</g>')
    else:
        body = (f'<clipPath id="uk{n}"><path d="M15,10h15v10zv10h-15zh-15v-10zv-10h15z"/></clipPath><rect width="30" height="20" fill="#012169"/>'
                '<path d="M0,0L30,20M30,0L0,20" stroke="#fff" stroke-width="4"/>'
                f'<path d="M0,0L30,20M30,0L0,20" clip-path="url(#uk{n})" stroke="#C8102E" stroke-width="2.4"/>'
                '<path d="M15,0v20M0,10h30" stroke="#fff" stroke-width="6.5"/><path d="M15,0v20M0,10h30" stroke="#C8102E" stroke-width="4"/>')
    return f'<svg class="flag" viewBox="0 0 30 20" width="21" height="14" aria-hidden="true">{body}</svg>'


# ---------------------------------------------------------------- 页面清单
# key, 路径（中文；英文加 en/ 前缀）, 导航归属, 上级
PAGES = [
    ("home", "", None, None),
    ("product", "product/", "product", "home"),
    ("scenarios", "scenarios/", "scenarios", "home"),
    ("kitting", "scenarios/material-kitting/", "scenarios", "scenarios"),
    ("delivery", "scenarios/order-delivery/", "scenarios", "scenarios"),
    ("margin", "scenarios/margin-review/", "scenarios", "scenarios"),
    ("drawings", "scenarios/drawing-ai/", "scenarios", "scenarios"),
    ("fde", "fde/", "fde", "home"),
    ("opensource", "open-source/", "opensource", "home"),
    ("glossary", "glossary/", None, "home"),
    ("book", "book-fde/", None, "home"),
]
PATH = {k: p for k, p, _, _ in PAGES}


def url(key, lang=None):
    lang = lang or LANG
    return f"{SITE}/{PREFIX[lang]}{PATH[key]}"


def href(cur, key, lang=None):
    """当前页到目标页的相对链接（GitHub Pages 子路径与正式域名都可用）。"""
    lang = lang or LANG
    depth = PREFIX[LANG].count("/") + PATH[cur].count("/")
    return "../" * depth + PREFIX[lang] + PATH[key] or "./"


def asset(cur, name):
    depth = PREFIX[LANG].count("/") + PATH[cur].count("/")
    return "../" * depth + "assets/" + name


# ---------------------------------------------------------------- 共用组件
def product_card():
    return f"""<div class="pc" role="img" aria-label="{x('产品示意：计划主管询问下周工单缺料，智能体调用齐套检查技能读取 ERP 与 WMS，给出缺料结论并派发催货待办', 'Product illustration: a planning lead asks which work orders lack materials; the agent runs the kitting skill on ERP and WMS data, answers with sources and assigns follow-ups')}">
  <div class="pc-top"><i></i><i></i><i></i><span>{x('华东工厂 · 计划部', 'East China plant · Planning')}</span><em>{x('企业私有部署', 'Private deployment')}</em></div>
  <div class="pc-body">
    <div class="ask st"><b>{x('李主管', 'Planning lead')}</b>{x('下周要开的 48 张工单，哪些缺料？没在途的直接催采购。', 'Which of next week’s 48 work orders are short of materials? Chase purchasing for anything not in transit.')}</div>
    <div class="skill st"><span class="t">{x('技能 · 齐套检查', 'Skill · Material kitting')}</span><span class="s">{x('ERP 工单', 'ERP orders')}</span><span class="s">BOM</span><span class="s">{x('WMS 库存', 'WMS stock')}</span><span class="s">{x('采购在途', 'In transit')}</span></div>
    <div class="ans st"><p>{x('<b>12 张工单缺料</b>，卡在 3 个物料上；其中 2 个没有在途。', '<b>12 work orders are short</b>, blocked by 3 materials; 2 of them have nothing in transit.')}</p>
      <table><tr><td>{x('铝材 6061', 'Aluminium 6061')}</td><td>{x('缺 1.2 t', 'short 1.2 t')}</td><td>{x('在途 0.8 t', '0.8 t in transit')}</td></tr><tr><td>{x('M6 螺丝', 'M6 screws')}</td><td>{x('缺 2 万颗', 'short 20,000')}</td><td><span class="no">{x('无在途', 'none in transit')}</span></td></tr><tr><td>{x('包装箱 B3', 'Carton B3')}</td><td>{x('缺 600 个', 'short 600')}</td><td><span class="no">{x('无在途', 'none in transit')}</span></td></tr></table></div>
    <div class="acts st"><div class="act">✓ {x('催货待办', 'Expedite task')}<small>{x('已派发给采购专员', 'Sent to the buyer')}</small></div><div class="act wait">{x('请购单 × 2', '2 purchase requests')}<small>{x('等待确认后写入 ERP', 'Written to ERP after approval')}</small></div></div>
    <div class="ex st">{x('示例数据', 'Illustrative data')}</div>
  </div>
</div>"""


def logos(cur):
    items = [("avic.svg", x("中航庆安", "AVIC Qing'an"), ""), ("hollysys.svg", x("和利时", ""), "wide"),
             ("xjtu.png", x("西安交通大学", "Xi'an Jiaotong University"), "wide"),
             ("china-railway.svg", x("中国铁路西安局集团", "China Railway Xi'an Group"), ""),
             ("china-railway.svg", x("中国铁路乌鲁木齐局集团", "China Railway Urumqi Group"), "")]
    li = "".join(f'<li class="lg"><img class="{c}" src="{asset(cur, "clients/" + f)}" alt="{"" if n else "HollySys"}" loading="lazy">{n}</li>' for f, n, c in items)
    return f'<ul class="logos" aria-label="{x("服务过的部分客户", "Selected clients")}" style="list-style:none">{li}</ul>'


BOOK_ICON = '<svg class="ic" viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 3v4M16 3v4M3.5 10h17" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M9 15l2 2 4-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def cta_pair(cur, light=False):
    return (f'<div class="cta"><a class="btn book" href="{href(cur, "book")}">{BOOK_ICON}<span>{x("预约 FDE", "Book an FDE visit")}</span><i class="go">→</i></a>'
            f'<a class="btn {"line" if light else "ghost"}" href="{REPO}" rel="noopener">{x("在 GitHub 查看源码", "View source on GitHub")}</a></div>')


def close_band(cur):
    return f"""<section class="grad close"><div class="wrap">
  <h2>{x('数据从不说谎。<br>现在，它可以<em>开口</em>了。', 'Data never lies.<br>Now it can <em>speak</em>.')}</h2>
  <p>{x('从一个岗位、一个场景开始，用企业自己的数据验证。', 'Start with one role and one scenario, proven on your own data.')}</p>
  <div class="cta"><a class="btn book" href="{href(cur, 'book')}">{BOOK_ICON}<span>{x('预约 FDE', 'Book an FDE visit')}</span><i class="go">→</i></a><a class="btn ghost" href="{TEL_HREF}">{x('致电', 'Call')} {TEL}</a></div>
</div></section>"""


def phead(cur, h1, lead):
    crumbs = []
    k = PAGE_PARENT[cur]
    while k:
        crumbs.insert(0, f'<a href="{href(cur, k)}">{TITLES[k]}</a>')
        k = PAGE_PARENT[k]
    return f"""<header class="grad phead"><div class="wrap">
  <nav class="crumb" aria-label="{x('面包屑', 'Breadcrumb')}">{' / '.join(crumbs)} / <span aria-current="page">{TITLES[cur]}</span></nav>
  <h1>{h1}</h1><p class="lead">{lead}</p>
</div></header>"""


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><b>{a}</b>{b}</li>" for a, b in items) + "</ol>"


def facts(items, note=True):
    f = "".join(f'<div class="fact"><b>{a}</b><span>{b}</span></div>' for a, b in items)
    return f'<div class="facts">{f}</div>' + (f'<p class="note">{x("示例数据，来自一家典型离散制造企业的场景模拟。", "Illustrative figures from a simulated discrete-manufacturing scenario.")}</p>' if note else "")


def split_duty(agent, human):
    return f"""<div class="cols3" style="grid-template-columns:1fr 1fr">
  <div><i>{x('智能体负责', 'The agent handles')}</i><span>{agent}</span></div>
  <div><i>{x('人负责', 'People decide')}</i><span>{human}</span></div></div>"""


def related(cur, keys):
    c = "".join(f'<a class="card" href="{href(cur, k)}" style="--c:{col}"><em>{x("场景", "Scenario")}</em><b>{TITLES[k]}</b><p>{DESC[k]}</p><span class="more">{x("查看场景", "Read more")} →</span></a>'
                for k, col in zip(keys, ["#58C1CB", "#5B53D9", "#7232DF"]))
    return f'<section class="sec"><div class="wrap"><h2>{x("相关场景", "Related scenarios")}</h2><div class="cards">{c}</div></div></section>'


# ---------------------------------------------------------------- 各页正文
def p_home(cur):
    return f"""<header class="grad hero"><div class="wrap">
  <div>
    <div class="kicker">{x(SLOGAN_ZH, SLOGAN_EN)}</div>
    <h1>{x('让数据<em>开口</em>，<br>也让它去<em>做事</em>。', 'Let data <em>speak</em>,<br>and let it <em>act</em>.')}</h1>
    <p class="lead">{x('czon agent 是知远驭盛推出的开源企业级智能体，面向制造与流通企业。员工一句话交代任务，它读取 ERP、MES、WMS 等系统中的数据，给出带来源的结论，再把后续动作安排妥当。',
                       'czon agent is an open-source enterprise AI agent for manufacturers and distributors, built by Zhiyuan Yusheng. Staff describe a task in one sentence; the agent reads ERP, MES and WMS data, answers with traceable sources and arranges the follow-up actions.')}</p>
    {cta_pair(cur)}
  </div>
  {product_card()}
</div></header>

<section class="sec" style="padding:56px 0 64px"><div class="wrap">
  <p class="eyebrow" style="color:var(--grey);font-weight:400">{x('服务过的部分客户', 'Selected clients')}</p>{logos(cur)}
</div></section>

<section class="sec"><div class="wrap">
  <h2>{x('克制，<br>是企业级智能的最高形式。', 'Restraint is the highest form<br>of enterprise intelligence.')}</h2>
  <p class="sub">{x('进入生产系统的智能体，先要守规矩，再谈聪明。', 'An agent inside production systems must follow the rules before it can be clever.')}</p>
  <div class="cols4">
    <div><i>01</i><b>{x('技能在工作', 'Skills do the work')}</b><span>{x('每次调用了哪个技能、读了哪些系统，清晰可查。', 'Every run shows which skill was used and which systems were read.')}</span></div>
    <div><i>02</i><b>{x('结论带来源', 'Answers cite sources')}</b><span>{x('每个数字都能追到 ERP、WMS 的具体单据。', 'Every figure traces back to a specific ERP or WMS record.')}</span></div>
    <div><i>03</i><b>{x('动作有分寸', 'Actions know their limits')}</b><span>{x('内部待办直接派发；写入 ERP 的单据，等人确认。', 'Internal tasks go out directly; anything written to ERP waits for approval.')}</span></div>
    <div><i>04</i><b>{x('运行可审计', 'Every run is auditable')}</b><span>{x('执行步骤、数据源、角色权限与用量，全部留痕。', 'Steps, data sources, role permissions and usage are all logged.')}</span></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2>{x('答案，本来就在你的数据里。', 'The answers are already in your data.')}</h2>
  <p class="sub">{x('从一个岗位、一个场景开始。每个场景沉淀为一项技能，可以复制到更多部门。', 'Start with one role and one scenario. Each scenario becomes a reusable skill that spreads to other departments.')}</p>
  <div class="cards" style="grid-template-columns:repeat(4,1fr)">
    {''.join(f'<a class="card" href="{href(cur, k)}" style="--c:{c}"><em>{dept}</em><b>{TITLES[k]}</b><q>{q}</q><span class="more">{x("查看场景", "Read more")} →</span></a>' for k, c, dept, q in [
        ("kitting", "#58C1CB", x("计划部", "Planning"), x("下周要开的工单，哪些缺料？", "Which of next week’s work orders are short?")),
        ("delivery", "#4A89D1", x("销售部", "Sales"), x("追加 3,000 件，12 月 20 日前能交吗？", "Can we ship 3,000 more units by Dec 20?")),
        ("margin", "#5B53D9", x("总经办", "Management"), x("上个月哪些订单毛利低于 15%？", "Which orders fell below 15% margin last month?")),
        ("drawings", "#7232DF", x("技术部", "Engineering"), x("这批历史图纸，能变成可编辑的模型吗？", "Can these legacy drawings become editable models?"))])}
  </div>
  <p style="margin-top:28px"><a class="btn line sm" href="{href(cur, 'scenarios')}">{x('查看九个岗位场景', 'See all nine role scenarios')}</a></p>
</div></section>

<section class="sec"><div class="wrap split">
  <div>
    <h2>{x('开源产品，<br>加一支懂业务的驻场团队。', 'An open-source product,<br>plus an on-site team that knows the business.')}</h2>
    <p class="sub">{x('产品提供机制，驻场工程师（FDE）把企业的经验写成技能。驻场期间写下的技能、口径和知识卡，全部归企业所有。', 'The product provides the mechanisms; forward-deployed engineers (FDE) turn the company’s know-how into skills. Every skill, metric definition and knowledge card written on site belongs to the customer.')}</p>
    {steps([(x('诊断', 'Diagnose'), ''), (x('写技能', 'Write skills'), ''), (x('真实数据试点', 'Pilot on real data'), ''), (x('效果验证', 'Measure'), ''), (x('交接与培训', 'Hand over'), '')])}
    <p style="margin-top:30px"><a class="btn line sm" href="{href(cur, 'fde')}">{x('了解驻场交付', 'How FDE delivery works')}</a></p>
  </div>
  <div class="roles">
    <div class="role"><b>{x('业务顾问', 'Business consultant')}</b><span>{x('访谈岗位、梳理流程、定口径', 'Interviews roles, maps processes, fixes metric definitions')}</span><em>{x('懂行业', 'Industry')}</em></div>
    <div class="role"><b>{x('智能体工程师', 'Agent engineer')}</b><span>{x('编写技能、对接系统、设定边界', 'Writes skills, connects systems, sets boundaries')}</span><em>{x('懂产品', 'Product')}</em></div>
    <div class="role"><b>{x('数据工程师', 'Data engineer')}</b><span>{x('评估就绪度、清理主数据、建知识卡', 'Assesses readiness, cleans master data, builds knowledge cards')}</span><em>{x('懂数据', 'Data')}</em></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="cols3">
    <div><i>{x('开源内核', 'Open-source core')}</i><b>{x('代码公开，随时可以带走', 'Public code you can take with you')}</b><span>{x('内核与技能机制开源，可自行审计与部署。', 'The core and skill mechanism are open source, auditable and self-hostable.')}</span></div>
    <div><i>{x('驻场落地', 'On-site delivery')}</i><b>{x('懂业务的团队，在现场交付', 'A team that knows the business, on site')}</b><span>{x('从诊断到上线由同一组人负责。', 'The same team stays from diagnosis to go-live.')}</span></div>
    <div><i>{x('数据留在企业', 'Data stays with you')}</i><b>{x('私有部署，经验归企业所有', 'Private deployment, your know-how stays yours')}</b><span>{x('模型网关是唯一出口，可完全内网运行。', 'The model gateway is the only exit; it can run fully on the intranet.')}</span></div>
  </div>
</div></section>
{close_band(cur)}"""


def p_product(cur):
    conn = [(x("经营管理", "Business management"), x("主流 ERP（SAP、Oracle、用友、金蝶等）· 财务", "Mainstream ERP (SAP, Oracle, Yonyou, Kingdee…) · finance"), "rw"),
            (x("生产制造", "Manufacturing"), "MES · QMS · EAM", "ro"),
            (x("供应链", "Supply chain"), "WMS · SRM · TMS", "rw"),
            (x("客户与销售", "Customers & sales"), x("CRM · 电商平台 · 报价", "CRM · e-commerce · quoting"), "ck"),
            (x("协同办公", "Collaboration"), x("钉钉 · 企业微信 · OA 审批", "DingTalk · WeCom · OA approvals"), "rw"),
            (x("数据与文档", "Data & documents"), x("数据库 · 数据仓库 · 共享文件", "Databases · data warehouse · shared files"), "ro")]
    tag = {"rw": ("rw", x("读写", "Read & write")), "ro": ("", x("只读", "Read only")), "ck": ("ck", x("需确认", "Needs approval"))}
    rows = "".join(f'<tr><td>{a}</td><td>{b}</td><td><span class="tag {tag[t][0]}">{tag[t][1]}</span></td></tr>' for a, b, t in conn)
    zones = [(x("直接执行", "Run directly"), x("查库存、出报表、做分析；结论标明来源", "Check stock, build reports, analyse; answers cite sources"), x("无需确认 · 全程留痕", "No approval · fully logged")),
             (x("执行后通知", "Run, then notify"), x("派待办、发内部通知", "Assign tasks, send internal notices"), x("事后知会 · 可撤回", "Notified after · reversible")),
             (x("生成草稿，人工确认", "Draft for approval"), x("写回 ERP、回复客户", "Write back to ERP, reply to customers"), x("业务负责人确认后执行", "Runs after the owner approves")),
             (x("只提建议", "Advise only"), x("付款、改账、调价", "Payments, ledger changes, pricing"), x("由人决策并执行", "People decide and act"))]
    zr = "".join(f"<tr><td>{a}</td><td>{b}</td><td class='dim'>{c}</td></tr>" for a, b, c in zones)
    return phead(cur, x("czon agent：一句话交代任务的企业级智能体", "czon agent: an enterprise AI agent you brief in one sentence"),
                 x("czon agent 是开源的企业级智能体。员工像交代同事一样提出任务，智能体调用技能读取企业系统，给出带来源的结论，再把后续动作安排好；全部运行在企业自己的环境里。",
                   "czon agent is an open-source enterprise AI agent. Staff brief it like a colleague; it runs skills against company systems, answers with sources and arranges the follow-up, all inside the company’s own environment.")) + f"""
<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">{x('它怎么工作', 'How it works')}</p><h2>{x('查数、判断，再把事情安排好', 'Look up, judge, then get it done')}</h2>
  <div class="prose" style="margin-top:20px"><p>{x('一个任务从一句话开始。内核为任务选用合适的技能，技能按企业定义的口径读取 ERP、MES、WMS 中的数据，给出结论并注明依据。需要后续动作时，内部待办直接派发，写回业务系统或对外的动作先生成草稿，等负责人确认。', 'Each task starts as one sentence. The core picks the right skill; the skill reads ERP, MES and WMS data using the company’s own metric definitions, and answers with its evidence. Internal tasks are dispatched directly; anything written back to business systems or sent outside is drafted first and waits for the owner’s approval.')}</p></div></div>
  {product_card()}
</div></section>

<section class="sec"><div class="wrap">
  <h2>{x('一层管一件事，数据边界清楚可控', 'One layer, one job, with clear data boundaries')}</h2>
  <p class="sub">{x('从入口、内核、技能到企业系统，全部部署在企业自己的环境里。模型网关是唯一的出口。', 'Entry points, core, skills and connections all run in the company’s environment. The model gateway is the only exit.')}</p>
  <dl class="dl">
    <dt>{x('入口', 'Entry points')}</dt><dd>{x('网页工作台、手机、钉钉与企业微信、语音设备、大屏；共用一套账号和权限。', 'Web workspace, mobile, DingTalk and WeCom, voice devices and wall displays, sharing one set of accounts and permissions.')}</dd>
    <dt>{x('czon 内核', 'czon core')}</dt><dd>{x('会话、任务执行、技能调度、工具策略、用量额度；每次调用都在这里校验与留痕。', 'Sessions, task execution, skill scheduling, tool policy and usage quotas; every call is checked and logged here.')}</dd>
    <dt>{x('技能', 'Skills')}</dt><dd>{x('把岗位 SOP 写成可执行的规则：什么时候用、读哪些数据、按什么规则、交付什么、边界在哪。', 'Role SOPs written as executable rules: when to use, which data to read, which rules apply, what to deliver and where the limits are.')}</dd>
    <dt>{x('知识与口径', 'Knowledge & definitions')}</dt><dd>{x('指标卡、知识卡、术语表、历史异常；由企业定义，一处维护。', 'Metric cards, knowledge cards, glossaries and past exceptions, defined by the company and maintained in one place.')}</dd>
    <dt>{x('企业系统', 'Business systems')}</dt><dd>{x('ERP、MES、WMS、CRM、OA 与数据库；原系统不迁移、不推翻。', 'ERP, MES, WMS, CRM, OA and databases; nothing is migrated or replaced.')}</dd>
    <dt>{x('模型网关', 'Model gateway')}</dt><dd>{x('兼容 OpenAI 接口；可只接企业自有模型，数据不出内网；调用外部模型时限定字段并脱敏。', 'OpenAI-compatible; can use only in-house models so data never leaves the intranet; external calls are field-limited and masked.')}</dd>
  </dl>
</div></section>

<section class="sec"><div class="wrap">
  <h2>{x('数据在哪里，智能体就在哪里', 'The agent goes where the data is')}</h2>
  <p class="sub">{x('智能体通过连接技能在原有系统里读、在原有系统里写，结果回到原来的流程。每类系统有默认的访问方式。', 'Connection skills read from and write to existing systems, and results flow back into existing processes. Each system class has a default access mode.')}</p>
  <table class="data"><tr><th>{x('系统类别', 'System class')}</th><th>{x('典型系统', 'Typical systems')}</th><th>{x('默认访问', 'Default access')}</th></tr>{rows}</table>
  <p class="note">{x('接入方式：开放接口、数据库只读账号、文件目录、MCP 工具协议。具体对象、字段与读写动作，在就绪度评估中逐项确认。', 'Connection methods: open APIs, read-only database accounts, file folders and the MCP tool protocol. Objects, fields and write actions are confirmed one by one during the readiness assessment.')}</p>
</div></section>

<section class="sec"><div class="wrap">
  <h2>{x('该执行的自动完成，该决策的交给人', 'Automate what should run; leave decisions to people')}</h2>
  <p class="sub">{x('动作按影响范围和能否撤回分为四区；越靠近客户和资金，越要停下来等人确认。分级写进技能和权限配置，可审计、可调整。', 'Actions fall into four zones by reach and reversibility; the closer to customers and money, the more they wait for people. The zones live in skill and permission settings, auditable and adjustable.')}</p>
  <table class="data"><tr><th>{x('分区', 'Zone')}</th><th>{x('典型动作', 'Typical actions')}</th><th>{x('处理方式', 'Handling')}</th></tr>{zr}</table>
  <div class="cols4">
    <div><i>{x('角色', 'Roles')}</i><b>{x('能力共享，权限归人', 'Shared skills, personal permissions')}</b><span>{x('同一个问题，不同角色问，得到的数据范围不同。', 'The same question returns different data scopes for different roles.')}</span></div>
    <div><i>{x('额度', 'Quotas')}</i><b>{x('成本看得见', 'Visible cost')}</b><span>{x('按部门和个人设置月度用量上限。', 'Monthly usage caps per department and person.')}</span></div>
    <div><i>{x('隔离', 'Isolation')}</i><b>{x('会话按人隔离', 'Per-person sessions')}</b><span>{x('会话与生成的文件只有本人可见。', 'Sessions and generated files are private to their owner.')}</span></div>
    <div><i>{x('审计', 'Audit')}</i><b>{x('每次变更可追溯', 'Every change traceable')}</b><span>{x('账号、角色、模型的变更都有记录。', 'Account, role and model changes are all recorded.')}</span></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <h2>{x('看得见，才信得过', 'Trust comes from visibility')}</h2>
  <p class="sub">{x('代码开源、私有部署、模型自选，三者共同构成信任的基础。', 'Open code, private deployment and a choice of models form the basis of trust.')}</p>
  {facts([(x('1 个出口', '1 exit'), x('模型网关，可完全内网运行', 'The model gateway; can run fully on the intranet')), (x('3 种系统', '3 platforms'), x('Ubuntu、Windows、macOS 均可部署', 'Deploys on Ubuntu, Windows or macOS')), ('100%', x('技能调用留痕', 'of skill calls logged'))], note=False)}
</div></section>
{close_band(cur)}"""


def twin_roles():
    """九个岗位的数字孪生数据：区域位置（示意工厂平面，x/z）、一句话交代、调用、回答与后续动作。数据均为示例。"""
    R = [((18, -12), x("经营分析", "Business review"), x("财务部 · 王经理", "Finance · Manager Wang"), x("上个月哪些订单毛利低于 15%？", "Which orders fell below 15% margin last month?"),
          [x("技能 · 毛利复盘", "Skill · margin review"), x("ERP 销售订单", "ERP sales orders"), x("MES 工时", "MES labour hours"), x("采购价格", "Purchase prices")],
          x("312 张订单里 <b>27 张</b>毛利低于 15%，主要原因是铝材涨价和返工工时。", "<b>27 of 312</b> orders fell below 15%, mainly from aluminium price rises and rework hours."),
          (x("复盘报告 · 周一经营例会", "Review pack · Monday meeting"), x("27 张订单明细与原因归类", "27 orders with causes grouped"), x("已生成", "Ready"), "ok")),
         ((26, 11), x("订单交期", "Order delivery"), x("销售部 · 陈经理", "Sales · Manager Chen"), x("追加 3,000 件，12 月 20 日前能交吗？", "Can we ship 3,000 more units by Dec 20?"),
          [x("技能 · 交期评估", "Skill · delivery check"), x("ERP 订单", "ERP orders"), x("MES 产能", "MES capacity"), x("WMS 库存", "WMS stock")],
          x("能交，前提是 <b>12 月 14 日</b>前到齐 2 种物料，3 号线加 2 个夜班。", "Yes, if 2 materials arrive by <b>Dec 14</b> and line 3 adds two night shifts."),
          (x("交期答复草稿 · B 公司", "Draft reply · Customer B"), x("销售确认后发出", "Sent after sales confirms"), x("等确认", "Awaiting"), "wait")),
         ((-4, -15), x("生产计划", "Production planning"), x("计划部 · 李主管", "Planning · Supervisor Li"), x("急单插进来，明天排产怎么调？", "A rush order came in: how should tomorrow change?"),
          [x("技能 · 插单排程", "Skill · rush scheduling"), x("MES 排产", "MES schedule"), x("ERP 订单", "ERP orders"), x("模具台账", "Tooling register")],
          x("急单排在 2 号线早班；<b>4 张工单</b>顺延半天，交期都不受影响。", "Put the rush order on line 2’s early shift; <b>4 work orders</b> slip half a day, all still on time."),
          (x("排产调整方案", "Schedule change"), x("计划主管确认后下发 MES", "Pushed to MES after approval"), x("等确认", "Awaiting"), "wait")),
         ((-12, 8), x("物料齐套", "Material kitting"), x("计划部 · 李主管", "Planning · Supervisor Li"), x("下周要开的工单，哪些缺料？", "Which of next week’s work orders are short?"),
          [x("技能 · 齐套检查", "Skill · kitting check"), x("ERP BOM", "ERP BOM"), x("WMS 库存", "WMS stock"), x("采购在途", "In transit")],
          x("48 张工单里 <b>12 张缺料</b>，卡在 3 个料上；其中 2 个没有在途。", "<b>12 of 48</b> work orders are short, blocked by 3 materials; 2 have nothing in transit."),
          (x("钉钉待办 · 采购专员", "DingTalk task · buyer"), x("两项催货，12/5 前到", "Chase two items, due Dec 5"), x("已派发", "Sent"), "ok")),
         ((2, 1), x("生产执行", "Shop floor"), x("生产部 · 赵班长", "Production · Lead Zhao"), x("3 号线昨天达成率为什么掉到 82%？", "Why did line 3 drop to 82% yesterday?"),
          [x("技能 · 产线分析", "Skill · line analysis"), x("MES 报工", "MES reporting"), x("设备停机记录", "Downtime log")],
          x("主要损失是 <b>注塑机 M-07 停机 96 分钟</b>（换模超时），其次是 2 次来料待检。", "Mostly <b>96 minutes of downtime on M-07</b> (slow changeover), then two waits for incoming inspection."),
          (x("改善待办 · 设备组", "Improvement task · maintenance"), x("复核换模标准作业", "Review changeover standard"), x("已派发", "Sent"), "ok")),
         ((15, 10), x("质量管理", "Quality"), x("质量部 · 孙工", "Quality · Engineer Sun"), x("这批铝板厚度超差，能判退吗？", "This aluminium batch is out of tolerance: can we reject it?"),
          [x("技能 · 来料判定", "Skill · incoming check"), x("QMS 检验记录", "QMS records"), x("检验标准", "Inspection specs")],
          x("抽检 20 张，<b>6 张</b>超出协议公差 ±0.05 mm，按协议可以判退。", "<b>6 of 20</b> samples exceed the agreed ±0.05 mm, so the batch can be rejected."),
          (x("不合格品报告草稿", "Non-conformance draft"), x("质量经理签字后发供应商", "Sent once the QA manager signs"), x("等确认", "Awaiting"), "wait")),
         ((8, -12), x("设备管理", "Equipment"), x("设备部 · 周主任", "Maintenance · Head Zhou"), x("本周哪些设备漏了点检？", "Which machines missed inspection this week?"),
          [x("技能 · 点检核对", "Skill · inspection audit"), x("EAM 点检计划", "EAM plan"), x("点检记录", "Inspection log")],
          x("本周应检 64 台次，<b>5 台次</b>未完成，其中 CNC-03、CNC-05 是关键设备。", "<b>5 of 64</b> checks are missing, including key machines CNC-03 and CNC-05."),
          (x("钉钉待办 · 点检员", "DingTalk task · inspector"), x("今天下班前补检", "Complete before end of shift"), x("已派发", "Sent"), "ok")),
         ((-26, 12), x("采购供应", "Sourcing"), x("采购部 · 刘洋", "Purchasing · Liu Yang"), x("哪家供应商最近到货总是晚？", "Which supplier keeps delivering late?"),
          [x("技能 · 供应商评估", "Skill · supplier review"), x("SRM 到货记录", "SRM receipts"), x("ERP 采购订单", "ERP POs")],
          x("近 90 天准时率最低的是 <b>供应商 C（71%）</b>，平均晚 3.2 天，集中在包材。", "<b>Supplier C (71% on time)</b> is the worst over 90 days, 3.2 days late on average, mostly packaging."),
          (x("约谈材料", "Supplier review pack"), x("附 18 笔延迟明细", "With 18 late deliveries"), x("已生成", "Ready"), "ok")),
         ((-24, -8), x("仓储库存", "Inventory"), x("仓储部 · 吴主管", "Warehouse · Supervisor Wu"), x("哪些物料超过 180 天没动？", "Which materials haven’t moved in 180 days?"),
          [x("技能 · 呆滞分析", "Skill · slow-stock analysis"), x("WMS 库存", "WMS stock"), x("ERP 出入库", "ERP movements")],
          x("共 <b>136 项</b>呆滞物料，占库存金额 8.6%；41 项可在在制订单中替代使用。", "<b>136 items</b> are idle, 8.6% of stock value; 41 can substitute in open orders."),
          (x("呆滞处理清单", "Slow-stock list"), x("财务与计划会签", "Finance and planning sign-off"), x("等确认", "Awaiting"), "wait"))]
    return [{"pos": list(pos), "name": n, "who": w, "q": q, "calls": c, "a": a, "act": list(act)} for pos, n, w, q, c, a, act in R]


def twin(cur):
    roles = twin_roles()
    data = json.dumps({"avatar": asset(cur, "mark-light.svg"), "roles": roles}, ensure_ascii=False).replace("</", "<\\/")
    chips = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{r["name"]}</button>' for i, r in enumerate(roles))
    r0 = roles[0]
    calls0 = "".join(f'<span class="{"sk" if k == 0 else ""}">{c}</span>' for k, c in enumerate(r0["calls"]))
    return f"""<section class="twin-sec"><div class="wrap wide">
  <div class="twin">
    <div class="tw-main"><canvas aria-label="{x('示意工厂的三维数字孪生，标出九个岗位区域', '3D digital twin of an illustrative factory with nine role zones')}" role="img"></canvas><div class="tw-labels"></div>
      <div class="tw-hud"><b>{x('数字孪生 · 示意工厂', 'Digital twin · illustrative plant')}</b><span class="tw-role">{r0['name']}</span></div></div>
    <aside class="tw-side mock" aria-live="polite"><div class="top"><i></i><i></i><i></i><span class="ttl">czon agent</span><span class="sp"></span><span class="pill">{x('示例数据', 'Sample data')}</span></div>
      <div class="tw-chat chat"><div class="msg u in"><span class="who">{r0['who']}</span>{r0['q']}</div><div class="msg a in"><img src="{asset(cur, 'mark-light.svg')}" alt=""><div><div class="calls">{calls0}</div><p>{r0['a']}</p></div></div></div>
      <div class="input"><span>{x('一句话交代任务…', 'Brief it in one sentence…')}</span><span class="sp"></span><span class="send"></span></div></aside>
  </div>
  <div class="tw-chips" role="group" aria-label="{x('选择岗位', 'Choose a role')}">{chips}</div>
  <script type="application/json" id="twin-data">{data}</script>
</div></section>"""


def extra_js(cur):
    return f'<script type="module" src="{asset(cur, "twin.js")}"></script>' if cur == "scenarios" else ""


def p_scenarios(cur):
    nine = [(x("经营分析", "Business review"), x("上个月哪些订单毛利低于 15%？", "Which orders fell below 15% margin last month?"), "ERP · MES · " + x("采购价格", "purchase prices"), x("每周例会", "Weekly")),
            (x("订单交期", "Order delivery"), x("追加 3,000 件，12 月 20 日前能交吗？", "Can we ship 3,000 more units by Dec 20?"), "ERP · MES · WMS", x("每天", "Daily")),
            (x("生产计划", "Production planning"), x("急单插进来，明天排产怎么调？", "A rush order came in: how should tomorrow’s schedule change?"), "MES · ERP · " + x("模具台账", "tooling register"), x("每天", "Daily")),
            (x("物料齐套", "Material kitting"), x("下周要开的工单，哪些缺料？", "Which of next week’s work orders are short?"), "ERP · BOM · WMS", x("每天", "Daily")),
            (x("生产执行", "Shop floor"), x("3 号线昨天达成率为什么掉到 82%？", "Why did line 3 drop to 82% attainment yesterday?"), "MES · " + x("设备停机", "downtime"), x("每班次", "Per shift")),
            (x("质量管理", "Quality"), x("这批铝板厚度超差，能判退吗？", "This aluminium batch is out of tolerance: can we reject it?"), "QMS · " + x("检验标准", "inspection specs"), x("每批次", "Per batch")),
            (x("设备管理", "Equipment"), x("本周哪些设备漏了点检？", "Which machines missed inspection this week?"), "EAM · " + x("点检计划", "inspection plan"), x("每周", "Weekly")),
            (x("采购供应", "Sourcing"), x("哪家供应商最近到货总是晚？", "Which supplier keeps delivering late?"), "SRM · ERP", x("每周", "Weekly")),
            (x("仓储库存", "Inventory"), x("哪些物料超过 180 天没动？", "Which materials haven’t moved in 180 days?"), "WMS · ERP", x("每月", "Monthly"))]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td class='dim'>{c}</td><td class='dim'>{d}</td></tr>" for a, b, c, d in nine)
    cards = "".join(f'<a class="card" href="{href(cur, k)}" style="--c:{c}"><em>{x("场景详解", "Scenario")}</em><b>{TITLES[k]}</b><p>{DESC[k]}</p><span class="more">{x("查看场景", "Read more")} →</span></a>'
                    for k, c in [("kitting", "#58C1CB"), ("delivery", "#4A89D1"), ("margin", "#5B53D9"), ("drawings", "#7232DF")])
    return phead(cur, x("落地场景：九个岗位，各用一句话交代", "Scenarios: nine roles, each briefed in one sentence"),
                 x("以制造企业为例，员工一句话说清要什么，czon agent 从对应系统中查数、判断并执行。第一个场景，选业务价值高、数据已经就绪的那一个。",
                   "Taking a manufacturer as the example: staff say what they need in one sentence and czon agent looks up the data, judges and acts. The first scenario should be the one with high business value and data that is already ready.")) + twin(cur) + f"""
<section class="sec"><div class="wrap">
  <h2>{x('九个岗位场景', 'Nine role scenarios')}</h2>
  <table class="data"><tr><th>{x('岗位', 'Role')}</th><th>{x('一句话交代', 'The one-sentence brief')}</th><th>{x('数据来源', 'Data sources')}</th><th>{x('频次', 'Frequency')}</th></tr>{rows}</table>
  <p class="note">{x('频次为一家典型离散制造企业的评估示意；同一类场景在不同企业的数据就绪度差异很大。', 'Frequencies are illustrative for a typical discrete manufacturer; data readiness for the same scenario varies widely between companies.')}</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('场景详解', 'Scenario deep dives')}</h2>
  <div class="cards" style="grid-template-columns:repeat(4,1fr)">{cards}</div>
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2>{x('第一个场景，从哪里开始', 'Choosing the first scenario')}</h2></div>
  <div class="prose"><p>{x('驻场诊断时用两把尺子给场景排序：业务价值看频次、耗时和影响；数据就绪度看数据在不在系统里、口径定没定。两者都高的场景最适合先做。', 'During on-site diagnosis, scenarios are ranked on two scales: business value (frequency, time spent, impact) and data readiness (whether the data is in systems and whether definitions are agreed). Start where both are high.')}</p></div>
</div></section>
{close_band(cur)}"""


def scenario_page(cur, h1, lead, quote, steps_, agent, human, table, facts_, rel):
    return phead(cur, h1, lead) + f"""
<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">{x('一句话交代', 'The brief')}</p><h2>“{quote}”</h2></div>
  <div>{table}</div>
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('处理步骤', 'How the agent works it')}</h2>{steps(steps_)}
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('分工', 'Who does what')}</h2>{split_duty(agent, human)}
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('效果示例', 'Illustrative results')}</h2>{facts(facts_)}
</div></section>
{related(cur, rel)}
{close_band(cur)}"""


def mini_table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="data" style="margin-top:0">{h and "<tr>" + h + "</tr>"}{r}</table><p class="note">{x("示例数据", "Illustrative data")}</p>'


def p_kitting(cur):
    return scenario_page(cur, x("物料齐套检查：缺不缺料，不必等到开工那天", "Material kitting: know about shortages long before start day"),
        x("齐套检查是 czon agent 的计划类技能：每天早上自动核对下周工单的物料，缺口按影响工单数排序；没有在途的直接派催货待办，请购单等采购确认后写入 ERP。",
          "Material kitting is a czon agent planning skill. Every morning it checks materials for next week’s work orders, ranks shortages by the number of orders affected, assigns expedite tasks for anything not in transit, and drafts purchase requests that are written to ERP only after purchasing approves."),
        x("下周要开的工单，哪些缺料？没在途的直接催采购。", "Which of next week’s work orders are short? Chase purchasing for anything not in transit."),
        [(x("工单清单", "Work orders"), x("下周开工", "Next week")), (x("展开 BOM", "Explode BOM"), x("算需求", "Requirements")), (x("数据对齐", "Align data"), x("库存 · 在途 · 需求", "Stock · transit · demand")), (x("标缺料", "Flag shortages"), x("按影响排序", "Ranked by impact")), (x("派请购", "Dispatch"), x("钉钉待办", "DingTalk tasks"))],
        x("每天定时跑齐套；缺料按工单影响排序；派发催货待办；生成请购单草稿。", "Runs kitting on schedule; ranks shortages by impact; assigns expedite tasks; drafts purchase requests."),
        x("替代料能不能用；请购审批。", "Whether substitutes are acceptable; purchase approval."),
        mini_table([x("物料", "Material"), x("缺口", "Shortage"), x("在途", "In transit"), x("影响工单", "Orders hit")],
                   [[x("铝材 6061", "Aluminium 6061"), "1.2 t", "0.8 t", "7"], [x("M6 螺丝", "M6 screws"), x("2 万颗", "20,000"), x("无", "None"), "3"], [x("包装箱 B3", "Carton B3"), x("600 个", "600"), x("无", "None"), "2"]]),
        [("07:30", x("每天自动完成齐套核对", "Daily automatic kitting check")), (x("提前 5 天", "5 days earlier"), x("缺料比开工日提前发现", "Shortages found before start day")), ("10 h → 1 h", x("计划员每周排查耗时", "Weekly planner effort"))],
        ["delivery", "margin", "drawings"])


def p_delivery(cur):
    return scenario_page(cur, x("订单交期答复：产能、物料、工艺一次核对", "Order delivery promises: capacity, materials and routing checked at once"),
        x("交期答复是 czon agent 的销售类技能：客户追加订单时，智能体同时核对产能、物料和工艺三组数据，给出最早交期和卡点；给客户的回复草稿经销售确认后才发出。",
          "Delivery promising is a czon agent sales skill. When a customer adds an order, the agent checks capacity, materials and routing together, returns the earliest date and the bottleneck, and drafts a reply that is sent only after sales approves it."),
        x("客户追加 G7 壳体 3,000 件，12 月 20 日前能交吗？", "The customer wants 3,000 more G7 housings. Can we deliver by Dec 20?"),
        [(x("拉订单", "Pull order"), "ERP"), (x("展开 BOM", "Explode BOM"), x("算用料", "Material needs")), (x("数据对齐", "Align data"), x("产能 · 物料 · 工艺", "Capacity · material · routing")), (x("找卡点", "Find bottleneck"), x("取最晚的那个", "The latest constraint")), (x("给交期", "Promise date"), x("附卡点说明", "With explanation"))],
        x("算交期、找卡点；写回复草稿；派补料待办。", "Calculates the date and the bottleneck; drafts the reply; assigns material follow-ups."),
        x("对客户的最终承诺；插单的优先级。", "The final commitment to the customer; rush-order priority."),
        mini_table([x("数据", "Data"), x("结论", "Finding"), x("依据", "Source")],
                   [[x("产能", "Capacity"), x("2 号线 12/9–12/14 有空档", "Line 2 has slack Dec 9–14"), x("MES 排产", "MES schedule")], [x("物料", "Material"), x("铝材 6061 缺 1.2 t，到货需 5 天", "Aluminium 6061 short 1.2 t, 5 days lead time"), x("WMS · 近 3 次到货", "WMS · last 3 receipts")], [x("工艺", "Routing"), x("阳极氧化外协 2 天", "Outsourced anodising, 2 days"), x("ERP 工艺路线", "ERP routing")]]),
        [(x("15 分钟", "15 min"), x("客户追问后给出有依据的答复", "To a sourced answer after the customer asks")), (x("3 组", "3 sets"), x("产能、物料、工艺同时核对", "Capacity, material and routing checked together")), (x("0 次", "0"), x("未经销售确认发给客户", "Replies sent without sales approval"))],
        ["kitting", "margin", "drawings"])


def p_margin(cur):
    return scenario_page(cur, x("毛利复盘：拆到料、工、费才看得清", "Margin review: break it down to material, labour and overhead"),
        x("毛利复盘是 czon agent 的经营分析技能：按财务定义的口径拆解每张订单的料、工、费，与标准成本对照，找出偏差原因，经营会材料自动生成初稿；每项结论都可追溯到具体单据。",
          "Margin review is a czon agent business-analysis skill. It breaks each order into material, labour and overhead using finance’s own definitions, compares against standard cost, explains the variance and drafts the management-meeting pack; every finding traces back to source documents."),
        x("上个月哪些订单毛利低于 15%？原因是什么？", "Which orders fell below 15% margin last month, and why?"),
        [(x("拉收入", "Revenue"), "ERP"), (x("归集成本", "Collect cost"), x("料 · 工 · 费", "Material · labour · overhead")), (x("对标准", "Compare"), x("标准成本", "Standard cost")), (x("定原因", "Explain"), x("追到单据", "Down to documents")), (x("出复盘", "Report"), x("经营会材料", "Meeting pack"))],
        x("月度毛利与成本拆解；经营会材料初稿。", "Monthly margin and cost breakdown; first draft of the meeting pack."),
        x("定价与接单策略；成本责任认定。", "Pricing and order-acceptance strategy; cost accountability."),
        mini_table([x("项目", "Item"), x("结果", "Result")],
                   [[x("低毛利订单", "Low-margin orders"), x("9 单", "9")], [x("主要原因", "Main causes"), x("铝材单价涨 7%，返工工时偏高", "Aluminium price +7%, high rework hours")], [x("最低一单", "Lowest"), x("G7 壳体 6.8%", "G7 housing, 6.8%")], [x("口径", "Definition"), x("毛利率 =（不含税收入 − 实际成本）÷ 不含税收入", "Margin = (net revenue − actual cost) ÷ net revenue")]]),
        [(x("9 单", "9 orders"), x("低于目标毛利，逐单拆解", "Below target, broken down one by one")), (x("3 类", "3 causes"), x("料价、返工、外协", "Material price, rework, outsourcing")), (x("2 天 → 2 h", "2 days → 2 h"), x("经营会材料准备", "Meeting-pack preparation"))],
        ["kitting", "delivery", "drawings"])


def p_drawings(cur):
    return scenario_page(cur, x("图纸 AI 化：沉睡的图纸，也是企业的数据", "Drawing AI: legacy drawings are company data too"),
        x("制造企业积累了成千上万张图纸，尺寸、公差和工艺要求都锁在文件里。czon agent 批量读图、建模和校核，把图纸变成可编辑的模型和可查询的数据，经工艺员确认后进入 PLM 与 ERP。",
          "Manufacturers hold thousands of drawings with dimensions, tolerances and process requirements locked in files. czon agent reads, models and checks them in batches, turning drawings into editable models and queryable data that enter PLM and ERP after a process engineer approves."),
        x("这批历史图纸，能变成可编辑的模型吗？", "Can this batch of legacy drawings become editable models?"),
        [(x("读图", "Read"), x("视图、尺寸、公差、材料；PDF 与扫描件", "Views, dimensions, tolerances, material; PDFs and scans")), (x("建模", "Model"), x("生成可继续修改的特征树", "An editable feature tree")), (x("校核", "Check"), x("对照标准库与工艺能力", "Against standards and process capability")), (x("确认", "Approve"), x("工艺员逐项确认", "Process engineer review")), (x("入系统", "Load"), x("物料、BOM 与工艺路线写入 PLM 与 ERP", "Items, BOMs and routings into PLM and ERP"))],
        x("批量读图、建模、标出缺尺寸和加工不了的地方。", "Batch reading and modelling; flags missing dimensions and unmachinable features."),
        x("工艺判断与最终确认；入库前的审核。", "Process judgement and final approval before loading."),
        mini_table([x("零件", "Part"), x("特征", "Features"), x("状态", "Status")],
                   [[x("支架板 ZJ-0412", "Bracket ZJ-0412"), x("拉伸 · 孔 4×Φ6.6 · 槽 20×6 · R3", "Extrude · 4×Φ6.6 holes · 20×6 slot · R3"), x("待工艺员确认", "Awaiting approval")], [x("阶梯轴 HK-0750", "Stepped shaft HK-0750"), x("旋转 · 键槽 8×40 · M20", "Revolve · 8×40 keyway · M20"), x("缺 1 处公差", "1 tolerance missing")], [x("法兰盘 ZJ-0258", "Flange ZJ-0258"), x("Φ210 · 阵列 6×Φ20", "Φ210 · 6×Φ20 pattern"), x("已入 PLM", "In PLM")]]),
        [("6,000", x("张历史图纸批量结构化", "legacy drawings structured in batch")), (x("3 分钟", "3 min"), x("单张图纸读图到建模", "from drawing to model, per sheet")), (x("100%", "100%"), x("入库前经工艺员确认", "approved by an engineer before loading"))],
        ["kitting", "delivery", "margin"])


def p_fde(cur):
    inv = mini_table([x("角色", "Role"), x("投入", "Commitment")],
                     [[x("智能体工程师", "Agent engineer"), x("1 人 · 全程驻场", "1 person · on site throughout")], [x("业务顾问", "Business consultant"), x("0.5 人", "0.5 person")], [x("数据工程师", "Data engineer"), x("0.5 人", "0.5 person")], [x("企业业务骨干", "Customer key users"), x("每周约 4 小时", "About 4 hours a week")]])
    return phead(cur, x("驻场交付（FDE）：开源产品，加一支懂业务的驻场团队", "Forward-deployed engineering (FDE): open-source product plus an on-site team"),
                 x("FDE（Forward Deployed Engineering，驻场工程）是知远驭盛交付 czon agent 的方式：工程师进驻企业现场，打通业务、数据和规则，把企业的经验写成技能。",
                   "FDE (forward-deployed engineering) is how Zhiyuan Yusheng delivers czon agent: engineers work on the customer’s site, connect business, data and rules, and turn the company’s know-how into skills.")) + f"""
<section class="sec"><div class="wrap split">
  <div><h2>{x('一个驻场小组，三种能力', 'One on-site team, three capabilities')}</h2><p class="sub">{x('每个项目由同一组人从诊断跟到上线。', 'The same team follows each project from diagnosis to go-live.')}</p></div>
  <div class="roles">
    <div class="role"><b>{x('业务顾问', 'Business consultant')}</b><span>{x('访谈岗位、梳理流程、定口径', 'Interviews roles, maps processes, fixes metric definitions')}</span><em>{x('懂行业', 'Industry')}</em></div>
    <div class="role"><b>{x('智能体工程师', 'Agent engineer')}</b><span>{x('编写技能、对接系统、设定边界', 'Writes skills, connects systems, sets boundaries')}</span><em>{x('懂产品', 'Product')}</em></div>
    <div class="role"><b>{x('数据工程师', 'Data engineer')}</b><span>{x('评估就绪度、清理主数据、建知识卡', 'Assesses readiness, cleans master data, builds knowledge cards')}</span><em>{x('懂数据', 'Data')}</em></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('一个试点的五个阶段', 'Five stages of a pilot')}</h2>
  {steps([(x('诊断', 'Diagnose'), x('按业务价值与数据就绪度给场景排序', 'Rank scenarios by value and data readiness')), (x('写技能', 'Write skills'), x('与业务骨干一起把 SOP 写成技能卡', 'Turn SOPs into skill cards with key users')), (x('真实数据试点', 'Pilot on real data'), x('在企业环境中用真实数据运行', 'Run on real data in the customer environment')), (x('效果验证', 'Measure'), x('用业务测试集和人工改写率评估', 'Evaluate with business test sets and edit rate')), (x('交接与培训', 'Hand over'), x('企业自己维护和扩展技能', 'The customer maintains and extends the skills'))])}
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2>{x('一个试点的典型投入', 'Typical pilot commitment')}</h2>
  <div class="prose" style="margin-top:18px"><p>{x('驻场期间写下的技能、口径和知识卡，全部归企业所有；团队离场后，企业自己就能维护和扩展。业务系统重建、全公司主数据治理等基础工程，另行约定范围。', 'Every skill, definition and knowledge card written on site belongs to the customer, who can maintain and extend them after the team leaves. Foundational work such as rebuilding business systems or company-wide master-data governance is scoped separately.')}</p></div></div>
  <div>{inv}</div>
</div></section>
{close_band(cur)}"""


def p_opensource(cur):
    stance = [(x("内核公开", "Open core, in full"), x("智能体内核与技能机制在 GitHub 公开，企业拿到的代码可以逐行对照。", "The agent core and skill mechanism are public on GitHub; what a company runs can be checked line by line.")),
              (x("技能与连接器共建", "Skills and connectors, built together"), x("行业通用的技能卡、ERP 与 MES 连接器向社区开放，每家企业都从中受益。", "Industry-wide skill cards and ERP/MES connectors are shared, so every company benefits.")),
              (x("路线与版本公开", "Roadmap and releases in the open"), x("版本说明、问题处理和后续方向在仓库公开，升级前就知道变了什么。", "Release notes, issue handling and direction are public, so changes are known before an upgrade.")),
              (x("收费只在服务", "Paid for service, not for the licence"), x("费用来自驻场交付、技能开发与持续支持；代码本身不设许可壁垒。", "Revenue comes from on-site delivery, skill development and ongoing support; the code carries no licence barrier."))]
    gains = [(x("可审计", "Auditable"), x("每一行代码、每一次模型调用、每一个权限都能查。安全与合规检查有据可查，不必凭供应商口头承诺。", "Every line of code, every model call and every permission can be inspected, so security and compliance reviews rest on evidence.")),
             (x("数据自主", "Data stays yours"), x("私有部署在企业内网，模型网关是唯一出口；接入哪个模型、数据去哪里，由企业决定。", "Deployed privately on the intranet with the model gateway as the only exit; the company decides which model and where data goes.")),
             (x("不被锁定", "No lock-in"), x("代码、技能、口径都在企业手里。换实施方、换模型、换服务器，智能体跟着走。", "Code, skills and definitions stay with the company. Change integrator, model or servers and the agent moves with you.")),
             (x("信创适配", "Fits domestic IT stacks"), x("开源内核可以在国产芯片、操作系统和数据库上部署，模型网关接入国产大模型。", "The open core can be deployed on domestic chips, operating systems and databases, with domestic models through the gateway.")),
             (x("持续升级", "Keeps upgrading"), x("定制挂在扩展点上，内核跟随社区升级，每家的定制原样保留。", "Customisation sits on extension points, so the core upgrades with the community while each customer’s work stays intact.")),
             (x("成本看得清", "Costs you can see"), x("省下许可费与锁定成本，预算集中在真正产生价值的驻场交付与技能开发上。", "No licence fees or lock-in premium; budget goes to the on-site delivery and skill work that create value."))]
    layers = [(x("业务系统", "Business systems"), x("国产 ERP（用友、金蝶等）· MES · OA", "Domestic ERP (Yonyou, Kingdee …) · MES · OA"), x("开放接口 · 只读账号", "Open APIs · read-only accounts")),
              ("czon agent", x("开源内核 · 技能 · 权限与留痕 · 私有部署", "Open core · skills · permissions and audit trail · private deployment"), x("代码公开，可逐行审计", "Public code, auditable line by line")),
              (x("大模型", "Models"), x("DeepSeek · 通义千问 · 智谱 GLM 等", "DeepSeek · Qwen · Zhipu GLM, etc."), x("经模型网关接入", "Through the model gateway")),
              (x("推理服务", "Inference"), "vLLM Ascend · MindIE", x("OpenAI 兼容接口", "OpenAI-compatible API")),
              (x("数据库", "Databases"), x("达梦 · 人大金仓 · OceanBase · GaussDB", "DM · KingbaseES · OceanBase · GaussDB"), x("只读账号取数", "Read-only queries")),
              (x("操作系统", "Operating systems"), x("openEuler 系 · 银河麒麟 · 统信 UOS", "openEuler family · Kylin · UOS"), x("Linux 服务部署", "Linux service")),
              (x("芯片与算力", "Chips and compute"), x("鲲鹏 · 海光 · 飞腾（CPU）· 昇腾（AI 加速）", "Kunpeng · Hygon · Phytium (CPU) · Ascend (AI)"), x("本地推理，数据不出内网", "Local inference, data stays inside"))]
    rows = "".join(f"<tr{' class=hl' if a == 'czon agent' else ''}><td>{a}</td><td>{b}</td><td class='dim'>{c}</td></tr>" for a, b, c in layers)
    card = lambda items, tag: "".join(f'<div><i>{tag(i)}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(items, 1))
    return phead(cur, x("开源：代码公开，智能体留在企业手里", "Open source: public code, an agent that stays yours"),
                 x("czon agent 的内核与技能机制在 GitHub 公开。企业可以自行审计代码、在内网部署、接入自有或国产模型；知远驭盛的价值放在驻场交付与持续支持上。",
                   "czon agent’s core and skill mechanism are public on GitHub. Companies can audit the code, deploy on their intranet and connect their own or domestic models; Zhiyuan Yusheng earns its keep through on-site delivery and support.")) + f"""
<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">{x('开源态度', 'Our stance')}</p><h2>{x('接触企业核心数据的软件，应当让企业看得见。', 'Software that touches a company’s core data should be visible to that company.')}</h2></div>
  <div class="prose"><p>{x('企业智能体要读 ERP、MES 里的订单、成本和库存，还要替人发起待办、生成单据。这样的软件放进企业内网，代码就应当公开、可查、可带走。', 'An enterprise agent reads orders, costs and inventory in ERP and MES, and raises tasks and documents on people’s behalf. Software like that, inside the intranet, should be public, inspectable and portable.')}</p>
  <p>{x('开源也让行业少走重复的路：通用的技能卡和系统连接器沉淀在社区，每家企业的投入集中在自己独有的流程与口径上。', 'Open source also saves the industry from repeating itself: common skill cards and connectors live in the community, so each company invests in what is unique to it.')}</p></div>
</div>
<div class="wrap"><div class="cols4">{card(stance, lambda i: f'0{i}')}</div></div></section>
<section class="sec tint"><div class="wrap">
  <h2>{x('开源给企业带来的六项实际好处', 'Six practical gains for the enterprise')}</h2>
  <p class="sub">{x('开源省下的是许可费与被锁定的成本；驻场交付、技能开发与持续支持按项目收费。', 'Open source removes licence fees and the cost of lock-in; on-site delivery, skill development and support are priced per project.')}</p>
  <div class="cols3 gains">{card(gains, lambda i: f'0{i}')}</div>
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('信创：每一层都可以选国产，智能体这一层保持不变', 'Domestic IT stacks: swap any layer, the agent layer stays the same')}</h2>
  <p class="sub">{x('开源内核可以逐行审计；模型网关兼容 OpenAI 接口，国产芯片、操作系统、数据库和大模型都能按层接入。', 'The open core can be audited line by line; the gateway is OpenAI-compatible, so domestic chips, operating systems, databases and models plug in layer by layer.')}</p>
  <table class="data stack"><tr><th>{x('层级', 'Layer')}</th><th>{x('可选的国产组件', 'Domestic options')}</th><th>{x('接入方式', 'How it connects')}</th></tr>{rows}</table>
  <p class="note">{x('适配路径示意。具体版本的适配在就绪度评估中逐项验证；产品互认证按项目需要办理。', 'Illustrative adaptation path. Specific versions are verified during the readiness assessment; certifications are handled per project.')}</p>
  <div class="cols4">
    <div><i>{x('场景', 'Scenario')}</i><b>{x('党政与央国企内网', 'Government and SOE intranets')}</b><span>{x('全栈私有部署，模型网关只接本地模型，数据不出内网。', 'Fully private stack; the gateway only reaches local models and data stays inside.')}</span></div>
    <div><i>{x('场景', 'Scenario')}</i><b>{x('国产模型 + 国产算力', 'Domestic models on domestic compute')}</b><span>{x('DeepSeek、通义千问等在昇腾上推理，通过网关统一调度。', 'DeepSeek, Qwen and others run on Ascend, routed through one gateway.')}</span></div>
    <div><i>{x('场景', 'Scenario')}</i><b>{x('国产 ERP 替换期', 'During an ERP migration')}</b><span>{x('新旧系统并行时，智能体跨两套系统取数、对账。', 'While old and new systems run side by side, the agent reads and reconciles across both.')}</span></div>
    <div><i>{x('场景', 'Scenario')}</i><b>{x('审计与等保检查', 'Audits and security reviews')}</b><span>{x('代码可审、调用留痕、权限可查，检查时有据可查。', 'Auditable code, logged calls and visible permissions give reviewers evidence.')}</span></div>
  </div>
  <div class="facts xc">
    <div class="fact"><b>35%</b><span>{x('2025 年上半年中国加速服务器市场中本土芯片品牌的份额（IDC）', 'Share of domestic chip brands in China’s accelerated server market, H1 2025 (IDC)')}</span></div>
    <div class="fact"><b>2200{x('万', 'm')}</b><span>{x('openEuler 系操作系统国内累计装机预计规模，2026 年底（openEuler Summit 2026 披露）', 'Expected cumulative installs of openEuler-family OS in China by end-2026 (openEuler Summit 2026)')}</span></div>
    <div class="fact"><b>800+</b><span>{x('央企“AI+”专项行动在 16 个重点行业形成的应用场景（国务院国资委）', 'Application scenarios built by central SOEs’ “AI+” programme across 16 key industries (SASAC)')}</span></div>
  </div>
  <p class="note">{x('来源：IDC 新闻稿《AI 服务器同比增长超一倍，市场环境深化本土化进程》（2025 年 10 月）；openEuler Summit 2026 公开披露；中国政府网《“十四五”时期中央企业“AI+”专项行动效果初显》（2025 年 9 月）。', 'Sources: IDC China press release on AI servers (Oct 2025); openEuler Summit 2026; gov.cn report on central SOEs’ “AI+” programme (Sep 2025).')}</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('定制再多，内核也能持续升级', 'Customise freely, keep upgrading the core')}</h2>
  <p class="sub">{x('企业的技能、系统连接、口径和模型都挂在内核之外的扩展点上。内核跟随社区升级，每家的定制原样保留。', 'Skills, connections, definitions and models attach to extension points outside the core. The core upgrades with the community while each customer’s customisation stays intact.')}</p>
  <div class="cols4" style="grid-template-columns:repeat(5,1fr)">
    <div><i>01</i><b>{x('业务技能', 'Skills')}</b><span>{x('按部门授权', 'Granted by department')}</span></div>
    <div><i>02</i><b>{x('系统连接', 'Connections')}</b><span>ERP · MES …</span></div>
    <div><i>03</i><b>{x('口径与知识', 'Definitions')}</b><span>{x('企业自管', 'Owned by the company')}</span></div>
    <div><i>04</i><b>{x('模型', 'Models')}</b><span>{x('可私有部署', 'Can be private')}</span></div>
    <div><i>05</i><b>{x('入口', 'Entry points')}</b><span>{x('网页 · IM · 语音', 'Web · IM · voice')}</span></div>
  </div>
</div></section>
<section class="sec tint"><div class="wrap split">
  <div><h2>{x('仓库与参与方式', 'Repository and ways to take part')}</h2>
  <dl class="dl">
    <dt>{x('仓库', 'Repository')}</dt><dd><a href="{REPO}" rel="noopener" style="color:var(--violet);font-weight:700">github.com/xi-pengfei/czon_agent</a></dd>
    <dt>{x('技术栈', 'Stack')}</dt><dd>Python · FastAPI · React · TypeScript</dd>
    <dt>{x('部署', 'Deployment')}</dt><dd>{x('Ubuntu 服务；Windows / macOS 安装包', 'Ubuntu service; Windows and macOS installers')}</dd>
    <dt>{x('模型', 'Models')}</dt><dd>{x('兼容 OpenAI 接口；可接企业自有或国产模型', 'OpenAI-compatible; works with in-house or domestic models')}</dd>
    <dt>{x('接入', 'Entry points')}</dt><dd>{x('网页、钉钉、MCP 语音设备', 'Web, DingTalk, MCP voice devices')}</dd>
  </dl></div>
  <div class="roles">
    <div><b>{x('试用', 'Try')}</b> · {x('按 README 在本地或内网部署，接入自有模型。', 'Deploy locally or on the intranet following the README, with your own model.')}</div>
    <div><b>{x('共建技能', 'Share skills')}</b> · {x('把行业通用的技能卡提交到社区。', 'Contribute industry-wide skill cards to the community.')}</div>
    <div><b>{x('共建连接器', 'Build connectors')}</b> · {x('适配更多 ERP、MES、OA 系统。', 'Add support for more ERP, MES and OA systems.')}</div>
    <div><b>{x('反馈问题', 'Report issues')}</b> · {x('在仓库提交 Issue，版本说明公开。', 'Open an issue on the repository; release notes are public.')}</div>
    {cta_pair(cur, light=True)}
  </div>
</div></section>
{close_band(cur)}"""


def gloss_terms():
    return [
        (x("企业级智能体", "Enterprise AI agent"), x("在企业自己的环境中运行、按角色权限读取业务系统数据、能给出带来源的结论并执行受控动作的 AI 系统。czon agent 是知远驭盛推出的开源企业级智能体。", "An AI system that runs in the company’s own environment, reads business-system data under role permissions, answers with sources and takes controlled actions. czon agent is the open-source enterprise AI agent from Zhiyuan Yusheng.")),
        (x("技能（技能卡）", "Skill (skill card)"), x("把岗位 SOP 写成的可执行规则，包含触发条件、读取的数据、判断规则、交付物和边界。技能是文件，可读、可审、可迁移。", "An executable rule set written from a role’s SOP: trigger, data read, judgement rules, deliverable and limits. Skills are files: readable, reviewable and portable.")),
        (x("知识卡与指标卡", "Knowledge and metric cards"), x("企业定义的知识与计算口径，例如毛利率的计算方法、有效的制度版本；一处维护，所有技能共用。", "Company-defined knowledge and calculation definitions, such as how margin is computed or which policy version applies; maintained once and shared by all skills.")),
        (x("口径", "Metric definition"), x("同一个指标在企业内部统一的计算方法与数据来源。口径不统一，同一个问题会得到不同答案。", "The single agreed calculation and data source for a metric. Without it, the same question gets different answers.")),
        (x("模型网关", "Model gateway"), x("czon agent 访问大模型的唯一出口，兼容 OpenAI 接口；可只接企业自有模型，也可在限定字段并脱敏后调用外部模型。", "czon agent’s only path to language models, OpenAI-compatible; it can use only in-house models or call external models with field limits and masking.")),
        (x("驻场工程（FDE）", "Forward-deployed engineering (FDE)"), x("工程师进驻客户现场，与业务骨干一起诊断场景、编写技能、在真实数据上试点并交接的交付方式。", "A delivery model where engineers work on the customer’s site with key users to diagnose scenarios, write skills, pilot on real data and hand over.")),
        (x("数据就绪度", "Data readiness"), x("一个场景所需的数据是否已在系统中、是否完整、口径是否确定，是选择第一个场景的两把尺子之一。", "Whether the data a scenario needs is in systems, complete and consistently defined; one of the two scales for choosing the first scenario.")),
        (x("人工改写率", "Human edit rate"), x("智能体产出被人工修改的比例，用于衡量技能质量和迭代效果。", "The share of agent output that people edit; used to measure skill quality and improvement.")),
        (x("私有部署", "Private deployment"), x("把入口、内核、技能和连接全部部署在企业自己的服务器或内网环境中，业务数据和日志不出企业边界。", "Running entry points, core, skills and connections on the company’s own servers or intranet, so business data and logs stay inside.")),
    ]


def p_glossary(cur):
    dl = "".join(f'<dt id="t{i}">{a}</dt><dd>{b}</dd>' for i, (a, b) in enumerate(gloss_terms(), 1))
    return phead(cur, x("术语", "Glossary"), x("czon agent 与企业级智能体相关的常用术语及其定义。", "Common terms and definitions for czon agent and enterprise AI agents.")) + f"""
<section class="sec"><div class="wrap"><dl class="dl">{dl}</dl></div></section>
{close_band(cur)}"""


NEEDS = [("kitting", "物料齐套", "Material kitting"), ("delivery", "订单交期", "Order delivery"), ("margin", "经营分析 · 毛利", "Margin review"),
         ("planning", "生产计划", "Production planning"), ("sourcing", "采购供应", "Sourcing"), ("quality", "质量管理", "Quality"),
         ("equipment", "设备管理", "Equipment"), ("inventory", "仓储库存", "Inventory"), ("drawings", "图纸 AI 化", "Drawing AI"),
         ("deploy", "私有部署与开源", "Private deployment & open source"), ("other", "其他", "Other")]


def p_book(cur):
    chips = "".join(f'<label><input type="checkbox" name="need" value="{k}"><span>{x(zh, en)}</span></label>' for k, zh, en in NEEDS)
    return phead(cur, x("预约 FDE", "Book an FDE visit"),
                 x(f"留下企业名称、联系方式和关心的场景，FDE 团队会联系您安排现场诊断。着急的话，可以直接拨打 {TEL}。",
                   f"Leave your company name, contact details and the scenarios you care about, and the FDE team will arrange an on-site diagnosis. In a hurry? Call {TEL}.")) + f"""
<section class="sec"><div class="wrap form-wrap">
  <div>
    <form class="book" novalidate data-endpoint=""
      data-err-company="{x('请填写客户名称', 'Please enter your company name')}" data-err-contact="{x('请填写手机、座机或邮箱', 'Please enter a phone number or email')}" data-err-need="{x('请至少选择一项需求', 'Please choose at least one need')}">
      <div class="field"><label for="company">{x('客户名称', 'Company name')}</label><input type="text" id="company" name="company" autocomplete="organization" placeholder="{x('企业全称', 'Full company name')}"></div>
      <div class="field"><label for="contact">{x('联系方式', 'Contact')}<small>{x('手机、座机或邮箱', 'Phone or email')}</small></label><input type="text" id="contact" name="contact" autocomplete="tel" placeholder="{x('例如 138 0000 0000', 'e.g. +86 138 0000 0000')}"></div>
      <fieldset class="field"><legend>{x('需求', 'Needs')}<small>{x('可多选', 'Choose any')}</small></legend><div class="chips">{chips}</div></fieldset>
      <p class="err" role="alert"></p>
      <button class="btn solid" type="submit">{x('提交预约', 'Submit')}</button>
    </form>
    <div class="done" role="status">
      <p>{x('预约已提交。FDE 团队会尽快联系您；<br>不想等待的话，现在就可以打过来：', 'Thanks, your request is in. The FDE team will contact you soon;<br>if you’d rather not wait, call us now:')}</p>
      <b>{TEL}</b>
      <a class="btn white" href="{TEL_HREF}">{x('立即拨打', 'Call now')}</a>
    </div>
  </div>
  <div>
    <h2 style="font-size:28px">{x('一次现场诊断会做什么', 'What an on-site diagnosis covers')}</h2>
    {steps([(x('访谈岗位', 'Interview roles'), x('了解高频、耗时的工作', 'Find frequent, time-consuming work')), (x('看数据', 'Check data'), x('评估系统与口径的就绪度', 'Assess system and definition readiness')), (x('排场景', 'Rank scenarios'), x('按价值与就绪度排序', 'By value and readiness')), (x('定试点', 'Pick a pilot'), x('选出第一个场景', 'Choose the first scenario')), (x('出方案', 'Proposal'), x('投入、周期与验收标准', 'Effort, timeline, acceptance'))]).replace('class="steps"', 'class="steps" style="grid-template-columns:1fr"')}
    <p class="note" style="margin-top:24px">{x('电话', 'Phone')}：<a href="{TEL_HREF}" style="font-weight:700;color:var(--violet)">{TEL}</a></p>
  </div>
</div></section>"""


BODY = {"home": p_home, "product": p_product, "scenarios": p_scenarios, "kitting": p_kitting, "delivery": p_delivery, "margin": p_margin,
        "drawings": p_drawings, "fde": p_fde, "opensource": p_opensource, "glossary": p_glossary, "book": p_book}
PAGE_PARENT = {k: parent for k, _, _, parent in PAGES}


def meta():
    """标题与描述随语言变化，每次切换语言后重算。"""
    t = {"home": x("czon agent", "czon agent"), "product": x("产品", "Product"), "scenarios": x("场景", "Scenarios"),
         "kitting": x("物料齐套检查", "Material kitting"), "delivery": x("订单交期答复", "Delivery promising"), "margin": x("毛利复盘", "Margin review"),
         "drawings": x("图纸 AI 化", "Drawing AI"), "fde": x("驻场交付 FDE", "FDE delivery"), "opensource": x("开源", "Open source"),
         "glossary": x("术语", "Glossary"), "book": x("预约 FDE", "Book FDE")}
    t["home"] = x("首页", "Home")
    d = {"home": x("czon agent 是知远驭盛推出的开源企业级智能体，面向制造与流通企业：一句话交代任务，读取 ERP、MES、WMS 数据，给出带来源的结论并安排后续动作。",
                   "czon agent is an open-source enterprise AI agent for manufacturers: brief it in one sentence; it reads ERP, MES and WMS data, answers with sources and arranges follow-up actions."),
         "product": x("czon agent 的工作方式、架构、系统连接、权限与边界、私有部署与开源。", "How czon agent works: architecture, system connections, permissions and boundaries, private deployment and open source."),
         "scenarios": x("制造企业九个岗位的智能体场景，以及物料齐套、订单交期、毛利复盘、图纸 AI 化的详解。", "Agent scenarios across nine manufacturing roles, with deep dives on kitting, delivery promising, margin review and drawing AI."),
         "kitting": x("每天自动核对下周工单物料，缺口按影响排序，派发催货待办。", "Daily kitting checks for next week’s orders, shortages ranked by impact, expedite tasks assigned."),
         "delivery": x("同时核对产能、物料与工艺，给出最早交期和卡点。", "Capacity, materials and routing checked together for the earliest date and bottleneck."),
         "margin": x("按口径拆解料、工、费，找出低毛利订单的原因。", "Material, labour and overhead broken down to explain low-margin orders."),
         "drawings": x("批量读图、建模和校核，把历史图纸变成可编辑模型与数据。", "Batch reading, modelling and checking turn legacy drawings into editable models and data."),
         "fde": x("知远驭盛的驻场工程交付方式：三种角色、五个阶段、成果归企业所有。", "Zhiyuan Yusheng’s forward-deployed delivery: three roles, five stages, results owned by the customer."),
         "opensource": x("知远驭盛的开源态度，以及开源给企业带来的好处：可审计、数据自主、不被锁定、信创适配、持续升级；附 GitHub 仓库与参与方式。", "Zhiyuan Yusheng’s open-source stance and what it gives enterprises: auditability, data ownership, no lock-in, domestic-stack fit and continuous upgrades; plus the GitHub repository."),
         "glossary": x("企业级智能体、技能卡、口径、模型网关、FDE 等术语定义。", "Definitions of enterprise AI agent, skill card, metric definition, model gateway, FDE and more."),
         "book": x("预约 czon agent 驻场诊断（FDE），或直接致电 400 029 3718。", "Book an on-site czon agent diagnosis (FDE), or call 400 029 3718.")}
    return t, d


# ---------------------------------------------------------------- 外壳
def nav(cur):
    items = [("product", x("产品", "Product")), ("scenarios", x("场景", "Scenarios")), ("fde", "FDE"), ("opensource", x("开源", "Open source"))]
    sec = {k: n for k, _, n, _ in PAGES}[cur]
    links = "".join(f'<a href="{href(cur, k)}"{" aria-current=page" if sec == k else ""}>{n}</a>' for k, n in items)
    opts = "".join(f'<li><a href="{href(cur, cur, l)}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}"{" aria-current=true" if l == LANG else ""}>{flag(l)}@@N_{l}@@</a></li>' for l in LANGS)
    return f"""<a class="skip" href="#main">{x('跳到正文', 'Skip to content')}</a>
<header class="nav"><div class="wrap">
  <a class="brand" href="{href(cur, 'home')}" aria-label="czon agent {x('首页', 'home')}"><img src="{asset(cur, 'mark-anim.svg')}" alt="czon agent" width="40" height="40"></a>
  <nav class="links" aria-label="{x('主导航', 'Main')}">{links}</nav>
  <div class="right"><a class="tel" href="{TEL_HREF}">{TEL}</a>
  <details class="langsel"><summary aria-label="{x('切换语言', 'Language')}">{flag(LANG)}<span>@@N_{LANG}@@</span><svg class="caret" viewBox="0 0 12 8" width="10" height="7" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></summary><ul>{opts}</ul></details>
  <a class="btn book sm" href="{href(cur, 'book')}">{BOOK_ICON}<span>{x('预约 FDE', 'Book FDE')}</span></a></div>
</div></header>"""


def footer(cur):
    col = lambda h, ks: f'<div><h4>{h}</h4><ul>' + "".join(f'<li><a href="{href(cur, k)}">{TITLES[k]}</a></li>' for k in ks) + "</ul></div>"
    return f"""<footer class="foot"><div class="wrap">
  <div class="top">
    <div><a class="brand" href="{href(cur, 'home')}"><img src="{asset(cur, 'mark-anim.svg')}" alt="" width="38" height="38">czon agent</a>
      <p>{x('知远驭盛 · 企业级智能体', 'Zhiyuan Yusheng · Enterprise AI agents')}</p><p>{x(SLOGAN_ZH, SLOGAN_EN)}</p></div>
    {col(x('产品', 'Product'), ['product', 'opensource', 'glossary'])}
    {col(x('场景', 'Scenarios'), ['scenarios', 'kitting', 'delivery', 'margin', 'drawings'])}
    {col(x('交付', 'Delivery'), ['fde', 'book'])}
    <div class="tel"><h4>{x('联系电话', 'Phone')}</h4><a href="{TEL_HREF}"><b>{TEL}</b></a></div>
  </div>
  <div class="legal"><span>© 2026 {LEGAL} {x('版权所有', 'All rights reserved')}</span>
    <span><a href="https://beian.miit.gov.cn/" rel="noopener">{ICP}</a> · czon.cn</span></div>
</div></footer>"""


def jsonld(cur):
    org = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "知远驭盛", "alternateName": ["Zhiyuan Yusheng", "czon"], "slogan": SLOGAN_ZH,
           "url": f"{SITE}/", "logo": f"{SITE}/assets/mark.svg", "telephone": "+86-400-029-3718",
           "contactPoint": {"@type": "ContactPoint", "telephone": "+86-400-029-3718", "contactType": "sales", "areaServed": "CN", "availableLanguage": ["zh-CN", "zh-Hant", "en"]},
           "sameAs": [REPO]}
    site = {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "czon agent", "publisher": {"@id": f"{SITE}/#org"}, "inLanguage": ["zh-CN", "zh-Hant", "en"]}
    app = {"@type": "SoftwareApplication", "@id": f"{SITE}/#czon-agent", "name": "czon agent", "applicationCategory": "BusinessApplication",
           "operatingSystem": "Ubuntu, Windows, macOS", "description": DESC["home"], "url": url("product"), "publisher": {"@id": f"{SITE}/#org"},
           "isAccessibleForFree": True, "softwareHelp": url("glossary")}
    code = {"@type": "SoftwareSourceCode", "@id": f"{SITE}/#source", "name": "czon_agent", "codeRepository": REPO,
            "programmingLanguage": ["Python", "TypeScript"], "targetProduct": {"@id": f"{SITE}/#czon-agent"}}
    crumbs, k = [], cur
    while k:
        crumbs.insert(0, k)
        k = PAGE_PARENT[k]
    bc = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": TITLES[k], "item": url(k)} for i, k in enumerate(crumbs, 1)]}
    page = {"@type": "WebPage", "@id": url(cur) + "#page", "url": url(cur), "name": TITLES[cur], "description": DESC[cur],
            "inLanguage": HREFLANG[LANG], "isPartOf": {"@id": f"{SITE}/#site"}, "dateModified": UPDATED,
            "about": {"@id": f"{SITE}/#czon-agent"}, "breadcrumb": bc}
    graph = [org, site, page]
    if cur in ("home", "product"):
        graph += [app, code]
    if cur == "opensource":
        graph.append(code)
    if cur == "fde":
        graph.append({"@type": "Service", "name": TITLES["fde"], "serviceType": "Forward Deployed Engineering", "provider": {"@id": f"{SITE}/#org"},
                      "areaServed": "CN", "description": DESC["fde"], "url": url("fde")})
    if cur == "glossary":
        graph.append({"@type": "DefinedTermSet", "name": TITLES["glossary"], "url": url("glossary"),
                      "hasDefinedTerm": [{"@type": "DefinedTerm", "name": a, "description": b, "url": f"{url('glossary')}#t{i}"} for i, (a, b) in enumerate(gloss_terms(), 1)]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def render(cur):
    title = f"{TITLES[cur]} · czon agent · {x('知远驭盛', 'Zhiyuan Yusheng')}" if cur != "home" else x("czon agent · 知远驭盛企业级智能体 · 让数据开口，也让它去做事", "czon agent · Open-source enterprise AI agent by Zhiyuan Yusheng")
    lang = HREFLANG[LANG]
    alt = "".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(cur, l)}">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{url(cur, "zh")}">'
    body = BODY[cur](cur)
    upd = f'<div class="wrap"><p class="updated">{x("最后更新", "Last updated")}：<time datetime="{UPDATED}">{UPDATED}</time></p></div>' if cur not in ("home", "book") else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(DESC[cur])}">
<link rel="canonical" href="{url(cur)}">{alt}
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(DESC[cur])}"><meta property="og:url" content="{url(cur)}"><meta property="og:site_name" content="czon agent">
<link rel="icon" href="{asset(cur, 'mark.svg')}" type="image/svg+xml">
<link rel="stylesheet" href="{asset(cur, 'site.css')}">
<script type="application/ld+json">{jsonld(cur)}</script>
</head>
<body>
{nav(cur)}
<main id="main">
{body}
{upd}
</main>
{footer(cur)}
<script src="{asset(cur, 'site.js')}" defer></script>{extra_js(cur)}
</body>
</html>
"""


def text_of(h):
    h = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", "", h, flags=re.S)
    h = re.sub(r"<br\s*/?>", "\n", h)
    h = re.sub(r"</(p|h1|h2|h3|li|tr|dt|dd|div)>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    return "\n".join(l.strip() for l in re.sub(r"[ \t]+", " ", t).splitlines() if l.strip())


def main():
    global LANG, TITLES, DESC
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets" / "clients").mkdir(parents=True)
    for f in ("site.css", "site.js", "twin.js"):
        shutil.copy(SRC / "assets" / f, OUT / "assets" / f)
    shutil.copytree(SRC / "assets" / "vendor", OUT / "assets" / "vendor")   # three.js r170（MIT）
    shutil.copy(ROOT / "docs" / "deck" / "assets" / "mark-light.svg", OUT / "assets" / "mark-light.svg")
    shutil.copy(ROOT / "docs" / "deck" / "assets" / "mark.svg", OUT / "assets" / "mark.svg")
    # 动态标志：开启「减少动态效果」的访客直接看到完整的静态标志
    anim = (ROOT / "docs" / "deck" / "assets" / "mark-anim.svg").read_text(encoding="utf-8")
    anim = anim.replace("<style>", "<style>@media (prefers-reduced-motion:reduce){*{animation:none!important}}", 1)
    (OUT / "assets" / "mark-anim.svg").write_text(anim, encoding="utf-8")
    for f in ("avic.svg", "hollysys.svg", "xjtu.png", "china-railway.svg"):
        shutil.copy(ROOT / "docs" / "deck" / "assets" / "clients" / f, OUT / "assets" / "clients" / f)

    import opencc
    s2t = opencc.OpenCC("s2t")
    llms, full, sm = {l: [] for l in LANGS}, [], []
    for LANG in LANGS:
        TITLES, DESC = meta()
        for key, path, _, _ in PAGES:
            page = render(key)
            line = f"- [{TITLES[key]}]({url(key)}): {DESC[key]}"
            if LANG == "hant":
                page, line = s2t.convert(page), s2t.convert(line)
            for l, n in LANG_NAME.items():
                page = page.replace(f"@@N_{l}@@", n)
            dest = OUT / PREFIX[LANG] / path / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(page, encoding="utf-8")
            llms[LANG].append(line)
            main_html = re.search(r"<main id=\"main\">(.*)</main>", page, re.S).group(1)
            full.append(f"# {re.search(r'<title>(.*?)</title>', page).group(1)}\n{url(key)}\n\n{text_of(main_html)}\n")
            if LANG == "zh":
                alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{url(key, l)}"/>' for l in LANGS)
                sm += [f"<url><loc>{url(key, l)}</loc><lastmod>{UPDATED}</lastmod>{alts}</url>" for l in LANGS]

    (OUT / "llms.txt").write_text(f"""# czon agent · 知远驭盛

> czon agent 是知远驭盛推出的开源企业级智能体，面向制造与流通企业。员工一句话交代任务，它读取 ERP、MES、WMS 等系统中的数据，给出带来源的结论，再把后续动作安排妥当；私有部署，模型网关是唯一出口。交付方式为开源产品加驻场工程（FDE）。
> czon agent is an open-source enterprise AI agent for manufacturers and distributors by Zhiyuan Yusheng (知远驭盛). Code: {REPO}. Phone: +86 {TEL}.

## 中文页面
{chr(10).join(llms['zh'])}

## 繁體中文頁面
{chr(10).join(llms['hant'])}

## English pages
{chr(10).join(llms['en'])}

## Optional
- [全文 / Full text]({SITE}/llms-full.txt)
""", encoding="utf-8")
    (OUT / "llms-full.txt").write_text("\n\n".join(full), encoding="utf-8")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                     + "\n".join(sm) + "\n</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"""User-agent: *
Allow: /

# 生成式搜索与大模型爬虫：允许抓取，便于被准确引用
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Bytespider
Allow: /
User-agent: Baiduspider
Allow: /

Sitemap: {SITE}/sitemap.xml
""", encoding="utf-8")
    print(f"已生成 {OUT}：{len(PAGES) * len(LANGS)} 个页面 + llms.txt + llms-full.txt + sitemap.xml + robots.txt")


TITLES, DESC = meta()
if __name__ == "__main__":
    main()
