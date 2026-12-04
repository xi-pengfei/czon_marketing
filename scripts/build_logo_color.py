#!/usr/bin/env python3
"""V3 节点与线条的颜色对比：同一个颜色能否同时用在白纸和深色底上。

用法：python3 scripts/build_logo_color.py
输出：素材/logo/方案v3/节点颜色/*.svg、preview.html
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402

OUT = L.OUT / "节点颜色"
OUT.mkdir(parents=True, exist_ok=True)


def lum(hex_):
    c = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


# 名称, 节点/线颜色, 说明
COLORS = [
    ("太空灰", "#7A7F8A", "中间调的冷灰。白纸和深底上都看得见，低调、不抢金色。"),
    ("深太空灰", "#5A5F6A", "更深一档。白纸上更清楚，深底上略弱。"),
    ("钢蓝灰", "#5E6E86", "带蓝的灰，冷静、偏科技，和金色是冷暖对比。"),
    ("雾银", "#9CA2AD", "浅一档的银灰。深底上很精致，白纸上偏淡。"),
    ("白（现状）", "#F2F1EC", "当前深底版本。白纸上看不见。"),
]
GOLD = "#E9A92E"   # 金色略加深，兼顾白纸
BGS = [("白纸", "#FFFFFF"), ("米白", "#F4F1EA"), ("太空灰底", "#26282D"), ("黑底", "#0E0F13")]

rows = []
for name, col, desc in COLORS:
    (OUT / f"V3-{name}.svg").write_text(L.svg(L.mark(col, GOLD, 3)), encoding="utf-8")
    cells = []
    for bname, bg in BGS:
        c = contrast(col, bg)
        ok = "清楚" if c >= 3 else ("勉强" if c >= 2 else "看不清")
        cells.append(f'<div class="cell"><div class="tile" style="background:{bg}">'
                     f'{L.svg(L.mark(col, GOLD, 3), size=210)}</div>'
                     f'<div class="cap">{bname} · 对比度 {c:.1f}（{ok}）</div></div>')
    rows.append(f'<section><h2>{name} <span>{col}</span></h2><p>{desc}</p><div class="row">{"".join(cells)}</div></section>')

gold_note = " / ".join(f"{b} {contrast(GOLD, bg):.1f}" for b, bg in BGS)
page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon 标志 · 节点颜色</title>
<style>
body{{margin:0;padding:40px 48px;background:#DDDAD3;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;width:1100px;}}
h1{{font-size:28px;margin:0 0 4px;}} .lead{{color:#55524C;margin:0 0 22px;font-size:14px;line-height:1.6;}}
section{{margin-bottom:24px;}} h2{{font-size:20px;margin:0 0 2px;}} h2 span{{font:14px Menlo,monospace;color:#7A756B;margin-left:8px;}}
section p{{margin:0 0 10px;font-size:14px;color:#33312D;}}
.row{{display:flex;gap:14px;}} .tile{{width:250px;height:250px;border-radius:6px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1px rgba(0,0,0,.06);}}
.cap{{font-size:13px;color:#55524C;margin-top:6px;}}
</style></head><body>
<h1>czon 标志 V3 · 节点与线条颜色</h1>
<p class="lead">同一种颜色放在白纸、米白、太空灰底、黑底上对比。对比度 ≥ 3 算清楚（图形的通行标准）。<br>
金色统一略加深为 {GOLD}，对比度：{gold_note}。</p>
{''.join(rows)}
</body></html>"""
(OUT / "preview.html").write_text(page, encoding="utf-8")
print("ok")
