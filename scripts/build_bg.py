#!/usr/bin/env python3
"""czon 主视觉：3D 数据星座。

把标志的 7 个节点 + 金色节点放进三维空间，旋转、透视后渲染成有体积、有景深的珠子网络，
周围散布远近不同的小节点。同一个场景换机位、换裁切，得到封面 / 章节 / 结尾 / 内页等背景。

用法：python3 scripts/build_bg.py         # 生成 SVG 场景到 素材/背景/src/
      再用 Chrome 截图成 PNG（见 README）
"""
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "素材" / "背景" / "src"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1920, 1080
CHAIN = ["p7", "p6", "p5", "p4", "p1", "p2", "p3", "g"]
INNER = [("p2", "p4"), ("p1", "p5"), ("p3", "p1"), ("p4", "p6"), ("p5", "p7"), ("p2", "p6"), ("p2", "g"), ("p5", "g")]
SIZE = {"p3": 40, "p2": 37, "p1": 39, "p4": 39, "p5": 37, "p6": 37, "p7": 33, "g": 54}

THEMES = {
    "dark": dict(bg0="#1C3170", bg1="#0B1638", bg2="#050A1C",
                 s0="#FFFFFF", s1="#E9EDF6", s2="#A3B0CF", s3="#33457A", rim="#7FA2FF",
                 line="#CFD8F0", chain="#E9EDF6", field=.55),
    "light": dict(bg0="#FFFFFF", bg1="#EEF1F7", bg2="#DCE2EE",
                  s0="#FFFFFF", s1="#F4F6FA", s2="#C9D1E2", s3="#8A97B6", rim="#FFFFFF",
                  line="#8A97B6", chain="#B4BED4", field=.45),
}


def rot(p, ax, ay, az=0.0):
    x, y, z = p
    # 绕 y
    c, s = math.cos(ay), math.sin(ay)
    x, z = x * c + z * s, -x * s + z * c
    # 绕 x
    c, s = math.cos(ax), math.sin(ax)
    y, z = y * c - z * s, y * s + z * c
    # 绕 z
    c, s = math.cos(az), math.sin(az)
    x, y = x * c - y * s, x * s + y * c
    return x, y, z


def scene(name, theme="dark", cx=1300, cy=520, scale=0.95, ax=-0.18, ay=0.62, az=-0.05,
          focus=0.0, dof=0.012, field_n=46, seed=7, glow=1.0, bloom=(None, None), vignette=True, extra=""):
    T = THEMES[theme]
    rnd = random.Random(seed)
    D = 2400.0

    def proj(p):
        x, y, z = rot(p, ax, ay, az)
        k = D / (D + z)
        return cx + x * k * scale, cy + y * k * scale, z, k

    # 标志节点：z 方向给一点起伏，让 C 有体积
    nodes = {}
    zoff = {"p7": 120, "p6": 60, "p5": -40, "p4": -120, "p1": -90, "p2": 10, "p3": 80, "g": 140}
    for n in CHAIN:
        px, py = L.P[n]
        nodes[n] = proj(((px - 500) * 1.0, (py - 500) * 1.0, zoff[n]))

    # 周围的远近小节点
    field = []
    for _ in range(field_n):
        r = rnd.uniform(380, 1500)
        a = rnd.uniform(0, 2 * math.pi)
        p3 = (math.cos(a) * r * 1.25, math.sin(a) * r * .75, rnd.uniform(-900, 1300))
        field.append((proj(p3), rnd.uniform(.25, .75)))

    defs = [f'''<radialGradient id="bg" cx="{cx / W:.3f}" cy="{cy / H:.3f}" r="1.05">
<stop offset="0" stop-color="{T['bg0']}"/><stop offset=".45" stop-color="{T['bg1']}"/><stop offset="1" stop-color="{T['bg2']}"/></radialGradient>
<radialGradient id="sph" cx=".5" cy=".5" fx=".33" fy=".3" r=".62">
<stop offset="0" stop-color="{T['s0']}"/><stop offset=".38" stop-color="{T['s1']}"/><stop offset=".8" stop-color="{T['s2']}"/><stop offset="1" stop-color="{T['s3']}"/></radialGradient>
<radialGradient id="rim" cx=".5" cy=".5" fx=".62" fy=".7" r=".55">
<stop offset=".72" stop-color="{T['rim']}" stop-opacity="0"/><stop offset=".97" stop-color="{T['rim']}" stop-opacity=".55"/><stop offset="1" stop-color="{T['rim']}" stop-opacity="0"/></radialGradient>
<radialGradient id="gold" cx=".5" cy=".5" fx=".36" fy=".32" r=".62">
<stop offset="0" stop-color="#FFF7DE"/><stop offset=".28" stop-color="#FFD98A"/><stop offset=".65" stop-color="#E9A92E"/><stop offset="1" stop-color="#9A5E0A"/></radialGradient>
<radialGradient id="gglow"><stop offset="0" stop-color="#F4B940" stop-opacity=".75"/><stop offset=".25" stop-color="#E9A92E" stop-opacity=".32"/>
<stop offset=".6" stop-color="#E9A92E" stop-opacity=".08"/><stop offset="1" stop-color="#E9A92E" stop-opacity="0"/></radialGradient>
<radialGradient id="shadow"><stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{.45 if theme == 'dark' else .06}"/></radialGradient>''']
    blur_ids = {}

    def blur(v):
        v = round(min(v, 40), 1)
        if v < .4:
            return ""
        if v not in blur_ids:
            bid = f"b{len(blur_ids)}"
            blur_ids[v] = bid
            defs.append(f'<filter id="{bid}" x="-400%" y="-400%" width="900%" height="900%"><feGaussianBlur stdDeviation="{v}"/></filter>')
        return f' filter="url(#{blur_ids[v]})"'

    def dofb(z, k):
        return abs(z - focus) * dof * k

    body = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    if bloom[0] is not None:
        bloom_op = .35 if theme == "light" else .14
        body.append(f'<circle cx="{bloom[0]}" cy="{bloom[1]}" r="900" fill="url(#gglow)" opacity="{bloom_op}"/>')

    # 远景小节点之间的细线
    pts = [(p, a) for p, a in field]
    for i, ((x1, y1, z1, k1), a1) in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: (pts[j][0][0] - x1) ** 2 + (pts[j][0][1] - y1) ** 2)[1:3]
        for j in near:
            if j < i:
                continue
            (x2, y2, z2, k2), _ = pts[j]
            op = T['field'] * .22 * min(k1, k2)
            body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{T["line"]}" stroke-opacity="{op:.3f}" '
                        f'stroke-width="{1.2 * min(k1, k2):.2f}"{blur(dofb((z1 + z2) / 2, (k1 + k2) / 2) * .6)}/>')

    # 收集所有球体，按深度从远到近画
    spheres = []
    for (x, y, z, k), a in field:
        spheres.append((z, "f", x, y, k, rnd.uniform(9, 22) * scale, a))
    for n, (x, y, z, k) in nodes.items():
        spheres.append((z, n, x, y, k, SIZE[n] * 1.7 * scale, 1.0))

    # 标志的连线（在球后面）：主链粗、内部细
    beams = []
    for a, b in zip(CHAIN, CHAIN[1:]):
        beams.append((a, b, 14, .9, "#E9A92E" if b == "g" else T["chain"]))
    for a, b in INNER:
        beams.append((a, b, 2.4, .35, "#E9A92E" if b == "g" else T["line"]))
    for a, b, w, op, col in beams:
        x1, y1, z1, k1 = nodes[a]
        x2, y2, z2, k2 = nodes[b]
        bl = dofb((z1 + z2) / 2, (k1 + k2) / 2)
        ww = w * scale * (k1 + k2) / 2
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-opacity="{op * .45:.2f}" '
                    f'stroke-width="{ww * 3:.1f}" stroke-linecap="round"{blur(bl + ww * 1.2)}/>')
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-opacity="{op:.2f}" '
                    f'stroke-width="{ww:.1f}" stroke-linecap="round"{blur(bl)}/>')

    for z, n, x, y, k, r, a in sorted(spheres, key=lambda s: -s[0]):
        rr = r * k
        bl = dofb(z, k)
        if n == "g":
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr * 9 * glow:.1f}" fill="url(#gglow)"/>')
            body.append(f'<g{blur(bl)}><circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="url(#gold)"/>'
                        f'<circle cx="{x - rr * .32:.1f}" cy="{y - rr * .36:.1f}" r="{rr * .22:.1f}" fill="#FFFFFF" opacity=".75"/></g>')
            continue
        op = a if n == "f" else 1
        body.append(f'<g opacity="{op:.2f}"{blur(bl)}>'
                    f'<circle cx="{x + rr * .25:.1f}" cy="{y + rr * .35:.1f}" r="{rr * 1.15:.1f}" fill="url(#shadow)"/>'
                    f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="url(#sph)"/>'
                    f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="url(#rim)"/>'
                    f'<ellipse cx="{x - rr * .3:.1f}" cy="{y - rr * .36:.1f}" rx="{rr * .3:.1f}" ry="{rr * .22:.1f}" fill="#FFFFFF" opacity=".35"{blur(rr * .12)}/></g>')
    if vignette:
        body.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    body.append(extra)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
           f'<defs>{"".join(defs)}</defs>{"".join(body)}</svg>')
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    return name


SCENES = [
    # 封面：星座在右侧，金色节点为焦点
    scene("cover-dark", "dark", cx=1330, cy=560, scale=1.0, ax=-.32, ay=.78, az=-.06, focus=140, dof=.016, bloom=(1500, 330)),
    # 章节页：贴近镜头的特写，大球出血、强景深
    scene("chapter-dark", "dark", cx=1500, cy=420, scale=2.6, ax=-.1, ay=.9, az=.15, focus=140, dof=.03, field_n=30, seed=3, glow=.8),
    # 结尾页：居中、稍远
    scene("end-dark", "dark", cx=960, cy=320, scale=.5, ax=-.3, ay=.6, az=-.04, focus=0, dof=.012, field_n=60, seed=11, bloom=(1080, 170)),
    scene("end-light", "light", cx=960, cy=320, scale=.5, ax=-.3, ay=.6, az=-.04, focus=0, dof=.012, field_n=60, seed=11, bloom=(1080, 170)),
    # 内页：只留角落里虚化的星座，几乎看不见
    scene("inner-dark", "dark", cx=2080, cy=1180, scale=1.4, ax=-.1, ay=.7, az=.3, focus=-2000, dof=.012, field_n=24, seed=5, glow=.5),
    # 浅色版：珍珠白
    scene("cover-light", "light", cx=1330, cy=560, scale=1.0, ax=-.32, ay=.78, az=-.06, focus=140, dof=.016, bloom=(1500, 330)),
    scene("chapter-light", "light", cx=1500, cy=420, scale=2.6, ax=-.1, ay=.9, az=.15, focus=140, dof=.03, field_n=30, seed=3, glow=.8),
    scene("inner-light", "light", cx=2080, cy=1180, scale=1.4, ax=-.1, ay=.7, az=.3, focus=-2000, dof=.012, field_n=24, seed=5, glow=.5),
]
print("ok", len(SCENES))
