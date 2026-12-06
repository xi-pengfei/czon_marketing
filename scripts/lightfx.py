"""渐变页光效的共用部件：SVG 光效工具，以及“甲 · 汇聚”（光落进标志的金色节点）的 CSS。"""
import math
import urllib.parse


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
