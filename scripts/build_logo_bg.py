#!/usr/bin/env python3
"""V3（光芒）在不同底色上的对比。

用法：python3 scripts/build_logo_bg.py
输出：素材/logo/方案v3/底色/*.svg 和 preview.html
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402  （导入时会顺带重新生成 v3 文件，不影响结果）

OUT = L.OUT / "底色"
OUT.mkdir(parents=True, exist_ok=True)

# 名称, 说明, 底色（纯色或 [内圈, 外圈] 径向渐变）, 节点白
BGS = [
    ("午夜蓝", "深夜天空的蓝。星图放在夜空里最自然，金色最亮。", "#0B1630", "#EEF1F7"),
    ("夜空渐变", "午夜蓝从中心向四周加深，像有光从网络中心透出来。", ["#1A2C57", "#060A17"], "#EEF1F7"),
    ("深靛", "偏紫的蓝，更有科技感和神秘感，与金色是互补色。", "#151A3D", "#EEEFF8"),
    ("深青", "墨绿偏蓝，沉稳，和大多数 AI 公司的蓝紫拉开距离。", "#0B2629", "#ECF3F1"),
    ("石墨", "带一点蓝的深灰，比纯黑柔和，商务感强。", "#1C222D", "#EFF0F2"),
    ("太空灰", "低调的深灰，带极轻的冷调，不抢戏，金色若隐若现地亮着。", "#26282D", "#E9EAEC"),
    ("太空灰渐变", "太空灰从中心向四周略微加深，层次似有似无。", ["#34373E", "#16171A"], "#E9EAEC"),
    ("原黑（对照）", "当前版本的底色。", "#0E0F13", L.WHITE),
]


def bg_rect(i, bg, rounded):
    rx = ' rx="220"' if rounded else ""
    if isinstance(bg, list):
        return (f'<defs><radialGradient id="bg{i}" cx="50%" cy="45%" r="70%">'
                f'<stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient></defs>'
                f'<rect width="1000" height="1000"{rx} fill="url(#bg{i})"/>')
    return f'<rect width="1000" height="1000"{rx} fill="{bg}"/>'


def full(i, bg, white, size=1000):
    return L.svg(bg_rect(i, bg, False) + L.mark(white, L.GOLD, 3), size=size)


def icon(i, bg, white, size=1000):
    body = f'<g transform="translate(150 150) scale(0.7)">{L.mark(white, L.GOLD, 3)}</g>'
    return L.svg(bg_rect(f"i{i}", bg, True) + body, size=size)


cards = []
for i, (name, desc, bg, white) in enumerate(BGS):
    (OUT / f"V3-{name}.svg").write_text(full(i, bg, white), encoding="utf-8")
    (OUT / f"V3-{name}-图标.svg").write_text(icon(i, bg, white), encoding="utf-8")
    sw = bg if isinstance(bg, str) else f"{bg[0]} → {bg[1]}"
    cards.append(f"""<div class="card">
<div class="pair">{full(i, bg, white, 300)}{icon(i, bg, white, 150)}</div>
<h2>{name}</h2><p class="hex">{sw}</p><p>{desc}</p></div>""")

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon 标志 · 底色对比</title>
<style>
body{{margin:0;padding:40px 48px;background:#E4E1DA;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;width:1430px;}}
h1{{font-size:28px;margin:0 0 4px;}} .lead{{color:#55524C;margin:0 0 24px;font-size:15px;}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;}}
.pair{{display:flex;gap:16px;align-items:center;}}
h2{{font-size:19px;margin:12px 0 2px;}} p{{margin:0;font-size:14px;color:#33312D;line-height:1.55;}} .hex{{color:#7A756B;font-family:Menlo,monospace;font-size:13px;margin-bottom:4px;}}
</style></head><body>
<h1>czon 标志 V3 · 底色对比</h1>
<p class="lead">每组左边是大尺寸，右边是 App 图标。金色不变（{L.GOLD}），节点白色随底色微调冷暖。</p>
<div class="grid">{''.join(cards)}</div>
</body></html>"""
(OUT / "preview.html").write_text(page, encoding="utf-8")

# ---------- 效果图：每种底色一张，放进实际场景 ----------
MOCK = OUT / "效果图"
MOCK.mkdir(exist_ok=True)


def css_bg(bg):
    return f"radial-gradient(70% 70% at 50% 45%, {bg[0]}, {bg[1]})" if isinstance(bg, list) else bg


for i, (name, desc, bg, white) in enumerate(BGS):
    mark_svg = L.svg(L.mark(white, L.GOLD, 3), size=460)
    ico = icon(i, bg, white, 150)
    fav_body = f'<g transform="translate(120 120) scale(0.76)">{L.mark(white, L.GOLD, 1, heavy=1.8)}</g>'
    fav = L.svg(bg_rect(f"f{i}", bg, True) + fav_body, size=22)
    html_ = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><style>
body{{margin:0;width:1600px;height:1000px;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;background:#DCD9D2;}}
.hero{{height:680px;background:{css_bg(bg)};display:flex;align-items:center;gap:90px;padding:0 140px;box-sizing:border-box;}}
.hero h1{{margin:0;color:{white};font-size:64px;font-weight:600;letter-spacing:.02em;}}
.hero p{{margin:22px 0 0;color:{white};opacity:.62;font-size:28px;line-height:1.6;}}
.strip{{height:320px;display:flex;align-items:center;gap:70px;padding:0 140px;box-sizing:border-box;}}
.tab{{width:420px;background:#F2F1EE;border-radius:12px 12px 0 0;padding:16px 20px;display:flex;align-items:center;gap:12px;font-size:20px;color:#333;box-shadow:0 2px 8px rgba(0,0,0,.08);}}
.label{{font-size:18px;color:#6B675F;margin-top:12px;}}
.name{{margin-left:auto;text-align:right;}} .name b{{font-size:34px;color:#16181D;}} .name div{{font-size:16px;color:#6B675F;margin-top:6px;font-family:Menlo,monospace;}}
</style></head><body>
<div class="hero">{mark_svg}<div><h1>数据从不说谎，<br>它只是一直沉默。</h1><p>让数据开口，也让它去做事。</p></div></div>
<div class="strip">
<div>{ico}<div class="label">App 图标</div></div>
<div><div class="tab">{fav}<span>czon · 企业智能体</span></div><div class="label">浏览器标签页图标</div></div>
<div class="name"><b>{name}</b><div>{bg if isinstance(bg, str) else bg[0] + " → " + bg[1]}</div></div>
</div></body></html>"""
    (MOCK / f"{i + 1:02d}-{name}.html").write_text(html_, encoding="utf-8")

# 总览：把所有效果图排在一页
thumbs = "".join(f'<figure><img src="{i + 1:02d}-{n}.png"><figcaption>{i + 1:02d} {n}</figcaption></figure>'
                 for i, (n, *_r) in enumerate(BGS))
(MOCK / "00-总览.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><style>
body{{margin:0;padding:36px;background:#E4E1DA;width:1528px;font-family:'PingFang SC',Arial,sans-serif;}}
.g{{display:grid;grid-template-columns:repeat(2,1fr);gap:24px;}} figure{{margin:0;}} img{{width:100%;display:block;border-radius:6px;}}
figcaption{{font-size:18px;color:#33312D;margin-top:8px;}}
</style></head><body><div class="g">{thumbs}</div></body></html>""", encoding="utf-8")
print("ok")
