#!/usr/bin/env python3
"""czon logo 定稿：标志三种形式 + 带字组合。

需要 fontTools 和两个 OFL 字体（Manrope、Noto Sans SC）。字体路径用环境变量指定：
    FONT_DIR=/path/to/fonts  python3 scripts/build_logo_final.py
输出：素材/logo/定稿/
"""
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_logo_v3 as L  # noqa: E402
from textpath import TextPath  # noqa: E402

FONT_DIR = pathlib.Path(os.environ["FONT_DIR"])
OUT = L.OUT.parent / "定稿"
(OUT / "标志").mkdir(parents=True, exist_ok=True)
(OUT / "组合").mkdir(parents=True, exist_ok=True)

WHITE, INK, GOLD = "#FFFFFF", "#1B1630", "#E9A92E"   # 视觉规范 v3：白 / 墨紫 / 标志金
GRAY, GRAY_D = "#5D5873", "#C9C2E8"   # 浅底 / 深底上的次要文字（灰紫 / 淡紫）
# 徽章底色：深紫渐变（与演示的渐变页一致）
BADGE = ('<defs><linearGradient id="czbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4A2BB8"/>'
         '<stop offset=".5" stop-color="#3A1D96"/><stop offset="1" stop-color="#211058"/></linearGradient></defs>')

EN = {w: TextPath(FONT_DIR / "Manrope.ttf", w) for w in (300, 400, 500, 600, 700)}
ZH = {w: TextPath(FONT_DIR / "NotoSansSC.ttf", w) for w in (300, 400, 500)}


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


TAG1, TAG2 = "AI Native", "Data to Done"     # 标语：大小写固定，不改全大写；两段之间只留空隙，不加圆点


def ink(tp, s, size, tr=0.0):
    """文字墨迹范围 (左, 上, 右, 下)，原点 x=0、基线 y=0。"""
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.transformPen import TransformPen
    k = size / tp.upm
    bp = BoundsPen(tp.gs)
    cur = 0.0
    for i, ch in enumerate(s):
        g = tp.cmap[ord(ch)]
        tp.gs[g].draw(TransformPen(bp, (k, 0, 0, -k, cur, 0)))
        cur += tp.gs[g].width * k + (tr * size if i < len(s) - 1 else 0)
    return bp.bounds


def tagline(tp, size, x, baseline, color):
    """一行标语 AI Native  Data to Done，x 为墨迹左边缘。返回 (svg, 墨迹宽度)。"""
    e1, e2 = ink(tp, TAG1, size), ink(tp, TAG2, size)
    gap = size * 0.64
    d1, _ = tp.path(TAG1, size, x - e1[0], baseline)
    x2 = x + (e1[2] - e1[0]) + gap
    d2, _ = tp.path(TAG2, size, x2 - e2[0], baseline)
    return p(d1, color) + p(d2, color), (x2 - x) + (e2[2] - e2[0])


# ---------- 标志（1000×1000 内容） ----------
def mark_body(style, on_dark):
    """style: badge-square / badge-circle / plain（反色版：浅底墨黑，深底白）。"""
    if style == "plain":
        return L.mark(WHITE if on_dark else INK, GOLD, 3)
    inner = f'<g transform="translate(170 170) scale(0.66)">{L.mark(WHITE, GOLD, 3)}</g>'
    if style == "badge-circle":
        return BADGE + '<circle cx="500" cy="500" r="470" fill="url(#czbg)"/>' + inner
    return BADGE + '<rect x="30" y="30" width="940" height="940" rx="210" fill="url(#czbg)"/>' + inner


def svg(body, w, h, bg=None):
    rect = f'<rect width="{f(w)}" height="{f(h)}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}" width="{f(w)}" height="{f(h)}">'
            f"{rect}{body}</svg>")


STYLES = {"badge-square": "徽章-圆角方", "badge-circle": "徽章-圆形", "plain": "反色"}
for st, zh in STYLES.items():
    (OUT / "标志" / f"{zh}-浅底用.svg").write_text(svg(mark_body(st, False), 1000, 1000), encoding="utf-8")
    if st == "plain":
        (OUT / "标志" / f"{zh}-深底用.svg").write_text(svg(mark_body(st, True), 1000, 1000), encoding="utf-8")


# ---------- 组合 ----------
def place_mark(style, on_dark, x, y, size):
    if style == "plain":  # 无徽章时标志四周留白较多，放大一档与文字平衡
        x, y, size = x - size * 0.08, y - size * 0.08, size * 1.16
    s = size / 1000
    return f'<g transform="translate({f(x)} {f(y)}) scale({s:.4f})">{mark_body(style, on_dark)}</g>'


def p(d, color):
    return f'<path d="{d}" fill="{color}"/>'


def name_parts(case):
    return {"lower": ("czon", "agent"), "title": ("Czon", "Agent"), "upper": ("CZON", "AGENT")}[case]


def wordmark(case, x, baseline, size, on_dark):
    """czon agent 字标：czon 粗，agent 细且偏灰。返回 (svg, 宽度)。"""
    a, b = name_parts(case)
    tr = 0.06 if case == "upper" else -0.01
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    wa = 700 if case != "upper" else 600
    wb = 400 if case != "upper" else 300
    d1, w1 = EN[wa].path(a, size, x, baseline, tr)
    gap = size * (0.28 if case != "upper" else 0.36)
    d2, w2 = EN[wb].path(b, size, x + w1 + gap, baseline, tr)
    return p(d1, main) + p(d2, sub), w1 + gap + w2


def lockup_name(case, style, on_dark):
    """横排：标志 + czon agent。"""
    H = 240
    m = H
    size = 120
    cap = EN[700].xh * size / EN[700].upm if case == "lower" else EN[700].cap * size / EN[700].upm
    baseline = H / 2 + cap / 2
    pad = 40
    wm, ww = wordmark(case, m + 56 + pad, baseline, size, on_dark)
    W = pad + m + 56 + ww + pad
    return svg(place_mark(style, on_dark, pad, 0, m) + wm, W, H, None), W, H


def lockup_slogan_stack(style, on_dark):
    """上下结构：标志居中在上，下方一行 AI Native  Data to Done 居中（Manrope 常规体）。
    演示和资料每页右上角用这一款：标志显示约 70 px 高，文字约 12 px。"""
    main = WHITE if on_dark else INK
    M, pad, top, gap, size = 270, 30, 20, 28, 46
    tp = EN[400]
    e1, e2 = ink(tp, TAG1, size), ink(tp, TAG2, size)
    tw = (e1[2] - e1[0]) + size * 0.64 + (e2[2] - e2[0])
    asc, desc = min(e1[1], e2[1]), max(e1[3], e2[3])
    k = M * 1.16 / 1000
    ink_l, ink_r = 132 * k, 838 * k              # 标志节点墨迹左右边缘（相对标志框）
    W = max(tw, ink_r - ink_l) + pad * 2
    H = top + M + gap + (desc - asc) + top
    mx = W / 2 - (ink_l + ink_r) / 2
    if style == "plain":                         # 反色版：标志四周留白多，放大 1.16 倍并按节点墨迹居中
        mark = f'<g transform="translate({f(mx)} {f(top - M * 0.08)}) scale({k:.4f})">{mark_body(style, on_dark)}</g>'
    else:                                        # 徽章版：徽章本身有底，按方框居中
        mark = f'<g transform="translate({f((W - M) / 2)} {f(top)}) scale({M / 1000:.4f})">{mark_body(style, on_dark)}</g>'
    t, _ = tagline(tp, size, (W - tw) / 2, top + M + gap - asc, main)
    return svg(mark + t, W, H), W, H


def lockup_full(style, on_dark):
    """横排：标志 + czon agent，下方小字 AI Native  Data to Done。"""
    H, pad = 260, 40
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    x = pad + H + 56
    wm, ww = wordmark("lower", x, 124, 112, on_dark)
    t, tw = tagline(EN[400], 48, x + 4, 214, sub)
    W = x + max(ww, tw + 4) + pad
    return svg(place_mark(style, on_dark, pad, 0, H) + wm + t, W, H), W, H


def lockup_vertical(style, on_dark):
    """竖排：标志在上，czon agent 居中，下方 AI Native  Data to Done。"""
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    W = 900
    m = 320
    body = place_mark(style, on_dark, (W - m) / 2, 40, m)
    _, ww = wordmark("lower", 0, 0, 104, on_dark)
    wm, _ = wordmark("lower", (W - ww) / 2, 40 + m + 130, 104, on_dark)
    _, tw = tagline(EN[400], 44, 0, 0, sub)
    t, _ = tagline(EN[400], 44, (W - tw) / 2, 40 + m + 216, sub)
    H = 40 + m + 262
    return svg(body + wm + t, W, H), W, H


def lockup_slogan_row(style, on_dark):
    """一行：标志 ｜ AI Native  Data to Done。放大用在页面内容中（封面、章节页、海报中部）。"""
    H, pad = 240, 40
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    x = pad + H + 56
    rule = f'<rect x="{f(x)}" y="{f(H * 0.26)}" width="3" height="{f(H * 0.48)}" fill="{sub}" opacity=".55"/>'
    x += 3 + 56
    size = 92
    tp = EN[400]
    e1 = ink(tp, TAG1, size)
    t, tw = tagline(tp, size, x, H / 2 - (e1[1] + e1[3]) / 2, main)
    W = x + tw + pad
    return svg(place_mark(style, on_dark, pad, 0, H) + rule + t, W, H), W, H


# 5×7 点阵字形
DOT_FONT = {
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "N": ["#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
}


def dot_text(text, x, y, pitch, r, color, ghost=None):
    """点阵文字：亮的点用 color，不亮的位置画极淡的点（ghost），像一块点阵屏。返回 (svg, 宽度)。"""
    out = []
    cx = x
    for ch in text:
        if ch == " ":
            cx += pitch * 3
            continue
        rows = DOT_FONT[ch]
        for j, row in enumerate(rows):
            for i, c in enumerate(row):
                px, py = cx + i * pitch + pitch / 2, y + j * pitch + pitch / 2
                if c == "#":
                    out.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(r)}" fill="{color}"/>')
                elif ghost:
                    out.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(r * .55)}" fill="{ghost}"/>')
        cx += pitch * 6
    return "".join(out), cx - x - pitch


def lockup_dot(style, on_dark, ghost=True):
    """标志 + 点阵 CZON AGENT。"""
    H, pad = 240, 40
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    gh = ("#5544A8" if on_dark else "#E4E0F0") if ghost else None
    pitch = 17.5
    r = 6.6
    y = (H - 7 * pitch) / 2
    x = pad + H + 56
    s1, w1 = dot_text("CZON", x, y, pitch, r, main, gh)
    s2, w2 = dot_text("AGENT", x + w1 + pitch * 3, y, pitch, r, sub, gh)
    W = x + w1 + pitch * 3 + w2 + pad
    return svg(place_mark(style, on_dark, pad, 0, H) + s1 + s2, W, H), W, H


# 保存组合文件
files = {}
for st, zh in STYLES.items():
    for dark in ((False, True) if st == "plain" else (False,)):
        tag = f"{zh}-{'深底用' if dark else '浅底用'}"
        files[f"czon-agent-{tag}"] = lockup_name("lower", st, dark)
        files[f"AI-Native-{tag}"] = lockup_slogan_stack(st, dark)
        files[f"完整横排-{tag}"] = lockup_full(st, dark)
        files[f"完整竖排-{tag}"] = lockup_vertical(st, dark)
        files[f"一行标语-{tag}"] = lockup_slogan_row(st, dark)
        files[f"点阵-CZON-AGENT-{tag}"] = lockup_dot(st, dark)
        files[f"点阵-CZON-AGENT-无底点-{tag}"] = lockup_dot(st, dark, ghost=False)
for name, (s, _, _) in files.items():
    (OUT / "组合" / f"{name}.svg").write_text(s, encoding="utf-8")


# ---------- 预览页 ----------
def tile(content, bg, w=None):
    style = f"background:{bg};" + (f"width:{w}px;" if w else "")
    return f'<div class="tile" style="{style}">{content}</div>'


def scaled(s, w, h, target_h):
    return s.replace(f'width="{f(w)}" height="{f(h)}"', f'width="{f(w * target_h / h)}" height="{target_h}"', 1)


DARKBG = "linear-gradient(135deg,#4A2BB8,#3A1D96 45%,#211058)"
sec = []

def mark_tile(st, dark, cap):
    m = svg(mark_body(st, dark), 1000, 1000).replace('width="1000" height="1000"', 'width="200" height="200"', 1)
    return f'<div class="cell">{tile(m, DARKBG if dark else "#FFFFFF")}<div class="cap">{cap}</div></div>'


marks_html = "".join(mark_tile(st, False, f"{zh} · 浅底") for st, zh in STYLES.items()) + mark_tile("plain", True, "反色 · 深底")
sec.append(f"<section><h2>一、标志定稿</h2><p>第 3、4、5 种：圆角方徽章、圆形徽章、反色版（浅底墨紫 / 深底白）。徽章底为深紫渐变，与视觉规范 v3 一致。</p><div class='row'>{marks_html}</div></section>")

rows = []
s1, w, h = lockup_name("lower", "plain", False)
s2, _, _ = lockup_name("lower", "plain", True)
s3, _, _ = lockup_name("lower", "badge-square", False)
sec.append("<section><h2>二、czon agent 字标（全小写）</h2><p>czon 粗体，agent 常规体偏灰。依次是反色版浅底、深底、徽章版。</p><div class='row'>"
           f"{tile(scaled(s1, w, h, 90), '#FFFFFF')}{tile(scaled(s2, w, h, 90), DARKBG)}{tile(scaled(s3, w, h, 90), '#FFFFFF')}</div></section>")

rows = []
for title, fn in (("标志在上 + 一行 AI Native  Data to Done（页面右上角）", lockup_slogan_stack),
                  ("标志 + czon agent + AI Native  Data to Done（完整横排）", lockup_full)):
    s1, w, h = fn("plain", False)
    s2, _, _ = fn("plain", True)
    s3, _, _ = fn("badge-circle", False)
    rows.append(f"<h3>{title}</h3><div class='row'>{tile(scaled(s1, w, h, 100), '#FFFFFF')}"
                f"{tile(scaled(s2, w, h, 100), DARKBG)}{tile(scaled(s3, w, h, 100), '#FFFFFF')}</div>")
s1, w, h = lockup_vertical("plain", False)
s2, _, _ = lockup_vertical("plain", True)
s3, _, _ = lockup_vertical("badge-square", False)
rows.append(f"<h3>竖排（封面、海报、易拉宝）</h3><div class='row'>{tile(scaled(s1, w, h, 300), '#FFFFFF')}"
            f"{tile(scaled(s2, w, h, 300), DARKBG)}{tile(scaled(s3, w, h, 300), '#FFFFFF')}</div>")
s1, w, h = lockup_slogan_row("plain", False)
s2, _, _ = lockup_slogan_row("plain", True)
s3, _, _ = lockup_slogan_row("badge-square", False)
rows.insert(0, f"<h3>一行：标志 ｜ AI Native  Data to Done（放大用在页面内容中）</h3><div class='row'>{tile(scaled(s1, w, h, 90), '#FFFFFF')}"
            f"{tile(scaled(s2, w, h, 90), DARKBG)}{tile(scaled(s3, w, h, 90), '#FFFFFF')}</div>")
sec.append("<section><h2>三、带标语 · AI Native  Data to Done</h2><p>依次是反色版浅底、深底、徽章版。</p>" + "".join(rows) + "</section>")

drows = []
for ghost, label in ((True, "带底点（点阵屏效果）"), (False, "不带底点（只有亮点）")):
    s1, w, h = lockup_dot("plain", False, ghost)
    s2, _, _ = lockup_dot("plain", True, ghost)
    s3, _, _ = lockup_dot("badge-square", False, ghost)
    drows.append(f"<h3>{label}</h3><div class='row'>{tile(scaled(s1, w, h, 90), '#FFFFFF')}"
                 f"{tile(scaled(s2, w, h, 90), DARKBG)}{tile(scaled(s3, w, h, 90), '#FFFFFF')}</div>")
sec.append("<section><h2>四、点阵字标 · CZON AGENT</h2><p>字母由 5×7 的圆点组成，与标志里的节点是同一种语言。CZON 为主色，AGENT 偏灰。依次是反色版浅底、深底、徽章版。</p>"
           + "".join(drows) + "</section>")

page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon logo 定稿</title>
<style>
body{{margin:0;padding:40px 48px;background:#F7F6FB;color:#1B1630;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;width:1500px;}}
h1{{font-size:30px;margin:0 0 20px;}} section{{margin-bottom:34px;}} h2{{font-size:22px;margin:0 0 4px;}} h3{{font-size:16px;margin:16px 0 8px;color:#33312D;}}
section p{{margin:0 0 10px;font-size:14px;color:#55524C;}}
.row{{display:flex;gap:14px;flex-wrap:wrap;}} .tile{{padding:26px 30px;border-radius:6px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1px rgba(0,0,0,.06);}}
.cap{{font-size:13px;color:#55524C;margin-top:6px;}}
</style></head><body><h1>czon logo 定稿</h1>{''.join(sec)}</body></html>"""
(OUT / "preview.html").write_text(page, encoding="utf-8")
print("ok", len(files), "个组合文件")
