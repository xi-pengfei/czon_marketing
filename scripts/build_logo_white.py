#!/usr/bin/env python3
"""保留白色节点，让 logo 在白纸上也能显示的几种做法。

用法：python3 scripts/build_logo_white.py
输出：素材/logo/方案v3/白色节点/*.svg、preview.html
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402

OUT = L.OUT / "白色节点"
OUT.mkdir(parents=True, exist_ok=True)

WHITE, INK, GOLD = "#F2F1EC", "#16181D", "#E9A92E"
SIZES = {"p3": 40, "p2": 37, "p1": 39, "p4": 39, "p5": 37, "p6": 37, "p7": 33}
INNER = [("p2", "p4"), ("p1", "p5"), ("p3", "p1"), ("p4", "p6"), ("p5", "p7"), ("p2", "p6")]


def outlined(outline, ow, inner_col):
    """白色节点 + 描边。ow = 描边宽度。"""
    s = []
    gx, gy = L.P["g"]
    s.append(f'<defs><radialGradient id="hw"><stop offset="0" stop-color="{GOLD}" stop-opacity=".34"/>'
             f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>')
    s.append(f'<circle cx="{L.f(gx)}" cy="{L.f(gy)}" r="190" fill="url(#hw)"/>')
    for a, b in INNER:
        s.append(L.line(a, b, inner_col, 5, 0.28))
    for b in ("p2", "p5"):
        s.append(L.line("g", b, GOLD, 5, 0.55))
    # 描边层：比白色层宽一圈
    for a, b in zip(L.CHAIN, L.CHAIN[1:]):
        s.append(L.line(a, b, outline, 21 + 2 * ow))
    for n, r in SIZES.items():
        s.append(L.dot(n, r + ow, outline))
    # 白色层
    for a, b in zip(L.CHAIN, L.CHAIN[1:]):
        s.append(L.line(a, b, WHITE, 21))
    for n, r in SIZES.items():
        s.append(L.dot(n, r, WHITE))
    s.append(L.line("p3", "g", GOLD, 21))
    s.append(L.dot("g", 54, GOLD))
    return "".join(s)


def badge(shape):
    """白色 logo 放在深色徽章里。"""
    inner = f'<g transform="translate(170 170) scale(0.66)">{L.mark(WHITE, GOLD, 3)}</g>'
    if shape == "circle":
        bg = f'<circle cx="500" cy="500" r="470" fill="{INK}"/>'
    else:
        bg = f'<rect x="30" y="30" width="940" height="940" rx="210" fill="{INK}"/>'
    return bg + inner


OPTIONS = [
    ("白 + 深色细描边", lambda: outlined(INK, 6, INK),
     "节点和线保持白色，外面加一圈很细的深色描边。白纸上看起来像精致的线稿，深底上描边几乎看不出，仍是白色。"),
    ("白 + 太空灰描边", lambda: outlined("#7A7F8A", 6, "#7A7F8A"),
     "描边换成太空灰，白纸上更柔和、更低调；深底上同样以白色为主。"),
    ("深色徽章（圆角方）", lambda: badge("rect"),
     "白色 logo 不变，放进一个深色圆角方块里，白纸上用这个“章”。很多科技品牌在浅色场合这样处理。"),
    ("深色徽章（圆形）", lambda: badge("circle"),
     "同上，圆形徽章，更像一枚印章，适合名片、文档页眉。"),
    ("反色版", lambda: L.mark(INK, GOLD, 3),
     "白纸上把白色换成深色（墨黑），深底上仍用白色。形状完全一样，只换颜色。这是最常见的做法：一个 logo、两个颜色版本。"),
]

rows = []
for i, (name, fn, desc) in enumerate(OPTIONS, 1):
    body = fn()
    (OUT / f"{i}-{name}.svg").write_text(L.svg(body), encoding="utf-8")
    def pick(bg):  # 反色版：深底上用白色
        return L.mark(WHITE, GOLD, 3) if name == "反色版" and bg in ("#26282D", "#0E0F13") else body
    tiles = "".join(f'<div class="cell"><div class="tile" style="background:{bg}">{L.svg(pick(bg), size=250)}</div>'
                    f'<div class="cap">{bn}</div></div>'
                    for bn, bg in (("白纸", "#FFFFFF"), ("米白", "#F4F1EA"), ("太空灰底", "#26282D"), ("黑底", "#0E0F13")))
    rows.append(f"<section><h2>{i}. {name}</h2><p>{desc}</p><div class='row'>{tiles}</div></section>")

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon 标志 · 白色节点在白纸上</title>
<style>
body{{margin:0;padding:40px 48px;background:#DDDAD3;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;width:1160px;}}
h1{{font-size:28px;margin:0 0 4px;}} .lead{{color:#55524C;margin:0 0 22px;font-size:14px;line-height:1.6;}}
section{{margin-bottom:24px;}} h2{{font-size:20px;margin:0 0 2px;}} section p{{margin:0 0 10px;font-size:14px;color:#33312D;line-height:1.6;}}
.row{{display:flex;gap:14px;}} .tile{{width:270px;height:270px;border-radius:6px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1px rgba(0,0,0,.06);}}
.cap{{font-size:13px;color:#55524C;margin-top:6px;}}
</style></head><body>
<h1>保留白色节点：在白纸上怎么显示</h1>
<p class="lead">白色节点直接放在白纸上，是白色叠白色，对比度只有约 1.1，所以几乎看不见。下面是保留白色、又能在白纸上显示的几种做法，每种都放在四种底色上对比。</p>
{''.join(rows)}
</body></html>"""
(OUT / "preview.html").write_text(page, encoding="utf-8")
print("ok")
