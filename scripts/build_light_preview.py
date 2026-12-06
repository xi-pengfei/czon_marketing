#!/usr/bin/env python3
"""效果页：渐变页的光（第二轮）。每个方案对应一个明确的参照，不改动正式演示 deck/。

    python3 scripts/build_light_preview.py
输出：docs/vi/light/（每个方案一套可翻页的试样；截图由无头浏览器另外生成：{key}-{1..3}.jpg）
"""
import json
import math
import pathlib
import shutil
import sys
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck"
OUT = ROOT / "docs" / "vi" / "light"
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def uri(svg):
    return "data:image/svg+xml;utf8," + urllib.parse.quote(svg, safe=" =:/;,'()")


def page_svg(defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" preserveAspectRatio="none">'
            f'<defs>{defs}</defs>{body}</svg>')


def blur(i, sd):
    return f'<filter id="b{i}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>'


def light_css(svg, base=None):
    """把整页光效作为渐变页 ::before 的背景。base 可替换页面底色。"""
    c = ("section.grad::before, section.sky::before, section.gold::before{ left:0; right:0; top:0; width:100%; height:100%; "
         f"transform:none; filter:none; opacity:1; background:url(\"{uri(svg)}\") 0 0/100% 100% no-repeat; }}")
    if base:
        c += f"\nsection.grad, section.sky, section.gold{{ background:var(--grain),{base}; }}"
    return c


def wedge(s, t, w0, w1):
    """从 s 到 t 的楔形：s 端半宽 w0，t 端半宽 w1。"""
    dx, dy = t[0] - s[0], t[1] - s[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    pts = [(s[0] + nx * w0, s[1] + ny * w0), (t[0] + nx * w1, t[1] + ny * w1),
           (t[0] - nx * w1, t[1] - ny * w1), (s[0] - nx * w0, s[1] - ny * w0)]
    return " ".join(f"{f(x)},{f(y)}" for x, y in pts)


def axis_grad(i, s, t, stops):
    st = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return (f'<linearGradient id="a{i}" gradientUnits="userSpaceOnUse" x1="{f(s[0])}" y1="{f(s[1])}" '
            f'x2="{f(t[0])}" y2="{f(t[1])}">{st}</linearGradient>')


def radial(i, stops):
    st = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<radialGradient id="r{i}">{st}</radialGradient>'


# ---------- 甲 · 汇聚：光从左下流向右上，落进标志的金色节点 ----------
# 水印（标志线稿，1300 px）移到让金色节点落在页面 (1640, 250)
NODE = (1590, 740)
G = (810.2, 260.8)                     # 金色节点在标志 1000×1000 坐标里的位置
WM = 1300
wm_left, wm_top = NODE[0] - G[0] * WM / 1000, NODE[1] - G[1] * WM / 1000
S1 = (-160, 1240)
conv_defs = (blur(1, 60) + blur(2, 16) + blur(3, 3)
             + axis_grad(1, S1, NODE, [(0, "#3FA9B8", 0), (.18, "#3FA9B8", .35), (.55, "#4F63D6", .55), (.85, "#6A3BDB", .75), (1, "#C9B8FF", .9)])
             + axis_grad(2, S1, NODE, [(0, "#7FD6E0", 0), (.45, "#8FA0FF", .22), (1, "#E8E0FF", .6)])
             + radial(1, [(0, "#FFF4D6", 1), (.25, "#F4C46B", .55), (1, "#F4C46B", 0)])
             + radial(2, [(0, "#8F6BFF", .55), (.4, "#6A3BDB", .22), (1, "#6A3BDB", 0)]))
conv_body = (f'<circle cx="{NODE[0]}" cy="{NODE[1]}" r="900" fill="url(#r2)"/>'
             f'<polygon points="{wedge(S1, NODE, 300, 10)}" fill="url(#a1)" filter="url(#b1)"/>'
             f'<polygon points="{wedge(S1, NODE, 70, 3)}" fill="url(#a2)" filter="url(#b2)"/>'
             f'<polygon points="{wedge(S1, NODE, 6, 1)}" fill="url(#a2)" opacity=".3" filter="url(#b3)"/>'
             f'<circle cx="{NODE[0]}" cy="{NODE[1]}" r="120" fill="url(#r1)"/>')
conv_css = light_css(page_svg(conv_defs, conv_body)) + (
    f"\nsection.grad::after, section.sky::after, section.gold::after{{ right:auto; left:{f(wm_left)}px; top:{f(wm_top)}px; "
    f"width:{WM}px; height:{WM}px; opacity:.34; "
    f"-webkit-mask-image:radial-gradient(circle 620px at {f(G[0] * WM / 1000)}px {f(G[1] * WM / 1000)}px,#000 0%,rgba(0,0,0,.55) 40%,rgba(0,0,0,.32) 100%); "
    f"mask-image:radial-gradient(circle 620px at {f(G[0] * WM / 1000)}px {f(G[1] * WM / 1000)}px,#000 0%,rgba(0,0,0,.55) 40%,rgba(0,0,0,.32) 100%); }}")

# ---------- 乙 · 体积光：一束有雾感的光从左下射入，越远越散、越淡 ----------
S2, T2 = (-260, 1260), (2150, -120)
vol_defs = (blur(1, 70) + blur(2, 30) + blur(3, 10)
            + axis_grad(1, S2, T2, [(0, "#7FD6E0", .95), (.25, "#4F63D6", .7), (.6, "#6A3BDB", .35), (1, "#6A3BDB", 0)])
            + axis_grad(2, S2, T2, [(0, "#FFFFFF", .55), (.35, "#9FB2FF", .2), (.7, "#9FB2FF", 0)])
            + radial(1, [(0, "#7FD6E0", .7), (.5, "#3FA9B8", .25), (1, "#3FA9B8", 0)]))
rays = ""
for k, (dw, op) in enumerate([(-0.11, .5), (-0.05, .8), (0.0, 1), (0.06, .7), (0.12, .45)]):
    ang = math.atan2(T2[1] - S2[1], T2[0] - S2[0]) + dw
    L = 2900
    t = (S2[0] + L * math.cos(ang), S2[1] + L * math.sin(ang))
    rays += f'<polygon points="{wedge(S2, t, 10, 150)}" fill="url(#a2)" opacity="{op * .5:.2f}" filter="url(#b3)"/>'
vol_body = (f'<polygon points="{wedge(S2, T2, 40, 560)}" fill="url(#a1)" filter="url(#b1)"/>'
            f'<polygon points="{wedge(S2, T2, 20, 240)}" fill="url(#a1)" opacity=".7" filter="url(#b2)"/>'
            + rays + f'<circle cx="{S2[0] + 120}" cy="{S2[1] - 80}" r="520" fill="url(#r1)"/>')
vol_css = light_css(page_svg(vol_defs, vol_body))

# ---------- 丙 · 色场：没有“一道光”，整页是一片光，在下三分之一处有一条发光的地平线 ----------
field_defs = (blur(1, 40) + blur(2, 120)
              + '<linearGradient id="v" x1="0" y1="0" x2="0" y2="1">'
                '<stop offset="0" stop-color="#120930"/><stop offset=".5" stop-color="#1D1150"/>'
                '<stop offset=".7" stop-color="#3A2A9C"/><stop offset=".765" stop-color="#6A5BD8"/>'
                '<stop offset=".8" stop-color="#4F7FC8"/><stop offset=".86" stop-color="#2E2A86"/>'
                '<stop offset="1" stop-color="#160C40"/></linearGradient>'
              + radial(1, [(0, "#9C8CFF", .55), (1, "#9C8CFF", 0)]))
field_body = ('<rect width="1920" height="1080" fill="url(#v)"/>'
              '<ellipse cx="760" cy="826" rx="1100" ry="120" fill="url(#r1)" filter="url(#b2)"/>'
              '<rect x="-100" y="822" width="2120" height="6" fill="#D8D0FF" opacity=".18" filter="url(#b1)"/>')
field_css = light_css(page_svg(field_defs, field_body)) + "\nsection.grad::before, section.sky::before, section.gold::before{ opacity:.96; }"

OPTIONS = [
    ("now", "对照 · 现在的光带", "", "", ""),
    ("converge", "甲 · 汇聚：光落进标志的金色节点", "品牌元素本身就是光源",
     "光从左下（数据）一路收拢，落进右下方标志线稿里那颗金色节点（办成），节点被点亮，周围几条线也随之变亮。光带由宽到窄、由暗到亮，有明确的起点和终点。"
     "这道光只能属于 czon：别家可以抄渐变，抄不走“光落进我们的节点”。与封面标志动画最后金色节点亮起是同一个故事。",
     conv_css),
    ("volume", "乙 · 体积光：有雾感的一束光", "电影摄影里的体积光",
     "像一束光穿过薄雾：光源在左下画外，光柱越往远处越宽、越散、越淡，里面隐约有几缕光线。和现在的光带相比，它有“光源—衰减—散射”的物理逻辑，不再是一条均匀的色带。",
     vol_css),
    ("field", "丙 · 色场：整页是一片光", "James Turrell 的光空间 / Rothko 的色域绘画",
     "不画“一道光”，而是让整页成为一片均匀过渡的色场，只在下三分之一处有一条极柔的发光地平线。最安静、最有艺术感，适合金句页和结尾。",
     field_css),
]

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
slide = {sid: (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]}
pages = [("封面", slide["cover"]), ("开篇", slide["opening"]), ("尾页", slide["end"])]

for key, _, _, _, extra in OPTIONS:
    (OUT / key).mkdir()
    render("czon · 光的试样 " + key, [p for _, p in pages], css + "\n" + extra + "\n", {}, OUT / key / "index.html", [SRC / "assets"])

REFS = [
    ("单一光源，有来处、有去处", "一流的画面里，光总有一个可信的光源和方向；均匀铺开的彩色带子读起来像“装饰”，不像“光”。"),
    ("物理衰减：亮芯、光晕、环境光三层", "真实的光离光源越远越弱、越散。只有一层模糊色块，画面会发“平”、发“塑料”。"),
    ("克制：光只占画面的一小部分", "成熟品牌把渐变当成有含义的元素来用，而不是满版墙纸（参照 Stripe 首页那道斜向的彩色光带）；铺满整页的紫青霓虹，正是现在 AI 产品的通病。"),
    ("光要和品牌有关", "苹果发布会的邀请函常把苹果标志本身做成光和材质。光如果能和自己的标志、自己的故事扣上，就不可替代。"),
    ("质感：细颗粒", "Stripe 做渐变时会调颗粒、模糊和纹理；大面积渐变加细颗粒，投影和印刷都更耐看。"),
]
refs = "".join(f"<li><b>{t}</b>　{d}</li>" for t, d in REFS)
secs = []
for key, title, ref, desc, _ in OPTIONS:
    shots = "".join(f'<figure><a href="{key}/#{n}"><img src="{key}-{n}.jpg" alt=""></a><figcaption>{cap}</figcaption></figure>'
                    for n, (cap, _) in enumerate(pages, 1))
    r = f'<p class="ref">参照：{ref}</p>' if ref else ""
    secs.append(f"""<section><h2>{title}</h2>{r}<p class="note">{desc}</p><div class="shots">{shots}</div>
<p class="note"><a href="{key}/">打开可翻页的试样 →</a>（← → 翻页，F 全屏）</p></section>""")
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · 渐变页的光 · 第二轮</title><style>
body{{margin:0;background:#F7F6FB;color:#1B1630;font-family:"Microsoft YaHei","PingFang SC",SimHei,sans-serif;}}
main{{max-width:1980px;margin:0 auto;padding:40px 48px 80px;}} a{{color:#5B2BC9;}} a.back{{color:#5D5873;text-decoration:none;font-size:15px;}}
h1{{font-size:34px;margin:10px 0 10px;}} section{{border-top:2px solid #1B1630;padding:22px 0 30px;}} h2{{font-size:24px;margin:0 0 6px;}}
.note{{color:#5D5873;font-size:16px;line-height:1.7;margin:6px 0 14px;max-width:1200px;}} .ref{{color:#5B2BC9;font-size:15px;margin:0 0 4px;}}
ol{{color:#1B1630;font-size:16px;line-height:1.9;max-width:1200px;padding-left:22px;margin:4px 0 30px;}} ol b{{color:#1B1630;}} ol li{{color:#5D5873;}}
.shots{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}}
figure{{margin:0;}} figure img{{width:100%;display:block;border-radius:6px;}} figcaption{{color:#5D5873;font-size:14px;margin-top:6px;}}
</style></head><body><main><a class="back" href="../../">← 返回首页</a>
<h1>渐变页的光 · 第二轮</h1>
<p class="note">上一轮只是调了位置和角度，没有参照。这一轮先定原则，再让每个方案对应一个明确的参照。颜色仍用色带四色，底色、颗粒不变。</p>
<ol>{refs}</ol>
{''.join(secs)}</main></body></html>""", encoding="utf-8")
print("ok")
