#!/usr/bin/env python3
"""czon 标志第二轮：不做字母，只做符号，表达“数据互联 + 智能”。

用法：python3 scripts/build_logo_v2.py
输出：素材/logo/方案v2/*.svg 和 preview.html
"""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "素材" / "logo" / "方案v2"
OUT.mkdir(parents=True, exist_ok=True)

INK, PAPER = "#16181D", "#F4F1EA"
RED, RED_D = "#B23F29", "#E3694F"
S = 200          # 画布
C = S / 2        # 中心


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def polar(r, deg):
    a = math.radians(deg)
    return C + r * math.cos(a), C + r * math.sin(a)


# ---------- A 星火：四个数据节点之间，生出一颗星 ----------
def mark_spark(fg, accent):
    out = []
    tip, node_r, node_d = 50, 13, 74
    n, e, s, w = polar(tip, -90), polar(tip, 0), polar(tip, 90), polar(tip, 180)
    k = 0.22  # 控制点离中心的距离比例，决定星的胖瘦
    ctrl = [polar(tip * k, a) for a in (-45, 45, 135, 225)]
    d = (f"M{f(n[0])} {f(n[1])} Q{f(ctrl[0][0])} {f(ctrl[0][1])} {f(e[0])} {f(e[1])} "
         f"Q{f(ctrl[1][0])} {f(ctrl[1][1])} {f(s[0])} {f(s[1])} "
         f"Q{f(ctrl[2][0])} {f(ctrl[2][1])} {f(w[0])} {f(w[1])} "
         f"Q{f(ctrl[3][0])} {f(ctrl[3][1])} {f(n[0])} {f(n[1])} Z")
    out.append(f'<path d="{d}" fill="{accent}"/>')
    for a in (-90, 0, 90, 180):
        x, y = polar(node_d, a)
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(node_r)}" fill="{fg}"/>')
    return "".join(out)


# ---------- B 唤醒：沉默的数据矩阵里，一条路径被点亮 ----------
def mark_awake(fg, accent):
    out = []
    gap = 56
    pos = lambda i, j: (C + (i - 1) * gap, C + (j - 1) * gap)
    path = [(0, 2), (1, 1), (2, 0)]
    x1, y1 = pos(*path[0])
    x2, y2 = pos(*path[-1])
    out.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{fg}" stroke-width="14" stroke-linecap="round"/>')
    for i in range(3):
        for j in range(3):
            x, y = pos(i, j)
            if (i, j) == path[-1]:
                out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="22" fill="{accent}"/>')
            elif (i, j) in path:
                out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="16" fill="{fg}"/>')
            else:
                out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="8" fill="{fg}"/>')
    return "".join(out)


# ---------- C 汇流：三个系统的数据旋转汇入中心，汇成智能 ----------
def mark_flow(fg, accent):
    out = []
    r = 70
    for a in (-90, 30, 150):
        x0, y0 = polar(r, a)
        c1x, c1y = polar(r, a + 55)        # 先沿外圈顺时针走
        c2x, c2y = polar(r * 0.55, a + 110)  # 再旋入中心
        out.append(f'<path d="M{f(x0)} {f(y0)} C{f(c1x)} {f(c1y)} {f(c2x)} {f(c2y)} {f(C)} {f(C)}" fill="none" '
                   f'stroke="{fg}" stroke-width="13" stroke-linecap="round"/>')
        out.append(f'<circle cx="{f(x0)}" cy="{f(y0)}" r="16" fill="{fg}"/>')
    out.append(f'<circle cx="{f(C)}" cy="{f(C)}" r="22" fill="{accent}"/>')
    return "".join(out)


def svg(body, bg=None, rounded=False, size=S):
    rect = ""
    if bg:
        rx = f' rx="{f(S * 0.22)}"' if rounded else ""
        rect = f'<rect width="{S}" height="{S}"{rx} fill="{bg}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{size}" height="{size}">'
            f"{rect}{body}</svg>")


def app_icon(fn, size=S):
    """App 图标：深色圆角方块，标志缩小到 64% 放在中间。"""
    body = f'<g transform="translate({f(C * 0.36)} {f(C * 0.36)}) scale(0.64)">{fn(PAPER, RED_D)}</g>'
    return svg(body, INK, rounded=True, size=size)


marks = {
    "A": ("星火", mark_spark,
          "四个点是企业的数据，它们之间生出一颗星，就是智能。",
          "对应文案：企业的一切，最终都会沉淀为数据。czon，让数据开口。"),
    "B": ("唤醒", mark_awake,
          "九个点是沉默的数据矩阵，一条路径被连通、点亮，终点亮起红色，表示数据开始行动。",
          "对应文案：数据从不说谎，它只是一直沉默。让数据开口，也让它去做事。"),
    "C": ("汇流", mark_flow,
          "三个节点是企业的不同系统，数据顺着同一个方向旋转汇入中心，汇成一个红色的智能核心。",
          "对应文案：数据在哪里，智能体就在哪里。（连接 / 流转）"),
}

for key, (name, fn, _, _) in marks.items():
    (OUT / f"{key}-{name}-彩色-浅底.svg").write_text(svg(fn(INK, RED)), encoding="utf-8")
    (OUT / f"{key}-{name}-彩色-深底.svg").write_text(svg(fn(PAPER, RED_D), INK), encoding="utf-8")
    (OUT / f"{key}-{name}-单色.svg").write_text(svg(fn(INK, INK)), encoding="utf-8")
    (OUT / f"{key}-{name}-图标.svg").write_text(app_icon(fn), encoding="utf-8")

rows = []
for key, (name, fn, idea, copy) in marks.items():
    small = "".join(f"<div>{svg(fn(INK, RED), size=s)}</div>" for s in (64, 32, 16))
    rows.append(f"""
<section>
<h2>方向 {key} · {name}</h2>
<p>{idea}<br><span>{copy}</span></p>
<div class="row">
<div class="tile light">{svg(fn(INK, RED), size=170)}</div>
<div class="tile dark">{svg(fn(PAPER, RED_D), size=170)}</div>
<div class="tile light">{svg(fn(INK, INK), size=170)}</div>
<div class="tile light">{app_icon(fn, 150)}</div>
<div class="tile light small">{small}</div>
</div>
</section>""")

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon 标志 · 第二轮</title>
<style>
body{{margin:0;padding:44px 56px;background:#ECE8DF;color:{INK};font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;width:1240px;}}
h1{{font-size:30px;margin:0 0 4px;}} .lead{{color:#55524C;margin:0 0 28px;font-size:15px;}}
section{{margin-bottom:30px;}} h2{{font-size:21px;margin:0 0 6px;}}
section p{{margin:0 0 14px;color:#33312D;font-size:15px;line-height:1.6;}} section p span{{color:{RED};}}
.row{{display:flex;gap:14px;}}
.tile{{width:220px;height:220px;border-radius:6px;display:flex;align-items:center;justify-content:center;gap:16px;}}
.light{{background:{PAPER};}} .dark{{background:{INK};}}
</style></head><body>
<h1>czon 标志 · 第二轮</h1>
<p class="lead">不做字母，只做符号。每个方向依次是：彩色浅底 / 彩色深底 / 单色 / App 图标 / 64·32·16px。</p>
{''.join(rows)}
</body></html>"""
(OUT / "preview.html").write_text(page, encoding="utf-8")
print("ok")
