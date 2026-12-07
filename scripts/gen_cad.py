"""生成 deck-v2/slides/cad.html：图纸 AI 化处理。镜头先对准一个建模窗口（特征树逐条生成），再拉远成一整面零件墙。"""
import pathlib, random
rnd = random.Random(21)
COLS, ROWS = 9, 7
F, S = "#C9C6D3", "#5D5873"   # 零件填充、轮廓
H = 'fill="#F3F2F7" stroke="#5D5873" stroke-width="3"'  # 孔
P = {
 "支架板": f'<path d="M40 60 H300 V120 L360 120 V210 H40 Z" fill="{F}" stroke="{S}" stroke-width="3"/><circle cx="80" cy="95" r="12" {H}/><circle cx="260" cy="95" r="12" {H}/><circle cx="80" cy="175" r="12" {H}/><rect x="150" y="150" width="120" height="30" rx="15" {H}/><circle cx="325" cy="175" r="12" {H}/>',
 "法兰盘": f'<circle cx="200" cy="135" r="105" fill="{F}" stroke="{S}" stroke-width="3"/><circle cx="200" cy="135" r="45" {H}/>' + "".join(f'<circle cx="{200 + 76 * c:.0f}" cy="{135 + 76 * s:.0f}" r="10" {H}/>' for c, s in ((1, 0), (.5, .866), (-.5, .866), (-1, 0), (-.5, -.866), (.5, -.866))),
 "阶梯轴": f'<path d="M30 110 H90 V90 H230 V70 H310 V90 H370 V180 H310 V200 H230 V180 H90 V160 H30 Z" fill="{F}" stroke="{S}" stroke-width="3"/><path d="M30 135 H370" stroke="{S}" stroke-dasharray="10 6 2 6" stroke-width="1.5"/>',
 "角码": f'<path d="M60 40 H130 V170 H350 V230 H60 Z" fill="{F}" stroke="{S}" stroke-width="3"/><circle cx="95" cy="80" r="11" {H}/><circle cx="95" cy="130" r="11" {H}/><circle cx="220" cy="200" r="11" {H}/><circle cx="300" cy="200" r="11" {H}/>',
 "拱形盖板": f'<path d="M110 240 V110 A90 90 0 0 1 290 110 V240 Z" fill="{F}" stroke="{S}" stroke-width="3"/><circle cx="200" cy="120" r="18" {H}/><circle cx="200" cy="185" r="18" {H}/>',
 "弧形压板": f'<path d="M60 200 A150 150 0 0 1 340 200 L300 200 A110 110 0 0 0 100 200 Z" fill="{F}" stroke="{S}" stroke-width="3"/><circle cx="85" cy="185" r="8" {H}/><circle cx="315" cy="185" r="8" {H}/>',
 "滑块": f'<rect x="60" y="60" width="280" height="150" rx="8" fill="{F}" stroke="{S}" stroke-width="3"/><rect x="150" y="60" width="100" height="70" {H}/><circle cx="100" cy="175" r="12" {H}/><circle cx="300" cy="175" r="12" {H}/>',
 "三通接头": f'<path d="M40 105 H160 V40 H240 V105 H360 V175 H40 Z" fill="{F}" stroke="{S}" stroke-width="3"/><circle cx="200" cy="140" r="26" {H}/>',
 "散热孔板": f'<rect x="50" y="45" width="300" height="180" rx="10" fill="{F}" stroke="{S}" stroke-width="3"/>' + "".join(f'<rect x="{80 + c * 34}" y="{75 + r * 30}" width="20" height="16" rx="3" {H.replace("3", "2")}/>' for c in range(8) for r in range(5)),
}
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
            f'<div class="cb"><ul class="tree">{items}</ul><div class="vp"><svg viewBox="0 0 400 260">{P[name]}</svg><span class="cs {st[1]}">{st[0]}</span></div></div></div>')
cells = "".join(win(i // COLS, i % COLS) for i in range(COLS * ROWS))
html = f'''<section id="cad" data-transition="fade">
<h2 class="epi">沉睡的图纸，也是企业的数据</h2>
<p class="ans">制造企业积累了成千上万张图纸，尺寸、公差和工艺要求都锁在文件里。czon agent 批量读图、建模和校核，把图纸变成可编辑的模型和可查询的数据，经工艺员确认后进入 PLM 与 ERP。</p>
<div class="stage"><div class="cad2">
<div class="cad-v"><div class="cad-wall">{cells}</div>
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
<aside>动效：镜头先对准一张支架板图纸，特征树逐条生成；再拉远，露出同时在建模的整面零件墙。右侧为四步处理流程。</aside>
</section>
'''
pathlib.Path("deck-v2/slides/cad.html").write_text(html, encoding="utf-8")
print("ok", COLS * ROWS)
