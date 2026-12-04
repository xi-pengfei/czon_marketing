#!/usr/bin/env python3
"""czon 标志动效：数据信号从最下面的节点出发，一个个点亮，最后金色节点亮起并发出光晕。

动画写成 SVG 内嵌 CSS，网页、电子资料可直接使用。
每个动画元素的进度由 CSS 变量 --t 偏移，便于逐帧截图导出 GIF / MP4。

用法：python3 scripts/build_logo_anim.py
输出：素材/logo/定稿/动效/
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402

OUT = L.OUT.parent / "定稿" / "动效"
OUT.mkdir(parents=True, exist_ok=True)

WHITE, INK, GOLD = "#F2F1EC", "#16181D", "#E9A92E"
SIZES = {"p3": 40, "p2": 37, "p1": 39, "p4": 39, "p5": 37, "p6": 37, "p7": 33}
INNER = [("p2", "p4"), ("p1", "p5"), ("p3", "p1"), ("p4", "p6"), ("p5", "p7"), ("p2", "p6")]
GOLD_LINKS = ["p2", "p5"]
ORDER = ["p7", "p6", "p5", "p4", "p1", "p2", "p3", "g"]   # 信号传递顺序：从最下面的节点到金色节点

T = 7.0          # 一个循环的总时长（秒）
START, STEP = 0.5, 0.34
LIT = {n: START + i * STEP for i, n in enumerate(ORDER)}
TG = LIT["g"]
FADE_S, FADE_E = 5.7, 6.5


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def dist(a, b):
    (x1, y1), (x2, y2) = L.P[a], L.P[b]
    return math.hypot(x2 - x1, y2 - y1)


class Anim:
    def __init__(self, loop):
        self.loop = loop
        self.css = []
        self.n = 0

    def add(self, frames):
        """frames: [(秒, {css 属性})]，返回动画名。不循环时去掉淡出段，停在点亮状态。"""
        if not self.loop:
            frames = [(t, p) for t, p in frames if t <= FADE_S]
        self.n += 1
        name = f"a{self.n}"
        body = []
        for t, props in frames:
            pct = max(0.0, min(100.0, t / T * 100))
            body.append(f"{pct:.3f}%{{{';'.join(f'{k}:{v}' for k, v in props.items())}}}")
        self.css.append(f"@keyframes {name}{{{''.join(body)}}}")
        return name


def build(fg, bg_svg, loop=True, size=1000):
    A = Anim(loop)
    it = "infinite" if loop else "1"

    def style(name):
        return (f'style="animation:{name} {T}s linear {it} both;'
                f'animation-delay:calc(-1 * var(--t, 0s))"')

    s = [bg_svg]
    gx, gy = L.P["g"]

    # 底层：沉默的数据（暗）
    for a, b in zip(ORDER[:-2], ORDER[1:-1]):
        s.append(L.line(a, b, fg, 21, 0.2))
    s.append(L.line("p3", "g", GOLD, 21, 0.25))
    for n, r in SIZES.items():
        x, y = L.P[n]
        s.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{fg}" fill-opacity=".2"/>')
    s.append(f'<circle cx="{f(gx)}" cy="{f(gy)}" r="54" fill="{GOLD}" fill-opacity=".3"/>')

    fade = [(FADE_S, {"opacity": 1}), (FADE_E, {"opacity": 0}), (T, {"opacity": 0})]

    def drawn_line(a, b, color, width, t0, t1, sop=1.0):
        """从 a 画到 b：t0 开始，t1 到达。"""
        ln = dist(a, b)
        name = A.add([(0, {"stroke-dashoffset": f(ln), "opacity": 0}),
                      (t0, {"stroke-dashoffset": f(ln), "opacity": 0}),
                      (t0 + .01, {"stroke-dashoffset": f(ln), "opacity": 1}),
                      (t1, {"stroke-dashoffset": 0, "opacity": 1})] + fade)
        (x1, y1), (x2, y2) = L.P[a], L.P[b]
        return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{color}" stroke-width="{width}" '
                f'stroke-linecap="round" stroke-opacity="{sop}" stroke-dasharray="{f(ln)} {f(ln)}" {style(name)}/>')

    # 光晕：金色节点点亮时绽放，然后轻轻呼吸
    halo = A.add([(0, {"opacity": 0, "transform": "scale(.3)"}),
                  (TG, {"opacity": 0, "transform": "scale(.3)"}),
                  (TG + .55, {"opacity": 1, "transform": "scale(1.15)"}),
                  (TG + 1.1, {"opacity": 1, "transform": "scale(1)"}),
                  (TG + 1.9, {"opacity": 1, "transform": "scale(1.08)"}),
                  (TG + 2.7, {"opacity": 1, "transform": "scale(1)"})] + fade)
    s.append(f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{GOLD}" stop-opacity=".6"/>'
             f'<stop offset=".45" stop-color="{GOLD}" stop-opacity=".24"/>'
             f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>')
    s.append(f'<circle class="c" cx="{f(gx)}" cy="{f(gy)}" r="200" fill="url(#glow)" {style(halo)}/>')

    # 内部细线：节点点亮时，从先亮的一端渐亮到后亮的一端
    for a, b in INNER:
        a, b = sorted((a, b), key=lambda n: LIT[n])
        s.append(drawn_line(a, b, fg, 5, LIT[a], LIT[b], 0.3))
    for a in GOLD_LINKS:
        s.append(drawn_line(a, "g", GOLD, 5, LIT[a], TG, 0.6))

    # 主链：信号沿着节点逐段点亮
    for a, b in zip(ORDER, ORDER[1:]):
        s.append(drawn_line(a, b, GOLD if b == "g" else fg, 21, LIT[a], LIT[b]))

    # 节点：信号到达时点亮并轻轻一跳
    for n in ORDER:
        x, y = L.P[n]
        big = n == "g"
        t = LIT[n]
        name = A.add([(0, {"opacity": 0, "transform": "scale(1)"}),
                      (t, {"opacity": 0, "transform": "scale(1)"}),
                      (t + .12, {"opacity": 1, "transform": f"scale({1.6 if big else 1.4})"}),
                      (t + .45, {"opacity": 1, "transform": "scale(1)"})] + fade)
        r = 54 if big else SIZES[n]
        s.append(f'<circle class="c" cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{GOLD if big else fg}" {style(name)}/>')

    css = ".c{transform-box:fill-box;transform-origin:center}" + "".join(A.css)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="{size}" height="{size}">'
            f"<style>{css}</style>{''.join(s)}</svg>")


BG = {
    "墨黑": (WHITE, f'<rect width="1000" height="1000" fill="{INK}"/>'),
    "夜空渐变": (WHITE, '<defs><radialGradient id="bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#1A2C57"/>'
                    '<stop offset="1" stop-color="#060A17"/></radialGradient></defs><rect width="1000" height="1000" fill="url(#bg)"/>'),
    "白底": (INK, '<rect width="1000" height="1000" fill="#FFFFFF"/>'),
    "透明-深底用": (WHITE, ""),
}
for name, (fg, bg) in BG.items():
    (OUT / f"动效-{name}-循环.svg").write_text(build(fg, bg, True), encoding="utf-8")
    (OUT / f"动效-{name}-播放一次.svg").write_text(build(fg, bg, False), encoding="utf-8")

# 预览页
cards = "".join(f'<figure><img src="动效-{n}-循环.svg"><figcaption>{n} · 循环</figcaption></figure>'
                for n in ("墨黑", "夜空渐变", "白底"))
(OUT / "preview.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon 标志动效</title>
<style>body{{margin:0;padding:40px;background:#DDDAD3;font-family:'PingFang SC',Arial,sans-serif;}}
.g{{display:flex;gap:24px;flex-wrap:wrap;}} figure{{margin:0;}} img{{width:360px;height:360px;display:block;border-radius:8px;}}
figcaption{{margin-top:8px;color:#33312D;}}</style></head><body><h1>czon 标志动效</h1><div class="g">{cards}</div></body></html>""",
                                  encoding="utf-8")
print("ok")
