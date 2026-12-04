#!/usr/bin/env python3
"""生成 czon logo 的几个方向（SVG）以及一张对比预览页。

用法：python3 scripts/build_logo.py
输出：素材/logo/方案/*.svg 和 素材/logo/方案/preview.html
"""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "素材" / "logo" / "方案"
OUT.mkdir(parents=True, exist_ok=True)

INK, PAPER = "#16181D", "#F4F1EA"
RED, RED_D = "#B23F29", "#E3694F"   # 浅底 / 深底用的强调色


def pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


# ---------- 方向 A：节点 C（原稿的规整版） ----------
def mark_a(fg, accent, size=200):
    cx = cy = size / 2
    r = size * 0.36
    sw = size * 0.055
    nr = size * 0.052
    angles = [45 + i * 54 for i in range(6)]   # 45°→315°，6 个节点均分 270°
    pts = [pt(cx, cy, r, a) for a in angles]
    out = []
    for i in range(len(pts) - 2):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        out.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{fg}" stroke-width="{f(sw)}" stroke-linecap="round"/>')
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    out.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{accent}" stroke-width="{f(sw)}" stroke-linecap="round"/>')
    for x, y in pts[:-1]:
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(nr)}" fill="{fg}"/>')
    x, y = pts[-1]
    out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(nr * 1.45)}" fill="{accent}"/>')
    return "\n".join(out)


# ---------- 方向 B：开口的 C（极简） ----------
def mark_b(fg, accent, size=200):
    cx = cy = size / 2
    r = size * 0.33
    sw = size * 0.13
    x1, y1 = pt(cx, cy, r, 40)
    x2, y2 = pt(cx, cy, r, 320)
    arc = (f'<path d="M{f(x1)} {f(y1)} A{f(r)} {f(r)} 0 1 1 {f(x2)} {f(y2)}" '
           f'fill="none" stroke="{fg}" stroke-width="{f(sw)}" stroke-linecap="round"/>')
    dot = f'<circle cx="{f(cx + r + sw * 0.15)}" cy="{f(cy)}" r="{f(sw * 0.62)}" fill="{accent}"/>'
    return arc + "\n" + dot


# ---------- 方向 C：数据流 C（三条弧线，最内一条点亮） ----------
def mark_c(fg, accent, size=200):
    cx = cy = size / 2
    sw = size * 0.06
    out = []
    for k, r in enumerate([size * 0.40, size * 0.29, size * 0.18]):
        col = accent if k == 2 else fg
        x1, y1 = pt(cx, cy, r, 45)
        x2, y2 = pt(cx, cy, r, 315)
        out.append(f'<path d="M{f(x1)} {f(y1)} A{f(r)} {f(r)} 0 1 1 {f(x2)} {f(y2)}" '
                   f'fill="none" stroke="{col}" stroke-width="{f(sw)}" stroke-linecap="round"/>')
    out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(sw * 0.9)}" fill="{accent}"/>')
    return "\n".join(out)


# ---------- 单线字标 zon，与标志同一笔画粗细 ----------
def wordmark_zon(fg, x0, h, sw):
    """从 x0 起画 z、o、n，x 高为 h，返回 (svg, 结束 x)。"""
    w = h * 0.78
    gap = h * 0.42
    y0, y1 = sw / 2, h - sw / 2
    s = []
    x = x0
    s.append(f'<path d="M{f(x)} {f(y0)} H{f(x + w)} L{f(x)} {f(y1)} H{f(x + w)}" fill="none" '
             f'stroke="{fg}" stroke-width="{f(sw)}" stroke-linecap="round" stroke-linejoin="round"/>')
    x += w + gap
    r = (h - sw) / 2
    s.append(f'<circle cx="{f(x + r)}" cy="{f(h / 2)}" r="{f(r)}" fill="none" stroke="{fg}" stroke-width="{f(sw)}"/>')
    x += 2 * r + gap
    rr = w / 2
    s.append(f'<path d="M{f(x)} {f(y1)} V{f(y0 + rr)} A{f(rr)} {f(rr)} 0 0 1 {f(x + w)} {f(y0 + rr)} V{f(y1)}" '
             f'fill="none" stroke="{fg}" stroke-width="{f(sw)}" stroke-linecap="round" stroke-linejoin="round"/>')
    x += w
    return "\n".join(s), x


def svg(body, w, h, bg=None):
    rect = f'<rect width="{f(w)}" height="{f(h)}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}" width="{f(w)}" height="{f(h)}">'
            f"{rect}{body}</svg>")


def c_glyph(key, fg, accent, h, sw):
    """组合版里的字母 c：与 zon 同字高、同笔画。返回 (svg, 宽度)。"""
    r = (h - sw) / 2
    cx, cy = sw / 2 + r, h / 2
    if key == "A":
        pts = [pt(cx, cy, r, 45 + i * 54) for i in range(6)]
        out = []
        for i in range(4):
            (x1, y1), (x2, y2) = pts[i], pts[i + 1]
            out.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{fg}" stroke-width="{f(sw * .8)}" stroke-linecap="round"/>')
        (x1, y1), (x2, y2) = pts[4], pts[5]
        out.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{accent}" stroke-width="{f(sw * .8)}" stroke-linecap="round"/>')
        for x, y in pts[:5]:
            out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(sw * .85)}" fill="{fg}"/>')
        x, y = pts[5]
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(sw * 1.15)}" fill="{accent}"/>')
        return "\n".join(out), cx + r + sw * 1.15
    if key == "B":
        x1, y1 = pt(cx, cy, r, 40)
        x2, y2 = pt(cx, cy, r, 320)
        d = sw * 0.62
        return (f'<path d="M{f(x1)} {f(y1)} A{f(r)} {f(r)} 0 1 1 {f(x2)} {f(y2)}" fill="none" stroke="{fg}" '
                f'stroke-width="{f(sw)}" stroke-linecap="round"/>'
                f'<circle cx="{f(cx + r)}" cy="{f(cy)}" r="{f(d)}" fill="{accent}"/>'), cx + r + d
    r2 = r - sw * 1.9
    out = []
    for rr, col in ((r, fg), (r2, accent)):
        x1, y1 = pt(cx, cy, rr, 45)
        x2, y2 = pt(cx, cy, rr, 315)
        out.append(f'<path d="M{f(x1)} {f(y1)} A{f(rr)} {f(rr)} 0 1 1 {f(x2)} {f(y2)}" fill="none" stroke="{col}" '
                   f'stroke-width="{f(sw)}" stroke-linecap="round"/>')
    return "\n".join(out), cx + r + sw / 2


def lockup(key, fg, accent, bg=None):
    """字标 czon：c 用标志的造型，与 zon 同字高。"""
    h, sw, pad = 100, 15, 20
    c, cw = c_glyph(key, fg, accent, h, sw)
    zon, end = wordmark_zon(fg, cw + h * 0.42, h, sw)
    W = end + pad * 2
    H = h + pad * 2
    return svg(f'<g transform="translate({pad} {pad})">{c}{zon}</g>', W, H, bg)


marks = {"A": ("节点 C", mark_a), "B": ("开口的 C", mark_b), "C": ("数据流 C", mark_c)}
for key, (_, fn) in marks.items():
    (OUT / f"{key}-标志-浅底.svg").write_text(svg(fn(INK, RED), 200, 200), encoding="utf-8")
    (OUT / f"{key}-标志-深底.svg").write_text(svg(fn(PAPER, RED_D), 200, 200, INK), encoding="utf-8")
    (OUT / f"{key}-组合-浅底.svg").write_text(lockup(key, INK, RED), encoding="utf-8")
    (OUT / f"{key}-组合-深底.svg").write_text(lockup(key, PAPER, RED_D, INK), encoding="utf-8")

desc = {
    "A": "保留原稿的想法：数据节点连成 C，最后一段亮起。改成 6 个节点，均分 270°，线宽和节点尺寸统一，亮起的节点放大一档。",
    "B": "把 C 理解成一张张开的嘴：沉默的数据开口，红点就是它说出的第一句话。笔画最少，16px 图标也认得出。",
    "C": "三层弧线代表系统里一层层的数据，最内层亮起并汇聚到中心一点：数据从沉默到行动。",
}

rows = []
for key, (name, fn) in marks.items():
    rows.append(f"""
<section>
<h2>方向 {key} · {name}</h2>
<p>{desc[key]}</p>
<div class="row">
  <div class="tile light">{svg(fn(INK, RED), 200, 200)}</div>
  <div class="tile dark">{svg(fn(PAPER, RED_D), 200, 200)}</div>
  <div class="lock light">{lockup(key, INK, RED)}</div>
  <div class="lock dark">{lockup(key, PAPER, RED_D)}</div>
  <div class="small light">
    <div>{svg(fn(INK, RED), 200, 200).replace('width="200" height="200"', 'width="64" height="64"')}</div>
    <div>{svg(fn(INK, RED), 200, 200).replace('width="200" height="200"', 'width="32" height="32"')}</div>
    <div>{svg(fn(INK, RED), 200, 200).replace('width="200" height="200"', 'width="16" height="16"')}</div>
  </div>
</div>
</section>""")

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon logo 方案</title>
<style>
body{{margin:0;padding:48px 56px;background:#ECE8DF;color:{INK};font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;width:1700px;}}
h1{{font-size:32px;margin:0 0 4px;}} .lead{{color:#55524C;margin:0 0 32px;font-size:16px;}}
section{{margin-bottom:40px;}} h2{{font-size:22px;margin:0 0 6px;}} section p{{margin:0 0 16px;color:#55524C;font-size:15px;}}
.row{{display:flex;gap:16px;align-items:stretch;}}
.tile,.lock,.small{{border-radius:6px;display:flex;align-items:center;justify-content:center;}}
.tile{{width:220px;height:220px;}} .tile svg{{width:180px;height:180px;}}
.lock{{width:470px;height:220px;}} .lock svg{{width:380px;height:auto;}}
.small{{width:220px;height:220px;flex-direction:row;gap:18px;}}
.light{{background:{PAPER};}} .dark{{background:{INK};}}
</style></head><body>
<h1>czon logo · 优化方向</h1>
<p class="lead">每个方向依次是：浅底标志 / 深底标志 / 浅底组合 / 深底组合 / 64·32·16px 小尺寸。强调色统一为演示稿的朱砂红。</p>
{''.join(rows)}
</body></html>"""
(OUT / "preview.html").write_text(page, encoding="utf-8")
print("已生成", sorted(p.name for p in OUT.iterdir()))
