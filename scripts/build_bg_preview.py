#!/usr/bin/env python3
"""效果页：渐变页（封面 / 开篇 / 尾页）的背景方案对比。不改动正式演示 deck/。

    python3 scripts/build_bg_preview.py
输出：docs/vi/bg/（每个方案一套可翻页的试样，截图由无头浏览器另外生成：{key}-{1..3}.jpg）
右上角沿用 docs/logo/tagline/a-*.svg（标志在上、一行 AI Native  Data to Done）。
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck"
OUT = ROOT / "docs" / "vi" / "bg"
OUT.mkdir(parents=True, exist_ok=True)
TAG = ROOT / "docs" / "logo" / "tagline"

# 细颗粒（SVG 噪点），叠在最上层，让大面积渐变不发“塑料感”
GRAIN = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .22 0'/></filter>"
         "<rect width='240' height='240' filter='url(%23n)' opacity='.5'/></svg>\")")

BAND = "linear-gradient(90deg,#3FA9B8,#4F63D6 30%,#6A3BDB 62%,#3A1D96)"   # 色带四色，青色压低饱和
# (key, 标题, 说明, 背景, 额外 CSS)
OPTIONS = [
    ("now", "对照 · 现状", "深紫线性渐变，偏暗、偏平。", None, ""),
    ("strip", "对照 · 甲（上一版）", "色带四色满版铺开。鲜明，但整页都在发光，青紫霓虹感强，容易被看成“又一家 AI 公司”。",
     "linear-gradient(28deg,#58C1CB 0%,#5B6BE0 24%,#5B53D9 40%,#7232DF 64%,#3A1D96 86%,#211058 100%)", ""),
    ("band", "甲 1 · 深色底 + 一道斜向光带",
     "参照 Stripe：渐变不当墙纸，而是收成一道有方向的光带，其余是安静的深色。光带从左下（青，数据）斜向右上（紫，办成），对应 Data to Done。叠一层细颗粒，去掉“塑料感”。",
     GRAIN + ",linear-gradient(160deg,#22124F,#140A33)",
     "section.grad::before{ display:block; content:''; position:absolute; left:-15%; width:130%; top:62%; height:42%; "
     "transform:rotate(-11deg); background:" + BAND + "; filter:blur(46px); opacity:.85; z-index:0; }"),
    ("deep", "甲 2 · 满版色带渐变，压暗、降饱和",
     "保留甲的满版和方向，但把整体压暗两档、青色降饱和，只在左下角留一点青。亮度范围收窄后更像“深色里透出的光”，不再是彩虹。加细颗粒。",
     GRAIN + ",radial-gradient(900px 600px at 0% 100%,rgba(63,169,184,.55),transparent 70%),"
     "linear-gradient(28deg,#2B5E8C 0%,#3A3FA8 28%,#3F2499 52%,#2C1574 76%,#150A38 100%)", ""),
    ("edge", "甲 3 · 深色底 + 底边宽色带",
     "最克制：页面是安静的深紫，色带只出现在底边，向上化开约五分之一页。和白色内容页顶部的细色带是同一个元素，一上一下，形成固定的版式语言。IBM、SAP 这类企业软件常用“纯色 + 一个固定品牌元素”的做法。",
     GRAIN + ",linear-gradient(180deg,#22124F,#160B3A)",
     "section.grad::before{ display:block; content:''; position:absolute; left:0; right:0; top:auto; bottom:0; height:300px; "
     "background:" + BAND + "; -webkit-mask-image:linear-gradient(to top,#000 0%,rgba(0,0,0,.55) 35%,transparent 100%); "
     "mask-image:linear-gradient(to top,#000 0%,rgba(0,0,0,.55) 35%,transparent 100%); opacity:.9; z-index:0; }"),
]
for old in ("mesh", "mesh-grain", "aurora"):
    if (OUT / old).exists():
        shutil.rmtree(OUT / old)
    for q in OUT.glob(old + "-[0-9].jpg"):
        q.unlink()

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
slide = {sid: (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]}
cover = slide["cover"].replace("AI NATIVE · 先人一步", "AI Native · Data to Done")
pages = [("封面", cover), ("开篇", slide["opening"]), ("尾页", slide["end"])]

h = float((TAG / "a-浅底.svg").read_text(encoding="utf-8").split('viewBox="')[1].split('"')[0].split()[3])
base_css = css + (f"\n.brand{{ top:28px; right:120px; }} .brand img{{ height:{h * 70 / 270:.1f}px; }}"
                  " .cover-kicker{ letter-spacing:.04em; font-size:30px; }\n")

for key, _, _, bg, extra in OPTIONS:
    d = OUT / key
    if d.exists():
        shutil.rmtree(d)
    d.mkdir()
    tmp = d / "_src_assets"
    shutil.copytree(SRC / "assets", tmp)
    shutil.copyfile(TAG / "a-深底.svg", tmp / "slogan-stack.svg")
    shutil.copyfile(TAG / "a-浅底.svg", tmp / "slogan-stack-light.svg")
    c = base_css + (f"\nsection.grad, section.sky, section.gold{{ background:{bg}; }}\n{extra}\n" if bg else "")
    render("czon · 背景试样 " + key, [p for _, p in pages], c, {}, d / "index.html", [tmp])
    shutil.rmtree(tmp)

STRIP = "linear-gradient(90deg,#58C1CB,#5B53D9 30%,#7232DF 60%,#3A1D96)"
secs = []
for key, title, desc, _, _ in OPTIONS:
    shots = "".join(f'<figure><a href="{key}/#{n}"><img src="{key}-{n}.jpg" alt=""></a><figcaption>{cap}</figcaption></figure>'
                    for n, (cap, _) in enumerate(pages, 1))
    secs.append(f"""<section><h2>{title}</h2><p class="note">{desc}</p><div class="shots">{shots}</div>
<p class="note"><a href="{key}/">打开可翻页的试样 →</a>（← → 翻页，F 全屏）</p></section>""")
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · 渐变页背景 · 效果</title><style>
body{{margin:0;background:#F7F6FB;color:#1B1630;font-family:"Microsoft YaHei","PingFang SC",SimHei,sans-serif;}}
main{{max-width:1980px;margin:0 auto;padding:40px 48px 80px;}} a{{color:#5B2BC9;}} a.back{{color:#5D5873;text-decoration:none;font-size:15px;}}
h1{{font-size:34px;margin:10px 0 10px;}} section{{border-top:2px solid #1B1630;padding:22px 0 30px;}} h2{{font-size:24px;margin:0 0 8px;}}
.note{{color:#5D5873;font-size:16px;line-height:1.7;margin:6px 0 14px;max-width:1200px;}}
.strip{{height:14px;border-radius:7px;background:{STRIP};max-width:900px;margin:6px 0 26px;}}
.shots{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}}
figure{{margin:0;}} figure img{{width:100%;display:block;border-radius:6px;}} figcaption{{color:#5D5873;font-size:14px;margin-top:6px;}}
</style></head><body><main><a class="back" href="../../">← 返回首页</a>
<h1>渐变页背景 · 甲的优化</h1><p class="note">你选了甲（横条同款渐变）。为了不显得“AI 味”过重，参照成熟企业软件品牌的做法做了三个优化方向：渐变收成有方向的光带、整体压暗降饱和、纯色加固定品牌元素；都加了细颗粒。只影响封面、开篇、尾页等渐变页，白色内容页不变。内容页（白底）不变。下面是页面顶部那条色带，作为参照：</p><div class="strip"></div>
{''.join(secs)}</main></body></html>""", encoding="utf-8")
print("ok")
