#!/usr/bin/env python3
"""效果页：① 上一版甲（满版色带）+ 毛玻璃；② 克莱因蓝 + 标志金两色，四种效果（过渡 / 晕染 / 毛玻璃 / 拟玻璃态）。
文案不改，只换 CSS 和素材颜色；不改动正式演示 deck/。

    python3 scripts/build_klein_preview.py
输出：docs/vi/klein/（每个方案一套可翻页的试样；截图由无头浏览器另外生成：{key}-{1..6}.jpg）
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402
from lightfx import f, page_svg, blur, radial, uri, G  # noqa: E402
from stylefx import GLASS  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck"
OUT = ROOT / "docs" / "vi" / "klein"
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)

IKB, GOLD = "#002FA7", "#E9A92E"      # 克莱因蓝（IKB 的常用屏幕近似值）、标志金色节点

# ---------- ① 上一版甲：色带四色满版 + 毛玻璃 ----------
STRIP_BG = "linear-gradient(28deg,#58C1CB 0%,#5B6BE0 24%,#5B53D9 40%,#7232DF 64%,#3A1D96 86%,#211058 100%)"
STRIP_GLASS = (f"section.grad, section.sky, section.gold{{ background:var(--grain),{STRIP_BG}; }}\n"
               "section.grad::before, section.sky::before, section.gold::before{ display:none; }\n" + GLASS)

# ---------- ② 克莱因蓝 + 金：共用的配色 ----------
# 只用两种颜色：克莱因蓝做主色（深色页底色、白页强调色），金色只做“点”（节点、重点字、色带末端）。
# 蓝和金不直接混合（中间会变成灰绿），金色外圈先过渡到亮蓝，再落回克莱因蓝。
KLEIN = f"""
:root{{ --violet:{IKB}; --violet2:#1E4FD6; --deep:#001A66; --teal:{IKB}; --blue:{IKB};
  --paper:#F6F7FA; --ink:#0B1433; --sub:#4E5570; --mute:#959AAD; --gold-on-dark:{GOLD};
  --grad:linear-gradient(135deg,#1E4FD6,{IKB} 55%,#001A66);
  --strip:linear-gradient(90deg,{IKB} 0 86%,{GOLD} 86% 100%); }}
section{{ --line:rgba(0,47,167,.14); }}
section.grad, section.sky, section.gold{{ background:var(--grain),{IKB}; }}
section.grad::before, section.sky::before, section.gold::before{{ display:none; }}
.card::before{{ background:{IKB}; }}
.window .bar{{ background:{IKB}; }}
.card{{ border-color:rgba(0,47,167,.10); box-shadow:0 18px 44px rgba(0,30,110,.08); }}
.window{{ border-color:rgba(0,47,167,.14); box-shadow:0 30px 80px rgba(0,30,110,.14); }}
.ph{{ border-color:rgba(0,47,167,.3); }}
"""


def node_wm(x, y, size, opacity, mask=520):
    """把标志线稿水印放到让金色节点正好落在 (x, y)。"""
    gx, gy = G[0] * size / 1000, G[1] * size / 1000
    m = f"radial-gradient(circle {mask}px at {f(gx)}px {f(gy)}px,#000 0%,rgba(0,0,0,.5) 45%,rgba(0,0,0,.25) 100%)"
    return (f"section.grad::after, section.sky::after, section.gold::after{{ right:auto; bottom:auto; left:{f(x - gx)}px; top:{f(y - gy)}px; "
            f"width:{size}px; height:{size}px; opacity:{opacity}; -webkit-mask-image:{m}; mask-image:{m}; }}\n")


def page_layer(svg):
    return ("section.grad::before, section.sky::before, section.gold::before{ display:block; content:''; position:absolute; "
            "left:0; top:0; right:0; width:100%; height:100%; transform:none; filter:none; opacity:1; z-index:0; "
            f"background:url(\"{uri(svg)}\") 0 0/100% 100% no-repeat; }}\n")


def bloom(x, y, scale=1.0):
    """金色节点的晕染：金芯 → 暖白 → 金晕 → 亮蓝 → 克莱因蓝。"""
    defs = (blur(1, 40)
            + radial(1, [(0, "#3D6BFF", .55), (.45, "#1E4FD6", .30), (1, IKB, 0)])
            + radial(2, [(0, GOLD, .85), (.35, GOLD, .35), (1, GOLD, 0)])
            + radial(3, [(0, "#FFF6DC", 1), (.4, "#FFE2A0", .8), (1, GOLD, 0)]))
    body = (f'<circle cx="{x}" cy="{y}" r="{f(820 * scale)}" fill="url(#r1)"/>'
            f'<circle cx="{x}" cy="{y}" r="{f(300 * scale)}" fill="url(#r2)" filter="url(#b1)"/>'
            f'<circle cx="{x}" cy="{y}" r="{f(70 * scale)}" fill="url(#r3)"/>')
    return page_svg(defs, body)


# K1 过渡：只变明度、不变色相
K1 = (f"section.grad, section.sky, section.gold{{ background:var(--grain),"
      f"radial-gradient(1400px 900px at 85% 0%,rgba(61,107,255,.55),transparent 70%),"
      f"linear-gradient(160deg,#0E3CC0 0%,{IKB} 45%,#001C73 100%); }}\n")

# K2 晕染：克莱因蓝里只有一处金色的光，落在标志线稿的金色节点上
BX, BY = 1620, 800
K2 = page_layer(bloom(BX, BY)) + node_wm(BX, BY, 1200, .30) + \
    f"section.grad, section.sky, section.gold{{ background:var(--grain),linear-gradient(160deg,#0A39BA 0%,{IKB} 40%,#00237F 100%); }}\n"

# K3 毛玻璃：后面是清晰的金色圆和亮蓝色块，右侧一整块磨砂玻璃把它们化开（哑光、无高光）
def frost_svg(cx, cy):
    return page_svg(
        radial(1, [(0, "#3D6BFF", .9), (1, "#3D6BFF", 0)]),
        f'<circle cx="1660" cy="240" r="380" fill="url(#r1)"/>'
        f'<circle cx="{cx}" cy="{cy}" r="150" fill="{GOLD}"/>'
        f'<rect x="1380" y="150" width="620" height="110" rx="55" fill="#E9EEFF" opacity=".5" transform="rotate(-16 1690 205)"/>')


K3 = (page_layer(frost_svg(1330, 880))
      + "#end" + page_layer(frost_svg(1330, 215)).replace(", section.sky::before, section.gold::before", "").replace("section.grad::before", "::before", 1)
      + "section.grad::after, section.sky::after, section.gold::after{ background:rgba(255,255,255,.07); left:1330px; right:0; top:0; bottom:0; "
        "width:auto; height:auto; opacity:1; -webkit-backdrop-filter:blur(48px) saturate(140%); backdrop-filter:blur(48px) saturate(140%); "
        "border-left:1px solid rgba(255,255,255,.16); -webkit-mask-image:none; mask-image:none; }\n"
      + "section:not(.grad):not(.sky):not(.gold){ background:"
        "radial-gradient(700px 500px at 90% 18%,rgba(0,47,167,.28),transparent 70%),"
        "radial-gradient(360px 300px at 12% 88%,rgba(233,169,46,.30),transparent 70%),var(--paper); }\n"
      + "section:not(.grad):not(.sky):not(.gold)::after{ opacity:.04; }\n"
      + ".card, .window, .node, .logo{ background:rgba(255,255,255,.55) !important; border:none !important; border-radius:20px; "
        "-webkit-backdrop-filter:blur(40px); backdrop-filter:blur(40px); box-shadow:0 10px 30px rgba(0,30,110,.06) !important; }\n"
      + ".window .bar{ background:rgba(0,47,167,.85); }\n")

# K4 拟玻璃态：晕染的底 + 有亮边、有高光的玻璃面板
K4_GLASS = GLASS.replace("rgba(88,193,203,.30)", "rgba(233,169,46,.26)").replace("rgba(114,50,223,.26)", "rgba(0,47,167,.30)") \
                .replace("rgba(74,137,209,.18)", "rgba(61,107,255,.14)").replace("rgba(60,40,140,", "rgba(0,30,110,") \
                .replace("rgba(90,60,200,", "rgba(0,47,167,").replace("rgba(91,43,201,", "rgba(0,47,167,")
K4_GLASS = K4_GLASS.replace("section.grad::before, section.sky::before, section.gold::before{ top:48%; height:50%; opacity:.95; }", "")
K4 = K2.replace(node_wm(BX, BY, 1200, .30), node_wm(BX, BY, 1200, .22)) + K4_GLASS + \
    ".window .bar{ background:rgba(255,255,255,.35); } .card::before{ background:" + IKB + "; }\n"

OPTIONS = [
    ("strip-glass", "一 · 上一版甲（色带满版）+ 毛玻璃", "",
     "深色页回到上一版甲：色带四色满版铺开、加细颗粒；在它上面放毛玻璃：封面文字区、尾页底栏、内容页卡片和窗口都做成半透明磨砂玻璃，带一道细亮边。"
     "满版色带颜色丰富，玻璃后面处处有颜色可透，所以玻璃感很强。",
     STRIP_GLASS, None),
    ("k-tone", "二 · 克莱因蓝 + 金 · 过渡", "伊夫·克莱因的单色画：克莱因蓝的力量在于饱和本身，只变明度、不变色相",
     "深色页只有克莱因蓝，从左上的亮蓝过渡到右下的深蓝，不加任何别的颜色；金色只出现在标志节点、重点字和色带末端。白色内容页的强调色全部换成克莱因蓝。最干净、最好印刷。",
     KLEIN + K1, "tone"),
    ("k-bloom", "三 · 克莱因蓝 + 金 · 晕染", "莫奈《日出·印象》：一片蓝里只有一个橙色的太阳，互补色以“大面积对一个点”的比例出现",
     "一片克莱因蓝里只有一处金色的光，正好落在右下方标志线稿的金色节点上，光由金芯向外晕开：金 → 暖白 → 亮蓝 → 克莱因蓝。"
     "蓝和金不直接相混（中间会变成灰绿），先过渡到亮蓝。这个金点就是标志里的“办成”。内容页同“过渡”。",
     KLEIN + K2, "bloom"),
    ("k-frost", "四 · 克莱因蓝 + 金 · 毛玻璃", "建筑和产品里的磨砂玻璃：后面的东西是清楚的，隔着玻璃就化开了，哑光、没有高光",
     "深色页后面放了清楚的金色圆和亮蓝色块，右侧三分之一是一整块磨砂玻璃，玻璃外是锐利的形，玻璃里是化开的光，两种状态并排。"
     "内容页的卡片是哑光磨砂，没有亮边和高光，比拟玻璃态安静。",
     KLEIN + K3, "frost"),
    ("k-glass", "五 · 克莱因蓝 + 金 · 拟玻璃态", "Apple 的系统材质（Liquid Glass）：透明、有亮边、有高光、有投影的玻璃面板",
     "底用“晕染”，在上面放有亮边、有高光的玻璃面板：封面文字区、尾页底栏、内容页卡片和窗口。和毛玻璃的区别是：更透、有光泽、边缘反光，像一块真的玻璃浮在上面。"
     "内容页后面铺了很淡的克莱因蓝和金色光。",
     KLEIN + K4, "glass"),
]

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
slide = {sid: (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]}
pages = [("封面", "cover"), ("开篇", "opening"), ("断层", "gap"), ("产品", "product"), ("场景", "scenes"), ("尾页", "end")]

for key, _, _, _, extra, klein in OPTIONS:
    d = OUT / key
    d.mkdir()
    tmp = d / "_src_assets"
    shutil.copytree(SRC / "assets", tmp)
    if klein:   # 素材里的紫色换成克莱因蓝
        for name, old, new in [("deco-violet.svg", "#5B2BC9", IKB), ("lockup-full.svg", "#C9C2E8", "#C7D2F2")]:
            q = tmp / name
            q.write_text(q.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
    render("czon · 风格试样 " + key, [slide[s] for _, s in pages], css + "\n" + extra + "\n", {}, d / "index.html", [tmp])
    shutil.rmtree(tmp)

secs = []
for i, (key, title, ref, desc, _, _) in enumerate(OPTIONS):
    shots = "".join(f'<figure><a href="{key}/#{n}"><img src="{key}-{n}.jpg" alt=""></a><figcaption>{cap}</figcaption></figure>'
                    for n, (cap, _) in enumerate(pages, 1))
    r = f'<p class="ref">参照：{ref}</p>' if ref else ""
    head = '<h1 class="part">克莱因蓝 + 金：两种颜色，四种效果</h1><p class="note">只用两种颜色：克莱因蓝（IKB，屏幕近似 #002FA7）做主色，标志的金（#E9A92E）只做点。下面四个方案配色相同，只是效果不同。</p><div class="pal"><span style="background:#002FA7"></span><span style="background:#E9A92E"></span></div>' if i == 1 else ""
    secs.append(f"""{head}<section><h2>{title}</h2>{r}<p class="note">{desc}</p><div class="shots">{shots}</div>
<p class="note"><a href="{key}/">打开可翻页的试样 →</a>（← → 翻页，F 全屏）</p></section>""")
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · 上一版甲 + 毛玻璃 / 克莱因蓝 + 金</title><style>
body{{margin:0;background:#F7F6FB;color:#1B1630;font-family:"Microsoft YaHei","PingFang SC",SimHei,sans-serif;}}
main{{max-width:1980px;margin:0 auto;padding:40px 48px 80px;}} a{{color:#5B2BC9;}} a.back{{color:#5D5873;text-decoration:none;font-size:15px;}}
h1{{font-size:34px;margin:10px 0 10px;}} h1.part{{margin-top:40px;}} section{{border-top:2px solid #1B1630;padding:22px 0 30px;}} h2{{font-size:24px;margin:0 0 6px;}}
.note{{color:#5D5873;font-size:16px;line-height:1.7;margin:6px 0 14px;max-width:1200px;}} .ref{{color:#5B2BC9;font-size:15px;margin:0 0 4px;}}
.pal{{display:flex;gap:10px;margin:0 0 20px;}} .pal span{{width:120px;height:40px;border-radius:6px;}}
.shots{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}}
figure{{margin:0;}} figure img{{width:100%;display:block;border-radius:6px;}} figcaption{{color:#5D5873;font-size:14px;margin-top:6px;}}
</style></head><body><main><a class="back" href="../../">← 返回首页</a>
<h1>上一版甲 + 毛玻璃</h1><p class="note">同一套文案，每个方案放了封面、开篇、断层、产品、场景、尾页六张。正式演示没有改动。</p>
{''.join(secs)}</main></body></html>""", encoding="utf-8")
print("ok")
