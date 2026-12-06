#!/usr/bin/env python3
"""效果页：渐变页那道光带的位置、角度、形状对比。不改动正式演示 deck/。

    python3 scripts/build_light_preview.py
输出：docs/vi/light/（每个方案一套可翻页的试样；截图由无头浏览器另外生成：{key}-{1..3}.jpg）
"""
import json
import pathlib
import shutil
import sys
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck"
OUT = ROOT / "docs" / "vi" / "light"
OUT.mkdir(parents=True, exist_ok=True)

GRAD = ('<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1920" y2="0">'
        '<stop offset="0" stop-color="#3FA9B8"/><stop offset=".3" stop-color="#4F63D6"/>'
        '<stop offset=".62" stop-color="#6A3BDB"/><stop offset="1" stop-color="#3A1D96"/></linearGradient>')


def blur(i, sd):
    return f'<filter id="b{i}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>'


def svg_css(body, defs=""):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" preserveAspectRatio="none">'
         f'<defs>{GRAD}{defs}</defs>{body}</svg>')
    uri = "data:image/svg+xml;utf8," + urllib.parse.quote(s, safe=" =:/;,'()")
    return ("section.grad::before, section.sky::before, section.gold::before{ left:0; right:0; top:0; width:100%; height:100%; "
            f"transform:none; filter:none; opacity:1; background:url(\"{uri}\") 0 0/100% 100% no-repeat; }}")


OPTIONS = [
    ("now", "对照 · 现在的光带",
     "一条较宽的柔光，从左下斜到右上，约 −11°，横穿页面下半部。", ""),
    ("beam", "A · 光束：细亮的芯 + 宽柔光晕",
     "像一束真的光打过来：中间一条细而亮的光芯，外面包一层很宽的柔光。角度略陡（约 −16°），从左下角射出，在右侧三分之一处出画。层次更多，“打光”感更强。",
     svg_css('<path d="M-200 1130 L2120 470" stroke="url(#g)" stroke-width="320" opacity=".55" filter="url(#b1)"/>'
             '<path d="M-200 1130 L2120 470" stroke="url(#g)" stroke-width="70" opacity=".9" filter="url(#b2)"/>'
             '<path d="M-200 1130 L2120 470" stroke="#BFD8FF" stroke-width="6" opacity=".35" filter="url(#b3)"/>',
             blur(1, 90) + blur(2, 22) + blur(3, 4))),
    ("wedge", "B · 扫光：左下窄、右上宽",
     "光从左下角一点射出，越往右越宽，像舞台追光或探照灯扫过。方向感最强，右侧更亮，正好把视线引向右上（办成）。",
     svg_css('<path d="M-60 1100 L1980 300 L1980 800 Z" fill="url(#g)" opacity=".85" filter="url(#b1)"/>'
             '<path d="M-60 1100 L1980 470 L1980 640 Z" fill="url(#g)" opacity=".6" filter="url(#b2)"/>',
             blur(1, 70) + blur(2, 26))),
    ("arc", "C · 弧光：地平线式的弯曲光带",
     "光带弯成一道大弧，从左下贴着底边升起，向右上扬，像日出时地平线的光。比直线柔和、有空间感，也更少见。",
     svg_css('<ellipse cx="1350" cy="2050" rx="1950" ry="1300" fill="none" stroke="url(#g)" stroke-width="260" opacity=".55" filter="url(#b1)"/>'
             '<ellipse cx="1350" cy="2050" rx="1950" ry="1300" fill="none" stroke="url(#g)" stroke-width="60" opacity=".95" filter="url(#b2)"/>',
             blur(1, 80) + blur(2, 18))),
    ("low", "D · 压低、放平，只在底部",
     "光带下移、角度放平（约 −6°），只占页面最下面四分之一，文字区完全是安静的深色。最稳重，像页面的“底座”。",
     svg_css('<path d="M-200 1060 L2120 820" stroke="url(#g)" stroke-width="300" opacity=".8" filter="url(#b1)"/>'
             '<path d="M-200 1060 L2120 820" stroke="url(#g)" stroke-width="60" opacity=".7" filter="url(#b2)"/>',
             blur(1, 70) + blur(2, 20))),
]

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
slide = {sid: (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]}
pages = [("封面", slide["cover"]), ("开篇", slide["opening"]), ("尾页", slide["end"])]

for key, _, _, extra in OPTIONS:
    d = OUT / key
    if d.exists():
        shutil.rmtree(d)
    d.mkdir()
    render("czon · 光带试样 " + key, [p for _, p in pages], css + "\n" + extra + "\n", {}, d / "index.html", [SRC / "assets"])

secs = []
for key, title, desc, _ in OPTIONS:
    shots = "".join(f'<figure><a href="{key}/#{n}"><img src="{key}-{n}.jpg" alt=""></a><figcaption>{cap}</figcaption></figure>'
                    for n, (cap, _) in enumerate(pages, 1))
    secs.append(f"""<section><h2>{title}</h2><p class="note">{desc}</p><div class="shots">{shots}</div>
<p class="note"><a href="{key}/">打开可翻页的试样 →</a>（← → 翻页，F 全屏）</p></section>""")
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · 渐变页光带 · 效果</title><style>
body{{margin:0;background:#F7F6FB;color:#1B1630;font-family:"Microsoft YaHei","PingFang SC",SimHei,sans-serif;}}
main{{max-width:1980px;margin:0 auto;padding:40px 48px 80px;}} a{{color:#5B2BC9;}} a.back{{color:#5D5873;text-decoration:none;font-size:15px;}}
h1{{font-size:34px;margin:10px 0 10px;}} section{{border-top:2px solid #1B1630;padding:22px 0 30px;}} h2{{font-size:24px;margin:0 0 8px;}}
.note{{color:#5D5873;font-size:16px;line-height:1.7;margin:6px 0 14px;max-width:1200px;}}
.shots{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}}
figure{{margin:0;}} figure img{{width:100%;display:block;border-radius:6px;}} figcaption{{color:#5D5873;font-size:14px;margin-top:6px;}}
</style></head><body><main><a class="back" href="../../">← 返回首页</a>
<h1>渐变页光带 · 位置、角度、形状</h1><p class="note">颜色、底色、颗粒都不变，只改那道光。方向都保持从左下（青，数据）到右上（紫，办成）。</p>
{''.join(secs)}</main></body></html>""", encoding="utf-8")
print("ok")
