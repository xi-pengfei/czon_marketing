#!/usr/bin/env python3
"""驻场工程页 v4：在原页一模一样的副本上，只换品牌与客户 logo。

输入：local/oa-copy/index.html（本地原样副本，由 local/oa-copy/build.py 生成，不提交）
输出：docs/web/v4/index.html 以及 docs/web/v4/css、docs/web/v4/img
用法：python3 scripts/web_v4_fde.py

改动范围（其余与原页相同）：
1. 页头 logo 换成 czon；文字里的 OpenAI 换成 czon（公司落款用知远驭盛）。
2. 首屏 logo 墙换成知远驭盛的客户：中航庆安、和利时、西安交通大学、中国铁路。
3. 原页属于别家的内容不能挂在 czon 名下，换成 czon 自有的同类内容：
   别家产品名（GPT、ChatGPT、Codex、Presence、DeployCo）、
   客户引语与案例数字（T-Mobile、BBVA 等）、关于 OpenAI 人物的媒体报道。
4. OpenAI Sans 是授权字体，不随网页发布，改用系统字体。
"""
import html
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "local" / "oa-copy"
OUT = ROOT / "docs" / "web" / "v4"
BOOK = "../book-fde/"
V2 = "../v2/"
GH = "https://github.com/xi-pengfei/czon_agent"

# ---------- 逐句替换（原文 → 新文） ----------
T = {
    "为何选择 OpenAI": "为何选择 czon",
    "体验 OpenAI": "体验 czon",
    "正式推出 GPT-6.3 Astra：": "正式推出 czon 企业版：",
    "我们迄今能力最强、最懂你工作需求的模型": "成长型组织的 AI Native 企业平台",
    # 客户案例：原页是别家客户的引语和数字，换成 czon 场景数字（来自产品理念 PPT）
    "“OpenAI 的技术专长与 T‑Mobile 对客户的深刻洞察相结合，正在彻底革新整个行业关爱客户的方式。”":
        "“AI 预读合同、入库记录与资金日报，管理者只做最后的判断。”",
    "Mike Sievert，T‑Mobile 首席执行官": "付款审批　决策简报",
    "BBVA 信用风险系统达到的准确率": "供应链早报每天送达，四项技能串联核查交期风险",
    # 平台
    "前线部署工程师带来 OpenAI 的模型、可复用的工程成果，以及与产品和研究团队的直接联系。我们会在适用时调整并采用经过验证的方法，围绕你的目标、系统和工作流程构建所需能力。":
        "前线部署工程师带来 czon 企业版、可复用的工程成果，以及与产品和研究团队的直接联系。我们会在适用时调整并采用经过验证的方法，围绕你的目标、系统和工作流程构建所需能力。",
    "OpenAI Presence": "czon 自动任务",
    "技术债务占用了工程师原本可以用于新开发工作的时间。可复用的 Codex 工作流程帮助团队理解旧系统、规划迁移并实施变更，工程师可以审查这些变更，并对照系统现有行为进行测试。":
        "技术债务占用了工程师原本可以用于新开发工作的时间。可复用的 czon 技能帮助团队理解旧系统、规划迁移并实施变更，工程师可以审查这些变更，并对照系统现有行为进行测试。",
    # 探索更多：原页是关于 OpenAI 及其员工的报道，换成 czon 自己的资料
    "OpenAI 前线部署工程师的角色：我们如何解决企业客户的问题": "czon 企业版：成长型组织的 AI Native 企业平台",
    "走近 OpenAI 前线部署工程师": "czon 轻量版：10 人以下团队的 AI 工作台",
    "Engineering Leadership": "产品",
    "使用 Codex 构建自我改进的税务智能体": "AI Native 组织的六项基础能力",
    "技术博客": "能力",
    "对话 OpenAI 前线部署工程负责人 Colin Jarvis": "从一线到管理层的典型场景",
    "Altimeter": "场景",
    "OpenAI 以深度协作推动 AI 服务企业，这场行动成败攸关": "信创与开源：每一层都可以选国产",
    "CIO Journal": "信创",
    "推出 OpenAI Presence": "AI Native 组织：从个体使用 AI，走向组织的能力",
    "与 OpenAI 的 Colin Jarvis 深入探讨：为什么前线部署工程师将成为智能体 AI 的关键": "czon 轻量版源码",
    "The Edge Singapore": "GitHub",
    "OpenAI 的税务智能体向专家学习": "AI Native 组织常用术语",
    "The Neuron": "术语",
    # 常见问题：DeployCo 是别家公司，换成 czon 驻场的对应问题
    "什么是 DeployCo？": "驻场小组由哪些人组成？",
    "DeployCo 是 OpenAI 旗下专注于企业业务、独立运营的子公司。它将技术团队直接派驻到企业中，致力于弥合 AI 试验与企业全面生产应用之间的差距。":
        "一个试点通常由一名全程驻场的智能体工程师牵头，业务顾问与数据工程师各约半人，企业业务骨干每周投入约 4 小时。驻场小组直接进入企业，致力于弥合 AI 试验与企业全面生产应用之间的差距。",
    "DeployCo 与 OpenAI 前线部署工程师之间是什么关系？": "前线部署工程和 czon 企业版是什么关系？",
    "OpenAI 与 OpenAI DeployCo 携手，将 OpenAI 技术转化为业务价值。OpenAI 前线部署工程师将客户项目与 OpenAI 的产品和研究团队连接起来，DeployCo 则提供额外的工程和部署力量，支持规模化落地。":
        "前线部署工程把 czon 企业版转化为业务价值。czon 前线部署工程师将客户项目与 czon 的产品和研究团队连接起来，czon 企业版则提供六项基础能力，支持规模化落地。",
    # 页脚
    "OpenAI © 2015–2026": "知远驭盛 © 2026",
}
# 案例数字（按原页顺序：55% / 6× / 80% / 50% / 15,000 及其说明）
CASES = [
    ("55%", "40 → 2", "的客户对话无需转交人工处理，让客服团队能专注于复杂问题。", "分钟，每笔付款审批所需时间；依据由 AI 整理成决策简报。"),
    ("6×", "27 → 5", "客户参与度提升，化学品用量最多减少 70%", "夜间事项由 AI 先处理，只有 5 件需要本人决定"),
    ("80%", "07:30", None, None),
    ("50%", "3 / 3", "纳税申报表处理吞吐量增幅，起草准确率高达 97%", "项目周会上的承诺，到期全部核验闭环"),
    ("15,000", "42 人", "需要进行现代化改造并加强安全保障的系统", "各用本人账号运行应收提醒，只看本人负责的客户"),
]

# 页脚：别家产品条目
FOOT_ITEMS = {
    "GPT-6.3 Astra": ("数据主权", V2 + "capabilities.html#cap1"), "GPT-6.2": ("身份与权限", V2 + "capabilities.html#cap2"),
    "GPT-6.1 Sol": ("系统连接", V2 + "capabilities.html#cap3"), "GPT-6 Astra": ("决策支持", V2 + "capabilities.html#cap4"),
    "ChatGPT": ("czon 企业版", V2 + "enterprise.html"), "ChatGPT Business": ("czon 轻量版", V2 + "lite.html"),
    "ChatGPT Enterprise": None, "ChatGPT for Education": None, "Codex": None, "dot": None, "Apps SDK": None,
}
FOOT_HEAD = {"最新进展": "六项基础能力"}

LOGO_FILES = {"amgen": "avic.svg", "tmobile": "xjtu.png", "bbva": "china-railway.svg", "morgan": "hollysys.svg",
              "john-deere": "xjtu.png", "hp-official": "china-railway.svg", "american-express": "hollysys.svg", "thrive": "avic.svg"}
# 轮播按位置排：五家客户，任何时刻都不重复。
# 手机 4 个位置各在两家之间轮换（每格 6 张）；桌面 5 个位置各轮换 4 家（每格 4 张），每一轮五家各出现一次
_A, _B, _C, _D, _E = "avic.svg", "hollysys.svg", "xjtu.png", "china-railway.svg", "yuanjie.png"
_F = [_A, _B, _C, _D, _E]
LOGO_SEQ = ([_A, _E] * 3 + [_B, _C] * 3 + [_C, _D] * 3 + [_D, _A] * 3
            + [_F[(k + t) % 5] for k in range(5) for t in range(4)])
LOGO_AR = {"avic.svg": (1, 1), "hollysys.svg": (217, 47), "xjtu.png": (324, 84), "china-railway.svg": (200, 230), "yuanjie.png": (163, 63)}

BADGE = '<img src="../assets/badge.svg" alt="" width="24" height="24" style="height:24px;width:24px;display:block">'


def esc(t):
    return html.escape(t, quote=False)


def build():
    s = (SRC / "index.html").read_text()

    # 页面信息
    s = re.sub(r"<title>.*?</title>", "<title>前线部署工程 | czon</title>", s, flags=re.S)
    s = re.sub(r'<meta (?:name|property)="(?:og:|twitter:)[^"]*"[^>]*>', "", s)
    s = re.sub(r'<link rel="(?:icon|apple-touch-icon|shortcut icon)[^>]*>', "", s)
    s = s.replace("</head>", '<meta name="robots" content="noindex"><link rel="icon" href="../assets/mark.svg" type="image/svg+xml">'
                  '<style>:root{--font-sans:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei","Helvetica Neue",Arial,sans-serif}'
                  'html,body{font-family:var(--font-sans)}</style></head>', 1)


    # 广告条星空图：原页写在 CSS 变量里，相对路径会按样式文件位置解析而失效，直接写到元素上
    s = re.sub(r'(style="--banner-image:url\(&quot;([^&]+)&quot;\)"><a )', lambda m: m.group(1) + f'style="background-image:url(&quot;{m.group(2)}&quot;)" ', s, count=1)

    # 1. 页头 logo
    s = re.sub(r'(<a aria-label=")OpenAI 主页("[^>]*href=")[^"]*("[^>]*><span[^>]*>)<svg[^>]*viewBox="0 0 156 154".*?</svg>',
               r'\1czon 主页\2index.html\3' + BADGE, s, count=1, flags=re.S)
    s = re.sub(r'<svg[^>]*viewBox="45\.628 8\.625 99\.031 23\.375".*?</svg>',
               '<span style="font-size:19px;font-weight:600;letter-spacing:-.02em;line-height:1">czon</span>', s, count=1, flags=re.S)

    # 轮播：所有位置同时切换（错开切换会在瞬间出现两个相同 logo）
    s = s.replace("}, 3000); }, si * 180);", "}, 3000); }, 0);", 1)
    # 2. 首屏 logo 墙
    seq = list(LOGO_SEQ)

    def logo(m):
        label = m.group(1).lower()
        f = seq.pop(0) if seq else next((v for k, v in LOGO_FILES.items() if k in label.replace(" ", "-")), "avic.svg")
        w, h = LOGO_AR[f]
        width = min(130, round(30 * w / h))
        return (f'<div role="img" aria-label="" class="relative max-w-full" style="width:min({width}px, 100cqw);aspect-ratio:{w} / {h}">'
                f'<div class="absolute size-full" style="width:100%;height:100%;left:0;top:0"><div class="absolute size-full bg-primary-100" '
                f'style="mask-image:url(&quot;../assets/clients/{f}&quot;);-webkit-mask-image:url(&quot;../assets/clients/{f}&quot;);mask-repeat:no-repeat;mask-position:center;mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;-webkit-mask-size:contain">')
    s = re.sub(r'<div role="img" aria-label="([^"]*)" class="relative max-w-full" style="[^"]*"><div class="absolute size-full" style="[^"]*"><div class="absolute size-full bg-primary-100" style="[^"]*">', logo, s)
    s = re.sub(r'role="group" tabindex="0" aria-label="[^"]*"', 'role="group" tabindex="0" aria-label="客户"', s)

    # 3. 客户案例：去掉别家客户 logo，换数字
    b0, b1 = s.index(">我们的合作客户<"), s.index(">推动进展的平台支撑<")
    seg = s[b0:b1]
    seg = re.sub(r'<div class="absolute inset-0 bg-primary-100 grayscale" style="mask-image:[^"]*"[^>]*></div>', "", seg)
    seg = re.sub(r'<div class="relative flex aspect-2\.5/1[^"]*"[^>]*>\s*</div>', "", seg)
    for old, new, old_d, new_d in CASES:
        seg = seg.replace(f">{old}<", f">{new}<", 1)
        if old_d and new_d:
            seg = re.sub(r">\s*" + re.escape(esc(old_d)) + r"\s*<", f">{esc(new_d)}<", seg, count=1)
    s = s[:b0] + seg + s[b1:]

    # 4. 页脚
    f0, f1 = s.index("<footer"), s.index("</footer>") + 9
    foot = s[f0:f1]
    for k, v in FOOT_ITEMS.items():
        pat = r'<li[^>]*><a[^>]*>' + re.escape(k) + r'(?:<svg.*?</svg>)?(?:<span[^>]*>[^<]*</span>)?</a></li>'
        if v is None:
            foot = re.sub(pat, "", foot, count=1, flags=re.S)
        else:
            foot = re.sub(pat, lambda m: re.sub(r'href="[^"]*"', f'href="{v[1]}"', m.group(0).replace(f">{k}<", f">{v[0]}<", 1), count=1), foot, count=1, flags=re.S)
    for k, v in FOOT_HEAD.items():
        foot = foot.replace(f">{k}<", f">{v}<")
    s = s[:f0] + foot + s[f1:]

    # 5. 文字替换
    def tx(m):
        raw = m.group(1)
        key = html.unescape(raw).strip()
        if key in T:
            return ">" + raw[:len(raw) - len(raw.lstrip())] + esc(T[key]) + "<"
        if "OpenAI" in key:
            return ">" + esc(html.unescape(raw).replace("OpenAI", "czon")) + "<"
        return m.group(0)
    head, body = s[:s.index("<body")], s[s.index("<body"):]
    body = re.sub(r">([^<>]+)<", tx, body)
    body = re.sub(r'(aria-label|alt|title|placeholder)="([^"]*)"', lambda m: f'{m.group(1)}="' + m.group(2).replace("OpenAI", "czon") + '"', body)
    head = re.sub(r'(<meta name="description" content=")([^"]*)"', lambda m: m.group(1) + m.group(2).replace("OpenAI", "czon") + '"', head)
    s = head + body

    # 6. 链接：不指向原站
    links = {
        "正式推出": V2 + "enterprise.html",
    }
    s = re.sub(r'href="https://openai\.com/zh-Hans-CN/index/introducing-gpt-6-3-astra/"', f'href="{V2}enterprise.html"', s)
    s = re.sub(r'href="https://openai\.com/(?:zh-Hans-CN/)?contact-sales/?"', f'href="{BOOK}"', s)
    more = [V2 + "enterprise.html", V2 + "lite.html", V2 + "capabilities.html", V2 + "scenarios.html", V2 + "xinchuang.html", "../deck-org/", GH, "../glossary/"]
    m0 = s.index(">探索更多<")
    m1 = s.index(">常见问题<", m0)
    it = iter(more)
    seg = re.sub(r'<a ([^>]*?)href="[^"]*"', lambda m: f'<a {m.group(1)}href="{next(it, "#")}"', s[m0:m1])
    seg = re.sub(r'aria-label="[^"]*"', 'aria-label=""', seg)
    s = s[:m0] + seg + s[m1:]
    s = re.sub(r'href="https?://(?:[a-z0-9-]+\.)*(?:openai\.com|chatgpt\.com|x\.com|youtube\.com|linkedin\.com|instagram\.com|tiktok\.com|discord\.gg|github\.com/openai|t-mobile\.com|wsj\.com|theneurondaily\.com|theedgesingapore\.com|eng-leadership\.com|hitachi\.com|forum\.openai\.com)[^"]*"', 'href="#"', s)
    s = s.replace('href="https://www.youtube.com/watch?v=cBD7_R-Cizg&amp;feature=youtu.be"', 'href="../deck-org/"')
    # 第二屏大图：原视频换成“本月事项流向”动画（docs/web/x/a1.html）；手机上换成竖版
    s, n = re.subn(r'<div class="relative min-h-0 w-full" style="aspect-ratio:16/9"><div class="@container w-full"><div class="relative w-full toc-collision-target rounded-md bg-background" data-video-container="true" style="aspect-ratio:16/9"><img [^>]*><iframe src="https://player\.vimeo\.com/video/1235619942[^"]*"[^>]*></iframe></div>',
                   '<div class="relative min-h-0 w-full czflow" style="aspect-ratio:16/9"><div class="@container w-full"><div class="relative w-full toc-collision-target rounded-md bg-background czflow" style="aspect-ratio:16/9">'
                   '<iframe src="../x/a1.html" style="position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:inherit" title="本月事项流向" loading="lazy"></iframe></div>', s, count=1)
    assert n == 1, "第二屏视频没找到"
    s = s.replace("</head>", "<style>@media (max-width:640px){.czflow{aspect-ratio:800/1150!important}}</style></head>", 1)
    # 页脚备案号（放在版权后面，样式同旁边的“管理 Cookie”）
    s = s.replace('<span>知远驭盛 © 2026</span>', '<span>知远驭盛 © 2026</span><a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener" '
                  'class="inline-flex items-center gap-1 underline decoration-gray-40 underline-offset-[0.125rem] hover:decoration-current dark:decoration-gray-60">陕ICP备2026038840号</a>', 1)
    return s


if __name__ == "__main__":
    out = build()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copytree(SRC / "css", OUT / "css")
    for css in (OUT / "css").glob("*.css"):      # 不发布授权字体
        css.write_text(re.sub(r"@font-face\{[^}]*\}", "", css.read_text()))
    used = set(re.findall(r'(?:src="|url\(&quot;|href=")((?:img|icons)/[^"&#]+)', out))
    for u in used:
        (OUT / u).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(SRC / u, OUT / u)
    (OUT / "index.html").write_text(out)
    left = sorted(set(t for t in re.findall(r">([^<>]*(?:OpenAI|GPT|ChatGPT|Codex|DeployCo|T‑Mobile|BBVA|Colin)[^<>]*)<", out[out.index("<body"):]) if not t.strip().startswith("[")))
    print(OUT / "index.html", len(out), "files:", len(used))
    print("残留：", left)
