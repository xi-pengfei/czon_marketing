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


# ---------------- v5：配图与麦肯锡式图表 ----------------
DEEP, GOLD = "#211058", "#F4C46B"
W = "#FFFFFF"


def hero_flow(w=900, h=620):
    """封面：企业系统汇入智能体，再变成动作。白色线稿，用于深色背景。"""
    src = ["主流 ERP", "MES", "WMS", "CRM", "OA · 审批", "SRM", "财务", "共享文件"]
    out = [("回答", "每个数字带来源"), ("单据", "等待人工确认"), ("待办", "已派发给负责人")]
    cx, cy = 470, h / 2
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    s += f'<defs><radialGradient id="hg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>'
    for i, t in enumerate(src):
        y = 50 + i * (h - 100) / (len(src) - 1)
        s += f'<path d="M150 {y:.0f} C 300 {y:.0f}, 330 {cy}, {cx - 70} {cy}" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="1.6"/>'
        s += f'<circle cx="150" cy="{y:.0f}" r="4" fill="#fff"/>'
        s += f'<rect x="0" y="{y - 19:.0f}" width="138" height="38" rx="19" fill="#fff" fill-opacity=".14" stroke="#fff" stroke-opacity=".35"/>'
        s += f'<text x="69" y="{y + 6:.0f}" text-anchor="middle" font-size="16" fill="#fff">{t}</text>'
    s += f'<circle cx="{cx}" cy="{cy}" r="150" fill="url(#hg)"/>'
    for r, o in ((112, .18), (86, .3)):
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity="{o}" stroke-dasharray="3 6"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="62" fill="#fff" fill-opacity=".16" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>'
    s += f'<text x="{cx}" y="{cy + 9}" text-anchor="middle" font-size="27" font-weight="bold" fill="#fff">czon</text>'
    s += f'<circle cx="{cx + 44}" cy="{cy - 44}" r="9" fill="{GOLD}"/>'
    for i, (a, b) in enumerate(out):
        y = cy + (i - 1) * 150
        s += f'<path d="M{cx + 70} {cy} C {cx + 150} {cy}, {cx + 150} {y}, {cx + 230} {y}" fill="none" stroke="{GOLD if i == 0 else "#fff"}" stroke-opacity="{1 if i == 0 else .6}" stroke-width="2.4"/>'
        s += f'<rect x="{cx + 236}" y="{y - 36}" width="190" height="72" rx="16" fill="#fff" fill-opacity=".18" stroke="#fff" stroke-opacity=".55"/>'
        s += f'<text x="{cx + 256}" y="{y - 5}" font-size="22" font-weight="bold" fill="#fff">{a}</text>'
        s += f'<text x="{cx + 256}" y="{y + 21}" font-size="15" fill="#fff" fill-opacity=".8">{b}</text>'
    return s + "</svg>"


def data_field(w=820, h=600):
    """开篇：一片沉默的数据，少数被点亮、汇聚、开口。"""
    import random
    rnd = random.Random(7)
    cols, rows, cell = 22, 15, 26
    lit = {(3, 2), (6, 5), (2, 9), (9, 12), (12, 3), (14, 8), (8, 7), (17, 11), (5, 13), (11, 10)}
    nx, ny = 640, 230
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    for r in range(rows):
        for c in range(cols):
            x, y = 20 + c * cell, 20 + r * cell * 1.1
            on = (c, r) in lit
            if on:
                s += f'<path d="M{x + 7} {y + 7} Q {(x + nx) / 2} {y - 40}, {nx} {ny}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.4"/>'
            op = .95 if on else rnd.choice((.10, .14, .18, .22))
            fill = GOLD if on and (c, r) in {(12, 3), (8, 7)} else "#fff"
            s += f'<rect x="{x}" y="{y:.0f}" width="14" height="14" rx="3" fill="{fill}" fill-opacity="{op}"/>'
    s += f'<circle cx="{nx}" cy="{ny}" r="34" fill="#fff" fill-opacity=".2" stroke="#fff" stroke-width="2"/><circle cx="{nx}" cy="{ny}" r="10" fill="{GOLD}"/>'
    return s + "</svg>"


def chap_art(kind, w=720, h=560):
    """章节页右侧线稿。"""
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    L = 'stroke="#fff" fill="none"'
    if kind == 1:  # 使用曲线上扬，回报平缓：中间的落差
        s += f'<path d="M40 500 H 690 M40 500 V 40" {L} stroke-opacity=".35"/>'
        s += f'<path d="M60 470 C 220 440, 360 300, 680 90" {L} stroke-width="5" stroke-linecap="round"/>'
        s += f'<path d="M60 480 C 260 470, 460 440, 680 400" {L} stroke-width="5" stroke-opacity=".5" stroke-dasharray="2 12" stroke-linecap="round"/>'
        s += f'<path d="M640 120 V 395" stroke="#fff" stroke-opacity=".7" stroke-width="2" stroke-dasharray="4 6"/><circle cx="640" cy="120" r="7" fill="#fff"/><circle cx="640" cy="397" r="7" fill="#fff"/>'
        s += f'<text x="560" y="70" font-size="22" fill="#fff">使用 AI</text><text x="480" y="452" font-size="22" fill="#fff" fill-opacity=".75">利润中的回报</text>'
        s += f'<text x="620" y="268" font-size="22" fill="#fff" text-anchor="end">落差</text>'
    elif kind == 2:  # 冰山：模型之上，企业上下文之下
        s += f'<path d="M0 210 H {w}" {L} stroke-opacity=".5" stroke-dasharray="6 8"/>'
        s += f'<path d="M300 210 L 360 90 L 410 150 L 450 120 L 500 210 Z" fill="#fff" fill-opacity=".85"/>'
        s += f'<path d="M300 210 L 170 330 L 220 470 L 380 540 L 560 480 L 620 330 L 500 210 Z" fill="#fff" fill-opacity=".14" stroke="#fff" stroke-opacity=".5"/>'
        s += f'<text x="520" y="110" font-size="22" fill="#fff">通用模型</text>'
        for i, t in enumerate(["单据与主数据", "指标口径", "权限与责任", "老师傅的经验"]):
            s += f'<text x="{400 if i % 2 else 260}" y="{290 + i * 52}" text-anchor="middle" font-size="21" fill="#fff" fill-opacity=".85">{t}</text>'
    elif kind == 3:  # 小内核，层层扩展
        cx, cy = 360, 280
        for r, o, t in ((250, .2, "企业系统与数据"), (185, .32, "技能"), (120, .5, "模型网关 · 连接")):
            s += f'<circle cx="{cx}" cy="{cy}" r="{r}" {L} stroke-opacity="{o + .2}" stroke-width="2"/>'
            s += f'<text x="{cx}" y="{cy - r + 30}" text-anchor="middle" font-size="18" fill="#fff" fill-opacity=".85">{t}</text>'
        s += f'<circle cx="{cx}" cy="{cy}" r="58" fill="#fff" fill-opacity=".9"/><text x="{cx}" y="{cy + 8}" text-anchor="middle" font-size="22" font-weight="bold" fill="{DEEP}">内核</text>'
        s += f'<circle cx="{cx + 41}" cy="{cy - 41}" r="8" fill="{GOLD}"/>'
    elif kind == 4:  # 场景气泡，一个被点亮
        pts = [(140, 160, 40), (260, 110, 28), (380, 200, 70), (520, 140, 34), (200, 330, 52), (360, 400, 36), (520, 330, 46), (620, 450, 26), (110, 460, 30)]
        for i, (x, y, r) in enumerate(pts):
            if i == 2:
                s += f'<circle cx="{x}" cy="{y}" r="{r + 22}" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2" stroke-dasharray="4 6"/>'
                s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".92"/><text x="{x}" y="{y + 7}" text-anchor="middle" font-size="20" font-weight="bold" fill="{DEEP}">第一个</text>'
            else:
                s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity="{.12 + (i % 3) * .08}" stroke="#fff" stroke-opacity=".5"/>'
    else:  # 两环相扣：产品 × 驻场
        s += f'<circle cx="270" cy="280" r="190" fill="#fff" fill-opacity=".1" stroke="#fff" stroke-width="2"/>'
        s += f'<circle cx="450" cy="280" r="190" fill="#fff" fill-opacity=".1" stroke="#fff" stroke-width="2"/>'
        s += f'<text x="190" y="288" text-anchor="middle" font-size="26" font-weight="bold" fill="#fff">开源产品</text>'
        s += f'<text x="530" y="288" text-anchor="middle" font-size="26" font-weight="bold" fill="#fff">驻场团队</text>'
        s += f'<text x="360" y="276" text-anchor="middle" font-size="18" fill="#fff">企业自己的</text><text x="360" y="302" text-anchor="middle" font-size="18" fill="#fff">智能体</text>'
    return s + "</svg>"


def slope(pairs, w=520, h=360, dark=True, lo=0, hi=50):
    """斜率图。pairs: [(名称, 前, 后, 是否强调)]"""
    fg = "#fff" if dark else INK
    x1, x2, T, B = 120, 400, 60, h - 50
    sc = lambda v: B - (v - lo) / (hi - lo) * (B - T)
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    s += f'<text x="{x1}" y="30" text-anchor="middle" font-size="17" fill="{fg}" fill-opacity=".7">2025</text><text x="{x2}" y="30" text-anchor="middle" font-size="17" fill="{fg}" fill-opacity=".7">2026</text>'
    s += f'<line x1="{x1}" y1="{T - 14}" x2="{x1}" y2="{B + 10}" stroke="{fg}" stroke-opacity=".2"/><line x1="{x2}" y1="{T - 14}" x2="{x2}" y2="{B + 10}" stroke="{fg}" stroke-opacity=".2"/>'
    for name, a, b, hot in pairs:
        col = GOLD if (hot and dark) else (V2 if hot else fg)
        op = 1 if hot else .5
        s += f'<line x1="{x1}" y1="{sc(a):.0f}" x2="{x2}" y2="{sc(b):.0f}" stroke="{col}" stroke-opacity="{op}" stroke-width="{5 if hot else 3}"/>'
        for x, v, anc, dx in ((x1, a, "end", -16), (x2, b, "start", 16)):
            s += f'<circle cx="{x}" cy="{sc(v):.0f}" r="8" fill="{col}" fill-opacity="{op}"/>'
            s += f'<text x="{x + dx}" y="{sc(v) + 9:.0f}" text-anchor="{anc}" font-size="{30 if hot else 24}" font-weight="bold" fill="{col}" fill-opacity="{op}">{v}%</text>'
        s += f'<text x="{(x1 + x2) / 2}" y="{(sc(a) + sc(b)) / 2 + (-30 if hot else 30):.0f}" text-anchor="middle" font-size="16" fill="{col}" fill-opacity="{op}">{name}</text>'
    return s + "</svg>"


def delta_cols(a, b, la, lb, w=760, h=420):
    """两柱 + 差值引线（参照麦肯锡 “+10” 的画法）。"""
    T, B = 40, h - 60
    sc = lambda v: B - v / 60 * (B - T)
    xa, xb, bw = 90, 330, 150
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    s += f'<line x1="40" y1="{B}" x2="{w - 20}" y2="{B}" stroke="rgba(60,40,140,.35)"/>'
    s += f'<rect x="{xa}" y="{sc(a):.0f}" width="{bw}" height="{B - sc(a):.0f}" fill="rgba(91,83,217,.28)"/>'
    s += f'<rect x="{xb}" y="{sc(b):.0f}" width="{bw}" height="{B - sc(b):.0f}" fill="url(#g-main)"/>'
    s += f'<rect x="{xb}" y="{sc(b):.0f}" width="{bw}" height="{sc(a) - sc(b):.0f}" fill="{TEAL}" fill-opacity=".85"/>'
    s += f'<text x="{xa + bw / 2}" y="{sc(a) - 14:.0f}" text-anchor="middle" font-size="40" font-weight="bold" fill="{INK}">{a}%</text>'
    s += f'<text x="{xb + bw / 2}" y="{sc(b) - 14:.0f}" text-anchor="middle" font-size="40" font-weight="bold" fill="{V2}">{b}%</text>'
    s += f'<line x1="{xa + bw}" y1="{sc(a):.0f}" x2="{xb + bw + 50}" y2="{sc(a):.0f}" stroke="{SUB}" stroke-dasharray="5 5"/>'
    s += f'<line x1="{xb + bw}" y1="{sc(b):.0f}" x2="{xb + bw + 50}" y2="{sc(b):.0f}" stroke="{SUB}"/>'
    s += f'<line x1="{xb + bw + 40}" y1="{sc(a):.0f}" x2="{xb + bw + 40}" y2="{sc(b) + 6:.0f}" stroke="{V2}" stroke-width="2"/><path d="M{xb + bw + 33} {sc(b) + 14:.0f} l7 -12 l7 12z" fill="{V2}"/>'
    s += f'<text x="{xb + bw + 60}" y="{(sc(a) + sc(b)) / 2 + 4:.0f}" font-size="46" font-weight="bold" fill="{V2}">+38</text>'
    s += f'<text x="{xb + bw + 62}" y="{(sc(a) + sc(b)) / 2 + 32:.0f}" font-size="16" fill="{SUB}">个百分点，约 3.4 倍</text>'
    s += f'<text x="{xa + bw / 2}" y="{B + 32}" text-anchor="middle" font-size="18" fill="{INK}">{la}</text><text x="{xb + bw / 2}" y="{B + 32}" text-anchor="middle" font-size="18" fill="{INK}">{lb}</text>'
    return uniq(s + "</svg>")


def heatmap(rows, cols, vals, w=980, cw=None):
    """热力矩阵：vals 0–3。"""
    L, T = 150, 64
    cw = cw or (w - L) / len(cols)
    rh = 66
    h = T + rh * len(rows) + 10
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    for j, c in enumerate(cols):
        s += f'<text x="{L + j * cw + cw / 2:.0f}" y="{T - 22}" text-anchor="middle" font-size="17" fill="{SUB}">{c}</text>'
    for i, r in enumerate(rows):
        y = T + i * rh
        s += f'<text x="0" y="{y + rh / 2 + 7:.0f}" font-size="19" font-weight="bold" fill="{INK}">{r}</text>'
        for j in range(len(cols)):
            v = vals[i][j]
            fill = ["rgba(91,83,217,.05)", "rgba(91,83,217,.22)", "rgba(91,83,217,.55)", DEEP][v]
            s += f'<rect x="{L + j * cw + 3:.0f}" y="{y + 3}" width="{cw - 6:.0f}" height="{rh - 6}" rx="6" fill="{fill}"/>'
            if v:
                s += f'<text x="{L + j * cw + cw / 2:.0f}" y="{y + rh / 2 + 6:.0f}" text-anchor="middle" font-size="16" fill="{"#fff" if v >= 2 else SUB}">{"低中高"[v - 1]}</text>'
    return s + "</svg>"


def harvey(v, size=30, dark=False):
    """哈维球 0–4。"""
    r = size / 2 - 2
    c = size / 2
    col = "#fff" if dark else V2
    s = f'<svg class="hv" viewBox="0 0 {size} {size}" style="width:{size}px;height:{size}px"><circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{col}" stroke-width="2"/>'
    if v >= 4:
        s += f'<circle cx="{c}" cy="{c}" r="{r}" fill="{col}"/>'
    elif v > 0:
        a = 2 * math.pi * v / 4
        x, y = c + r * math.sin(a), c - r * math.cos(a)
        s += f'<path d="M{c} {c} L{c} {c - r} A{r} {r} 0 {1 if v > 2 else 0} 1 {x:.2f} {y:.2f} Z" fill="{col}"/>'
    return s + "</svg>"


def time_compare(w=1600, h=250):
    """同一件事的耗时对比（分钟），分段条。"""
    L = 250
    sc = (w - L - 40) / 270
    man = [("导出工单", 40), ("逐张展开 BOM", 60), ("查库存与在途", 80), ("汇总缺口", 50), ("通知采购", 30)]
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    for m in range(0, 271, 30):
        x = L + m * sc
        s += f'<line x1="{x:.0f}" y1="30" x2="{x:.0f}" y2="{h - 34}" stroke="rgba(60,40,140,.08)"/><text x="{x:.0f}" y="{h - 10}" text-anchor="middle" font-size="14" fill="{MUTE}">{m}</text>'
    s += f'<text x="0" y="80" font-size="20" font-weight="bold" fill="{INK}">人工处理</text><text x="0" y="104" font-size="15" fill="{MUTE}">跨 4 个系统 · 约 4.3 小时</text>'
    x = L
    for i, (t, m) in enumerate(man):
        s += f'<rect x="{x + 1:.0f}" y="56" width="{m * sc - 2:.0f}" height="52" rx="4" fill="rgba(91,83,217,{.16 + i * .07:.2f})"/>'
        s += f'<text x="{x + 12:.0f}" y="88" font-size="15" fill="{INK}">{t} {m}′</text>'
        x += m * sc
    s += f'<text x="0" y="170" font-size="20" font-weight="bold" fill="{V2}">czon agent</text><text x="0" y="194" font-size="15" fill="{MUTE}">读取、核对、派发 · 约 13 分钟</text>'
    s += f'<rect x="{L}" y="146" width="{3 * sc:.0f}" height="52" rx="4" fill="url(#g-main)"/>'
    s += f'<rect x="{L + 3 * sc + 2:.0f}" y="146" width="{10 * sc:.0f}" height="52" rx="4" fill="{TEAL}"/>'
    s += f'<text x="{L + 13 * sc + 14:.0f}" y="168" font-size="15" fill="{INK}">自动读取核对 3′ ＋ 人工确认请购 10′</text>'
    s += f'<text x="{L + 13 * sc + 14:.0f}" y="192" font-size="15" fill="{V2}" font-weight="bold">核对时间减少约 95%，人员只处理需要判断的环节</text>'
    return uniq(s + "</svg>")


def strip(w=900, h=360):
    """同一问题问 20 次：未定义口径 vs 已定义口径。"""
    import random
    rnd = random.Random(5)
    L, R = 170, w - 40
    sc = lambda v: L + (v - 16) / 8 * (R - L)
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    for v in range(16, 25):
        s += f'<line x1="{sc(v):.0f}" y1="14" x2="{sc(v):.0f}" y2="{h - 40}" stroke="rgba(60,40,140,.08)"/><text x="{sc(v):.0f}" y="{h - 12}" text-anchor="middle" font-size="16" fill="{MUTE}">{v}%</text>'
    vals = [17.4, 23.2] + [rnd.uniform(17.6, 23.0) for _ in range(18)]
    y0 = 110
    s += f'<rect x="{sc(17.4):.0f}" y="{y0 - 62}" width="{sc(23.2) - sc(17.4):.0f}" height="124" rx="14" fill="{V1}" fill-opacity=".07" stroke="{V1}" stroke-opacity=".35" stroke-dasharray="5 6"/>'
    s += f'<text x="0" y="{y0 - 4}" font-size="20" font-weight="bold" fill="{INK}">未定义口径</text><text x="0" y="{y0 + 20}" font-size="15" fill="{MUTE}">模型临时写查询</text>'
    pts = []
    for i, v in enumerate(vals):
        y = y0 + (-44 if i % 2 else 44) * rnd.uniform(.15, 1)
        pts.append((sc(v), y, v))
    for x, y, v in pts:
        hot = v in (17.4, 23.2)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{12 if hot else 10}" fill="{TEAL if v < 19.4 else V1}" fill-opacity="{1 if hot else .8}" stroke="#fff" stroke-width="2"/>'
    s += f'<text x="{sc(17.4):.0f}" y="{y0 - 72}" text-anchor="middle" font-size="16" font-weight="bold" fill="{TEAL}">最低 17.4%</text>'
    s += f'<text x="{sc(23.2):.0f}" y="{y0 - 72}" text-anchor="middle" font-size="16" font-weight="bold" fill="{V1}">最高 23.2%</text>'
    s += f'<text x="{(sc(17.4) + sc(23.2)) / 2:.0f}" y="{y0 + 88}" text-anchor="middle" font-size="17" fill="{SUB}">20 次回答相差 <tspan font-weight="bold" fill="{V2}">5.8 个百分点</tspan></text>'
    y1 = 262
    s += f'<text x="0" y="{y1 - 4}" font-size="20" font-weight="bold" fill="{V2}">已定义口径</text><text x="0" y="{y1 + 20}" font-size="15" fill="{MUTE}">技能中的指标卡</text>'
    for k in range(20):
        s += f'<circle cx="{sc(19.4):.0f}" cy="{y1 + (k % 5 - 2) * 3}" r="10" fill="{V2}" fill-opacity=".14"/>'
    s += f'<circle cx="{sc(19.4):.0f}" cy="{y1}" r="12" fill="{V2}"/><text x="{sc(19.4) + 24:.0f}" y="{y1 + 8}" font-size="25" font-weight="bold" fill="{V2}">19.4%　20 次结果一致</text>'
    return s + "</svg>"


def risk_matrix(w=900, h=560):
    L, T, R, B = 90, 20, w - 20, h - 70
    mx, my = (L + R) / 2, (T + B) / 2
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    zones = [(L, my, "直接执行", .05), (mx, my, "执行后通知", .12), (L, T, "生成草稿 · 人工确认", .22), (mx, T, "只提建议 · 由人决策", .42)]
    for x, y, t, o in zones:
        s += f'<rect x="{x + 3}" y="{y + 3}" width="{mx - L - 6}" height="{my - T - 6}" rx="12" fill="rgba(91,43,201,{o})"/>'
        s += f'<text x="{x + 20}" y="{y + 34}" font-size="18" font-weight="bold" fill="{"#fff" if o > .3 else V2}">{t}</text>'
    pts = [("查库存", .18, .12), ("出日报", .32, .2), ("做分析", .24, .3), ("派待办", .62, .18), ("内部通知", .78, .28), ("写回 ERP 单据", .3, .72), ("回复客户", .4, .62), ("催货函", .18, .58), ("付款", .8, .88), ("改账", .66, .8), ("调价", .88, .7)]
    for t, x, y in pts:
        cx, cy = L + x * (R - L), B - y * (B - T)
        dark = x > .5 and y > .5
        s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="8" fill="{"#fff" if dark else V2}"/><text x="{cx + 14:.0f}" y="{cy + 6:.0f}" font-size="17" fill="{"#fff" if dark else INK}">{t}</text>'
    s += f'<text x="{(L + R) / 2}" y="{B + 40}" text-anchor="middle" font-size="17" fill="{SUB}">影响范围 →　企业内部　……　客户与资金</text>'
    s += f'<text x="{L - 34}" y="{(T + B) / 2}" text-anchor="middle" font-size="17" fill="{SUB}" transform="rotate(-90 {L - 34} {(T + B) / 2})">不可撤回程度 →</text>'
    return s + "</svg>"


def lines_cost(w=760, h=380):
    """升级成本随定制数量（示意）。"""
    L, T, R, B = 70, 30, w - 30, h - 60
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    s += f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="rgba(60,40,140,.3)"/><line x1="{L}" y1="{T}" x2="{L}" y2="{B}" stroke="rgba(60,40,140,.3)"/>'
    s += f'<path d="M{L} {B - 20} C {L + 200} {B - 50}, {R - 220} {T + 120}, {R} {T + 10}" fill="none" stroke="{MUTE}" stroke-width="4" stroke-dasharray="8 7"/>'
    s += f'<path d="M{L} {B - 20} C {L + 200} {B - 34}, {R - 200} {B - 44}, {R} {B - 52}" fill="none" stroke="{V2}" stroke-width="5"/>'
    s += f'<text x="{R - 10}" y="{T + 46}" text-anchor="end" font-size="18" fill="{SUB}">每家拉一个分支</text>'
    s += f'<text x="{R - 10}" y="{B - 66}" text-anchor="end" font-size="18" font-weight="bold" fill="{V2}">定制挂在扩展点上</text>'
    s += f'<text x="{(L + R) / 2}" y="{B + 38}" text-anchor="middle" font-size="16" fill="{SUB}">客户与定制数量 →</text>'
    s += f'<text x="{L - 22}" y="{(T + B) / 2}" text-anchor="middle" font-size="16" fill="{SUB}" transform="rotate(-90 {L - 22} {(T + B) / 2})">每次升级的成本 →</text>'
    return s + "</svg>"


def os_rings(w=620, h=600):
    cx, cy = w / 2, h / 2
    rings = [(285, "企业数据与工作区", "文件系统"), (222, "业务技能", "应用"), (160, "会话 · 任务", "进程"), (100, "模型网关 · 系统连接", "驱动")]
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    for i, (r, a, b) in enumerate(rings):
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="rgba(91,83,217,{.05 + i * .05:.2f})" stroke="rgba(91,43,201,.3)"/>'
        s += f'<text x="{cx}" y="{cy - r + 28}" text-anchor="middle" font-size="18" font-weight="bold" fill="{INK}">{a}</text>'
        s += f'<text x="{cx}" y="{cy - r + 48}" text-anchor="middle" font-size="13" fill="{MUTE}">≈ {b}</text>'
    s += f'<circle cx="{cx}" cy="{cy}" r="46" fill="url(#g-main)"/><text x="{cx}" y="{cy + 2}" text-anchor="middle" font-size="20" font-weight="bold" fill="#fff">内核</text><text x="{cx}" y="{cy + 22}" text-anchor="middle" font-size="12" fill="#fff" fill-opacity=".8">权限 · 审计</text>'
    return uniq(s + "</svg>")


def loop(w=700, h=620):
    """技能生命周期飞轮：五段彩色环 + 外圈刻度 + 中心改写率走势。"""
    cx, cy, r = w / 2, h / 2 + 14, 205
    steps = [("驻场访谈", "把老师傅的判断问清楚"), ("对话生成", "业务人员描述"), ("审核上线", "验证后按部门授权"), ("调用留痕", "每次调用有记录"), ("迭代改进", "按改写率完善")]
    cols = [TEAL, "#5BA0D3", V1, "#6A3BDB", V2]
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>{DEFS}'
    for k in range(60):
        a = 2 * math.pi * k / 60
        r1, r2 = r + 30, r + (40 if k % 12 == 0 else 35)
        s += f'<line x1="{cx + r1 * math.sin(a):.1f}" y1="{cy - r1 * math.cos(a):.1f}" x2="{cx + r2 * math.sin(a):.1f}" y2="{cy - r2 * math.cos(a):.1f}" stroke="{V1}" stroke-opacity=".25" stroke-width="2"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r - 34}" fill="{V1}" fill-opacity=".05"/>'
    n = len(steps)
    for i in range(n):
        a0 = 2 * math.pi * i / n + .06
        a1 = 2 * math.pi * (i + 1) / n - .06
        x0, y0 = cx + r * math.sin(a0), cy - r * math.cos(a0)
        x1, y1 = cx + r * math.sin(a1), cy - r * math.cos(a1)
        s += f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{cols[i]}" stroke-width="22" stroke-linecap="round"/>'
    # 箭头方向
    for i in range(n):
        a = 2 * math.pi * (i + .5) / n
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        s += f'<path d="M-6 -7 L4 0 L-6 7" fill="none" stroke="#fff" stroke-width="3" transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(a):.0f})"/>'
    for i, (a_, b_) in enumerate(steps):
        ang = 2 * math.pi * i / n
        x, y = cx + r * math.sin(ang), cy - r * math.cos(ang)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="#fff" stroke="{cols[i]}" stroke-width="4"/><text x="{x:.0f}" y="{y + 7:.0f}" text-anchor="middle" font-size="19" font-weight="bold" fill="{cols[i]}">{i + 1}</text>'
        sx = math.sin(ang)
        tx = x + (40 if sx > .2 else -40 if sx < -.2 else 0)
        anc = "start" if sx > .2 else "end" if sx < -.2 else "middle"
        ty = y + (-52 if i == 0 else 4)
        s += f'<text x="{tx:.0f}" y="{ty:.0f}" text-anchor="{anc}" font-size="20" font-weight="bold" fill="{INK}">{a_}</text><text x="{tx:.0f}" y="{ty + 22:.0f}" text-anchor="{anc}" font-size="14" fill="{SUB}">{b_}</text>'
    # 中心：改写率逐月下降
    data = [("首月", 18), ("2 月", 12), ("3 月", 9), ("4 月", 7), ("5 月", 6)]
    bw, gap, base = 22, 12, cy + 62
    x0 = cx - (len(data) * bw + (len(data) - 1) * gap) / 2
    s += f'<text x="{cx}" y="{cy - 92}" text-anchor="middle" font-size="15" fill="{SUB}">人工改写率</text>'
    s += f'<text x="{cx}" y="{cy - 52}" text-anchor="middle" font-size="40" font-weight="bold" fill="{V2}">18%→6%</text>'
    for i, (m, v) in enumerate(data):
        x = x0 + i * (bw + gap)
        hgt = v / 18 * 70
        s += f'<rect x="{x:.0f}" y="{base - hgt:.0f}" width="{bw}" height="{hgt:.0f}" rx="5" fill="{V2 if i == len(data) - 1 else V1}" fill-opacity="{1 if i == len(data) - 1 else .35 + i * .1:.2f}"/>'
        s += f'<text x="{x + bw / 2:.0f}" y="{base + 20}" text-anchor="middle" font-size="12" fill="{MUTE}">{m}</text>'
    return uniq(s + "</svg>")


def radial_bars(items, w=520, h=440):
    """极坐标环形条（参照 ECharts polar bar）。items: [(标签, 值, 强调)]，由外向内；100% = 270°。"""
    cx, cy = w / 2 + 60, h / 2 + 10
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    r0, step, sw = 190, 40, 24
    for i, (lab, v, hot) in enumerate(items):
        r = r0 - i * step
        def pt(deg):
            a = math.radians(deg - 90)
            return cx + r * math.cos(a), cy + r * math.sin(a)
        x0, y0 = pt(0)
        xe, ye = pt(270)
        s += f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 1 1 {xe:.1f} {ye:.1f}" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="{sw}" stroke-linecap="round"/>'
        deg = 270 * v / 100
        x1, y1 = pt(deg)
        col = GOLD if hot else "#fff"
        op = 1 if hot else (.62 - i * .12)
        s += f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if deg > 180 else 0} 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-opacity="{op:.2f}" stroke-width="{sw}" stroke-linecap="round"/>'
        s += f'<text x="{x0 - 18:.1f}" y="{y0 + 6:.1f}" text-anchor="end" font-size="15" fill="#fff" fill-opacity="{.95 if hot else .7}">{lab}<tspan dx="10" font-size="{19 if hot else 16}" font-weight="bold" fill="{col}">{v}%</tspan></text>'
    s += f'<text x="{cx}" y="{cy + 14}" text-anchor="middle" font-size="54" font-weight="bold" fill="{GOLD}">+13</text>'
    s += f'<text x="{cx}" y="{cy + 42}" text-anchor="middle" font-size="15" fill="#fff" fill-opacity=".75">个百分点 · 一年</text>'
    return s + "</svg>"


def data_speak(w=1010, h=620):
    """开篇：左侧是沉默的业务数据，被点亮的记录汇入智能体，右侧分成“开口”与“做事”两路。白色线稿，用于深色背景。"""
    import random
    rnd = random.Random(11)
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    rows = ["订单", "工单", "库存", "采购", "凭证", "质检", "合同"]
    cols, cell, gx, gy = 11, 26, 70, 70
    lit = {(1, 2), (4, 0), (7, 3), (2, 5), (9, 1), (5, 6), (8, 4)}
    nx, ny = 520, 300
    for r, name in enumerate(rows):
        y = gy + r * 66
        s += f'<text x="{gx - 14}" y="{y + 16}" text-anchor="end" font-size="16" fill="#fff" fill-opacity=".6">{name}</text>'
        for c in range(cols):
            x = gx + c * cell
            on = (c, r) in lit
            if on:
                s += f'<path d="M{x + 9} {y + 10} C {x + 120} {y + 10}, {nx - 120} {ny}, {nx - 44} {ny}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.6"/>'
            s += f'<rect x="{x}" y="{y}" width="18" height="20" rx="4" fill="#fff" fill-opacity="{.95 if on else rnd.choice((.1, .13, .17))}"/>'
    s += f'<text x="{gx}" y="{gy - 26}" font-size="17" fill="#fff" fill-opacity=".7">沉默的业务数据</text>'
    s += f'<circle cx="{nx}" cy="{ny}" r="64" fill="#fff" fill-opacity=".12"/><circle cx="{nx}" cy="{ny}" r="44" fill="#fff" fill-opacity=".9"/>'
    s += f'<text x="{nx}" y="{ny + 7}" text-anchor="middle" font-size="19" font-weight="bold" fill="{DEEP}">czon</text>'
    outs = [(ny - 120, "开口", "12 张工单缺料，卡在 3 个物料", "结论附来源：ERP · WMS"),
            (ny + 120, "做事", "已向采购派发催货待办", "请购单草稿等待确认")]
    for y, k, a, b in outs:
        s += f'<path d="M{nx + 44} {ny} C {nx + 90} {ny}, {nx + 90} {y}, {nx + 130} {y}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>'
        s += f'<rect x="{nx + 134}" y="{y - 50}" width="{w - nx - 140}" height="100" rx="18" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".45"/>'
        s += f'<text x="{nx + 158}" y="{y - 12}" font-size="22" font-weight="bold" fill="{GOLD}">{k}</text>'
        s += f'<text x="{nx + 218}" y="{y - 12}" font-size="17" fill="#fff">{a}</text>'
        s += f'<text x="{nx + 158}" y="{y + 24}" font-size="15" fill="#fff" fill-opacity=".65">{b}</text>'
    return s + "</svg>"


def curve_slope(series, w=520, h=440, lo=10, hi=50):
    """平滑斜率图（参照 ECharts smooth line）。series: [(名称, 2025, 2026, kind)]，kind: hot / real / demo。"""
    x1, x2, T, B = 92, 330, 64, h - 58
    sc = lambda v: B - (v - lo) / (hi - lo) * (B - T)
    mid = (x1 + x2) / 2
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}><defs><linearGradient id="cs-a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".32"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>'
    for x, yr in ((x1, "2025"), (x2, "2026")):
        s += f'<text x="{x}" y="30" text-anchor="middle" font-size="16" fill="#fff" fill-opacity=".65">{yr}</text>'
        s += f'<line x1="{x}" y1="{T - 18}" x2="{x}" y2="{B + 8}" stroke="#fff" stroke-opacity=".14"/>'
    for v in range(lo + 10 - lo % 10, hi + 1, 10):
        s += f'<line x1="{x1}" y1="{sc(v):.0f}" x2="{x2}" y2="{sc(v):.0f}" stroke="#fff" stroke-opacity=".05"/>'
    order = sorted(series, key=lambda t: {"demo": 0, "real": 1, "hot": 2}[t[3]])
    for name, a, b, k in order:
        ya, yb = sc(a), sc(b)
        d = f'M{x1} {ya:.1f} C {mid} {ya:.1f}, {mid} {yb:.1f}, {x2} {yb:.1f}'
        if k == "hot":
            s += f'<path d="{d} L {x2} {B} L {x1} {B} Z" fill="url(#cs-a)"/>'
            s += f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>'
        elif k == "real":
            s += f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="3"/>'
        else:
            s += f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="2" stroke-dasharray="5 6"/>'
        col, r = (GOLD, 7) if k == "hot" else ("#fff", 5 if k == "real" else 4)
        s += f'<circle cx="{x1}" cy="{ya:.1f}" r="{r}" fill="{col}" fill-opacity="{1 if k != "demo" else .6}"/><circle cx="{x2}" cy="{yb:.1f}" r="{r}" fill="{col}" fill-opacity="{1 if k != "demo" else .6}"/>'

    def spread(items, gap):
        items = sorted(items, key=lambda t: t[0])
        for i in range(1, len(items)):
            if items[i][0] - items[i - 1][0] < gap:
                items[i] = (items[i - 1][0] + gap,) + items[i][1:]
        return items
    left = spread([(sc(a), a, k) for n, a, b, k in series], 22)
    for y, v, k in left:
        s += f'<text x="{x1 - 14}" y="{y + 5:.0f}" text-anchor="end" font-size="{17 if k == "hot" else 14}" font-weight="bold" fill="{GOLD if k == "hot" else "#fff"}" fill-opacity="{1 if k != "demo" else .55}">{v}%</text>'
    right = spread([(sc(b), b, k, n, b - a) for n, a, b, k in series], 26)
    for y, v, k, n, dv in right:
        c, op = (GOLD, 1) if k == "hot" else ("#fff", .9 if k == "real" else .6)
        s += f'<text x="{x2 + 14}" y="{y + 6:.0f}" font-size="{19 if k == "hot" else 15}" font-weight="bold" fill="{c}" fill-opacity="{op}">{v}%<tspan dx="8" font-size="14" font-weight="normal">{n}</tspan>'
        if k == "hot":
            s += f'<tspan dx="8" font-size="14">+{dv}</tspan>'
        s += '</text>'
    s += f'<g font-size="13" fill="#fff" fill-opacity=".6"><line x1="{x1}" y1="{h - 16}" x2="{x1 + 26}" y2="{h - 16}" stroke="#fff" stroke-width="3" stroke-opacity=".75"/><text x="{x1 + 34}" y="{h - 11}">调研数据</text>'
    s += f'<line x1="{x1 + 120}" y1="{h - 16}" x2="{x1 + 146}" y2="{h - 16}" stroke="#fff" stroke-width="2" stroke-dasharray="5 6" stroke-opacity=".5"/><text x="{x1 + 154}" y="{h - 11}">行业分组（示意）</text></g>'
    return s + "</svg>"


def heatmap_m(rows, cols, vals, w=980):
    """带边际合计的热力矩阵：右侧为每类错误的合计，底部为每类资料的合计。"""
    L, T, R, rh = 150, 64, 150, 70
    cw = (w - L - R) / len(cols)
    hb = 80
    h = T + rh * len(rows) + hb + 10
    s = f'<svg viewBox="0 0 {w} {h}" {FONT}>'
    rs = [sum(r) for r in vals]
    cs = [sum(vals[i][j] for i in range(len(rows))) for j in range(len(cols))]
    for j, c in enumerate(cols):
        s += f'<text x="{L + j * cw + cw / 2:.0f}" y="{T - 22}" text-anchor="middle" font-size="17" fill="{SUB}">{c}</text>'
    s += f'<text x="{w - R + 20}" y="{T - 22}" font-size="15" fill="{MUTE}">合计</text>'
    for i, r in enumerate(rows):
        y = T + i * rh
        s += f'<text x="0" y="{y + rh / 2 + 7:.0f}" font-size="19" font-weight="bold" fill="{INK}">{r}</text>'
        for j in range(len(cols)):
            v = vals[i][j]
            fill = ["rgba(91,83,217,.05)", "rgba(91,83,217,.22)", "rgba(91,83,217,.55)", DEEP][v]
            s += f'<rect x="{L + j * cw + 3:.0f}" y="{y + 3}" width="{cw - 6:.0f}" height="{rh - 6}" rx="6" fill="{fill}"/>'
            if v:
                s += f'<text x="{L + j * cw + cw / 2:.0f}" y="{y + rh / 2 + 6:.0f}" text-anchor="middle" font-size="16" fill="{"#fff" if v >= 2 else SUB}">{"低中高"[v - 1]}</text>'
        bw = rs[i] / max(rs) * (R - 64)
        s += f'<rect x="{w - R + 20}" y="{y + rh / 2 - 9:.0f}" width="{bw:.0f}" height="18" rx="9" fill="url(#hm-g)"/><text x="{w - R + 28 + bw:.0f}" y="{y + rh / 2 + 6:.0f}" font-size="15" font-weight="bold" fill="{V2}">{rs[i]}</text>'
    yb = T + rh * len(rows) + 14
    for j in range(len(cols)):
        bh = cs[j] / max(cs) * (hb - 30)
        x = L + j * cw + cw / 2
        s += f'<rect x="{x - 14:.0f}" y="{yb:.0f}" width="28" height="{bh:.0f}" rx="6" fill="url(#hm-g2)"/><text x="{x:.0f}" y="{yb + bh + 20:.0f}" text-anchor="middle" font-size="15" font-weight="bold" fill="{V2}">{cs[j]}</text>'
    s += f'<text x="0" y="{yb + 22}" font-size="15" fill="{MUTE}">合计</text>'
    s += f'<defs><linearGradient id="hm-g" x1="0" x2="1"><stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{V1}"/></linearGradient><linearGradient id="hm-g2" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{V1}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient></defs>'
    return s + "</svg>"
