#!/usr/bin/env python3
"""视觉规范 v3 审查页：去掉 3D，改为“青 → 蓝 → 紫”渐变（参考导航栏与 czon cn 色系），浅色内页 + 标志水印，系统通用字体。

输出：docs/vi/v3/（效果图 PNG + 审查页）
用法：python3 scripts/build_vi_v3.py   （需要本机 Chrome）
"""
import os
import pathlib
import subprocess
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "vi" / "v3"
OUT.mkdir(parents=True, exist_ok=True)
TMP = pathlib.Path(os.environ.get("TMPDIR_EXPLORE", "/tmp")) / "czon_v3"
TMP.mkdir(parents=True, exist_ok=True)
A = ROOT / "deck" / "assets"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# 字体：只用普通电脑自带的字体。Windows = 微软雅黑；Mac = 苹方（装了 Office 的 Mac 也有微软雅黑）；英文数字 = Arial
ZH = "&quot;Microsoft YaHei&quot;,&quot;PingFang SC&quot;,&quot;Heiti SC&quot;,SimHei,sans-serif"
EN = "Arial,&quot;Microsoft YaHei&quot;,&quot;PingFang SC&quot;,sans-serif"

# 三种渐变方案
VARIANTS = {
    "a": dict(name="A · 全谱：青 → 蓝 → 紫", note="与导航栏一致，最明亮、最有活力。",
              grad="linear-gradient(115deg,#58C1CB 0%,#4A89D1 32%,#5B53D9 62%,#7232DF 100%)",
              strip="linear-gradient(90deg,#58C1CB,#4A89D1 35%,#5B53D9 65%,#7232DF)", accent="#6A35D9"),
    "b": dict(name="B · 蓝 → 紫", note="去掉青色，更沉稳；紫色占画面一半以上。",
              grad="linear-gradient(120deg,#3F63D6 0%,#5A4BD8 40%,#6E34DC 70%,#4E1FAE 100%)",
              strip="linear-gradient(90deg,#3F63D6,#5A4BD8 40%,#6E34DC 75%,#4E1FAE)", accent="#6A35D9"),
    "c": dict(name="C · 深紫：渐变的终点色", note="以导航栏最右端的紫为主，向深紫过渡，青蓝只在一角透出，最沉静、最高级。",
              grad="radial-gradient(1200px 900px at 0% 100%,rgba(88,193,203,.35),transparent 60%),"
                   "radial-gradient(1400px 1000px at 100% 0%,#7B3FE6 0%,transparent 70%),"
                   "linear-gradient(135deg,#4A2BB8 0%,#3A1D96 45%,#211058 100%)",
              strip="linear-gradient(90deg,#58C1CB,#5B53D9 30%,#7232DF 60%,#3A1D96)", accent="#5B2BC9"),
}
PAPER = "#F7F6FB"     # 珍珠白，带一点紫
INK = "#1B1630"       # 带紫调的墨色
SUB = "#5D5873"
GOLD = "#F4C46B"


def img(n):
    return f"file://{A / n}"


def shoot(name, html, w=1920, h=1080):
    src = TMP / f"{name}.html"
    src.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;}}"
                   f"*{{-webkit-font-smoothing:antialiased;}}</style></head><body>{html}</body></html>", encoding="utf-8")
    out = OUT / f"{name}.png"
    if out.exists():
        out.unlink()
    p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=3000",
                          f"--window-size={w},{h}", f"--user-data-dir={TMP}/prof", f"--screenshot={out}", f"file://{src}"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        time.sleep(1)
        if out.exists() and out.stat().st_size > 0:
            time.sleep(1)
            break
    p.kill()
    p.wait()
    return out.name


def frame(bg, body, color="#FFFFFF"):
    return (f"<div style=\"position:relative;width:1920px;height:1080px;overflow:hidden;font-family:{ZH};color:{color};"
            f"background:{bg};\">{body}</div>")


def wm(src, style):
    return f"<img src='{img(src)}' style='position:absolute;{style}'>"


def cover(v):
    return frame(v["grad"], f"""
{wm('deco-line.svg', 'width:1500px;right:-330px;top:-260px;opacity:.16;')}
<img src="{img('mark.svg')}" style="position:absolute;left:140px;top:110px;width:92px;">
<div style="position:absolute;left:150px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;">
<p style="margin:0 0 26px;font-family:{EN};font-size:26px;letter-spacing:.3em;opacity:.85;">AI NATIVE · 先人一步</p>
<h1 style="margin:0;font-family:{EN};font-size:150px;font-weight:700;letter-spacing:-.03em;line-height:1;">czon agent</h1>
<p style="margin:34px 0 0;font-size:52px;font-weight:700;letter-spacing:.06em;">企业智能体</p>
<p style="margin:20px 0 0;font-size:34px;opacity:.82;letter-spacing:.04em;">让数据开口，也让它去做事。</p></div>
<p style="position:absolute;left:150px;bottom:80px;margin:0;font-size:22px;letter-spacing:.14em;opacity:.7;">公司及产品介绍 · 2026</p>""")


def chapter(v):
    return frame(v["grad"], f"""
{wm('deco-line.svg', 'width:1100px;right:-120px;bottom:-300px;opacity:.14;')}
<div style="position:absolute;left:150px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;">
<p style="margin:0;font-family:{EN};font-size:220px;font-weight:700;line-height:.9;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:2px rgba(255,255,255,.75);">01</p>
<h2 style="margin:36px 0 0;font-size:96px;font-weight:700;">断层</h2>
<p style="margin:20px 0 0;font-size:34px;opacity:.82;">通用的智能，解决不了具体的企业。</p></div>
<div style="position:absolute;top:56px;right:150px;display:flex;align-items:center;gap:12px;font-family:{EN};font-size:24px;font-weight:700;">
<img src="{img('mark.svg')}" style="width:40px;">czon <span style="font-weight:400;opacity:.75">agent</span></div>""")


def inner(v):
    acc = v["accent"]
    cards = "".join(
        f"<div style='flex:1;background:#FFFFFF;border-radius:18px;padding:36px 34px 38px;box-shadow:0 18px 44px rgba(60,40,140,.08);border:1px solid rgba(90,60,200,.08);'>"
        f"<div style='width:44px;height:4px;border-radius:2px;background:{v['strip']};margin-bottom:22px;'></div>"
        f"<h3 style='margin:0 0 12px;font-size:34px;font-weight:700;color:{INK};'>{t}</h3><p style='margin:0;font-size:23px;line-height:1.7;color:{SUB};'>{d}</p></div>"
        for t, d in [("数据进不来", "业务数据在 ERP、MES、WMS 等系统里，模型看不见。"), ("权限说不清", "谁能查什么、能做什么，模型不知道。"),
                     ("流程走不通", "一次报价、一张凭证要经过多个系统和审批，模型办不完。")])
    return frame(PAPER, f"""
<div style="position:absolute;left:0;right:0;top:0;height:10px;background:{v['strip']};"></div>
{wm('deco-violet.svg', 'width:900px;right:-200px;bottom:-280px;opacity:.07;')}
<div style="position:absolute;top:52px;right:150px;display:flex;align-items:center;gap:12px;font-family:{EN};font-size:24px;font-weight:700;color:{INK};">
<img src="{img('mark-light.svg')}" style="width:40px;">czon <span style="font-weight:400;color:{SUB}">agent</span></div>
<div style="position:absolute;inset:140px 150px 140px;display:flex;flex-direction:column;">
<p style="margin:0 0 24px;font-family:{EN};font-size:22px;font-weight:700;letter-spacing:.24em;color:{acc};">01 · 断层</p>
<h2 style="margin:0 0 22px;font-size:66px;font-weight:700;color:{INK};">通用的智能，解决不了具体的企业。</h2>
<p style="margin:0;font-size:30px;color:{SUB};">大模型读过整个互联网，却没读过你的一张单据。</p>
<div style="flex:1"></div><div style="display:flex;gap:24px;">{cards}</div>
<p style="margin:38px 0 0;font-size:32px;font-weight:700;color:{INK};">企业需要的不是一个更聪明的聊天框，而是一个<span style="color:{acc}">懂规矩、能办事</span>的智能体。</p></div>
<p style="position:absolute;right:150px;bottom:56px;margin:0;font-family:{EN};font-size:20px;color:#9C97AE;letter-spacing:.12em;">03 / 13</p>""", INK)


def end(v):
    return frame(v["grad"], f"""
{wm('deco-line.svg', 'width:1300px;left:50%;top:50%;margin:-700px 0 0 -650px;opacity:.12;')}
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:80px;">
<p style="margin:0;font-size:80px;font-weight:700;letter-spacing:.03em;">数据从不说谎。</p>
<p style="margin:22px 0 0;font-size:80px;font-weight:700;letter-spacing:.03em;">现在，它可以<span style="color:{GOLD}">开口</span>了。</p></div>
<div style="position:absolute;left:150px;right:150px;bottom:70px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(255,255,255,.25);padding-top:30px;">
<img src="{img('lockup-full.svg')}" style="height:84px;"><p style="margin:0;font-size:24px;opacity:.85;">[官网] · [联系方式] · github.com/xi-pengfei/czon_agent</p></div>""")


PAGES = [("cover", "封面", cover), ("chapter", "章节页", chapter), ("inner", "内页（浅色 + 顶部渐变条 + 标志水印）", inner), ("end", "结尾页", end)]
for k, v in VARIANTS.items():
    for pk, _, fn in PAGES:
        shoot(f"{k}-{pk}", fn(v))

# 字体示意：系统字体
SPEC = [("微软雅黑 / 苹方（推荐标准）", ZH, 700, 400), ("黑体（兜底）", "&quot;Heiti SC&quot;,SimHei,sans-serif", 400, 400)]
for i, (lab, fam, hw, bw) in enumerate(SPEC):
    shoot(f"font{i}", f"""<div style="width:1600px;height:460px;box-sizing:border-box;padding:56px 70px;background:{PAPER};color:{INK};font-family:{fam};">
<div style="height:8px;margin:-56px -70px 48px;background:{VARIANTS['c']['strip']};"></div>
<p style="margin:0;font-size:68px;font-weight:{hw};">数据在哪里，智能体就在哪里。</p>
<p style="margin:24px 0 0;font-size:30px;font-weight:{bw};color:{SUB};line-height:1.7;">不迁移数据，不推翻系统。czon 通过技能连接 ERP、MES、WMS 等现有系统，<br>查询、汇总、生成单据、跨系统同步，在一次对话里完成。</p>
<p style="margin:26px 0 0;font-family:Arial,sans-serif;font-size:40px;font-weight:700;color:#5B2BC9;">46% · 2026 · AI Native</p></div>""", 1600, 460)

# 审查页
def row(k, v):
    imgs = "".join(f"<figure><img src='{k}-{pk}.png'><figcaption>{lab}</figcaption></figure>" for pk, lab, _ in PAGES)
    return f"<div class='var'><h3>{v['name']}</h3><p class='n'>{v['note']}</p><div class='four'>{imgs}</div></div>"


(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon 视觉规范 v3 · 待确认</title><style>
body{{margin:0;background:#F4F1EA;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;}}
main{{max-width:1500px;margin:0 auto;padding:44px 32px 90px;}} h1{{font-size:38px;margin:0 0 8px;}}
.lead{{color:#55524C;font-size:17px;line-height:1.8;margin:0 0 26px;}}
section{{border-top:3px solid #16181D;padding:24px 0 40px;}}
h2{{font-size:28px;margin:0 0 6px;}} h2 span{{display:inline-block;background:#16181D;color:#F4F1EA;font-size:15px;padding:4px 10px;border-radius:4px;margin-right:10px;vertical-align:4px;}}
.q{{color:#55524C;font-size:16px;line-height:1.8;margin:0 0 20px;}}
.var{{margin:0 0 34px;}} .var h3{{font-size:22px;margin:0 0 4px;}} .var .n{{color:#55524C;font-size:15px;margin:0 0 12px;}}
.four{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;}}
figure{{margin:0;}} img{{width:100%;display:block;border-radius:6px;box-shadow:0 0 0 1px rgba(0,0,0,.08);}}
figcaption{{color:#7A766E;font-size:13px;margin-top:6px;}}
.sw{{display:flex;height:46px;border-radius:8px;overflow:hidden;margin:8px 0 6px;}} .sw div{{flex:1;}}
.rec{{background:#211058;color:#F4F1EA;border-radius:10px;padding:16px 20px;font-size:16px;line-height:1.8;margin-top:6px;}} .rec b{{color:#F4C46B;}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:24px;}}
table{{border-collapse:collapse;width:100%;font-size:15px;background:#fff;border-radius:8px;overflow:hidden;}} td,th{{border-top:1px solid #E5E1D8;padding:10px 12px;text-align:left;}}
a{{color:#55524C;}}
</style></head><body><main>
<a href="../">← 视觉规范 v1</a>
<h1>视觉规范 v3 · 待你确认</h1>
<p class="lead">按你的意见调整：<b>去掉 3D</b>；底色从深海蓝改为参考导航栏和 czon cn 的 <b>青 → 蓝 → 紫渐变，以紫色收尾</b>；<b>浅色（珍珠白）保留</b>做内页；<b>标志水印</b>保留；<b>字体只用普通电脑自带的</b>。</p>

<section><h2><span>问题 1</span>渐变选哪一种？</h2>
<p class="q">参考色：导航栏从左到右取色 #58C1CB → #4A89D1 → #5B53D9 → #7232DF；czon cn PPT 用的是 #1836B2 宝蓝、#A066CB 紫、#86C7ED 天蓝。三种方案同样四页：封面、章节页、内页、结尾页。内页都是珍珠白，只在顶部有一条渐变色带（学导航栏），右下角是标志水印。</p>
<div class="sw"><div style="background:#58C1CB"></div><div style="background:#4A89D1"></div><div style="background:#5B53D9"></div><div style="background:#7232DF"></div><div style="background:#4E1FAE"></div><div style="background:#211058"></div><div style="background:#F7F6FB"></div><div style="background:#F4C46B"></div></div>
{''.join(row(k, v) for k, v in VARIANTS.items())}
<div class="rec">我的建议：<b>C · 深紫</b>。紫色占主导、青蓝只在角落透出一点，既保留了导航栏的渐变感，又比满屏亮色沉稳，标志的金色节点在紫底上也最出彩。如果觉得太暗，B 是折中。</div>
</section>

<section><h2><span>问题 2</span>字体：只用电脑自带的</h2>
<p class="q">规则：做 PPT 时中文一律用<b>微软雅黑</b>（Windows 自带；Mac 装了 Office 也会带），英文和数字用 <b>Arial</b>；网页上 Mac 自动显示为苹方。万一连雅黑都没有，退到<b>黑体</b>。标志和带字组合里的 czon agent 已转成图形，不受字体影响。</p>
<div class="two"><figure><img src="font0.png"><figcaption>微软雅黑 / 苹方（标准）：标题加粗，正文常规</figcaption></figure>
<figure><img src="font1.png"><figcaption>黑体（兜底）</figcaption></figure></div>
<table style="margin-top:16px;"><tr><th>用途</th><th>中文</th><th>英文 / 数字</th><th>字号（PPT）</th></tr>
<tr><td>封面标题</td><td>微软雅黑 Bold</td><td>Arial Bold</td><td>40–60 pt</td></tr>
<tr><td>页面标题</td><td>微软雅黑 Bold</td><td>Arial Bold</td><td>32–36 pt</td></tr>
<tr><td>导语</td><td>微软雅黑</td><td>Arial</td><td>16 pt</td></tr>
<tr><td>卡片标题 / 正文</td><td>微软雅黑 Bold / 常规</td><td>Arial</td><td>17 pt / 12 pt，行距 1.5</td></tr>
<tr><td>注释、页码</td><td>微软雅黑</td><td>Arial</td><td>10 pt</td></tr></table>
<p class="q" style="margin-top:12px;">注：本页效果图在 Mac 上生成，中文显示为苹方，和 Windows 上的微软雅黑字形非常接近。</p>
</section>

<section><h2><span>已处理</span>新上传的两个文件</h2>
<p class="q">“czon cn.pptx”和启动会截图里有客户名称和人名，已和金蝶模板一样移到本地的 素材/内部资料/（不上传，本机照常可读，我已读取并参考了配色）。</p></section>
</main></body></html>""", encoding="utf-8")
print("ok", OUT)
