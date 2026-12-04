#!/usr/bin/env python3
"""czon 标志第三轮：在原稿（素材/logo/logo.png）的构图上精修。

保留：节点星图式的走线、略带不规则的轮廓、深色底 + 白 + 金黄。
调整：线和节点的粗细比例、节点大小层级、整体居中；
      加入内部互联的细线和金色节点的光晕，表达“数据互联 + 智能”。

用法：python3 scripts/build_logo_v3.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "素材" / "logo" / "方案v3"
OUT.mkdir(parents=True, exist_ok=True)

DARK, LIGHT = "#0E0F13", "#F4F1EA"
WHITE, INK = "#F2F1EC", "#16181D"
GOLD, GOLD_L = "#F3B63F", "#D9961A"   # 深底金 / 浅底金（加深以保证对比度）

# 原稿节点坐标（按原图像素量取），走线顺序：金色端点 → 顶部 → 左侧 → 底部 → 右下末端
RAW = {
    "g": (893, 375), "p3": (598, 220), "p2": (313, 288), "p1": (73, 500),
    "p4": (73, 870), "p5": (313, 1095), "p6": (668, 1128), "p7": (900, 943),
}
CHAIN = ["p3", "p2", "p1", "p4", "p5", "p6", "p7"]

# 归一化到 1000×1000，整体居中
xs = [p[0] for p in RAW.values()]
ys = [p[1] for p in RAW.values()]
k = 0.80
cx0, cy0 = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
P = {n: (485 + (x - cx0) * k, 500 + (y - cy0) * k) for n, (x, y) in RAW.items()}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def line(a, b, color, w, op=1):
    (x1, y1), (x2, y2) = P[a], P[b]
    o = f' stroke-opacity="{op}"' if op < 1 else ""
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{color}" '
            f'stroke-width="{w}" stroke-linecap="round"{o}/>')


def dot(n, r, color):
    x, y = P[n]
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{color}"/>'


def mark(fg, gold, variant, halo=True, heavy=1.0):
    """variant: 1 精修 / 2 互联 / 3 互联 + 光晕更强"""
    s = []
    gx, gy = P["g"]
    if halo and variant >= 2:
        op = 0.22 if variant == 2 else 0.52
        s.append(f'<defs><radialGradient id="h{variant}"><stop offset="0" stop-color="{gold}" stop-opacity="{op}"/>'
                 f'<stop offset=".45" stop-color="{gold}" stop-opacity="{op * .42:.3f}"/>'
                 f'<stop offset="1" stop-color="{gold}" stop-opacity="0"/></radialGradient></defs>')
        s.append(f'<circle cx="{f(gx)}" cy="{f(gy)}" r="{150 if variant == 2 else 235}" fill="url(#h{variant})"/>')
    if variant >= 2:
        # 内部互联：节点之间的细线，像数据之间的关系
        for a, b in [("p2", "p4"), ("p1", "p5"), ("p3", "p1"), ("p4", "p6"), ("p5", "p7"), ("p2", "p6")]:
            s.append(line(a, b, fg, 5, 0.22))
        # 智能：金色节点与内部节点的连接
        for b in (["p2"] if variant == 2 else ["p2", "p5"]):
            s.append(line("g", b, gold, 5, 0.5))
    for a, b in zip(CHAIN, CHAIN[1:]):
        s.append(line(a, b, fg, round(21 * heavy)))
    s.append(line("p3", "g", gold, round(21 * heavy)))
    sizes = {"p3": 40, "p2": 37, "p1": 39, "p4": 39, "p5": 37, "p6": 37, "p7": 33}
    for n, r in sizes.items():
        s.append(dot(n, round(r * heavy), fg))
    s.append(dot("g", round(54 * heavy), gold))
    return "".join(s)


def svg(body, bg=None, size=1000, rounded=False):
    rect = ""
    if bg:
        rx = ' rx="220"' if rounded else ""
        rect = f'<rect width="1000" height="1000"{rx} fill="{bg}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="{size}" height="{size}">'
            f"{rect}{body}</svg>")


def icon(variant, size=1000):
    body = f'<g transform="translate(150 150) scale(0.7)">{mark(WHITE, GOLD, variant)}</g>'
    return svg(body, DARK, size, rounded=True)


names = {1: "精修", 2: "互联", 3: "光芒"}
desc = {
    1: "原稿的构图和走线不动，线与节点的粗细比例接近原稿。节点大小有轻微层级，整体居中；金色节点放大一档，作为视觉焦点。",
    2: "在精修版上加入节点之间若隐若现的细线：数据之间本来就存在关系。金色节点伸出一条淡金色连线接入内部，表示智能把数据连接起来。",
    3: "互联再多一层：金色节点的光晕更强，接入内部的连线增加到两条。智能从这一点向外照亮整张数据网络。",
}

for v, name in names.items():
    (OUT / f"V{v}-{name}-深底.svg").write_text(svg(mark(WHITE, GOLD, v), DARK), encoding="utf-8")
    (OUT / f"V{v}-{name}-浅底.svg").write_text(svg(mark(INK, GOLD_L, v), LIGHT), encoding="utf-8")
    (OUT / f"V{v}-{name}-透明.svg").write_text(svg(mark(WHITE, GOLD, v)), encoding="utf-8")
    (OUT / f"V{v}-{name}-图标.svg").write_text(icon(v), encoding="utf-8")

orig = "../logo.png"
rows = [f"""<section><h2>原稿</h2><p>参照对象。</p><div class="row">
<div class="tile dark"><img src="{orig}" style="width:230px;height:230px;object-fit:contain"></div></div></section>"""]
for v, name in names.items():
    small = "".join(f"<div>{svg(mark(WHITE, GOLD, 1, heavy=1.7 if s <= 32 else 1.2), size=s)}</div>" for s in (64, 32, 16))
    rows.append(f"""<section><h2>V{v} · {name}</h2><p>{desc[v]}</p><div class="row">
<div class="tile dark">{svg(mark(WHITE, GOLD, v), size=250)}</div>
<div class="tile light">{svg(mark(INK, GOLD_L, v), size=250)}</div>
<div class="tile light">{icon(v, 190)}</div>
<div class="tile dark small">{small}</div>
</div></section>""")

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon 标志 · 第三轮</title>
<style>
body{{margin:0;padding:40px 52px;background:#E4E1DA;color:{INK};font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;width:1180px;}}
h1{{font-size:28px;margin:0 0 4px;}} .lead{{color:#55524C;margin:0 0 24px;font-size:15px;}}
section{{margin-bottom:26px;}} h2{{font-size:20px;margin:0 0 4px;}} section p{{margin:0 0 12px;color:#33312D;font-size:14px;line-height:1.6;max-width:1060px;}}
.row{{display:flex;gap:14px;}}
.tile{{width:270px;height:270px;border-radius:6px;display:flex;align-items:center;justify-content:center;gap:18px;}}
.light{{background:{LIGHT};}} .dark{{background:{DARK};}}
</style></head><body>
<h1>czon 标志 · 第三轮（基于原稿）</h1>
<p class="lead">依次是：深底 / 浅底 / App 图标 / 64·32·16px（小尺寸统一用加粗的精修版）。</p>
{''.join(rows)}
</body></html>"""
(OUT / "preview.html").write_text(page, encoding="utf-8")
print("ok")
