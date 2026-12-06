"""演示 v2 的图表：生成内联 SVG（不依赖外部库，只用系统字体）。

图表形式参考麦肯锡报告与 ECharts 示例：点阵小多图、环形仪表、瀑布图、气泡矩阵、雷达图、甘特图。
"""
import itertools
import math

_ids = itertools.count(1)


def uniq(svg):
    """每个 SVG 的渐变 id 唯一，避免多张图之间互相引用失效。"""
    k = next(_ids)
    for g in ("g-main", "g-teal"):
        svg = svg.replace(f'id="{g}"', f'id="{g}-{k}"').replace(f"url(#{g})", f"url(#{g}-{k})")
    return svg

DASH = 'stroke-dasharray="6 5"'
FONT = 'font-family="Arial,PingFang SC,Microsoft YaHei"'
INK, SUB, MUTE = "#1B1630", "#5D5873", "#9C97AE"
V1, V2, TEAL, ORANGE = "#5B53D9", "#7232DF", "#58C1CB", "#C2410C"
DEFS = ('<defs><linearGradient id="g-main" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{V1}"/><stop offset="1" stop-color="{V2}"/></linearGradient>'
        f'<linearGradient id="g-teal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TEAL}"/>'
        f'<stop offset="1" stop-color="{V1}"/></linearGradient></defs>')


def dot_multiples(items, w=900, cell=13, gap=5):
    """点阵小多图：每项一个 10×10 方阵，填充数 = 百分比。items: [(值, 标签, 是否强调)]"""
    n = len(items)
    blk = 10 * cell + 9 * gap
    sp = (w - n * blk) / (n - 1)
    h = blk + 120
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    for k, (v, lab, hot) in enumerate(items):
        x0 = k * (blk + sp)
        s += f'<text x="{x0}" y="44" font-size="46" font-weight="bold" fill="{ORANGE if hot else INK}">{v}<tspan font-size="24">%</tspan></text>'
        for i in range(100):
            r, c = divmod(i, 10)
            # 自下而上、自左而右填充
            on = (9 - r) * 10 + c < v
            fill = (ORANGE if hot else "url(#g-main)") if on else "rgba(90,60,200,.08)"
            s += f'<rect x="{x0 + c * (cell + gap):.1f}" y="{62 + r * (cell + gap):.1f}" width="{cell}" height="{cell}" rx="3" fill="{fill}"/>'
        lines = lab.split("\n")
        for j, ln in enumerate(lines):
            s += f'<text x="{x0}" y="{62 + blk + 30 + j * 22}" font-size="{17 if j == 0 else 14}" fill="{INK if j == 0 else MUTE}">{ln}</text>'
    return uniq(s + "</svg>")


def ring(v, big, label, sub, color="url(#g-main)", size=260, track="rgba(90,60,200,.09)", text=INK):
    """环形仪表：v 为 0–100。"""
    r = size / 2 - 18
    c = size / 2
    L = 2 * math.pi * r
    s = (f'<svg viewBox="0 0 {size} {size + 70}" {FONT}>{DEFS}'
         f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{track}" stroke-width="22"/>'
         f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{color}" stroke-width="22" stroke-linecap="round" '
         f'stroke-dasharray="{L * v / 100:.1f} {L:.1f}" transform="rotate(-90 {c} {c})"/>'
         f'<text x="{c}" y="{c + 6}" text-anchor="middle" font-size="64" font-weight="bold" fill="{text}">{big}</text>'
         f'<text x="{c}" y="{c + 40}" text-anchor="middle" font-size="16" fill="{MUTE}">{sub}</text>'
         f'<text x="{c}" y="{size + 44}" text-anchor="middle" font-size="19" fill="{text}">{label}</text>')
    return uniq(s + "</svg>")


def waterfall(w=860, h=400):
    """瀑布图：16% → +38 → +46 → ≈100%"""
    x0, y0, base = 70, 30, 330  # 坐标区
    sc = (base - y0) / 100
    cols = [("直接写 SQL", 0, 16, "abs"), ("补业务语义", 16, 54, "inc"), ("按口径计算", 54, 100, "inc"), ("结果", 0, 100, "abs")]
    bw, step = 120, 190
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    for g in (0, 25, 50, 75, 100):
        y = base - g * sc
        s += f'<line x1="{x0}" y1="{y}" x2="{w - 20}" y2="{y}" stroke="rgba(60,40,140,{.22 if g == 0 else .08})"/>'
        s += f'<text x="{x0 - 12}" y="{y + 5}" text-anchor="end" font-size="14" fill="{MUTE}">{g}</text>'
    for i, (lab, a, b, kind) in enumerate(cols):
        x = x0 + 40 + i * step
        top, bot = base - b * sc, base - a * sc
        fill = "url(#g-main)" if i == 3 else ("rgba(91,83,217,.30)" if kind == "abs" else "url(#g-teal)")
        s += f'<rect x="{x}" y="{top:.1f}" width="{bw}" height="{bot - top:.1f}" rx="6" fill="{fill}"/>'
        if i < 3:
            nx = x0 + 40 + (i + 1) * step
            s += f'<line x1="{x + bw}" y1="{top:.1f}" x2="{nx}" y2="{top:.1f}" stroke="{SUB}" stroke-dasharray="4 4"/>'
        val = {0: "16%", 1: "+38", 2: "+46", 3: "≈100%"}[i]
        col = INK if kind == "abs" else "#2E8C97"
        if i == 3:
            col = V2
        s += f'<text x="{x + bw / 2}" y="{top - 12:.1f}" text-anchor="middle" font-size="26" font-weight="bold" fill="{col}">{val}</text>'
        s += f'<text x="{x + bw / 2}" y="{base + 30}" text-anchor="middle" font-size="17" fill="{INK}">{lab}</text>'
    s += f'<text x="{x0 + 40 + step + bw / 2}" y="{base + 52}" text-anchor="middle" font-size="13" fill="{MUTE}">个百分点</text>'
    s += f'<text x="{x0 + 40 + 2 * step + bw / 2}" y="{base + 52}" text-anchor="middle" font-size="13" fill="{MUTE}">个百分点</text>'
    return uniq(s + "</svg>")


def bubble_matrix(points, w=980, h=600):
    """气泡矩阵：x 数据就绪度，y 业务价值，r 发生频次。points: [(名称, x, y, r, 是否首选)]"""
    L, T, R, B = 90, 30, w - 30, h - 70
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    mx, my = (L + R) / 2, (T + B) / 2
    s += f'<rect x="{mx}" y="{T}" width="{R - mx}" height="{my - T}" rx="14" fill="rgba(91,43,201,.07)"/>'
    s += f'<text x="{R - 16}" y="{T + 30}" text-anchor="end" font-size="18" font-weight="bold" fill="{V2}">先做：价值高、底子好</text>'
    s += f'<text x="{L + 16}" y="{T + 30}" font-size="16" fill="{MUTE}">先补底子，再上智能</text>'
    s += f'<text x="{R - 16}" y="{B - 16}" text-anchor="end" font-size="16" fill="{MUTE}">顺手做：快速见效</text>'
    s += f'<text x="{L + 16}" y="{B - 16}" font-size="16" fill="{MUTE}">暂缓</text>'
    s += f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="rgba(60,40,140,.3)"/><line x1="{L}" y1="{T}" x2="{L}" y2="{B}" stroke="rgba(60,40,140,.3)"/>'
    s += f'<line x1="{mx}" y1="{T}" x2="{mx}" y2="{B}" stroke="rgba(60,40,140,.15)" stroke-dasharray="5 5"/><line x1="{L}" y1="{my}" x2="{R}" y2="{my}" stroke="rgba(60,40,140,.15)" stroke-dasharray="5 5"/>'
    s += f'<text x="{(L + R) / 2}" y="{B + 44}" text-anchor="middle" font-size="18" fill="{SUB}">数据就绪度 →　（数据在系统里、口径已定、权限清楚）</text>'
    s += f'<text x="{L - 40}" y="{(T + B) / 2}" text-anchor="middle" font-size="18" fill="{SUB}" transform="rotate(-90 {L - 40} {(T + B) / 2})">业务价值 →　（频次 × 耗时 × 影响）</text>'
    for name, x, y, r, top in points:
        cx, cy = L + x / 100 * (R - L), B - y / 100 * (B - T)
        fill = "url(#g-main)" if top else "rgba(91,83,217,.22)"
        s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="2"/>'
        s += f'<text x="{cx:.0f}" y="{cy + r + 24:.0f}" text-anchor="middle" font-size="{19 if top else 17}" font-weight="{"bold" if top else "normal"}" fill="{V2 if top else INK}">{name}</text>'
    return uniq(s + "</svg>")


def radar(axes, series, w=560, h=500):
    """雷达图。axes: [标签]；series: [(值列表 0–5, 颜色, 是否填充, 名称)]"""
    cx, cy, R = w / 2, h / 2 + 10, 180
    n = len(axes)
    pt = lambda i, v: (cx + R * v / 5 * math.sin(2 * math.pi * i / n), cy - R * v / 5 * math.cos(2 * math.pi * i / n))
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    for lv in range(1, 6):
        ps = " ".join(f"{pt(i, lv)[0]:.1f},{pt(i, lv)[1]:.1f}" for i in range(n))
        s += f'<polygon points="{ps}" fill="{"rgba(90,60,200,.03)" if lv % 2 else "none"}" stroke="rgba(60,40,140,.14)"/>'
    for i, a in enumerate(axes):
        x, y = pt(i, 5)
        s += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="rgba(60,40,140,.14)"/>'
        lx, ly = pt(i, 6.1)
        s += f'<text x="{lx:.1f}" y="{ly + 6:.1f}" text-anchor="middle" font-size="19" font-weight="bold" fill="{INK}">{a}</text>'
    for vals, col, fill, _ in series:
        ps = " ".join(f"{pt(i, v)[0]:.1f},{pt(i, v)[1]:.1f}" for i, v in enumerate(vals))
        s += f'<polygon points="{ps}" fill="{col if fill else "none"}" fill-opacity="{.22 if fill else 0}" stroke="{col}" stroke-width="{3 if fill else 2}" {"" if fill else DASH}/>'
        if fill:
            for i, v in enumerate(vals):
                x, y = pt(i, v)
                s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{col}" stroke="#fff" stroke-width="2"/>'
    return uniq(s + "</svg>")


def gantt(rows, weeks=12, w=1640, h=430):
    """甘特图。rows: [(阶段, 说明, 起周, 止周, 交付物, 颜色)]"""
    L, T = 300, 46
    cw = (w - L - 20) / weeks
    rh = (h - T - 20) / len(rows)
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    for k in range(weeks + 1):
        x = L + k * cw
        s += f'<line x1="{x:.1f}" y1="{T - 10}" x2="{x:.1f}" y2="{h - 10}" stroke="rgba(60,40,140,{.16 if k % 4 == 0 else .06})"/>'
        if k < weeks:
            s += f'<text x="{x + cw / 2:.1f}" y="{T - 18}" text-anchor="middle" font-size="14" fill="{MUTE}">W{k + 1}</text>'
    for i, (name, desc, a, b, out, col) in enumerate(rows):
        y = T + i * rh
        s += f'<text x="0" y="{y + rh / 2 - 4:.1f}" font-size="24" font-weight="bold" fill="{INK}">{name}</text>'
        s += f'<text x="0" y="{y + rh / 2 + 22:.1f}" font-size="16" fill="{SUB}">{desc}</text>'
        x1, x2 = L + (a - 1) * cw, L + b * cw
        s += f'<rect x="{x1 + 3:.1f}" y="{y + rh / 2 - 22:.1f}" width="{x2 - x1 - 6:.1f}" height="44" rx="10" fill="{col}"/>'
        s += f'<text x="{x1 + 20:.1f}" y="{y + rh / 2 + 7:.1f}" font-size="17" fill="#fff" font-weight="bold">{out}</text>'
        s += f'<path d="M{x2:.1f} {y + rh / 2 - 12:.1f} l12 12 l-12 12 l-12 -12z" fill="{V2 if i < len(rows) - 1 else ORANGE}" stroke="#fff" stroke-width="2"/>'
    return uniq(s + "</svg>")
