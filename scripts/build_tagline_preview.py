#!/usr/bin/env python3
"""效果页：右上角“AI Native / Data to Done”两行组合 + 封面副标题“生为 AI，长于数据”。

    FONT_DIR=/path/to/fonts python3 scripts/build_tagline_preview.py
输出：docs/logo/tagline/（两套可翻页的试样演示 h1/ h2/，以及对比页 index.html）
不改动正式演示 deck/。
"""
import json
import os
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402
from deckkit import render  # noqa: E402
from textpath import TextPath  # noqa: E402
from fontTools.pens.boundsPen import BoundsPen  # noqa: E402
from fontTools.pens.transformPen import TransformPen  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT_DIR = pathlib.Path(os.environ["FONT_DIR"])
OUT = ROOT / "docs" / "logo" / "tagline"
OUT.mkdir(parents=True, exist_ok=True)
EN = TextPath(FONT_DIR / "Manrope.ttf", 600)
WHITE, INK, GOLD = "#FFFFFF", "#1B1630", "#E9A92E"
L1, L2 = "AI Native", "Data to Done"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def ink(s, size, tr):
    k = size / EN.upm
    bp = BoundsPen(EN.gs)
    cur = 0.0
    for i, ch in enumerate(s):
        g = EN.cmap[ord(ch)]
        EN.gs[g].draw(TransformPen(bp, (k, 0, 0, -k, cur, 0)))
        cur += EN.gs[g].width * k + (tr * size if i < len(s) - 1 else 0)
    return bp.bounds


def text(s, size, left, baseline, tr, color):
    d, _ = EN.path(s, size, left - ink(s, size, tr)[0], baseline, tr)
    return f'<path d="{d}" fill="{color}"/>'


def lockup(dark, mode):
    """标志居中在上，两行字在下且等宽。
    mode="track"：两行同字号，AI Native 拉开字距与 Data to Done 等宽。
    mode="size"：两行同字距，Data to Done 缩小字号与 AI Native 等宽。"""
    c = WHITE if dark else INK
    M, pad, top, gap, lg = 270, 30, 20, 30, 20
    s1 = s2 = 62
    tr1 = tr2 = 0.0
    w2 = ink(L2, s2, 0)
    w2 = w2[2] - w2[0]
    if mode == "track":
        a, b = ink(L1, s1, 0), ink(L1, s1, 1)
        tr1 = (w2 - (a[2] - a[0])) / ((b[2] - b[0]) - (a[2] - a[0]))
    else:
        b1 = ink(L1, s1, 0)
        s2 = s2 * (b1[2] - b1[0]) / w2
    e1, e2 = ink(L1, s1, tr1), ink(L2, s2, tr2)
    w = e1[2] - e1[0]
    h1, h2 = e1[3] - e1[1], e2[3] - e2[1]
    W = max(w, M) + pad * 2
    H = top + M + gap + h1 + lg + h2 + top
    y = top + M + gap
    m = f'<g transform="translate({f((W - M * 1.16) / 2)} {f(top - M * 0.08)}) scale({M * 1.16 / 1000:.4f})">{L.mark(c, GOLD, 3)}</g>'
    t1 = text(L1, s1, (W - w) / 2, y - e1[1], tr1, c)
    t2 = text(L2, s2, (W - (e2[2] - e2[0])) / 2, y + h1 + lg - e2[1], tr2, c)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} {f(H)}" width="{f(W)}" height="{f(H)}">'
            f"{m}{t1}{t2}</svg>")


SRC = ROOT / "deck"
deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
css += "\n/* 试样：右上角改为上下结构 */\n.brand{ top:26px; right:120px; } .brand img{ height:118px; }\n"
slide = {sid: (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]}

cover = slide["cover"].replace("AI NATIVE · 先人一步", "AI NATIVE · DATA TO DONE")
cover_a = cover.replace('<p class="cover-line">让数据开口，也让它去做事。</p>',
                        '<p class="cover-line">生为 AI，长于数据。</p>')
cover_b = cover.replace('<p class="cover-sub">企业智能体</p>',
                        '<p class="cover-sub">生为 AI，长于数据</p>')
pages = [("封面 · 甲：副标题替换“让数据开口……”那一行", cover_a),
         ("封面 · 乙：副标题替换“企业智能体”，保留“让数据开口……”", cover_b),
         ("白色内容页 · 右上角", slide["gap"]),
         ("白色内容页 · 右上角", slide["product"]),
         ("紫色渐变页 · 右上角", slide["opening"])]

VARIANTS = [("h1", "甲 · 同字号，AI Native 拉开字距与下一行等宽", "track"),
            ("h2", "乙 · 同字距，Data to Done 略小一号与上一行等宽", "size")]

for key, _, mode in VARIANTS:
    d = OUT / key
    d.mkdir(exist_ok=True)
    tmp = d / "_src_assets"
    if tmp.exists():
        shutil.rmtree(tmp)
    shutil.copytree(SRC / "assets", tmp)
    (tmp / "slogan-stack.svg").write_text(lockup(True, mode), encoding="utf-8")
    (tmp / "slogan-stack-light.svg").write_text(lockup(False, mode), encoding="utf-8")
    render("czon · 试样 " + key, [p for _, p in pages], css, {}, d / "index.html", [tmp])
    shutil.rmtree(tmp)
    (OUT / f"{key}-浅底.svg").write_text(lockup(False, mode), encoding="utf-8")
    (OUT / f"{key}-深底.svg").write_text(lockup(True, mode), encoding="utf-8")
print("ok", [t for t, _ in pages])

# ---------- 对比页（截图由无头浏览器另外生成：{h1,h2}-{1..5}.jpg） ----------
DARKBG = "linear-gradient(135deg,#4A2BB8,#3A1D96 45%,#211058)"
secs = []
for key, title, mode in VARIANTS:
    shots = "".join(f'<figure><a href="{key}/#{n}"><img src="{key}-{n}.jpg" alt=""></a><figcaption>{cap}</figcaption></figure>'
                    for n, (cap, _) in enumerate(pages, 1) if n >= 3)
    secs.append(f"""<section><h2>右上角 · {title}</h2>
<div class="tiles"><div class="tile">{lockup(False, mode)}</div><div class="tile" style="background:{DARKBG}">{lockup(True, mode)}</div></div>
<div class="shots">{shots}</div><p class="note"><a href="{key}/">打开可翻页的试样 →</a>（← → 翻页，F 全屏）</p></section>""")
covers = "".join(f'<figure><a href="h1/#{n}"><img src="h1-{n}.jpg" alt=""></a><figcaption>{pages[n - 1][0]}</figcaption></figure>' for n in (1, 2))
secs.insert(0, f"""<section><h2>封面 · 副标题“生为 AI，长于数据”</h2><p class="note">两版封面顶部小字都改为 AI NATIVE · DATA TO DONE。</p><div class="shots two">{covers}</div></section>""")
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · AI Native / Data to Done 效果</title><style>
body{{margin:0;background:#F7F6FB;color:#1B1630;font-family:"Microsoft YaHei","PingFang SC",SimHei,sans-serif;}}
main{{max-width:1980px;margin:0 auto;padding:40px 48px 80px;}} a{{color:#5B2BC9;}} a.back{{color:#5D5873;text-decoration:none;font-size:15px;}}
h1{{font-size:34px;margin:10px 0 24px;}} section{{border-top:2px solid #1B1630;padding:22px 0 36px;}} h2{{font-size:24px;margin:0 0 14px;}}
.note{{color:#5D5873;font-size:16px;margin:10px 0;}}
.tiles{{display:flex;gap:16px;margin-bottom:16px;}} .tile{{background:#fff;border-radius:8px;padding:24px 40px;box-shadow:0 0 0 1px #E4E0F0;}} .tile svg{{height:200px;width:auto;display:block;}}
.shots{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}} .shots.two{{grid-template-columns:repeat(2,1fr);}}
figure{{margin:0;}} figure img{{width:100%;display:block;border-radius:6px;box-shadow:0 0 0 1px #E4E0F0;}} figcaption{{color:#5D5873;font-size:14px;margin-top:6px;}}
</style></head><body><main><a class="back" href="../">← 返回 logo 评审</a>
<h1>AI Native / Data to Done · 效果</h1>{''.join(secs)}</main></body></html>""", encoding="utf-8")
