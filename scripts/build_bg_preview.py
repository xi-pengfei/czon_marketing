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

OPTIONS = [
    ("now", "现状", "深紫线性渐变，左下一点青色、右上一点亮紫，整体偏暗、偏平。", None),
    ("strip", "甲 · 横条同款渐变", "直接用页面顶部色带的四个颜色：青 → 蓝紫 → 紫 → 深紫，从左下斜向右上铺满。和内容页的色带是同一条“光”，整套演示更统一；颜色最鲜明。",
     "linear-gradient(28deg,#58C1CB 0%,#5B6BE0 24%,#5B53D9 40%,#7232DF 64%,#3A1D96 86%,#211058 100%)"),
    ("mesh", "乙 · 晕染（网格渐变）", "深紫底上铺几团柔和的色块：左下青、中间蓝紫、右上亮紫、右下一点品红，边缘互相化开，像水彩晕开。苹果、Stripe 一类发布会常用的效果，有层次但不刺眼。",
     "radial-gradient(900px 700px at 8% 92%,rgba(88,193,203,.85),transparent 70%),"
     "radial-gradient(1200px 900px at 40% 45%,rgba(91,83,217,.85),transparent 70%),"
     "radial-gradient(900px 700px at 92% 8%,rgba(138,63,240,.9),transparent 70%),"
     "radial-gradient(800px 600px at 85% 95%,rgba(176,79,216,.45),transparent 70%),"
     "linear-gradient(135deg,#3A1D96,#211058)"),
    ("mesh-grain", "丙 · 晕染 + 细颗粒", "在乙的基础上叠一层很细的颗粒，近看像磨砂纸、印刷品的质感，大面积渐变不会显得“塑料”。投影和打印都更耐看。",
     None),
    ("aurora", "丁 · 极光", "色块拉成斜向的光带，从左下扫到右上，青、蓝、紫依次过渡，中间留一道亮的“光束”，动感最强。",
     "radial-gradient(1400px 380px at 30% 75%,rgba(88,193,203,.75),transparent 70%),"
     "radial-gradient(1500px 420px at 60% 45%,rgba(91,107,224,.8),transparent 70%),"
     "radial-gradient(1300px 400px at 85% 20%,rgba(150,70,240,.85),transparent 70%),"
     "linear-gradient(160deg,#2A1478,#1A0C4A)"),
]
mesh = dict((k, b) for k, _, _, b in OPTIONS)["mesh"]
OPTIONS[3] = OPTIONS[3][:3] + (GRAIN + "," + mesh,)
# 极光的光带加旋转：用一个斜向的线性渐变叠在上面模拟光束
OPTIONS[4] = OPTIONS[4][:3] + ("linear-gradient(28deg,transparent 30%,rgba(255,255,255,.08) 46%,transparent 58%)," + OPTIONS[4][3],)

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
slide = {sid: (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]}
cover = slide["cover"].replace("AI NATIVE · 先人一步", "AI Native · Data to Done")
pages = [("封面", cover), ("开篇", slide["opening"]), ("尾页", slide["end"])]

h = float((TAG / "a-浅底.svg").read_text(encoding="utf-8").split('viewBox="')[1].split('"')[0].split()[3])
base_css = css + (f"\n.brand{{ top:28px; right:120px; }} .brand img{{ height:{h * 70 / 270:.1f}px; }}"
                  " .cover-kicker{ letter-spacing:.04em; font-size:30px; }\n")

for key, _, _, bg in OPTIONS:
    d = OUT / key
    if d.exists():
        shutil.rmtree(d)
    d.mkdir()
    tmp = d / "_src_assets"
    shutil.copytree(SRC / "assets", tmp)
    shutil.copyfile(TAG / "a-深底.svg", tmp / "slogan-stack.svg")
    shutil.copyfile(TAG / "a-浅底.svg", tmp / "slogan-stack-light.svg")
    c = base_css + (f"\nsection.grad, section.sky, section.gold{{ background:{bg}; }}\n" if bg else "")
    render("czon · 背景试样 " + key, [p for _, p in pages], c, {}, d / "index.html", [tmp])
    shutil.rmtree(tmp)

STRIP = "linear-gradient(90deg,#58C1CB,#5B53D9 30%,#7232DF 60%,#3A1D96)"
secs = []
for key, title, desc, _ in OPTIONS:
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
<h1>渐变页背景 · 效果</h1><p class="note">封面、开篇、尾页等渐变页的背景对比。内容页（白底）不变。下面是页面顶部那条色带，作为参照：</p><div class="strip"></div>
{''.join(secs)}</main></body></html>""", encoding="utf-8")
print("ok")
