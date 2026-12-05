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
    """横排：标志 + 两行（AI Native / 先人一步）。两行等宽左右对齐，“先人一步”与“AI Native”同等分量。"""
    H, pad = 240, 40
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    x = pad + H + 50
    s1 = 90
    w1 = EN[600].width("AI Native", s1, -0.01)
    tr = 0.10
    s2 = w1 / ZH[500].width("先人一步", 100, tr) * 100      # 让四个字与 AI Native 等宽
    cap = EN[600].cap * s1 / EN[600].upm
    zh_h = s2 * 0.86                                            # 中文字面高度约 0.86 em
    gap = s1 * 0.26
    top = (H - (cap + gap + zh_h)) / 2
    b1 = top + cap
    b2 = b1 + gap + zh_h - s2 * 0.06
    d1, _ = EN[600].path("AI Native", s1, x, b1, -0.01)
    d2, w2 = ZH[500].path("先人一步", s2, x + 2, b2, tr)
    W = x + max(w1, w2) + pad
    zh_col = main if on_dark else INK
    return svg(place_mark(style, on_dark, pad, 0, H) + p(d1, main) + p(d2, zh_col), W, H), W, H


def lockup_full(style, on_dark):
    """横排：标志 + czon agent，下方小字 AI Native · 先人一步。"""
    H, pad = 260, 40
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    x = pad + H + 56
    wm, ww = wordmark("lower", x, 124, 112, on_dark)
    d1, w1 = EN[500].path("AI Native", 48, x + 4, 214, 0.02)
    dot_x = x + 4 + w1 + 22
    d2, w2 = ZH[500].path("先人一步", 48, dot_x + 34, 216, 0.12)
    dot = f'<circle cx="{f(dot_x + 10)}" cy="197" r="6" fill="{GOLD}"/>'
    W = x + max(ww, w1 + 50 + w2) + pad
    return svg(place_mark(style, on_dark, pad, 0, H) + wm + p(d1, sub) + dot + p(d2, sub), W, H), W, H


def lockup_vertical(style, on_dark):
    """竖排：标志在上，czon agent 居中，下方 AI Native · 先人一步。"""
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    W = 900
    m = 320
    body = place_mark(style, on_dark, (W - m) / 2, 40, m)
    _, ww = wordmark("lower", 0, 0, 104, on_dark)
    wm, _ = wordmark("lower", (W - ww) / 2, 40 + m + 130, 104, on_dark)
    w1 = EN[500].width("AI Native", 46, 0.02)
    w2 = ZH[500].width("先人一步", 46, 0.12)
    tot = w1 + 50 + w2
    x0 = (W - tot) / 2
    d1, _ = EN[500].path("AI Native", 46, x0, 40 + m + 216, 0.02)
    d2, _ = ZH[500].path("先人一步", 46, x0 + w1 + 50, 40 + m + 218, 0.12)
    dot = f'<circle cx="{f(x0 + w1 + 25)}" cy="{f(40 + m + 199)}" r="6" fill="{GOLD}"/>'
    H = 40 + m + 262
    return svg(body + wm + p(d1, sub) + dot + p(d2, sub), W, H), W, H


def lockup_slogan_row(style, on_dark, zh_text="先人一步"):
    """一行：标志 + AI Native · 先人一步。"""
    H, pad = 240, 40
    main, sub = (WHITE, GRAY_D) if on_dark else (INK, GRAY)
    x = pad + H + 56
    size = 96
    base = H / 2 + EN[600].cap * size / EN[600].upm / 2
    d1, w1 = EN[600].path("AI Native", size, x, base, -0.01)
    dx = x + w1 + 34
    dot = f'<circle cx="{f(dx + 10)}" cy="{f(H / 2)}" r="10" fill="{GOLD}"/>'
    d2, w2 = ZH[500].path(zh_text, size, dx + 54, base + 6, 0.08)
    W = dx + 54 + w2 + pad
    return svg(place_mark(style, on_dark, pad, 0, H) + p(d1, main) + dot + p(d2, main), W, H), W, H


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
for title, fn in (("标志 + AI Native / 先人一步（两行）", lockup_slogan_stack),
                  ("标志 + czon agent + AI Native · 先人一步（完整横排）", lockup_full)):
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
rows.insert(0, f"<h3>一行：标志 + AI Native · 先人一步</h3><div class='row'>{tile(scaled(s1, w, h, 90), '#FFFFFF')}"
            f"{tile(scaled(s2, w, h, 90), DARKBG)}{tile(scaled(s3, w, h, 90), '#FFFFFF')}</div>")
sec.append("<section><h2>三、带标语 · AI Native 先人一步</h2><p>依次是反色版浅底、深底、徽章版。</p>" + "".join(rows) + "</section>")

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
