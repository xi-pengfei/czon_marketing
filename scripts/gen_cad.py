"""生成 deck-v2/slides/cad.html：图纸 AI 化处理。镜头先对准一个建模窗口（特征树逐条生成），再拉远成一整面零件墙。"""
import pathlib, random
rnd = random.Random(21)
COLS, ROWS = 9, 7
# 零件轮廓：{b} 为实体面属性，{h} 为孔属性。渲染时做斜二测投影 + 拉伸厚度 + 光影，模拟建模软件中的三维实体。
P = {
 "支架板": '<path d="M40 60 H300 V120 L360 120 V210 H40 Z" {b}/><circle cx="80" cy="95" r="12" {h}/><circle cx="260" cy="95" r="12" {h}/><circle cx="80" cy="175" r="12" {h}/><rect x="150" y="150" width="120" height="30" rx="15" {h}/><circle cx="325" cy="175" r="12" {h}/>',
 "法兰盘": '<circle cx="200" cy="135" r="105" {b}/><circle cx="200" cy="135" r="45" {h}/>' + "".join(f'<circle cx="{200 + 76 * c:.0f}" cy="{135 + 76 * s:.0f}" r="10" {{h}}/>' for c, s in ((1, 0), (.5, .866), (-.5, .866), (-1, 0), (-.5, -.866), (.5, -.866))),
 "阶梯轴": '<path d="M30 110 H90 V90 H230 V70 H310 V90 H370 V180 H310 V200 H230 V180 H90 V160 H30 Z" {b}/>',
 "角码": '<path d="M60 40 H130 V170 H350 V230 H60 Z" {b}/><circle cx="95" cy="80" r="11" {h}/><circle cx="95" cy="130" r="11" {h}/><circle cx="220" cy="200" r="11" {h}/><circle cx="300" cy="200" r="11" {h}/>',
 "拱形盖板": '<path d="M110 240 V110 A90 90 0 0 1 290 110 V240 Z" {b}/><circle cx="200" cy="120" r="18" {h}/><circle cx="200" cy="185" r="18" {h}/>',
 "弧形压板": '<path d="M60 200 A150 150 0 0 1 340 200 L300 200 A110 110 0 0 0 100 200 Z" {b}/><circle cx="85" cy="185" r="8" {h}/><circle cx="315" cy="185" r="8" {h}/>',
 "滑块": '<rect x="60" y="60" width="280" height="150" rx="8" {b}/><rect x="150" y="60" width="100" height="70" {h}/><circle cx="100" cy="175" r="12" {h}/><circle cx="300" cy="175" r="12" {h}/>',
 "三通接头": '<path d="M40 105 H160 V40 H240 V105 H360 V175 H40 Z" {b}/><circle cx="200" cy="140" r="26" {h}/>',
 "散热孔板": '<rect x="50" y="45" width="300" height="180" rx="10" {b}/>' + "".join(f'<rect x="{80 + c * 34}" y="{75 + r * 30}" width="20" height="16" rx="3" {{h}}/>' for c in range(8) for r in range(5)),
}
DEPTH = {"支架板": 16, "法兰盘": 22, "阶梯轴": 30, "角码": 14, "拱形盖板": 12, "弧形压板": 18, "滑块": 26, "三通接头": 28, "散热孔板": 8}
PROJ = "translate(112 6) matrix(.8 .25 -.45 .6 0 0)"  # 斜视投影：零件平放在地面上
def solid(name):
    tpl, d = P[name], DEPTH[name]
    body_only = "".join(x + "/>" for x in tpl.split("/>") if "{b}" in x)
    side = body_only.format(b='fill="url(#cS)"', h="")
    out = f'<ellipse cx="205" cy="{170 + d}" rx="170" ry="62" fill="url(#cSh)"/>'
    out += '<g class="sd">' + "".join(f'<g transform="translate(0 {k})"><g transform="{PROJ}">{side}</g></g>' for k in range(d, 0, -2)) + "</g>"
    out += f'<g class="tp"><g transform="{PROJ}">' + tpl.format(b='fill="url(#cT)" stroke="#6E6A85" stroke-width="1.6"', h='fill="url(#cH)" stroke="#55506B" stroke-width="1.4"') + "</g></g>"
    out += f'<g class="sk"><g transform="{PROJ}">' + body_only.format(b='fill="none" stroke="#5B53D9" stroke-width="3" stroke-dasharray="1400"', h="") + "</g></g>"
    return out
GRID = "".join(f'<line x1="{x}" y1="300" x2="{200 + (x - 200) * .35:.0f}" y2="120" stroke="#9A97B0" stroke-opacity=".22"/>' for x in range(-200, 620, 60)) + "".join(f'<line x1="0" y1="{y}" x2="400" y2="{y}" stroke="#9A97B0" stroke-opacity="{.08 + (y - 120) / 900:.2f}"/>' for y in (140, 168, 202, 244, 294))
AX = '<g transform="translate(26 268)"><line x1="0" y1="0" x2="26" y2="8" stroke="#D9534F" stroke-width="3"/><line x1="0" y1="0" x2="-4" y2="-26" stroke="#58C1CB" stroke-width="3"/><line x1="0" y1="0" x2="-20" y2="10" stroke="#5B53D9" stroke-width="3"/><text x="30" y="14" font-size="11" fill="#D9534F">X</text><text x="-8" y="-30" font-size="11" fill="#2E8C97">Z</text><text x="-34" y="18" font-size="11" fill="#5B53D9">Y</text></g>'
CUBE = '<g transform="translate(360 30)"><path d="M0 -16 L18 -7 L0 2 L-18 -7 Z" fill="#E7E6EF" stroke="#8C88A3"/><path d="M-18 -7 L0 2 L0 22 L-18 13 Z" fill="#CFCDDB" stroke="#8C88A3"/><path d="M18 -7 L0 2 L0 22 L18 13 Z" fill="#BDBACC" stroke="#8C88A3"/><text x="-9" y="13" font-size="7" fill="#55506B" transform="skewY(27)">前</text></g>'
DEFS = '<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="cT" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F3F8"/><stop offset=".55" stop-color="#D3D1DE"/><stop offset="1" stop-color="#B4B1C4"/></linearGradient><linearGradient id="cS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A86A0"/><stop offset=".5" stop-color="#A9A6BC"/><stop offset="1" stop-color="#6F6B88"/></linearGradient><radialGradient id="cH" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#3A3550"/><stop offset=".7" stop-color="#6F6B88"/><stop offset="1" stop-color="#BDBACC"/></radialGradient><radialGradient id="cSh"><stop offset="0" stop-color="#2B2640" stop-opacity=".28"/><stop offset="1" stop-color="#2B2640" stop-opacity="0"/></radialGradient></defs></svg>'
TOOL = '<div class="tb">' + "".join(f'<i class="t{k}"></i>' for k in range(9)) + '<span>草图</span><span class="on">特征</span><span>评估</span></div>'
TREE = {"支架板": ["草图1 · 底板轮廓", "凸台-拉伸1 · 厚 8", "孔 · 4×Φ6.6", "切除-拉伸1 · 槽 20×6", "圆角1 · R3", "材料 · 6061-T6"],
        "法兰盘": ["草图1 · 外圆 Φ210", "旋转1", "孔 · 中心 Φ90", "阵列 · 6×Φ20", "倒角 · C1", "材料 · Q235"],
        "阶梯轴": ["草图1 · 轴截面", "旋转1", "倒角 · C1.5", "键槽 · 8×40", "螺纹 · M20", "材料 · 45 钢"],
        "角码": ["草图1 · L 形截面", "拉伸 · 宽 60", "孔 · 4×Φ9", "折弯 · R4", "材料 · 冷轧板"],
        "拱形盖板": ["草图1 · 拱形轮廓", "拉伸 · 厚 5", "孔 · 2×Φ36", "圆角 · R2", "材料 · 304"],
        "弧形压板": ["草图1 · 圆弧带", "拉伸 · 厚 10", "孔 · 2×Φ16", "材料 · 6061"],
        "滑块": ["草图1 · 外形", "拉伸 · 高 40", "切除 · 槽 50×35", "孔 · 2×Φ12", "材料 · Cr12"],
        "三通接头": ["草图1 · 主管", "旋转1", "草图2 · 支管", "合并", "材料 · 黄铜"],
        "散热孔板": ["草图1 · 外框", "拉伸 · 厚 2", "切除 · 方孔", "阵列 · 8×5", "材料 · 铝板"]}
NAMES = list(P)
def win(r, c):
    center = r == ROWS // 2 and c == COLS // 2
    name = "支架板" if center else rnd.choice(NAMES)
    tree = TREE[name]
    done = len(tree) if center else rnd.randint(2, len(tree))
    code = "ZJ-0412" if center else f"{rnd.choice(['ZJ', 'FL', 'ZH', 'JM', 'GB', 'YB', 'HK', 'ST', 'SR'])}-{rnd.randint(100, 999):04d}"
    items = "".join(f'<li class="{"ok" if i < done else ""}">{t}</li>' for i, t in enumerate(tree))
    st = ("可编辑 · 待工艺员确认", "wait") if center else rnd.choice([("已入 PLM", "done"), ("建模中", "run"), ("校核：缺 1 处公差", "warn"), ("已入 PLM", "done"), ("建模中", "run")])
    return (f'<div class="cw{" c" if center else ""}"><div class="ct"><i></i><i></i><i></i><b>{name}</b><em>{code}</em></div>'
            f'{TOOL}<div class="cb"><ul class="tree">{items}</ul><div class="vp"><svg viewBox="0 0 400 300">{GRID}{solid(name)}{AX}{CUBE}</svg><span class="cs {st[1]}">{st[0]}</span></div></div></div>')
cells = "".join(win(i // COLS, i % COLS) for i in range(COLS * ROWS))
html = f'''<section id="cad" data-transition="fade">
<h2 class="epi">沉睡的图纸，也是企业的数据</h2>
<p class="ans">制造企业积累了成千上万张图纸，尺寸、公差和工艺要求都锁在文件里。czon agent 批量读图、建模和校核，把图纸变成可编辑的模型和可查询的数据，经工艺员确认后进入 PLM 与 ERP。</p>
<div class="stage"><div class="cad2">
{DEFS}<div class="cad-v"><div class="cad-wall">{cells}</div>
<div class="wall-cap"><b>{COLS * ROWS}</b><span>张历史图纸同时建模<br>批量处理示意</span></div></div>
<div class="cad-p">
<h4>图纸 AI 化处理</h4>
<div class="cst"><i>1</i><div><b>读图</b><span>识别视图、尺寸、公差、材料和技术要求；PDF、扫描件都可以</span></div></div>
<div class="cst"><i>2</i><div><b>建模</b><span>生成工程师能继续修改的特征树，不只是一个外形</span></div></div>
<div class="cst"><i>3</i><div><b>校核</b><span>与标准件库、工艺能力比对，标出缺尺寸、加工不了的地方</span></div></div>
<div class="cst"><i>4</i><div><b>入系统</b><span>物料、BOM 和工艺路线经工艺员确认，写入 PLM 与 ERP</span></div></div>
<div class="cres"><div><b>6,000</b><span>张历史图纸批量结构化</span></div><div><b>3 分钟</b><span>单张图纸读图到建模</span></div></div>
<p class="cres-n">示例数据</p>
</div>
</div></div>
<aside>动效：镜头先对准支架板，特征树逐条生成，草图描线后拉伸出三维实体；再拉远，露出同时在建模的整面零件墙（示意）。右侧为四步处理流程。</aside>
</section>
'''
pathlib.Path("deck-v2/slides/cad.html").write_text(html, encoding="utf-8")
print("ok", COLS * ROWS)
