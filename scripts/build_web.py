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
LANG_NAME = {"zh": "简体中文", "hant": "繁體中文", "en": "English"}
LANG_SHORT = {"zh": "简", "hant": "繁", "en": "EN"}   # 以占位符写入，繁体转换后再替换，保证各自字形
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
    ("home", "", "home", None),
    ("product", "product/", "product", "home"),
    ("governance", "product/governance/", "product", "product"),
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
def logos(cur):
    items = [("avic.svg", x("中航庆安", "AVIC Qing'an"), ""), ("hollysys.svg", x("和利时", ""), "wide"),
             ("xjtu.png", x("西安交通大学", "Xi'an Jiaotong University"), "wide"),
             ("china-railway.svg", x("中国铁路西安局集团", "China Railway Xi'an Group"), ""),
             ("china-railway.svg", x("中国铁路乌鲁木齐局集团", "China Railway Urumqi Group"), "")]
    li = "".join(f'<li class="lg"><img class="{c}" src="{asset(cur, "clients/" + f)}" alt="{"" if n else "HollySys"}" loading="lazy">{n}</li>' for f, n, c in items)
    return f'<ul class="logos" aria-label="{x("服务过的部分客户", "Selected clients")}" style="list-style:none">{li}</ul>'


BOOK_ICON = '<svg class="ic" viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 3v4M16 3v4M3.5 10h17" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M9 15l2 2 4-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def cta_pair(cur, light=True):
    return (f'<div class="cta"><a class="btn book" href="{href(cur, "book")}">{BOOK_ICON}<span>{x("预约 FDE", "Book an FDE visit")}</span><i class="go">→</i></a>'
            f'<a class="btn line" href="{REPO}" rel="noopener">{x("在 GitHub 查看源码", "View source on GitHub")}</a></div>')


def close_band(cur):
    return f"""<section class="close"><div class="wrap">
  <h2>{x('数据从不说谎。<br>现在，它可以<em>开口</em>了。', 'Data never lies.<br>Now it can <em>speak</em>.')}</h2>
  <p>{x('从一个岗位、一件事开始，用企业自己的数据验证。', 'Start with one role and one task, proven on your own data.')}</p>
  <div class="cta"><a class="btn book" href="{href(cur, 'book')}">{BOOK_ICON}<span>{x('预约 FDE', 'Book an FDE visit')}</span><i class="go">→</i></a><a class="btn ghost" href="{TEL_HREF}">{x('致电', 'Call')} {TEL}</a></div>
</div></section>"""


def phead(cur, h1, lead):
    crumbs = []
    k = PAGE_PARENT[cur]
    while k:
        crumbs.insert(0, f'<a href="{href(cur, k)}">{TITLES[k]}</a>')
        k = PAGE_PARENT[k]
    return f"""<header class="phead"><div class="wrap">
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
    return f'<section class="sec"><div class="wrap"><h2>{x("更多场景", "More scenarios")}</h2>{scene_cards(cur, keys)}</div></section>'


# ---------------------------------------------------------------- 各页正文
FIGSIZE = json.loads((ROOT / "scripts" / "deck_stage_sizes.json").read_text())   # 各页画面区域的宽高比，用于加载前预留高度
DECK = (ROOT / "docs" / "deck" / "index.html").read_text(encoding="utf-8")


# 每张图的展示方式：loupe 放大镜、pan 悬停跟随放大、focus 先看局部再拉远（x%, y%, 倍数）；其余为点击看大图
FX = {"product-ui": ("loupe",), "value": ("pan",), "trend": ("pan",), "economics": ("pan",), "context": ("pan",), "metric": ("pan",),
      "harness": ("pan",), "github": ("pan",), "permission": ("pan",), "trust": ("pan",),
      "action": ("focus", 42, 22, 2.1), "fde": ("focus", 24, 22, 2.0), "iceberg": ("focus", 16, 50, 1.9), "open": ("focus", 50, 48, 1.7),
      "kitting": ("focus", 22, 30, 2.1), "delivery": ("focus", 22, 28, 2.1), "margin": ("focus", 22, 40, 2.1), "flow": ("focus", 55, 45, 1.8),
      "os": ("focus", 50, 40, 1.7), "boundary": ("focus", 30, 45, 1.8)}
LIVE = {"wall", "cad"}


# 每张图的看图效果：pan 悬停跟随放大、focus 先看局部再拉远（x%, y%, 倍数）；所有图都可点开放大
FX = {"product-ui": ("pan",), "value": ("pan",), "trend": ("pan",), "economics": ("pan",), "context": ("pan",), "metric": ("pan",),
      "harness": ("pan",), "github": ("pan",), "permission": ("pan",), "trust": ("pan",),
      "action": ("focus", 42, 22, 2.1), "fde": ("focus", 24, 22, 2.0), "iceberg": ("focus", 16, 50, 1.9), "open": ("focus", 50, 48, 1.7),
      "kitting": ("focus", 22, 30, 2.1), "delivery": ("focus", 22, 28, 2.1), "margin": ("focus", 22, 40, 2.1), "flow": ("focus", 55, 45, 1.8),
      "os": ("focus", 50, 40, 1.7), "boundary": ("focus", 30, 45, 1.8)}
LIVE = {"wall", "cad"}                                   # 动画循环播放
SRCSLIDE = {"product-ui": ("product", ".stage"), "open": ("open", ".house")}


def fig(cur, name, alt, cap=None, eager=False):
    """演示里的一页画面，以原生网页嵌入（影子 DOM 隔离样式），文字可选中、随屏幕清晰缩放。"""
    w, h = FIGSIZE.get(name, [2400, 1100])
    sid, target = SRCSLIDE.get(name, (name, ".stage"))
    note = " · Figure labels are in Chinese." if LANG == "en" else ""
    c = f"<figcaption>{cap}{note}</figcaption>" if cap or note else ""
    fx = FX.get(name, ("zoom",))
    data = f' data-fx="{fx[0]}"' + (f' style="--fx:{fx[1]}%;--fy:{fx[2]}%;--fz:{fx[3]}"' if fx[0] == "focus" else "")
    chip = {"pan": x("鼠标移入，跟随放大", "Hover to zoom"), "focus": x("点击放大", "Click to enlarge"), "zoom": x("点击放大", "Click to enlarge")}[fx[0]]
    if name in LIVE:
        chip = '<i></i>' + x("动态演示 · 点击放大", "Live · click to enlarge")
    return (f'<figure class="fig"{data}><div class="fig-in"><div class="dk" role="img" aria-label="{html.escape(alt)}" data-t="{target}"{" data-loop" if name in LIVE else ""} style="aspect-ratio:{w}/{h}">'
            f'<template shadowrootmode="open"><link rel="stylesheet" href="{asset(cur, "deck.css")}">{slide(cur, sid)}</template></div></div>'
            f'<span class="fx-chip">{chip}</span>{c}</figure>')


def story(cur, name, h2, lead, cap=None, eyebrow="", sid=""):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    plain = re.sub(r"<[^>]+>", "", h2)
    return f"""<section class="sec story"{f' id="{sid}"' if sid else ''}><div class="wrap">
  <div class="st-head"><div>{eb}<h2>{h2}</h2></div><p class="sub">{lead}</p></div>
  {fig(cur, name, x('示意图：', 'Figure: ') + plain, cap)}
</div></section>"""


def scene_cards(cur, keys):
    # 缩略图用网页原生的小对话框：一句提问 + 智能体的结论
    meta_ = {"kitting": (x("计划部", "Planning"), x("下周要开的工单，哪些缺料？", "Which of next week’s work orders are short?"), x("齐套检查", "Kitting check"), "12", x("张工单缺料，共 48 张", "of 48 work orders short"), [72, 46, 30]),
             "delivery": (x("销售部", "Sales"), x("追加 3,000 件，12 月 20 日前能交吗？", "Can we ship 3,000 more units by Dec 20?"), x("交期评估", "Delivery check"), "12/18", x("最早可交，需 2 种料按时到", "earliest date, if 2 materials arrive"), [88, 64, 40]),
             "margin": (x("经营管理", "Management"), x("上个月哪些订单毛利低于 15%？", "Which orders fell below 15% margin last month?"), x("毛利复盘", "Margin review"), "27", x("张订单毛利低于 15%", "orders below 15% margin"), [60, 82, 36]),
             "drawings": (x("技术部", "Engineering"), x("这批历史图纸，能变成可编辑的模型吗？", "Can these legacy drawings become editable models?"), x("图纸建模", "Drawing modelling"), "6,000", x("张历史图纸批量结构化", "legacy drawings structured"), [94, 70, 52])}
    av = asset(cur, "avatar.png")
    out = ""
    for k in keys:
        dept, q, skill, big, lab, bars = meta_[k]
        bs = "".join(f'<i style="--w:{b}%"></i>' for b in bars)
        out += (f'<a class="card" href="{href(cur, k)}"><div class="thumb mini"><span class="glass">{dept}</span>'
                f'<div class="mq">{q}</div><div class="ma"><img src="{av}" alt="" width="26" height="26"><div><span class="sk">{x("技能", "Skill")} · {skill}</span>'
                f'<p><b>{big}</b>{lab}</p><div class="bars">{bs}</div></div></div></div>'
                f'<div class="tx"><b>{TITLES[k]}</b><span class="more">{x("查看场景", "Read more")} →</span></div></a>')
    return f'<div class="cards" style="grid-template-columns:repeat({len(keys)},1fr)">{out}</div>'


def build_deck_css():
    """演示的样式表，改写成在影子 DOM 里使用：:root / html,body 换成 :host，资源路径指向 assets/dk/。"""
    css = re.search(r"<style[^>]*>(.*?)</style>", DECK, re.S).group(1)
    css = css.replace("html,body{", ":host{").replace(":root{", ":host{").replace("url(assets/", "url(dk/")
    css += """
:host{ display:block; position:relative; overflow:hidden; background:transparent; }
section{ position:absolute!important; left:0; top:0; width:1920px; height:1080px; display:flex; transform-origin:0 0; background:transparent!important; }
section > .dots, section > .brand, section > .pageno, section > .deco{ display:none!important; }
section > .epi, section > .ans{ visibility:hidden; }
section::before, section::after{ display:none!important; }
"""
    (OUT / "assets" / "deck.css").write_text(css, encoding="utf-8")
    (OUT / "assets" / "dk").mkdir(exist_ok=True)
    used = set(re.findall(r'src="assets/([^"]+)"', DECK)) | {"deco-line.svg", "deco-violet.svg"}
    for f in used:
        d = OUT / "assets" / "dk" / f
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / "docs" / "deck" / "assets" / f, d)


def slide(cur, sid):
    """从演示里取出一页的原始网页代码（标题与说明保留占位但隐藏，避免重复）。"""
    a = DECK.index(f'<section id="{sid}"'); b = DECK.index("</section>", a) + len("</section>")
    s = DECK[a:b]
    s = re.sub(r'<section id="([^"]+)"[^>]*>', r'<section id="\1">', s, count=1)
    s = re.sub(r'<div class="brand[^"]*">.*?</div>', "", s, count=1, flags=re.S)
    s = re.sub(r'<h2 class="epi">(.*?)</h2>', r'<div class="epi" aria-hidden="true">\1</div>', s, count=1, flags=re.S)
    s = s.replace('<p class="ans">', '<p class="ans" aria-hidden="true">', 1)
    return re.sub(r'src="assets/([^"]+)"', lambda m: f'src="{asset(cur, "dk/" + m.group(1))}"', s)


def p_home(cur):
    return f"""<header class="hero"><div class="wrap hero-top">
  <div>
    <div class="kicker">{x(SLOGAN_ZH, SLOGAN_EN)}</div>
    <h1>{x('让数据<em>开口</em>，<br>也让它去<em>做事</em>。', 'Let data <em>speak</em>,<br>and let it <em>act</em>.')}</h1>
  </div>
  <div>
    <p class="lead">{x('czon agent 是知远驭盛推出的开源企业级智能体，面向制造与流通企业。员工一句话交代任务，它读取 ERP、MES、WMS 等系统中的数据，给出带来源的结论，再把后续动作安排妥当。',
                       'czon agent is an open-source enterprise AI agent for manufacturers and distributors, built by Zhiyuan Yusheng. Staff describe a task in one sentence; the agent reads ERP, MES and WMS data, answers with traceable sources and arranges the follow-up actions.')}</p>
    {cta_pair(cur)}
  </div>
</div>
<div class="wrap">{fig(cur, 'product-ui', x('czon agent 工作台：计划主管询问下周工单缺料，智能体调用齐套检查技能，给出带来源的结论并派发待办', 'czon agent workspace: a planning lead asks about material shortages; the agent runs the kitting skill and answers with sources and follow-up tasks'), eager=True)}</div>
</header>

<section class="trust"><div class="wrap">
  <p>{x('服务过的部分客户', 'Selected clients')}</p>{logos(cur)}
</div></section>

{story(cur, 'value', x('个人效率普遍提升，<br>利润里的回报仍属少数', 'Personal productivity is up;<br>profit impact is still rare'),
       x('八成受访者说 AI 提高了自己的效率，看到任何利润贡献的企业只有 37%，从 AI 获得 5% 以上息税前利润的仅 6%。差距主要出现在把 AI 嵌入业务流程、推广到整个组织的阶段。',
         'Eight in ten respondents say AI makes them more productive, yet only 37% of companies see any profit contribution and just 6% get more than 5% of EBIT from AI. The gap opens when AI has to be embedded in business processes and scaled across the organisation.'),
       x('来源：McKinsey《The state of AI in 2026》，全球 1,719 位受访者。', 'Source: McKinsey, The state of AI in 2026 (1,719 respondents).'), x('时代之变', 'What is changing'))}

{story(cur, 'trend', x('智能体正在改写企业软件，<br>也会淘汰一批仓促上马的项目', 'Agents are rewriting enterprise software,<br>and will sink many rushed projects'),
       x('Gartner 预计到 2030 年，约两成企业应用 SaaS 支出会受到智能体冲击；同时，四成以上的智能体项目将在 2027 年底前被取消。能够持续推进的项目，通常在立项时就对成本、价值和风险做了安排。',
         'Gartner expects about a fifth of enterprise SaaS spend to be disrupted by agents by 2030, while more than 40% of agent projects will be cancelled by the end of 2027. Projects that last plan for cost, value and risk from day one.'),
       x('来源：Gartner 新闻稿与预测。', 'Source: Gartner press releases and forecasts.'))}

{story(cur, 'action', x('回答只是起点，<br>执行闭环才是价值', 'An answer is the start;<br>closing the loop is the value'),
       x('以物料齐套排查为例：同一件事，人工跨四个系统要半天；智能体几分钟完成核对和派发，人员只需处理需要判断的环节。',
         'Take a material-kitting check: by hand it means half a day across four systems; the agent checks and dispatches in minutes, leaving people only the decisions that need judgement.'),
       x('示例数据。', 'Illustrative data.'), x('解决之道', 'The approach'))}

<section class="sec"><div class="wrap">
  <div class="story"><div class="st-head"><div><p class="eyebrow">{x('落地场景', 'Scenarios')}</p><h2>{x('答案，本来就在你的数据里。', 'The answers are already in your data.')}</h2></div>
  <p class="sub">{x('计划、销售、经营、技术……员工每天要问、要做的事，都可以从一句话开始。下面是几件常见的事；能做什么，由企业自己的流程和数据决定。', 'Planning, sales, management, engineering: whatever staff need to ask or do can start with one sentence. Here are a few common ones; what is possible depends on your own processes and data.')}</p></div></div>
  {scene_cards(cur, ['kitting', 'delivery', 'margin', 'drawings'])}
  <div class="go-band"><div><b>{x('看智能体在工厂里怎么工作', 'See the agent at work in a plant')}</b><span>{x('车间实景 · 示例数据实时演示 · 场景远不止这些', 'Real plant photo · live sample data · and far more scenarios')}</span></div><a class="btn go" href="{href(cur, 'scenarios')}">{x('进入工厂演示', 'Enter the plant demo')}<i class="go">→</i></a></div>
</div></section>

{story(cur, 'wall', x('一句话交代一件事，<br>上百件事同时在跑', 'One sentence per task,<br>hundreds of tasks running at once'),
       x('每个任务按各自的技能、权限和口径运行，互不干扰；需要人确认的停在待办，其余自动完成并留痕。驻场团队从一个岗位做起，再把经验复制到整个工厂。',
         'Each task runs with its own skill, permissions and definitions; anything that needs approval waits as a task, the rest completes and is logged. The on-site team starts with one role, then spreads the know-how across the plant.'),
       x('示意：一家制造企业的一个工作日。', 'Illustration: one working day at a manufacturer.'))}

{story(cur, 'fde', x('开源产品，<br>加一支懂业务的驻场团队', 'An open-source product,<br>plus an on-site team that knows the business'),
       x('进入生产系统的环节，需要有人在现场打通业务、数据和规则。知远驭盛的驻场工程师（FDE）与 czon agent 一起交付：产品提供机制，团队把企业的经验写成技能，成果全部归企业所有。',
         'Getting into production systems takes people on site who connect business, data and rules. Zhiyuan Yusheng’s forward-deployed engineers deliver alongside czon agent: the product provides the mechanisms, the team turns your know-how into skills, and everything belongs to you.'),
       eyebrow=x('落地方式', 'How it lands'))}

{story(cur, 'open', x('内核开源，<br>价值留给数据、规则和责任', 'Open core;<br>the value lies in data, rules and accountability'),
       x('代码公开，企业随时可以带走。知远驭盛把力气花在代码之外更值钱的三件事上：数据自主、规则透明、实施负责。', 'The code is public and yours to take. Zhiyuan Yusheng invests in what matters beyond the code: data ownership, transparent rules and accountable delivery.'),
       eyebrow=x('开源', 'Open source'))}
{close_band(cur)}"""


def p_product(cur):
    return phead(cur, x("czon agent：一句话交代任务，智能体查数、判断并执行", "czon agent: brief it in one sentence; it looks up the data, judges and acts"),
                 x("czon agent 是知远驭盛推出的开源企业级智能体。员工像交代同事一样提出任务，智能体调用技能读取企业系统，给出带来源的结论，再把后续动作安排好；全部部署在企业自己的环境里。",
                   "czon agent is Zhiyuan Yusheng’s open-source enterprise AI agent. Staff hand over a task as they would to a colleague; the agent uses skills to read company systems, answers with sources and arranges the next steps, all inside the company’s own environment.")) + f"""
<section class="sec" style="padding-top:24px"><div class="wrap">{fig(cur, 'product-ui', x('czon agent 工作台：技能在工作、结论带来源、动作有分寸、运行可审计', 'czon agent workspace: skills at work, sourced answers, bounded actions, auditable runs'), x('示例数据。', 'Illustrative data.'), eager=True)}</div></section>
{story(cur, 'os', x('把智能体当作一台操作系统来设计', 'Designed like an operating system'),
       x('操作系统的内核很小，驱动、进程和应用都能替换和扩展。czon agent 用同样的结构组织智能体，能长期演进，也便于审计。', 'An OS keeps a small kernel while drivers, processes and apps can be swapped and extended. czon agent is organised the same way, so it can evolve for years and stay auditable.'), eyebrow=x('架构', 'Architecture'))}
{story(cur, 'arch', x('一层管一件事，数据边界清楚可控', 'One job per layer, clear data boundaries'),
       x('从入口、内核、技能到企业系统，全部部署在企业自己的环境里。模型网关是唯一的出口：只接企业自有模型时，数据不出内网；调用外部模型时，请求经网关发出，按约定限定字段并脱敏。', 'Entry points, core, skills and connections all run in the company’s environment. The model gateway is the only exit: with in-house models, data never leaves the intranet; with external models, requests go through the gateway with restricted, masked fields.'))}
{story(cur, 'connect', x('数据在哪里，智能体就在哪里', 'The agent goes where the data is'),
       x('数据不迁移，系统不推翻。智能体通过连接技能，在原有系统里读、在原有系统里写，结果回到原来的流程。', 'No data migration, no system replacement. Through connection skills the agent reads and writes in existing systems, and results flow back into existing processes.'))}
{story(cur, 'skills', x('经验一旦写下来，就成了组织的资产', 'Written-down experience becomes an organisational asset'),
       x('驻场工程师和业务骨干一起，把老师傅脑子里的判断写成技能卡：什么时候用、读哪些数据、按什么规则、交付什么、边界在哪。人员变动，能力留下。', 'On-site engineers and key users turn veterans’ judgement into skill cards: when to use them, what data to read, which rules apply, what to deliver and where the limits are. People move on; the capability stays.'), eyebrow=x('技能', 'Skills'))}
{story(cur, 'harness', x('同一个模型，换一层外壳，效果和成本都不一样', 'Same model, different harness, different results and cost'),
       x('斯坦福等机构的 Meta-Harness 研究固定底层模型，只优化模型之外的运行框架（检索、记忆和上下文组织）：准确率比此前最好的上下文工程方法高 7.7 分，所用上下文只有四分之一。', 'The Meta-Harness study (Stanford and others) kept the model fixed and optimised only the harness around it (retrieval, memory, context): accuracy rose 7.7 points over the best prior context engineering, using a quarter of the context.'),
       x('来源：Lee 等，《Meta-Harness: End-to-End Optimization of Model Harnesses》。', 'Source: Lee et al., Meta-Harness: End-to-End Optimization of Model Harnesses.'))}
{story(cur, 'extend', x('每家企业都不一样，定制再多，内核也能持续升级', 'Every company is different; the core keeps upgrading anyway'),
       x('企业的技能、系统连接、口径和模型都挂在内核之外的扩展点上。客户越多，共享的内核越成熟，每家的定制都原样保留。', 'Skills, connections, definitions and models attach to extension points outside the core. The more customers, the more mature the shared core, while each customer’s customisation stays intact.'))}
{story(cur, 'entry', x('智能体应该出现在员工工作的地方', 'The agent shows up where people work'),
       x('网页、手机、钉钉、语音设备和大屏共用一套账号和权限，员工在哪里工作，就在哪里交代任务。', 'Web, mobile, DingTalk, voice devices and wall displays share one set of accounts and permissions; staff brief the agent wherever they work.'))}
<section class="sec"><div class="wrap split">
  <div><h2>{x('可信与治理', 'Trust and governance')}</h2><p class="sub">{x('口径、权限、动作边界和审计，决定了智能体能不能进生产系统。', 'Definitions, permissions, action boundaries and audit decide whether an agent can enter production systems.')}</p></div>
  <div class="roles">
    <div><b>{x('口径', 'Definitions')}</b> · {x('同一个问题，始终算出同一个数', 'The same question always yields the same number')}</div>
    <div><b>{x('权限', 'Permissions')}</b> · {x('能力可以共享，权限必须归人', 'Capabilities are shared; permissions belong to people')}</div>
    <div><b>{x('边界', 'Boundaries')}</b> · {x('该执行的自动完成，该决策的交给人', 'Execute what can be automated, hand decisions to people')}</div>
    <p><a class="btn line sm" href="{href(cur, 'governance')}">{x('查看可信与治理', 'Read about trust and governance')} →</a></p>
  </div>
</div></section>
{close_band(cur)}"""


def p_governance(cur):
    return phead(cur, x("可信与治理：口径、权限、边界与审计", "Trust and governance: definitions, permissions, boundaries and audit"),
                 x("企业敢把生产系统交给智能体，前提是数据留在自己手里、每一步都查得到。czon agent 把口径写进技能、权限由内核校验、动作按风险分级、运行全程留痕。",
                   "Companies hand production systems to an agent only when data stays in their hands and every step can be traced. czon agent writes definitions into skills, checks permissions in the core, grades actions by risk and logs every run.")) + f"""
{story(cur, 'context', x('回答准不准，取决于口径和语义', 'Accuracy depends on definitions and semantics'),
       x('同一组企业数据库问题，让模型直接写查询，正确率 16%；补上业务语义后升到 54%。czon agent 将口径和业务对象写进技能，沿用同一思路。', 'On the same set of enterprise database questions, models writing queries directly scored 16%; adding business semantics raised it to 54%. czon agent writes definitions and business objects into skills along the same lines.'),
       x('来源：Sequeda 等，《A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model’s Accuracy for Question Answering on Enterprise SQL Databases》。', 'Source: Sequeda et al., knowledge-graph benchmark for enterprise SQL question answering.'), x('口径', 'Definitions'))}
{story(cur, 'metric', x('同一个问题，始终算出同一个数', 'The same question, always the same number'),
       x('模型临时编写查询时，同一个问题问两遍可能得出两个数。先在技能里定义口径，再按口径查询，结果才稳定、可追溯。', 'When a model writes ad-hoc queries, asking twice can give two answers. Define the metric in the skill first, then query by that definition, and results become stable and traceable.'), x('示例数据。', 'Illustrative data.'))}
{story(cur, 'permission', x('能力可以共享，权限必须归人', 'Capabilities are shared; permissions belong to people'),
       x('同一个问题，不同角色问，得到的数据范围不同。权限在每次执行前由内核校验，随人员角色生效，所有技能调用都须经过这一校验。', 'The same question returns different data scopes for different roles. The core checks permissions before every run, following each person’s role; every skill call goes through it.'), x('示例数据。', 'Illustrative data.'), x('权限', 'Permissions'))}
{story(cur, 'boundary', x('该执行的自动完成，该决策的交给人', 'Automate execution; hand decisions to people'),
       x('动作按两条线分级：影响范围有多大、做了能不能撤回。越靠近客户和资金，越要停下来等人确认。分级写进技能和权限配置，可审计、可调整。', 'Actions are graded on two axes: how far the impact reaches and whether it can be undone. The closer to customers and money, the more it waits for a person. The grading lives in skills and permissions, auditable and adjustable.'), x('示例数据。', 'Illustrative data.'), x('边界', 'Boundaries'))}
{story(cur, 'trust', x('看得见，才信得过', 'Visible, therefore trustworthy'),
       x('代码开源、私有部署、模型自选，三者共同构成信任的基础。每一次执行的步骤、数据源、角色权限与用量都有记录。', 'Open code, private deployment and a model of your choice form the basis of trust. Every run’s steps, data sources, role permissions and usage are recorded.'), x('示例数据。', 'Illustrative data.'), x('审计', 'Audit'))}
{close_band(cur)}"""


def twin_scenes():
    """实景孪生的场景：热点位置为照片上的百分比坐标（x, y），zoom 为镜头推近倍数；pos 为空表示全景。数据均为示例。"""
    S = [(None, 1.0, x("经营分析", "Business review"), ("", "", ""),
          x("总经办 · 王总", "GM office · Mr Wang"), x("上个月哪些订单毛利低于 15%？", "Which orders fell below 15% margin last month?"),
          [x("技能 · 毛利复盘", "Skill · margin review"), x("ERP 销售订单", "ERP sales orders"), x("MES 工时", "MES hours"), x("采购价格", "Purchase prices")],
          x("312 张订单里 <b>27 张</b>毛利低于 15%，主要原因是钢管涨价和返工工时。", "<b>27 of 312</b> orders fell below 15%, mainly from steel-tube prices and rework hours."),
          (x("复盘报告 · 周一经营例会", "Review pack · Monday meeting"), x("27 张订单明细与原因归类", "27 orders with causes grouped"), x("已生成", "Ready"), "ok")),
         ((28, 52), 1.7, x("生产执行", "Shop floor"), (x("3 号线 · 切管机", "Line 3 · tube cutter"), "82%", x("昨日达成率", "attainment")),
          x("生产部 · 赵班长", "Production · Lead Zhao"), x("3 号线昨天达成率为什么掉到 82%？", "Why did line 3 drop to 82% yesterday?"),
          [x("技能 · 产线分析", "Skill · line analysis"), x("MES 报工", "MES reporting"), x("设备停机记录", "Downtime log")],
          x("主要损失是 <b>切管机 L-03 停机 96 分钟</b>（换刀超时），其次是 2 次来料待检。", "Mostly <b>96 minutes of downtime on L-03</b> (slow tool change), then two waits for incoming inspection."),
          (x("改善待办 · 设备组", "Improvement task · maintenance"), x("复核换刀标准作业", "Review the tool-change standard"), x("已派发", "Sent"), "ok")),
         ((32.6, 37), 1.9, x("设备管理", "Equipment"), (x("L-03 三色灯", "L-03 andon"), x("黄灯 18 min", "Amber 18 min"), ""),
          x("设备部 · 周主任", "Maintenance · Head Zhou"), x("本周哪些设备漏了点检？", "Which machines missed inspection this week?"),
          [x("技能 · 点检核对", "Skill · inspection audit"), x("EAM 点检计划", "EAM plan"), x("点检记录", "Inspection log")],
          x("本周应检 64 台次，<b>5 台次</b>未完成，其中激光切割机 LC-02 是关键设备。", "<b>5 of 64</b> checks are missing, including key machine LC-02."),
          (x("钉钉待办 · 点检员", "DingTalk task · inspector"), x("今天下班前补检", "Complete before end of shift"), x("已派发", "Sent"), "ok")),
         ((76, 62), 1.8, x("质量管理", "Quality"), (x("来料 · 不锈钢管", "Incoming · steel tube"), "1.46", x("mm 壁厚", "mm wall")),
          x("质量部 · 孙工", "Quality · Engineer Sun"), x("这批不锈钢管壁厚偏薄，能判退吗？", "This batch of steel tube looks thin: can we reject it?"),
          [x("技能 · 来料判定", "Skill · incoming check"), x("QMS 检验记录", "QMS records"), x("检验标准", "Inspection specs")],
          x("抽检 20 根，<b>6 根</b>低于协议下限 1.5 mm，按协议可以判退。", "<b>6 of 20</b> samples are below the agreed 1.5 mm minimum, so the batch can be rejected."),
          (x("不合格品报告草稿", "Non-conformance draft"), x("质量经理签字后发供应商", "Sent once the QA manager signs"), x("等确认", "Awaiting"), "wait")),
         ((62, 51), 1.7, x("物料齐套", "Material kitting"), (x("待装配区", "Staging area"), x("缺 3 项", "3 short"), x("影响 12 张工单", "12 orders hit")),
          x("计划部 · 李主管", "Planning · Supervisor Li"), x("下周要开的工单，哪些缺料？", "Which of next week’s work orders are short?"),
          [x("技能 · 齐套检查", "Skill · kitting check"), "ERP BOM", x("WMS 库存", "WMS stock"), x("采购在途", "In transit")],
          x("48 张工单里 <b>12 张缺料</b>，卡在 3 个料上；其中 2 个没有在途。", "<b>12 of 48</b> work orders are short, blocked by 3 materials; 2 have nothing in transit."),
          (x("钉钉待办 · 采购专员", "DingTalk task · buyer"), x("两项催货，12/5 前到", "Chase two items, due Dec 5"), x("已派发", "Sent"), "ok")),
         ((86, 47), 1.8, x("仓储库存", "Inventory"), (x("成品暂存区", "Finished-goods area"), x("136 项", "136 items"), x("超 180 天未动", "idle 180+ days")),
          x("仓储部 · 吴主管", "Warehouse · Supervisor Wu"), x("哪些物料超过 180 天没动？", "Which materials haven’t moved in 180 days?"),
          [x("技能 · 呆滞分析", "Skill · slow-stock analysis"), x("WMS 库存", "WMS stock"), x("ERP 出入库", "ERP movements")],
          x("共 <b>136 项</b>呆滞物料，占库存金额 8.6%；41 项可在在制订单中替代使用。", "<b>136 items</b> are idle, 8.6% of stock value; 41 can substitute in open orders."),
          (x("呆滞处理清单", "Slow-stock list"), x("财务与计划会签", "Finance and planning sign-off"), x("等确认", "Awaiting"), "wait")),
         ((9, 39), 1.8, x("采购供应", "Sourcing"), (x("到货区", "Receiving"), "71%", x("供应商 C 准时率", "Supplier C on time")),
          x("采购部 · 刘洋", "Purchasing · Liu Yang"), x("哪家供应商最近到货总是晚？", "Which supplier keeps delivering late?"),
          [x("技能 · 供应商评估", "Skill · supplier review"), x("SRM 到货记录", "SRM receipts"), x("ERP 采购订单", "ERP POs")],
          x("近 90 天准时率最低的是 <b>供应商 C（71%）</b>，平均晚 3.2 天，集中在包材。", "<b>Supplier C (71% on time)</b> is the worst over 90 days, 3.2 days late on average, mostly packaging."),
          (x("约谈材料", "Supplier review pack"), x("附 18 笔延迟明细", "With 18 late deliveries"), x("已生成", "Ready"), "ok")),
         ((49, 25), 1.3, x("订单交期", "Order delivery"), (x("车间产能", "Plant capacity"), "78%", x("本周负荷", "load this week")),
          x("销售部 · 陈经理", "Sales · Manager Chen"), x("追加 3,000 件，12 月 20 日前能交吗？", "Can we ship 3,000 more units by Dec 20?"),
          [x("技能 · 交期评估", "Skill · delivery check"), x("ERP 订单", "ERP orders"), x("MES 产能", "MES capacity"), x("WMS 库存", "WMS stock")],
          x("能交，前提是 <b>12 月 14 日</b>前到齐 2 种物料，3 号线加 2 个夜班。", "Yes, if 2 materials arrive by <b>Dec 14</b> and line 3 adds two night shifts."),
          (x("交期答复草稿 · B 公司", "Draft reply · Customer B"), x("销售确认后发出", "Sent after sales confirms"), x("等确认", "Awaiting"), "wait"))]
    return [{"pos": list(p) if p else None, "zoom": z, "name": n, "tag": list(tg), "who": w, "q": q, "calls": c, "a": a, "act": list(act)} for p, z, n, tg, w, q, c, a, act in S]


def twin(cur):
    sc = twin_scenes()
    data = json.dumps({"avatar": asset(cur, "avatar.png"), "scenes": sc,
                       "kpi": [x("设备综合效率 OEE", "OEE"), x("在制工单", "Open work orders"), x("今日完工", "Completed today"), x("待人确认", "Awaiting approval")]},
                      ensure_ascii=False).replace("</", "<\\/")
    chips = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{s["name"]}</button>' for i, s in enumerate(sc))
    hots = "".join(f'<button type="button" class="tw-hot" data-i="{i}" style="left:{s["pos"][0]}%;top:{s["pos"][1]}%" aria-label="{s["name"]}"><i></i>'
                   f'<span class="tw-tag"><b>{s["tag"][0]}</b><span class="v">{s["tag"][1]}<small>{s["tag"][2]}</small></span></span></button>'
                   for i, s in enumerate(sc) if s["pos"])
    s0 = sc[0]
    calls0 = "".join(f'<span class="{"sk" if k == 0 else ""}">{c}</span>' for k, c in enumerate(s0["calls"]))
    av = asset(cur, "avatar.png")
    return f"""<section class="twin-sec"><div class="wrap">
  <div class="twin">
    <div class="tw-main" role="img" aria-label="{x('一家机加工车间的实景照片，叠加示例数据热点：切管线、设备三色灯、来料钢管、待装配区、成品暂存区、到货区与车间产能', 'Photo of a machining plant overlaid with sample data hotspots: tube-cutting line, andon light, incoming tube, staging area, finished goods, receiving and capacity')}">
      <div class="tw-stage"><img src="{asset(cur, 'twin/factory.webp')}" srcset="{asset(cur, 'twin/factory-1200.webp')} 1200w, {asset(cur, 'twin/factory.webp')} 2400w" sizes="(max-width:960px) 100vw, 64vw" alt="" width="2400" height="1600"><div class="tw-shade"></div><div class="tw-grid"></div>{hots}</div>
      <div class="tw-scan"></div>
      <div class="tw-hud"><div class="l"><b>{x('数字孪生 · 机加工车间', 'Digital twin · machining plant')}</b><span class="tw-role">{s0['name']}</span></div><div class="r"><span class="live">{x('实时数据', 'Live data')}</span><br><span class="tw-clock">08:30:00</span> · {x('示例', 'sample')}</div></div>
      <div class="tw-kpi"><div><b data-k="0">78.4%</b>{x('设备综合效率 OEE', 'OEE')}</div><div><b data-k="1">136</b>{x('在制工单', 'Open work orders')}</div><div><b data-k="2">42</b>{x('今日完工', 'Completed today')}</div><div><b data-k="3">3</b>{x('待人确认', 'Awaiting approval')}</div></div>
      <span class="tw-credit">{x('实景照片：Pexels / YIHAI LASER；数据为示例', 'Photo: Pexels / YIHAI LASER; sample data')}</span>
    </div>
    <aside class="tw-side mock" aria-live="polite"><div class="top"><img src="{av}" alt=""><span class="ttl">czon agent<small>{x('在线 · 企业私有部署', 'Online · private deployment')}</small></span><span class="sp"></span><span class="pill">{x('示例数据', 'Sample data')}</span></div>
      <div class="tw-chat chat"><div class="msg u in"><span class="who">{s0['who']}</span>{s0['q']}</div><div class="msg a in"><img src="{av}" alt=""><div><div class="calls">{calls0}</div><p>{s0['a']}</p></div></div></div>
      <div class="input"><span>{x('一句话交代任务…', 'Brief it in one sentence…')}</span><span class="sp"></span><span class="send"></span></div></aside>
  </div>
  <div class="tw-chips" role="group" aria-label="{x('选择场景', 'Choose a scenario')}">{chips}<span class="more">{x('场景远不止这些，', 'And many more: ')}<a href="{href(cur, 'book')}">{x('按你的流程梳理', 'map them to your processes')} →</a></span></div>
  <script type="application/json" id="twin-data">{data}</script>
</div></section>"""


def extra_js(cur):
    return f'<script src="{asset(cur, "twin.js")}" defer></script>' if cur == "scenarios" else ""


def p_scenarios(cur):
    return phead(cur, x("落地场景：员工要做的事，从一句话开始", "Scenarios: whatever staff need, starting with one sentence"),
                 x("员工一句话说清要什么，czon agent 从对应系统查数、判断并执行。下面以一家机加工车间为例；能做的事不止这些，具体由企业自己的流程和数据决定。",
                   "Staff say what they need in one sentence; czon agent looks up the data, judges and acts. Below is a machining plant as an example; there is far more it can do, shaped by each company’s own processes and data.")) + twin(cur) + f"""
{story(cur, 'flow', x('一张订单走完五个系统，<br>全程无需人工转录数据', 'One order through five systems,<br>no manual re-keying'),
       x('以跨境电商为例：海外平台接单，国内系统发货，异常单经钉钉审批，最后在金蝶出库记账，全程留有记录。', 'A cross-border e-commerce example: orders arrive on an overseas platform, ship from domestic systems, exceptions are approved in DingTalk and the books close in Kingdee, all on record.'),
       x('示例数据。', 'Illustrative data.'), x('跨系统', 'Across systems'))}
{story(cur, 'wall', x('一句话交代一件事，<br>上百件事同时在跑', 'One sentence per task,<br>hundreds running at once'),
       x('每个任务按各自的技能、权限和口径运行，互不干扰；需要人确认的停在待办，其余自动完成并留痕。', 'Each task runs with its own skill, permissions and definitions; anything needing approval waits as a task, the rest completes and is logged.'),
       x('示意：一家制造企业的一个工作日。', 'Illustration: one working day at a manufacturer.'))}
<section class="sec"><div class="wrap">
  <h2>{x('场景详解', 'Scenario deep dives')}</h2>
  <p class="sub">{x('每个场景沉淀为一项技能，可以复制到更多部门、更多工厂。', 'Each scenario becomes a skill that can be reused across departments and plants.')}</p>
  {scene_cards(cur, ['kitting', 'delivery', 'margin', 'drawings'])}
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2>{x('第一件事，从哪里开始', 'Where to start')}</h2></div>
  <div class="prose"><p>{x('驻场诊断时用两把尺子给企业里的大小事务排序：业务价值看频次、耗时和影响；数据就绪度看数据在不在系统里、口径定没定。两者都高的先做，跑通一件，再复制到相邻岗位。', 'During on-site diagnosis, every candidate task is ranked on two scales: business value (frequency, time spent, impact) and data readiness (is the data in systems, are definitions agreed). Start where both are high, prove one, then spread to neighbouring roles.')}</p>
  <p>{x('计划、销售、生产、质量、设备、采购、仓储、财务、技术、售后……哪些事值得先做，以企业自己的流程为准。', 'Planning, sales, production, quality, maintenance, purchasing, warehousing, finance, engineering, after-sales: which come first depends on your own processes.')}</p></div>
</div></section>
{close_band(cur)}"""


def scenario_page(cur, h1, lead, quote, steps_, agent, human, table, facts_, rel, figname=None):
    pic = f'<section class="sec" style="padding-top:16px"><div class="wrap">{fig(cur, figname, x("示意图：", "Figure: ") + TITLES[cur], x("示例数据。", "Illustrative data."), eager=True)}</div></section>' if figname else ""
    return phead(cur, h1, lead) + pic + f"""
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
        ["delivery", "margin", "drawings"], figname="kitting")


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
        ["kitting", "margin", "drawings"], figname="delivery")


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
        ["kitting", "delivery", "drawings"], figname="margin")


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
        ["kitting", "delivery", "margin"], figname="cad")


def p_fde(cur):
    inv = mini_table([x("角色", "Role"), x("投入", "Commitment")],
                     [[x("智能体工程师", "Agent engineer"), x("1 人 · 全程驻场", "1 person · on site throughout")], [x("业务顾问", "Business consultant"), x("0.5 人", "0.5 person")], [x("数据工程师", "Data engineer"), x("0.5 人", "0.5 person")], [x("企业业务骨干", "Customer key users"), x("每周约 4 小时", "About 4 hours a week")]])
    return phead(cur, x("驻场交付（FDE）：开源产品，加一支懂业务的驻场团队", "Forward-deployed engineering (FDE): open-source product plus an on-site team"),
                 x("FDE（Forward Deployed Engineering，驻场工程）是知远驭盛交付 czon agent 的方式：工程师进驻企业现场，打通业务、数据和规则，把企业的经验写成技能；驻场期间写下的技能、口径和知识卡全部归企业所有。",
                   "FDE (forward-deployed engineering) is how Zhiyuan Yusheng delivers czon agent: engineers work on the customer’s site, connect business, data and rules, and turn the company’s know-how into skills. Every skill, definition and knowledge card written on site belongs to the customer.")) + f"""
<section class="sec" style="padding-top:16px"><div class="wrap">{fig(cur, 'fde', x('驻场小组的三种能力，以及产品加驻场带来的经济、安全与数据收敛三点不同', 'The on-site team’s three capabilities and what product-plus-FDE changes'), eager=True)}</div></section>
<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">{x('团队', 'The team')}</p><h2>{x('一个驻场小组，三种能力', 'One on-site team, three capabilities')}</h2><p class="sub">{x('每个项目由同一组人从诊断跟到上线。', 'The same team follows each project from diagnosis to go-live.')}</p></div>
  <div class="roles">
    <div class="role"><b>{x('业务顾问', 'Business consultant')}</b><span>{x('访谈岗位、梳理流程、定口径', 'Interviews roles, maps processes, fixes metric definitions')}</span><em>{x('懂行业', 'Industry')}</em></div>
    <div class="role"><b>{x('智能体工程师', 'Agent engineer')}</b><span>{x('编写技能、对接系统、设定边界', 'Writes skills, connects systems, sets boundaries')}</span><em>{x('懂产品', 'Product')}</em></div>
    <div class="role"><b>{x('数据工程师', 'Data engineer')}</b><span>{x('评估就绪度、清理主数据、建知识卡', 'Assesses readiness, cleans master data, builds knowledge cards')}</span><em>{x('懂数据', 'Data')}</em></div>
  </div>
</div></section>
{story(cur, 'fails', x('智能体在企业里答错，<br>多半错在上下文', 'When an enterprise agent is wrong,<br>it is usually the context'),
       x('驻场中反复遇到四类错误：资料没取全、叫法对不上、版本用错、口径没定。它们集中在哪类资料里，就决定了知识先从哪里整理。', 'On site we keep meeting four kinds of error: incomplete sources, mismatched names, wrong versions and undefined metrics. Where they cluster decides which knowledge gets organised first.'),
       x('驻场项目经验汇总，示意。', 'Summary of on-site experience; illustrative.'), x('为什么要驻场', 'Why on site'))}
{story(cur, 'iceberg', x('可靠的智能体，建在五层地基上', 'A reliable agent stands on five layers'),
       x('应用层之下的四层，决定了智能体能不能用、敢不敢用。每一层都由产品、驻场团队和企业共同承担，分工在项目开始前就说清楚。', 'Beneath the application layer, four layers decide whether an agent is usable and trusted. Product, on-site team and customer share each layer, with the split agreed before the project starts.'))}
{story(cur, 'ready', x('先看清底子，再上智能', 'Check the foundations before adding intelligence'),
       x('项目开始前，驻场工程师用一周左右做就绪度评估，五个维度逐项打分。基础不足的部分如实写进报告并建议先行补齐；属于信息化建设的工作，不纳入 AI 项目范围。', 'Before the project, engineers spend about a week on a readiness assessment across five dimensions. Gaps are written into the report with a recommendation to fix them first; general IT build-out is kept outside the AI project scope.'),
       x('示例评估。', 'Sample assessment.'), x('就绪度评估', 'Readiness'))}
{story(cur, 'start', x('先跑通一件事，再改变一群人', 'Prove one thing, then change how many people work'),
       x('从评估到首个试点上线，大约三个月。驻场团队全程在现场，每个阶段都有明确的交付物；用真实数据验证后，再决定往哪些岗位扩展。', 'From assessment to the first pilot takes about three months. The team stays on site throughout with clear deliverables at each stage; after proving it on real data, you decide which roles to extend to.'),
       x('典型节奏，按项目调整。', 'Typical timeline; adjusted per project.'), x('节奏', 'Timeline'))}
<section class="sec"><div class="wrap split">
  <div><h2>{x('一个试点的典型投入', 'Typical pilot commitment')}</h2>
  <div class="prose" style="margin-top:18px"><p>{x('团队离场后，企业自己就能维护和扩展技能。业务系统重建、全公司主数据治理等基础工程，另行约定范围。', 'After the team leaves, the customer can maintain and extend the skills. Foundational work such as rebuilding business systems or company-wide master-data governance is scoped separately.')}</p></div></div>
  <div>{inv}</div>
</div></section>
{close_band(cur)}"""


def xinchuang(cur):
    layers = [(x("业务系统", "Business systems"), x("国产 ERP（用友、金蝶等）· MES · OA", "Domestic ERP (Yonyou, Kingdee…) · MES · OA"), x("开放接口 · 只读账号", "Open APIs · read-only accounts")),
              ("czon agent", x("开源内核 · 技能 · 权限与留痕 · 私有部署", "Open core · skills · permissions and audit trail · private deployment"), x("代码公开，可逐行审计", "Public code, auditable line by line")),
              (x("大模型", "Models"), "DeepSeek · " + x("通义千问 · 智谱 GLM 等", "Qwen · GLM and more"), x("经模型网关接入", "Through the model gateway")),
              (x("推理服务", "Inference"), "vLLM Ascend · MindIE", x("OpenAI 兼容接口", "OpenAI-compatible API")),
              (x("数据库", "Databases"), x("达梦 · 人大金仓 · OceanBase · GaussDB", "DM · KingbaseES · OceanBase · GaussDB"), x("只读账号取数", "Read-only access")),
              (x("操作系统", "Operating systems"), x("openEuler 系 · 银河麒麟 · 统信 UOS", "openEuler family · Kylin · UOS"), x("Linux 服务部署", "Linux service deployment")),
              (x("芯片与算力", "Chips and compute"), x("鲲鹏 · 海光 · 飞腾（CPU）　昇腾（AI 加速）", "Kunpeng · Hygon · Phytium (CPU)　Ascend (AI)"), x("本地推理，数据不出内网", "Local inference, data stays inside"))]
    rows = "".join(f'<li class="{"me" if i == 1 else ""}" style="--i:{i}"><b>{n}</b><span>{o}</span><em>{m}</em></li>' for i, (n, o, m) in enumerate(layers))
    stats = [("35", "%", x("本土芯片品牌份额", "Domestic chip brands’ share"), x("2025 年上半年中国加速服务器市场（IDC）", "China accelerated-server market, H1 2025 (IDC)")),
             (x("2200", "22"), x("万", "M"), x("openEuler 系累计装机（套，2026 预计）", "openEuler-family installs (2026 est.)"), x("2024 年约 1000 万套（openEuler 社区披露）", "About 10 million in 2024 (openEuler community)")),
             ("800", "+", x("央企 AI+ 应用场景", "AI+ scenarios at central SOEs"), x("覆盖 16 个重点行业（国务院国资委）", "Across 16 key industries (SASAC)"))]
    st = "".join(f'<div class="xc-stat"><b><span class="cnt" data-to="{v}">{v}</span><small>{u}</small></b><strong>{l}</strong><span>{s}</span></div>' for v, u, l, s in stats)
    sc = [(x("党政与央国企内网", "Government and SOE intranets"), x("全栈私有部署，模型网关只接本地模型，数据不出内网。", "Fully private stack; the gateway connects only local models; data stays inside.")),
          (x("国产模型 + 国产算力", "Domestic models on domestic compute"), x("DeepSeek、通义千问等在昇腾上推理，通过网关统一调度。", "DeepSeek, Qwen and others run on Ascend, scheduled through the gateway.")),
          (x("国产 ERP 替换期", "During an ERP switch"), x("新旧系统并行时，智能体跨两套系统取数、对账。", "While old and new systems run in parallel, the agent reads and reconciles across both.")),
          (x("审计与等保检查", "Audits and MLPS checks"), x("代码可审、调用留痕、权限可查，检查时有据可查。", "Auditable code, logged calls and checkable permissions give evidence for inspections."))]
    scs = "".join(f'<div><i>0{i}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(sc, 1))
    return f"""<section class="sec xc" id="xc"><div class="wrap">
  <div class="story"><div class="st-head"><div><p class="eyebrow">{x('信创', 'Domestic IT stacks')}</p><h2>{x('自主可控，<br>从看得见每一行代码开始', 'Control starts<br>with seeing every line of code')}</h2></div>
  <p class="sub">{x('开源内核可以逐行审计；模型网关兼容 OpenAI 接口，国产芯片、操作系统、数据库和大模型都能按层接入。每一层都可以选国产，智能体这一层保持不变，留在企业自己手里。', 'The open core can be audited line by line; the OpenAI-compatible gateway lets domestic chips, operating systems, databases and models plug in layer by layer. Swap any layer for a domestic option; the agent layer stays the same and stays yours.')}</p></div></div>
  <div class="xc-grid">
    <div class="xc-stack"><div class="xc-h"><b>{x('信创全栈中的 czon agent', 'czon agent in a domestic stack')}</b><span>{x('逐层替换，智能体这一层保持不变（适配路径示意）', 'Swap layer by layer; the agent layer stays put (illustrative path)')}</span></div>
      <ol>{rows}</ol>
      <p class="note">{x('具体版本的适配在就绪度评估中逐项验证；产品互认证按项目需要办理。', 'Specific versions are verified during the readiness assessment; certifications are arranged per project.')}</p></div>
    <div class="xc-side"><div class="xc-h"><b>{x('国产底座，正在成为常态', 'Domestic foundations are becoming normal')}</b><span>{x('算力、系统与应用三个层面', 'Compute, systems and applications')}</span></div>{st}
      <p class="note">{x('来源：IDC；openEuler Summit 公开披露；中国政府网《“十四五”时期中央企业“AI+”专项行动效果初显》；国务院国资委。', 'Sources: IDC; openEuler Summit; gov.cn; SASAC.')}</p></div>
  </div>
  <div class="cols4">{scs}</div>
</div></section>"""


def p_opensource(cur):
    I = {"audit": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M7.8 10.6l1.9 1.9 3.6-3.8"/>',
         "data": '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v6c0 1.6 3.4 2.8 7.5 2.8s7.5-1.2 7.5-2.8v-6M4.5 11.5v6c0 1.6 3.4 2.8 7.5 2.8"/><rect x="15" y="15.5" width="6" height="5" rx="1"/><path d="M16.3 15.5v-1.3a1.7 1.7 0 013.4 0v1.3"/>',
         "free": '<path d="M7 7h11l-3-3M17 17H6l3 3"/>',
         "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
         "up": '<circle cx="12" cy="12" r="9"/><path d="M12 16.5v-9M8 11l4-4 4 4"/>',
         "cost": '<path d="M3 12s3.5-6 9-6 9 6 9 6-3.5 6-9 6-9-6-9-6z"/><circle cx="12" cy="12" r="2.8"/>'}
    gains = [("audit", "#5B53D9", "#7232DF", x("可审计", "Auditable"), x("每一行代码、每一次模型调用、每一个权限都能查。安全与合规检查有据可查，不必凭供应商口头承诺。", "Every line of code, model call and permission can be inspected, so security and compliance reviews rest on evidence."), x("代码 · 调用 · 权限", "Code · calls · permissions")),
             ("data", "#58C1CB", "#5B53D9", x("数据自主", "Data stays yours"), x("私有部署在企业内网，模型网关是唯一出口；接入哪个模型、数据去哪里，由企业决定。", "Deployed on the intranet with the gateway as the only exit; the company decides which model and where data goes."), x("内网 · 网关唯一出口", "Intranet · single exit")),
             ("free", "#7232DF", "#3A1D96", x("不被锁定", "No lock-in"), x("代码、技能、口径都在企业手里。换实施方、换模型、换服务器，智能体跟着走。", "Code, skills and definitions stay with you. Change integrator, model or servers and the agent moves with you."), x("可迁移", "Portable")),
             ("chip", "#5B2BC9", "#211058", x("信创适配", "Domestic-stack fit"), x("开源内核可以在国产芯片、操作系统和数据库上部署，模型网关接入国产大模型。", "The open core runs on domestic chips, operating systems and databases; the gateway connects domestic models."), x("芯片 · 系统 · 数据库 · 模型", "Chips · OS · DB · models")),
             ("up", "#4A89D1", "#5B53D9", x("持续升级", "Keeps upgrading"), x("定制挂在扩展点上，内核跟随社区升级，每家的定制原样保留。", "Customisation sits on extension points; the core upgrades with the community and your work stays intact."), x("扩展点", "Extension points")),
             ("cost", "#58C1CB", "#7232DF", x("成本看得清", "Costs you can see"), x("省下许可费与锁定成本，预算集中在真正产生价值的驻场交付与技能开发上。", "No licence fees or lock-in premium; budget goes to the delivery and skill work that create value."), x("开源 ≠ 免费交付", "Open ≠ free delivery"))]
    ic = "".join(f'<div class="icard" style="--c1:{a};--c2:{b}"><div class="ico"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg></div><b>{t}</b><span>{d}</span><br><em class="k">{tag}</em></div>' for k, a, b, t, d, tag in gains)
    stance = [(x("内核公开", "Open core, in full"), x("智能体内核与技能机制在 GitHub 公开，企业拿到的代码可以逐行对照。", "The core and skill mechanism are public on GitHub; what you run can be checked line by line.")),
              (x("技能与连接器共建", "Skills and connectors, built together"), x("行业通用的技能卡、ERP 与 MES 连接器向社区开放，每家企业都从中受益。", "Industry-wide skill cards and ERP/MES connectors are shared, so every company benefits.")),
              (x("路线与版本公开", "Roadmap and releases in the open"), x("版本说明、问题处理和后续方向在仓库公开，升级前就知道变了什么。", "Release notes, issues and direction are public, so you know what changes before upgrading.")),
              (x("收费只在服务", "Paid for service, not licences"), x("费用来自驻场交付、技能开发与持续支持；代码本身不设许可壁垒。", "Revenue comes from on-site delivery, skill development and support; the code has no licence barrier."))]
    cols = "".join(f'<div><i>0{i}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(stance, 1))
    return phead(cur, x("开源与信创：代码看得见，每一层都能自主可控", "Open source and domestic stacks: visible code, control at every layer"),
                 x("czon agent 的内核与技能机制在 GitHub 公开，可以逐行审计；模型网关兼容 OpenAI 接口，国产芯片、操作系统、数据库和大模型都能按层接入。知远驭盛的价值放在驻场交付与持续支持上。",
                   "czon agent’s core and skill mechanism are public on GitHub and can be audited line by line; its OpenAI-compatible gateway lets domestic chips, operating systems, databases and models plug in layer by layer. Zhiyuan Yusheng earns its keep through on-site delivery and support.")) + f"""
<nav class="subnav wrap"><a href="#oss">{x('开源', 'Open source')}</a><a href="#xc">{x('信创', 'Domestic stacks')}</a><a href="#repo">{x('仓库与参与', 'Repository')}</a></nav>
<section class="sec" style="padding-top:16px"><div class="wrap">{fig(cur, 'open', x('企业自己的智能体：数据自主、规则透明、实施负责，建在开源内核之上', 'The company’s own agent: data ownership, transparent rules and accountable delivery on an open core'), eager=True)}</div></section>
<section class="sec" id="oss"><div class="wrap">
  <div class="story"><div class="st-head"><div><p class="eyebrow">{x('开源态度', 'Our stance')}</p><h2>{x('接触企业核心数据的软件，<br>应当让企业看得见。', 'Software that touches core data<br>should be visible to the company.')}</h2></div>
  <p class="sub">{x('企业智能体要读 ERP、MES 里的订单、成本和库存，还要替人发起待办、生成单据。这样的软件放进企业内网，代码就应当公开、可查、可带走。开源也让行业少走重复的路：通用的技能和连接器沉淀在社区，每家企业的投入集中在自己独有的流程与口径上。', 'An enterprise agent reads orders, costs and inventory in ERP and MES, and raises tasks and documents for people. Software like that, inside the intranet, should be public, inspectable and portable. Open source also saves the industry from repeating itself: common skills and connectors live in the community, so each company invests in what is unique to it.')}</p></div></div>
  <div class="cols4">{cols}</div>
</div></section>
<section class="sec"><div class="wrap">
  <h2>{x('开源给企业带来的六项实际好处', 'Six practical gains for the enterprise')}</h2>
  <p class="sub">{x('开源省下的是许可费与被锁定的成本；驻场交付、技能开发与持续支持按项目收费。', 'Open source removes licence fees and lock-in costs; delivery, skill development and support are priced per project.')}</p>
  <div class="icards">{ic}</div>
</div></section>
{story(cur, 'economics', x('智能体时代，<br>企业为软件付费的方式在变', 'In the agent era,<br>how companies pay for software is changing'),
       x('Gartner 预计到 2030 年，约两成企业应用 SaaS 支出会受到智能体套利的冲击：智能体跨系统完成任务，人不必逐个打开软件界面。价值随之转向结果、知识和责任。', 'Gartner expects about a fifth of enterprise SaaS spend to face agentic arbitrage by 2030: agents complete work across systems without people opening each interface. Value shifts to outcomes, knowledge and accountability.'),
       x('来源：Gartner《Gartner Says $234 Billion in Enterprise Application Software Spend Is at Risk from Agentic AI》。', 'Source: Gartner press release on $234B of enterprise application spend at risk from agentic AI.'), x('为什么开源', 'Why open source'))}
{xinchuang(cur)}
{story(cur, 'github', x('对智能体的理解，写在开源代码里', 'What we know about agents is in the open code'),
       x('团队持续跟踪模型与智能体工程的前沿：上下文工程、技能、工具协议、外壳优化与评测。每项研究先在驻场项目中验证，再沉淀进开源内核。', 'The team tracks the frontier of model and agent engineering: context engineering, skills, tool protocols, harness optimisation and evaluation. Each idea is proven on site before it lands in the open core.'),
       eyebrow=x('开源仓库', 'Repository'))}
<section class="sec" id="repo"><div class="wrap split">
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
    {cta_pair(cur)}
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


BODY = {"home": p_home, "product": p_product, "governance": p_governance, "scenarios": p_scenarios, "kitting": p_kitting, "delivery": p_delivery, "margin": p_margin,
        "drawings": p_drawings, "fde": p_fde, "opensource": p_opensource, "glossary": p_glossary, "book": p_book}
PAGE_PARENT = {k: parent for k, _, _, parent in PAGES}


def meta():
    """标题与描述随语言变化，每次切换语言后重算。"""
    t = {"home": x("czon agent", "czon agent"), "product": x("产品", "Product"), "governance": x("可信与治理", "Trust & governance"), "scenarios": x("场景", "Scenarios"),
         "kitting": x("物料齐套检查", "Material kitting"), "delivery": x("订单交期答复", "Delivery promising"), "margin": x("毛利复盘", "Margin review"),
         "drawings": x("图纸 AI 化", "Drawing AI"), "fde": x("驻场交付 FDE", "FDE delivery"), "opensource": x("开源与信创", "Open source & domestic stacks"),
         "glossary": x("术语", "Glossary"), "book": x("预约 FDE", "Book FDE")}
    t["home"] = x("首页", "Home")
    d = {"home": x("czon agent 是知远驭盛推出的开源企业级智能体，面向制造与流通企业：一句话交代任务，读取 ERP、MES、WMS 数据，给出带来源的结论并安排后续动作。",
                   "czon agent is an open-source enterprise AI agent for manufacturers by Zhiyuan Yusheng: brief it in one sentence; it reads ERP, MES and WMS data, answers with sources and arranges follow-up actions."),
         "product": x("czon agent 的工作方式与架构：操作系统式内核、模型网关唯一出口、连接原有系统、技能卡沉淀经验、扩展点支持定制与持续升级，网页、手机、钉钉与语音多入口。",
                      "How czon agent works: an OS-style core, a model gateway as the single exit, connections to existing systems, skill cards that capture know-how, extension points for customisation, and multiple entry points."),
         "governance": x("czon agent 的可信与治理：口径写进技能保证同问同数，权限由内核按角色校验，动作按影响与可撤回性分级，运行全程留痕可审计。",
                         "Trust and governance in czon agent: definitions in skills give consistent numbers, the core checks role permissions, actions are graded by impact and reversibility, and every run is logged."),
         "scenarios": x("czon agent 在制造企业的落地场景：以机加工车间实景演示经营分析、生产执行、设备、质量、齐套、仓储、采购、交期等事务，以及跨系统订单流和场景详解。",
                        "czon agent scenarios in manufacturing, shown on a real machining plant: business review, shop floor, equipment, quality, kitting, inventory, sourcing and delivery, plus cross-system flows and deep dives."),
         "kitting": x("物料齐套检查：czon agent 每天自动核对下周工单的物料，缺口按影响工单数排序，没有在途的派催货待办，请购单等采购确认后写入 ERP。",
                      "Material kitting: czon agent checks next week’s work orders every morning, ranks shortages by impact, assigns expedite tasks and drafts purchase requests for approval."),
         "delivery": x("订单交期答复：客户追加订单时，czon agent 同时核对产能、物料与工艺三组数据，给出最早交期和卡点，回复草稿经销售确认后发出。",
                       "Delivery promising: when a customer adds an order, czon agent checks capacity, materials and routing together and drafts a reply with the earliest date for sales to approve."),
         "margin": x("毛利复盘：czon agent 按财务口径拆解每张订单的料、工、费，与标准成本对照找出低毛利原因，自动生成经营会材料初稿。",
                     "Margin review: czon agent breaks each order into material, labour and overhead using finance’s definitions, explains low margins and drafts the meeting pack."),
         "drawings": x("图纸 AI 化：czon agent 批量读图、建模和校核，把历史图纸变成可编辑模型和可查询数据，经工艺员确认后写入 PLM 与 ERP。",
                       "Drawing AI: czon agent reads, models and checks legacy drawings in batches, turning them into editable models and data that enter PLM and ERP after approval."),
         "fde": x("驻场交付（FDE）是知远驭盛交付 czon agent 的方式：业务顾问、智能体工程师与数据工程师进驻现场，就绪度评估、写技能、真实数据试点，约三个月上线首个场景。",
                  "FDE is how Zhiyuan Yusheng delivers czon agent: consultants and engineers work on site, assess readiness, write skills and pilot on real data, going live in about three months."),
         "opensource": x("知远驭盛的开源态度，以及开源给企业带来的好处：可审计、数据自主、不被锁定、信创适配、持续升级、成本看得清；附 GitHub 仓库与参与方式。",
                         "Zhiyuan Yusheng’s open-source stance and what it gives enterprises: auditability, data ownership, no lock-in, domestic-stack fit, continuous upgrades and clear costs; plus the GitHub repository."),
         "glossary": x("企业级智能体相关术语定义：智能体、技能卡、口径、模型网关、驻场交付 FDE、就绪度评估等，供理解 czon agent 与引用参考。",
                       "Definitions of enterprise AI agent terms: agent, skill card, metric definition, model gateway, FDE, readiness assessment and more, for understanding and citing czon agent."),
         "book": x("预约 czon agent 驻场诊断（FDE）：填写客户名称、联系方式与需求，或直接致电 400 029 3718，与知远驭盛的驻场团队沟通第一个场景。",
                   "Book an on-site czon agent diagnosis (FDE): leave your company, contact and needs, or call 400 029 3718 to discuss your first scenario with Zhiyuan Yusheng.")}
    return t, d


# ---------------------------------------------------------------- 外壳
def nav(cur):
    items = [("home", x("首页", "Home")), ("product", x("产品", "Product")), ("scenarios", x("场景", "Scenarios")), ("fde", "FDE"), ("opensource", x("开源与信创", "Open source"))]
    sec = {k: n for k, _, n, _ in PAGES}[cur]
    links = "".join(f'<a href="{href(cur, k)}"{" aria-current=page" if sec == k else ""}>{n}</a>' for k, n in items)
    opts = "".join(f'<li><a href="{href(cur, cur, l)}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}"{" aria-current=true" if l == LANG else ""}>{flag(l)}@@N_{l}@@</a></li>' for l in LANGS)
    return f"""<a class="skip" href="#main">{x('跳到正文', 'Skip to content')}</a>
<header class="nav"><div class="wrap">
  <a class="brand" href="{href(cur, 'home')}" aria-label="czon agent {x('首页', 'home')}"><img src="{asset(cur, 'badge.svg')}" alt="czon agent" width="40" height="40"></a>
  <nav class="links" aria-label="{x('主导航', 'Main')}">{links}</nav>
  <div class="right"><a class="tel" href="{TEL_HREF}"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>{TEL}</a>
  <details class="langsel"><summary aria-label="{x('切换语言', 'Language')}"><svg class="globe" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 2.6 15.4 0 18M12 3c-2.6 2.6-2.6 15.4 0 18"/></svg><span>@@S_{LANG}@@</span><svg class="caret" viewBox="0 0 12 8" width="10" height="7" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></summary><ul>{opts}</ul></details>
  <a class="btn book sm" href="{href(cur, 'book')}">{BOOK_ICON}<span>{x('预约 FDE', 'Book FDE')}</span></a></div>
</div></header>"""


def footer(cur):
    links = "".join(f'<a href="{href(cur, k)}">{TITLES[k]}</a>' for k in ["product", "scenarios", "fde", "opensource", "glossary", "book"])
    return f"""<footer class="foot"><div class="wrap">
  <div class="top">
    <a class="lockup" href="{href(cur, 'home')}"><img src="{asset(cur, 'lockup-wall-dark.svg')}" alt="czon · AI Native 先行一步" width="300" height="69"></a>
    <nav class="flinks" aria-label="{x('页脚导航', 'Footer')}">{links}</nav>
    <a class="ftel" href="{TEL_HREF}">{TEL}</a>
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
    build_deck_css()
    shutil.copytree(SRC / "assets" / "twin", OUT / "assets" / "twin")                                                # 场景页实景照片（Pexels 许可）
    shutil.copy(SRC / "assets" / "avatar.png", OUT / "assets" / "avatar.png")
    shutil.copy(ROOT / "素材" / "logo" / "定稿" / "标志" / "徽章-圆角方-浅底用.svg", OUT / "assets" / "badge.svg")       # 导航：渐变紫徽章
    wall = (ROOT / "素材" / "logo" / "墙面横排" / "横排logo-矢量.svg").read_text(encoding="utf-8")                     # 页脚：墙面横排标志，深底反白
    wall = re.sub(r'(<g transform="translate\(46 46\) scale\(0.187\)">)\s*<defs>.*?</defs>', r'\1', wall, count=1, flags=re.S)
    (OUT / "assets" / "lockup-wall-dark.svg").write_text(wall.replace('fill="#1B1630"', 'fill="#FFFFFF"').replace('fill="#8A84A8"', 'fill="#FFFFFF" fill-opacity=".35"'), encoding="utf-8")
                                       # czon agent 助手头像（来自 czon_agent 仓库）
    shutil.copy(ROOT / "docs" / "deck" / "assets" / "mark.svg", OUT / "assets" / "mark.svg")
    # 动态标志：开启「减少动态效果」的访客直接看到完整的静态标志
    anim = (ROOT / "docs" / "deck" / "assets" / "mark-anim.svg").read_text(encoding="utf-8")
    anim = anim.replace("<style>", "<style>@media (prefers-reduced-motion:reduce){*{animation:none!important}}", 1)
    (OUT / "assets" / "mark-anim.svg").write_text(anim, encoding="utf-8")
    (OUT / "assets" / "mark-anim-ink.svg").write_text(anim.replace("#FFFFFF", "#211058"), encoding="utf-8")   # 浅色导航用深紫线条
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
                page = page.replace(f"@@N_{l}@@", n).replace(f"@@S_{l}@@", LANG_SHORT[l])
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
