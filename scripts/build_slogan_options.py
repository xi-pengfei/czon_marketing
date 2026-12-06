#!/usr/bin/env python3
"""右上角标语组合的排版方案对比页（标志 + AI Native / 先人一步）。

    FONT_DIR=/path/to/fonts python3 scripts/build_slogan_options.py
输出：docs/logo/slogan/index.html
"""
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402
from textpath import TextPath  # noqa: E402
from fontTools.pens.boundsPen import BoundsPen  # noqa: E402
from fontTools.pens.transformPen import TransformPen  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT_DIR = pathlib.Path(os.environ["FONT_DIR"])
OUT = ROOT / "docs" / "logo" / "slogan"
OUT.mkdir(parents=True, exist_ok=True)

WHITE, INK, GOLD, VIOLET = "#FFFFFF", "#1B1630", "#E9A92E", "#5B2BC9"
SUB_L, SUB_D = "#5D5873", "#C9C2E8"
EN = {w: TextPath(FONT_DIR / "Manrope.ttf", w) for w in (500, 600, 700)}
ZH = {w: TextPath(FONT_DIR / "NotoSansSC.ttf", w) for w in (400, 500)}
H, PAD = 240, 40


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def ink(tp, text, size, tr=0.0):
    """文字实际墨迹范围 (左, 上, 右, 下)，原点在 x=0、基线 y=0（向下为正）。"""
    k = size / tp.upm
    bp = BoundsPen(tp.gs)
    cur = 0.0
    for i, ch in enumerate(text):
        g = tp.cmap[ord(ch)]
        tp.gs[g].draw(TransformPen(bp, (k, 0, 0, -k, cur, 0)))
        cur += tp.gs[g].width * k + (tr * size if i < len(text) - 1 else 0)
    return bp.bounds


def fit_tracking(tp, text, size, target):
    """求字距，使墨迹宽度等于 target。"""
    a, b = ink(tp, text, size, 0), ink(tp, text, size, 1)
    w0, w1 = a[2] - a[0], b[2] - b[0]
    return (target - w0) / (w1 - w0)


def text(tp, s, size, left, baseline, tr, color):
    """按墨迹左边缘对齐放置。"""
    x0 = ink(tp, s, size, tr)[0]
    d, _ = tp.path(s, size, left - x0, baseline, tr)
    return f'<path d="{d}" fill="{color}"/>'


def mark(dark, x=PAD, y=0, size=H):
    x, y, size = x - size * 0.08, y - size * 0.08, size * 1.16   # 与定稿“反色版”放法一致
    return f'<g transform="translate({f(x)} {f(y)}) scale({size / 1000:.4f})">{L.mark(WHITE if dark else INK, GOLD, 3)}</g>'


def svg(body, w, h=H):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}">{body}</svg>'


def col(dark):
    return (WHITE, SUB_D) if dark else (INK, SUB_L)


# ---------- 现状：两行等宽，中文放大到与 AI Native 同宽 ----------
def opt_now(dark):
    main, _ = col(dark)
    x = PAD + H + 50
    s1 = 90
    w1 = EN[600].width("AI Native", s1, -0.01)
    s2 = w1 / ZH[500].width("先人一步", 100, 0.10) * 100
    cap = EN[600].cap * s1 / EN[600].upm
    zh_h = s2 * 0.86
    gap = s1 * 0.26
    top = (H - (cap + gap + zh_h)) / 2
    b1 = top + cap
    b2 = b1 + gap + zh_h - s2 * 0.06
    d1, _ = EN[600].path("AI Native", s1, x, b1, -0.01)
    d2, w2 = ZH[500].path("先人一步", s2, x + 2, b2, 0.10)
    return svg(mark(dark) + f'<path d="{d1}" fill="{main}"/><path d="{d2}" fill="{main}"/>', x + max(w1, w2) + PAD)


def stacked(dark, en_top):
    """中文大字 + 英文全大写小字，两行墨迹左右对齐。en_top=True 英文在上（眉题式），否则在下（双语标准字式）。"""
    main, sub = col(dark)
    x = PAD + H + 48
    zs, ztr = 100, 0.04
    zb = ink(ZH[500], "先人一步", zs, ztr)
    zw, zh = zb[2] - zb[0], zb[3] - zb[1]
    es = 58
    etr = fit_tracking(EN[600], "AI NATIVE", es, zw)
    eb = ink(EN[600], "AI NATIVE", es, etr)
    eh = eb[3] - eb[1]
    gap = 22
    top = (H - (eh + gap + zh)) / 2
    en_col = VIOLET if not dark else "#F4C46B"
    if en_top:
        e = text(EN[600], "AI NATIVE", es, x, top - eb[1], etr, en_col)
        z = text(ZH[500], "先人一步", zs, x, top + eh + gap - zb[1], ztr, main)
    else:
        z = text(ZH[500], "先人一步", zs, x, top - zb[1], ztr, main)
        e = text(EN[600], "AI NATIVE", es, x, top + zh + gap - eb[1], etr, en_col)
    return svg(mark(dark) + e + z, x + zw + PAD)


def opt_a(dark):
    return stacked(dark, True)


def opt_b(dark):
    return stacked(dark, False)


def opt_c(dark):
    """一行：标志 ｜ AI Native 先人一步。中文墨迹高度略高于英文大写，二者按视觉中线对齐。"""
    main, sub = col(dark)
    x = PAD + H + 56
    rule = f'<rect x="{f(x)}" y="{f(H * 0.26)}" width="3" height="{f(H * 0.48)}" fill="{sub}" opacity=".55"/>'
    x += 3 + 56
    es = 104
    eb = ink(EN[600], "AI Native", es, -0.01)
    zs = 94
    zb = ink(ZH[500], "先人一步", zs, 0.04)
    mid = H / 2
    e = text(EN[600], "AI Native", es, x, mid - (eb[1] + eb[3]) / 2 + 0, -0.01, main)
    x2 = x + (eb[2] - eb[0]) + 40
    z = text(ZH[500], "先人一步", zs, x2, mid - (zb[1] + zb[3]) / 2, 0.04, main)
    return svg(mark(dark) + rule + e + z, x2 + (zb[2] - zb[0]) + PAD)


def opt_d(dark):
    return svg(mark(dark), PAD * 2 + H)


def opt_v(dark, align):
    """上下结构：标志在上，一行 AI Native 先人一步 在下。align: center / right。"""
    main, _ = col(dark)
    M, es, zs, sp = 270, 90, 82, 32
    eb = ink(EN[600], "AI Native", es, -0.01)
    zb = ink(ZH[500], "先人一步", zs, 0.04)
    ew, zw = eb[2] - eb[0], zb[2] - zb[0]
    tw = ew + sp + zw
    th = max(zb[3], eb[3]) - min(zb[1], eb[1])
    W = tw + PAD * 2
    top, gap = 20, 34
    Ht = top + M + gap + th + top
    mx = (W - M) / 2 if align == "center" else W - PAD - M * 0.9
    mid = top + M + gap + th / 2
    e = text(EN[600], "AI Native", es, PAD, mid - (eb[1] + eb[3]) / 2, -0.01, main)
    z = text(ZH[500], "先人一步", zs, PAD + ew + sp, mid - (zb[1] + zb[3]) / 2, 0.04, main)
    return svg(mark(dark, mx, top, M) + e + z, W, Ht)


def opt_f(dark, equal, es=90, gap=34, lg=26):
    """居中上下结构，文字分两行：AI Native / 先人一步。equal=True 时“先人一步”用字距撑到与英文等宽（字号不变）。"""
    main, _ = col(dark)
    M = 270
    zs = es * 82 / 90
    eb = ink(EN[600], "AI Native", es, -0.01)
    ew = eb[2] - eb[0]
    ztr = fit_tracking(ZH[500], "先人一步", zs, ew) if equal else 0.06
    zb = ink(ZH[500], "先人一步", zs, ztr)
    zw = zb[2] - zb[0]
    eh, zh = eb[3] - eb[1], zb[3] - zb[1]
    W = max(ew, zw, M) + PAD * 2
    top = 20
    Ht = top + M + gap + eh + lg + zh + top
    y1 = top + M + gap
    e = text(EN[600], "AI Native", es, (W - ew) / 2, y1 - eb[1], -0.01, main)
    z = text(ZH[500], "先人一步", zs, (W - zw) / 2, y1 + eh + lg - zb[1], ztr, main)
    return svg(mark(dark, (W - M) / 2, top, M) + e + z, W, Ht)


def opt_f1(dark):
    return opt_f(dark, False)


def opt_f2(dark):
    return opt_f(dark, True)


def opt_g1(dark):
    return opt_f(dark, True, 64, 30, 20)


def opt_g2(dark):
    return opt_f(dark, True, 54, 28, 17)


def opt_e1(dark):
    return opt_v(dark, "center")


def opt_e2(dark):
    return opt_v(dark, "right")


NEW = [
    ("g1", "G1 · 居中，两行等宽，字号缩小", opt_g1,
     "在 F2 的基础上把字缩小约三成，两行仍然等宽（“先人一步”靠字距撑宽）。文字宽度比图标略宽一点。图标在角上的大小和 F 版相同，只有字变小。"),
    ("g2", "G2 · 居中，两行等宽，字号再小", opt_g2,
     "再小一档，文字宽度和图标差不多，整块更像一个竖版印章。"),
    ("f1", "F1 · 居中，文字两行，同样大小", opt_f1,
     "图标在上，下面分两行“AI Native / 先人一步”，都居中。两行字号按视觉大小一致（中文略小一号），各自自然宽度，不硬拉等宽。"),
    ("f2", "F2 · 居中，文字两行，等宽", opt_f2,
     "同 F1，但“先人一步”字号不变，只把字距拉开到和“AI Native”一样宽，两行成一个整齐的方块。"),
    ("e1", "E1 · 上下结构，居中，一行（上一轮，已定居中）", opt_e1,
     "标志在上，一行“AI Native 先人一步”在下，两者居中对齐。按右上角的实际大小放进页面：整块高 112 px（这里缩到一半）。"),
    ("e2", "E2 · 上下结构，右对齐（右上角用）", opt_e2,
     "同 E1，但标志靠右，与文字右边缘对齐，贴着页面右边更整齐。"),
]

OPTIONS = [
    ("now", "现状 · 两行等宽", opt_now,
     "“AI Native”大小写混排，顶边高低不齐；“先人一步”为了和它等宽被放大，字面比英文高出三成，而且是四个实心方块。结果是上轻下重、上碎下整，两行像两种东西叠在一起。"),
    ("a", "A · 眉题式：英文小字在上，中文大字在下", opt_a,
     "“先人一步”做主角，“AI NATIVE”改全大写、拉开字距，做成一条细窄的小标签放在上面，宽度与中文严格对齐。读的顺序不变（先 AI Native 再先人一步），一大一小主次分明。杂志标题、发布会主视觉常用这种“小眉题 + 大标题”。"),
    ("b", "B · 双语标准字式：中文在上，英文小字在下", opt_b,
     "同样是中文大、英文小，但英文放在下面当“注音”。这是中国品牌中英文标准字最常见的排法（如中国银行、故宫博物院的中英文字标），稳重、正式，最像一个品牌签名。"),
    ("c", "C · 一行，竖线分隔", opt_c,
     "不叠两行，标志后加一道细竖线，再接一行“AI Native 先人一步”，中英文按视觉高度对齐。企业 PPT 页眉里“标志 ｜ 标语”的常规做法，最安静，但横向更长。"),
    ("d", "D · 角上只放标志", opt_d,
     "苹果发布会、咨询公司的模板，内容页角上通常只放标志；标语留给封面和尾页（尾页已有完整横排）。页面最干净，标语出现得少反而更有分量。"),
]

DARKBG = "radial-gradient(60% 70% at 0% 100%,rgba(88,193,203,.35),transparent 60%),radial-gradient(50% 60% at 100% 0%,#7B3FE6,transparent 70%),linear-gradient(135deg,#4A2BB8,#3A1D96 45%,#211058)"
STRIP = "linear-gradient(90deg,#58C1CB,#5B53D9 30%,#7232DF 60%,#3A1D96)"


def slide(s, dark, bh=38, top=19):
    """960×540 的缩小页面，右上角按演示实际比例放置（76px/1920 → 38px）。"""
    bg = DARKBG if dark else "#F7F6FB"
    strip = "" if dark else f'<i class="strip" style="background:{STRIP}"></i>'
    t = "#FFFFFF" if dark else "#1B1630"
    bar = "rgba(255,255,255,.18)" if dark else "#E4E0F0"
    return (f'<div class="slide" style="background:{bg}">{strip}<div class="brand" style="top:{top}px"><div style="height:{bh}px">{s}</div></div>'
            f'<div class="ttl" style="color:{t}">为什么现在需要企业级 AI 智能体</div>'
            f'<div class="cards">' + "".join(f'<i style="background:{bar}"></i>' for _ in range(3)) + "</div></div>")


def hero(s, dark):
    """C 放大用在内容中：页面中部的大尺寸品牌行。"""
    bg = DARKBG if dark else "#F7F6FB"
    strip = "" if dark else f'<i class="strip" style="background:{STRIP}"></i>'
    sub = "#C9C2E8" if dark else "#5D5873"
    return (f'<div class="slide" style="background:{bg}">{strip}<div class="hero">{s}'
            f'<div class="hsub" style="color:{sub}">开源的企业级 AI 智能体</div></div></div>')


secs = []
for key, title, fn, desc in NEW:
    lt, dk = fn(False), fn(True)
    vh = lambda v: float(v.split('viewBox="')[1].split('"')[0].split()[3])
    bh = round(66 * vh(lt) / vh(opt_f1(False)), 1) if key[0] in "fg" else 56
    (OUT / f"{key}-浅底.svg").write_text(lt, encoding="utf-8")
    (OUT / f"{key}-深底.svg").write_text(dk, encoding="utf-8")
    secs.append(f"""<section id="{key}"><h2>{title} <span class="rec">{'新' if key[0] == 'g' else '上一轮'}</span></h2><p>{desc}</p>
<div class="big{' tall' if key[0] in 'fg' else ''}"><div class="tile">{lt}</div><div class="tile dk" style="background:{DARKBG}">{dk}</div></div>
<div class="pair">{slide(lt, False, bh, 15)}{slide(dk, True, bh, 15)}</div></section>""")
cl, cd = opt_c(False), opt_c(True)
secs.append(f"""<section id="c-big"><h2>C · 放大用在页面内容里 <span class="rec">新</span></h2><p>一行版不放角上，作为页面里的大元素使用，例如封面、章节页、尾页或海报中部。这里放在页面中间，宽度约占页面一半；页面右上角用上面的上下结构版。</p>
<div class="pair">{hero(cl, False).replace('<div class="hero">', '<div class="brand" style="top:15px"><div style="height:56px">' + opt_e2(False) + '</div></div><div class="hero">')}{hero(cd, True).replace('<div class="hero">', '<div class="brand" style="top:15px"><div style="height:56px">' + opt_e2(True) + '</div></div><div class="hero">')}</div></section>
<h1 style="margin-top:40px;font-size:26px">之前的方案（存档）</h1>""")
for key, title, fn, desc in OPTIONS:
    lt, dk = fn(False), fn(True)
    (OUT / f"{key}-浅底.svg").write_text(lt, encoding="utf-8")
    (OUT / f"{key}-深底.svg").write_text(dk, encoding="utf-8")
    tag = ' <span class="rec">已选 · 用在内容中</span>' if key == "c" else ""
    secs.append(f"""<section id="{key}"><h2>{title}{tag}</h2><p>{desc}</p>
<div class="big"><div class="tile">{lt}</div><div class="tile dk" style="background:{DARKBG}">{dk}</div></div>
<div class="pair">{slide(lt, False)}{slide(dk, True)}</div></section>""")

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · 右上角标语组合 · 排版方案</title><style>
body{{margin:0;background:#F7F6FB;color:#1B1630;font-family:"Microsoft YaHei","PingFang SC",SimHei,sans-serif;}}
main{{max-width:1980px;margin:0 auto;padding:40px 48px 80px;}}
a.back{{color:#5D5873;text-decoration:none;font-size:15px;}}
h1{{font-size:34px;margin:10px 0 6px;}} .lead{{color:#5D5873;font-size:16px;line-height:1.7;max-width:1100px;margin:0 0 30px;}}
section{{border-top:2px solid #1B1630;padding:22px 0 40px;}} h2{{font-size:24px;margin:0 0 6px;}}
section p{{color:#5D5873;font-size:16px;line-height:1.7;max-width:1100px;margin:0 0 18px;}}
.rec{{display:inline-block;background:#5B2BC9;color:#fff;font-size:14px;padding:3px 10px;border-radius:4px;vertical-align:4px;margin-left:8px;}}
.big{{display:flex;gap:16px;margin-bottom:16px;flex-wrap:wrap;}}
.tile{{background:#fff;border-radius:8px;padding:28px 36px;box-shadow:0 0 0 1px #E4E0F0;}} .tile svg{{height:120px;width:auto;display:block;}} .tall .tile svg{{height:240px;}}
.pair{{display:flex;gap:16px;flex-wrap:wrap;}}
.slide{{position:relative;width:960px;height:540px;border-radius:6px;overflow:hidden;box-shadow:0 0 0 1px #E4E0F0;flex:none;}}
.strip{{position:absolute;left:0;right:0;top:0;height:5px;}}
.slide .brand{{position:absolute;top:19px;right:68px;}} .slide .brand svg{{height:100%;width:auto;display:block;}}
.ttl{{position:absolute;left:75px;top:150px;font-size:30px;font-weight:700;}}
.cards{{position:absolute;left:75px;right:75px;top:240px;display:flex;gap:22px;}} .cards i{{flex:1;height:170px;border-radius:8px;}}
\n.hero{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;}} .hero svg{{width:520px;height:auto;display:block;}} .hsub{{font-size:20px;letter-spacing:.1em;}}\nol{{color:#5D5873;font-size:16px;line-height:1.8;max-width:1100px;padding-left:22px;margin:0 0 30px;}}
</style></head><body><main>
<a class="back" href="../">← 返回 logo 评审</a>
<h1>右上角标语组合 · 排版方案</h1>
<p class="lead">每个方案先放大看一次，再按演示里的真实大小（右上角高 76 px，这里整页缩到一半）放进白页和紫页。</p>
<ol>
<li><b>不协调的原因</b>：中文是等高的方块，“AI Native”大小写混排、顶边参差；硬把两行拉成等宽后，中文比英文高出三成，上轻下重。</li>
<li><b>经典做法</b>：中英文放在一起时，几乎总是<b>一个做主、一个做辅</b>——辅助的那一种用全大写或小字、拉开字距，变成一条整齐的细带，去衬托主角；或者干脆排成一行。很少让两种文字同样大小上下硬叠。</li>
</ol>
{''.join(secs)}
</main></body></html>"""
(OUT / "index.html").write_text(page, encoding="utf-8")
print("ok", OUT)
