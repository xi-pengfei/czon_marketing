#!/usr/bin/env python3
"""czon 视觉规范手册（PPT / 演示用）：生成 docs/vi/index.html。

结构参照常见企业 PPT 规范：基本规范 → 版式 → 图形与图表 → 图标。
样式 = deck/deck.css（演示同一套）+ vi/vi.css（浅色版与规范页组件）。

用法：python3 scripts/build_vi.py
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "vi" / "index.html"
deck = json.loads((ROOT / "deck" / "deck.json").read_text(encoding="utf-8"))
css = (ROOT / "deck" / "deck.css").read_text(encoding="utf-8") + (ROOT / "vi" / "vi.css").read_text(encoding="utf-8")

GOLD, SKY, TEAL, VIOLET, GRAY = "#E9A92E", "#5B8DEF", "#3FB8AF", "#8E82E8", "#6E7382"
S = []


def page(cls, body, note=""):
    S.append(f'<section class="{cls}">{body}<aside>{note}</aside></section>')


def head(eyebrow, title, lead=""):
    h = f'<p class="eyebrow"><i></i>{eyebrow}</p><h2 class="spec-t">{title}</h2>'
    if lead:
        h += f'<p class="spec-l">{lead}</p>'
    return h


# ================= 封面 / 目录 =================
page("sky nochrome", """
<img class="deco" src="assets/deco.svg" alt="" style="width:1500px;left:-520px;top:-260px;opacity:.05;">
<img class="cover-mark" src="assets/mark-anim.svg" alt="" style="position:absolute;">
<div class="spacer"></div>
<div class="cover-text">
<div class="goldbar"></div>
<p class="eyebrow" style="margin-bottom:18px;">VISUAL IDENTITY · PRESENTATION</p>
<h1 class="mark-word" style="font-size:120px;">czon 视觉规范</h1>
<p class="cover-sub" style="font-size:38px;">演示文稿与电子资料 · v1.0</p>
<p class="cover-line">一套规则，让每一页都像同一家公司做的。</p>
</div>
<div class="spacer"></div>
<p class="cover-meta">2026 · 内部使用</p>""")

page("base", head("CONTENTS · 目录", "目录") + """
<div class="spacer"></div>
<div class="toc">
<a><span class="n">01</span><div><h3>基本规范</h3><p>标志 · 色彩 · 字体 · 背景 · 辅助图形 · 线条 · 网格 · 文案</p></div></a>
<a><span class="n">02</span><div><h3>版式</h3><p>封面 · 目录 · 章节页 · 内容页 · 浅色页 · 结尾页</p></div></a>
<a><span class="n">03</span><div><h3>图形与图表</h3><p>架构图 · 流程 · 时间轴 · 图表 · 关键数字</p></div></a>
<a><span class="n">04</span><div><h3>图标</h3><p>线性图标库与绘制规则</p></div></a>
</div>
<div class="spacer"></div>""")


def chapter(num, title, en, items, cls="sky"):
    page(cls, f"""
<img class="deco" src="assets/deco.svg" alt="" style="width:1250px;right:-300px;top:-120px;opacity:.10;">
<div class="spacer"></div>
<p class="ch-num">{num}</p>
<h2 class="ch-t">{title}</h2>
<p class="ch-en">{en}</p>
<p class="ch-list">{items}</p>
<div class="spacer"></div>""")


# ================= 01 基本规范 =================
chapter("01", "基本规范", "FOUNDATIONS", "标志　色彩　字体　背景　辅助图形　线条　网格　文案")

# --- 标志 ---
page("base", head("01 · 基本规范 · 标志", "标志：数据点亮的那一刻",
                  "七个节点连成一个 C，代表互联的企业数据；末端的金色节点代表被点亮的智能。金色节点是整个品牌唯一的光源。") + """
<div class="spacer"></div>
<div class="row" style="gap:22px;">
<div class="col"><div class="logo-tile dk"><img src="assets/mark.svg" style="height:220px;"><span class="cap">反色版 · 深底</span></div></div>
<div class="col"><div class="logo-tile lt"><img src="assets/mark-light.svg" style="height:220px;"><span class="cap">反色版 · 浅底</span></div></div>
<div class="col"><div class="logo-tile wt"><img src="assets/badge.svg" style="height:170px;"><span class="cap">徽章版 · 图标 / 头像</span></div></div>
<div class="col" style="flex:1.6;"><div class="logo-tile dk" style="flex-direction:column;gap:26px;"><img src="assets/lockup.svg" style="height:96px;"><img src="assets/dot.svg" style="height:70px;"><span class="cap">字标 · 全小写 czon agent / 点阵 CZON AGENT</span></div></div>
</div>
<div class="row" style="margin-top:34px;gap:60px;">
<div class="col"><div class="rule"><b>安全距离</b>四周至少留出一个金色节点直径的空白。</div></div>
<div class="col"><div class="rule"><b>最小尺寸</b>屏幕上标志高度不小于 24 px；印刷不小于 8 mm。</div></div>
<div class="col"><div class="rule"><b>文件</b>素材/logo/定稿/，文字已转路径，可直接使用。</div></div>
</div>""")

page("base", head("01 · 基本规范 · 标志", "标志：位置与禁用") + """
<div class="spacer"></div>
<div class="row" style="gap:40px;">
<div class="col" style="flex:1.1;">
<p class="label">固定位置</p>
<div class="rule"><b>封面</b>大标志放右侧，播放“从空白开始绘制”的动效；左侧放品牌名和标题。</div>
<div class="rule"><b>内页</b>右上角，小标志 + czon agent，高 40 px，距上 58 px、距右 150 px。</div>
<div class="rule"><b>结尾页</b>左下角，完整横排组合：标志 + czon agent + AI Native · 先人一步。</div>
<div class="rule"><b>合作页</b>与客户、伙伴标志并排时，高度一致，用细竖线分隔。</div>
</div>
<div class="col" style="flex:1.4;">
<p class="label">不要这样做</p>
<div class="row" style="gap:16px;">
<div class="col"><div class="logo-tile dk dont"><img src="assets/mark.svg" style="height:150px;transform:scaleX(1.45);"><span class="no x">✕</span><span class="cap">拉伸变形</span></div></div>
<div class="col"><div class="logo-tile dk dont"><img src="assets/mark.svg" style="height:150px;filter:hue-rotate(160deg) saturate(2);"><span class="no x">✕</span><span class="cap">改变颜色</span></div></div>
<div class="col"><div class="logo-tile dk dont"><img src="assets/mark.svg" style="height:150px;transform:rotate(-30deg);"><span class="no x">✕</span><span class="cap">旋转</span></div></div>
</div>
<div class="row" style="gap:16px;margin-top:16px;">
<div class="col"><div class="logo-tile wt dont"><img src="assets/mark.svg" style="height:150px;"><span class="no x">✕</span><span class="cap">深底版放在白底上</span></div></div>
<div class="col"><div class="logo-tile dk dont"><img src="assets/mark.svg" style="height:150px;filter:drop-shadow(0 12px 10px rgba(0,0,0,.9)) drop-shadow(0 0 30px #5B8DEF);"><span class="no x">✕</span><span class="cap">加投影、发光</span></div></div>
<div class="col"><div class="logo-tile dont" style="background:repeating-linear-gradient(45deg,#7a4b2a 0 30px,#2a6a7a 30px 60px);"><img src="assets/mark.svg" style="height:150px;"><span class="no x">✕</span><span class="cap" style="color:#fff;">放在花哨的图片上</span></div></div>
</div>
</div>
</div>""")

# --- 色彩 ---
def sw(name, hexv, use, bg, fg="#F2F1EC", sm=""):
    return (f'<div class="col"><div class="sw {sm}"><div class="c" style="background:{bg};"><span style="color:{fg};">{hexv}</span></div>'
            f'<div class="i"><h4>{name}</h4><p>{use}</p></div></div></div>')


page("base", head("01 · 基本规范 · 色彩", "色彩：一片夜空，一处光",
                  "深色是底，金色是光。金色只用来标出一页里最重要的那一个点，面积不超过 5%。") + f"""
<div class="spacer"></div>
<p class="label">主色</p>
<div class="row" style="gap:22px;">
{sw("墨黑 Ink", "#0E0F13", "标准底色；印刷品、徽章底、浅底上的节点（#16181D）。", "#0E0F13")}
{sw("夜空蓝 Night", "#1A2C57", "渐变底色的中心色，向 #060A17 过渡。屏幕主视觉、封面、章节页。", "radial-gradient(circle at 40% 40%,#1A2C57,#060A17)")}
{sw("信号金 Signal", "#E9A92E", "唯一的强调色：关键词、关键路径、编号、金色节点。亮部 #F4C46B。", "radial-gradient(circle at 70% 30%,#F4C46B,#E9A92E 60%,#C98C16)", "#1A1204")}
</div>
<p class="label" style="margin-top:34px;">辅助色</p>
<div class="row" style="gap:16px;">
{sw("暖白", "#F2F1EC", "深底上的标题与正文", "#F2F1EC", "#16181D", "sm")}
{sw("纸白", "#F5F4EF", "浅色版底色", "#F5F4EF", "#16181D", "sm")}
{sw("雾灰", "#A3A8B3", "深底上的次要文字", "#A3A8B3", "#16181D", "sm")}
{sw("石灰", "#6E7382", "注释、页码、不可点状态", "#6E7382", "#F2F1EC", "sm")}
{sw("深金", "#B87A0E", "浅底上的金色文字", "#B87A0E", "#F2F1EC", "sm")}
</div>
<div class="row" style="margin-top:30px;align-items:center;gap:30px;">
<p class="label" style="margin:0;white-space:nowrap;">面积比例</p>
<div class="ratio" style="flex:1;"><div style="width:70%;background:#0E0F13;"></div><div style="width:18%;background:#1A2C57;"></div><div style="width:8%;background:#F2F1EC;"></div><div style="width:4%;background:#E9A92E;"></div></div>
<p class="note" style="white-space:nowrap;">墨黑 70 · 夜空蓝 18 · 暖白 8 · 信号金 4</p>
</div>""")

page("base", head("01 · 基本规范 · 色彩", "数据配色：金色只给最重要的那一组",
                  "图表最多用 5 种颜色。需要突出的那一组用信号金，其余按顺序取用；对比的“基准”一律用石灰。") + f"""
<div class="spacer"></div>
<div class="row" style="gap:18px;">
{sw("① 信号金", "#E9A92E", "重点数据、本方、本期", "#E9A92E", "#1A1204", "sm")}
{sw("② 天蓝", "#5B8DEF", "第二组数据", "#5B8DEF", "#F2F1EC", "sm")}
{sw("③ 青绿", "#3FB8AF", "第三组 / 正向变化", "#3FB8AF", "#F2F1EC", "sm")}
{sw("④ 雾紫", "#8E82E8", "第四组数据", "#8E82E8", "#F2F1EC", "sm")}
{sw("⑤ 石灰", "#6E7382", "基准、往期、其他", "#6E7382", "#F2F1EC", "sm")}
</div>
<div class="row" style="margin-top:40px;gap:60px;">
<div class="col"><div class="rule"><span class="ok">✓</span>一张图只有一个金色，眼睛知道先看哪里。</div><div class="rule"><span class="ok">✓</span>负向、风险用 #EB5757，只在确有风险时出现。</div></div>
<div class="col"><div class="rule"><span class="no">✕</span>不用彩虹色、不用 3D、不加阴影和渐变填充。</div><div class="rule"><span class="no">✕</span>不用常见的科技蓝作主色，避免与通用模板撞色。</div></div>
</div>""")

# --- 字体 ---
TY = [
    ("封面品牌", '<span style="font-family:Manrope,Arial;font-size:64px;font-weight:700;letter-spacing:-.03em;">czon</span>', "Manrope Bold", "160 px · 80 pt", "字距 -4%"),
    ("引言标题", '<span style="font-family:\'Noto Serif SC\',\'Songti SC\',serif;font-size:44px;font-weight:600;">数据从不说谎，它只是一直沉默。</span>', "思源宋体 SemiBold", "72 px · 36 pt", "行距 1.22"),
    ("规范 / 图表标题", '<span style="font-size:34px;font-weight:700;">数据配色</span>', "思源黑体 Bold", "52 px · 26 pt", "行距 1.3"),
    ("导语", '<span style="font-size:26px;color:var(--gray);">不迁移数据，不推翻系统。</span>', "思源黑体 Regular", "30 px · 15 pt", "行距 1.7"),
    ("卡片标题", '<span style="font-size:30px;font-weight:700;">即插即用</span>', "思源黑体 Bold", "34 px · 17 pt", "行距 1.3"),
    ("正文", '<span style="font-size:22px;color:var(--gray);">技能装上就能用，停用不影响其他能力。</span>', "思源黑体 Regular", "24 px · 12 pt", "行距 1.7"),
    ("标签", '<span style="font-family:Manrope,Arial;font-size:19px;font-weight:700;letter-spacing:.26em;color:var(--gold);">03 · CONNECT</span>', "Manrope Bold 大写", "22 px · 11 pt", "字距 26%"),
    ("注释 / 页码", '<span style="font-size:18px;color:var(--dim);">数据来源：示例</span>', "思源黑体 Regular", "20 px · 10 pt", "—"),
]
rows = "".join(f'<tr><td>{a}</td><td class="s">{b}</td><td>{c}</td><td class="m">{d}</td><td>{e}</td></tr>' for a, b, c, d, e in TY)
page("base", head("01 · 基本规范 · 字体", "字体：宋体说观点，黑体讲事实") + f"""
<div class="spacer"></div>
<table class="ty">{rows}</table>
<div class="spacer"></div>
<p class="note">中文：思源宋体 / 思源黑体（Noto Serif SC / Noto Sans SC，免费可商用）；电脑未安装时回退为 宋体 / 微软雅黑。英文与数字：Manrope，回退 Arial。
PPT 尺寸 16:9（33.867 × 19.05 cm），1 pt ≈ 2 px（按 1920 宽计）。全文只用这三款字体。</p>""")

# --- 背景 ---
def thumb(cls, name, use, extra=""):
    return f'<div class="thumb bgv {cls}"><div class="dots"></div>{extra}<b>{name}</b><em>{use}</em></div>'


DECO_T = '<img src="assets/deco.svg" style="width:70%;right:-14%;top:-14%;opacity:.12;">'
page("base", head("01 · 基本规范 · 背景", "背景：不用纯色平铺",
                  "所有背景都由三层叠成：深色渐变底 + 一处光源 + 极淡的点阵。光源的位置随页面轮换，避免每页一样。") + f"""
<div class="spacer"></div>
<div class="thumbs">
{thumb("sky", "夜空 sky", "封面、开篇、章节页", DECO_T)}
{thumb("base", "默认 base", "内容页 · 光在右上")}
{thumb("glow-bl", "反光 glow-bl", "内容页 · 光在左下")}
{thumb("slate", "石板 slate", "内容页 · 光在顶部，信息密集时用")}
{thumb("gold", "金光 gold", "结尾页、金句页", DECO_T)}
{thumb("light", "浅色 light", "打印、报告、表格多的页面")}
</div>
<div class="spacer"></div>
<p class="note">点阵：36 px 间距、1.3 px 圆点、白色 11% 不透明度，从中心向四周淡出。相邻两页不要用同一种背景。</p>""")

# --- 辅助图形 ---
page("base", head("01 · 基本规范 · 辅助图形", "辅助图形：星图",
                  "从标志里拆出的线稿：节点、细线和一个金点。它是 czon 的“云朵”，在封面、章节页、结尾页上以不同的裁切出现。") + """
<div class="spacer"></div>
<div class="row" style="gap:30px;align-items:stretch;">
<div class="box" style="flex:none;width:460px;display:flex;align-items:center;justify-content:center;"><img src="assets/deco.svg" style="width:380px;opacity:.85;"></div>
<div class="col"><div class="thumbs" style="grid-template-columns:repeat(2,1fr);gap:20px;">
<div class="thumb bgv sky"><img src="assets/deco.svg" style="width:110%;left:-38%;top:-30%;opacity:.07;"><b>封面 · 左上大幅出血</b><em>不透明度 5–7%</em></div>
<div class="thumb bgv sky"><img src="assets/deco.svg" style="width:75%;right:-18%;top:-12%;opacity:.12;"><b>章节页 · 右侧出血</b><em>不透明度 10%</em></div>
<div class="thumb bgv gold"><img src="assets/deco.svg" style="width:72%;left:14%;top:-14%;opacity:.08;"><b>结尾页 · 居中</b><em>不透明度 6–8%</em></div>
<div class="thumb bgv base"><img src="assets/deco.svg" style="width:60%;right:-20%;top:-8%;opacity:.09;"><b>开篇 / 金句页 · 右侧</b><em>不透明度 9%</em></div>
</div></div>
</div>
<div class="row" style="margin-top:28px;gap:60px;">
<div class="col"><div class="rule"><span class="ok">✓</span>可以放大、裁切、出血；必须保持原比例。</div></div>
<div class="col"><div class="rule"><span class="no">✕</span>不要压在正文下面，不要超过 12% 不透明度，内容页不用。</div></div>
</div>""")

# --- 线条与箭头 ---
def demo_line(kind):
    if kind == "hair":
        return '<line x1="20" y1="40" x2="380" y2="40" stroke="#F2F1EC" stroke-opacity=".12" stroke-width="1"/>'
    if kind == "link":
        return ('<line x1="30" y1="40" x2="370" y2="40" stroke="#F2F1EC" stroke-opacity=".45" stroke-width="2"/>'
                '<circle cx="30" cy="40" r="6" fill="#F2F1EC"/><circle cx="370" cy="40" r="6" fill="#F2F1EC"/>')
    if kind == "key":
        return ('<line x1="30" y1="40" x2="352" y2="40" stroke="#E9A92E" stroke-width="3"/>'
                '<circle cx="30" cy="40" r="6" fill="#F2F1EC"/><path d="M350 31 L368 40 L350 49 Z" fill="#E9A92E"/>')
    if kind == "flow":
        return ('<line x1="20" y1="40" x2="352" y2="40" stroke="#F2F1EC" stroke-opacity=".55" stroke-width="2"/>'
                '<path d="M350 32 L366 40 L350 48" fill="none" stroke="#F2F1EC" stroke-opacity=".8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "dash":
        return ('<line x1="20" y1="40" x2="352" y2="40" stroke="#F2F1EC" stroke-opacity=".45" stroke-width="2" stroke-dasharray="8 8"/>'
                '<path d="M350 32 L366 40 L350 48" fill="none" stroke="#F2F1EC" stroke-opacity=".7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "grad":
        return ('<defs><linearGradient id="gl"><stop offset="0" stop-color="#F2F1EC" stop-opacity=".2"/><stop offset=".5" stop-color="#E9A92E"/>'
                '<stop offset="1" stop-color="#F2F1EC" stop-opacity=".2"/></linearGradient></defs>'
                '<line x1="20" y1="40" x2="380" y2="40" stroke="url(#gl)" stroke-width="2"/>')


LINES = [("hair", "分隔线", "1 px · 暖白 12%", "卡片边框、列表分隔、页脚线"),
         ("link", "连接线", "2 px · 暖白 45% · 两端圆点", "系统之间的关系；圆点呼应标志节点"),
         ("key", "关键路径", "3 px · 信号金 · 实心箭头", "一页只有一条，表示最重要的流向"),
         ("flow", "流程箭头", "2 px · 暖白 55% · 开口箭头", "步骤之间的先后顺序"),
         ("dash", "可选 / 异步", "2 px 虚线 8-8", "可选步骤、异步回写、未来规划"),
         ("grad", "辐射线", "2 px · 两端淡出、中间金色", "以 czon 为中心连向各系统")]
cells = "".join(f'<div class="box" style="padding:22px 26px;"><svg viewBox="0 0 400 80" style="width:100%;height:70px;">{demo_line(k)}</svg>'
                f'<h4 style="margin:6px 0 4px;font-size:26px;">{n}</h4><p class="note" style="color:var(--gold);font-family:Manrope,Arial;">{spec}</p>'
                f'<p class="note">{use}</p></div>' for k, n, spec, use in LINES)
page("slate", head("01 · 基本规范 · 线条与箭头", "线条：像数据在节点之间流动") + f"""
<div class="spacer"></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;">{cells}</div>
<div class="spacer"></div>
<p class="note">线条只用直线和 45° 折线，不用弯曲的弧线和手绘箭头；线端用圆头。</p>""")

# --- 网格 ---
page("base", head("01 · 基本规范 · 网格", "网格：留白比内容更重要") + """
<div class="spacer"></div>
<div class="row" style="gap:60px;align-items:center;">
<div class="gridbox bgv base">
<div class="col12">""" + "<div></div>" * 12 + """</div>
<div class="m"></div>
<span class="tag" style="left:10px;top:30px;">150</span><span class="tag" style="right:10px;top:30px;">150</span>
<span class="tag" style="left:80px;top:48px;">150 · 页眉标志在 58</span>
<span class="tag" style="left:80px;bottom:48px;">150 · 页码在 58</span>
<span class="tag" style="left:50%;top:50%;transform:translate(-50%,-50%);background:#0E0F13;padding:6px 12px;border-radius:6px;">内容区 1620 × 780 · 12 栏 · 栏间距 24</span>
</div>
<div class="col">
<div class="rule"><b>画布</b>1920 × 1080（16:9）。</div>
<div class="rule"><b>边距</b>四边 150 px；标志、页码放在边距内 58 px 处。</div>
<div class="rule"><b>分栏</b>12 栏。卡片按 3 / 4 等分；图文按 5 : 7。</div>
<div class="rule"><b>纵向</b>标签 → 标题 → 导语在顶部；内容贴底；中间留白自适应。</div>
<div class="rule"><b>密度</b>一页最多 4 张卡片、每张不超过 3 行字。</div>
</div>
</div>
<div class="spacer"></div>""")

# --- 文案 ---
page("glow-bl", head("01 · 基本规范 · 文案", "文案：标题是一句判断，不是一个名词") + """
<div class="spacer"></div>
<div class="row" style="gap:40px;">
<div class="col">
<div class="rule"><span class="ok">✓</span><span><b style="min-width:0;">数据在哪里，智能体就在哪里。</b><br>一句话说清观点，用句号收尾。</span></div>
<div class="rule"><span class="ok">✓</span><span><b style="min-width:0;">答案取自实时数据，并给出口径。</b><br>所有能力都落到企业自己的数据上。</span></div>
<div class="rule"><span class="ok">✓</span><span><b style="min-width:0;">一页只讲一件事。</b><br>引言标题 + 一句导语 + 不超过 4 个要点。</span></div>
</div>
<div class="col">
<div class="rule"><span class="no">✕</span><span><b style="min-width:0;">系统集成能力介绍</b><br>名词式标题，不表达观点。</span></div>
<div class="rule"><span class="no">✕</span><span><b style="min-width:0;">强大的 AI 写作、翻译能力！</b><br>不强调通用大模型能力，不用感叹号。</span></div>
<div class="rule"><span class="no">✕</span><span><b style="min-width:0;">赋能 · 颠覆 · 全方位 · 一站式 · 极致</b><br>少用形容词和行业套话；不写画面感的场景描写。</span></div>
</div>
</div>
<div class="spacer"></div>
<p class="note">书写：中文全角标点；中英文、中文与数字之间加空格；数字用阿拉伯数字；产品名写作 czon / czon agent，全小写。</p>""")

# ================= 02 版式 =================
chapter("02", "版式", "LAYOUTS", "封面　目录　章节页　内容页　浅色页　金句页　结尾页")

page("base", head("02 · 版式 · 内容页 A", "这里是引言式标题，一句话说清观点。",
                  "这里是导语，补充说明标题，不超过两行。卡片用于并列的 3–4 个要点。") + """
<div class="spacer"></div>
<div class="cards c3">
<div class="card"><p class="k">KEYWORD</p><h3>要点标题</h3><p class="d">要点说明，一到两句话，不超过三行。</p></div>
<div class="card"><p class="k">KEYWORD</p><h3>要点标题</h3><p class="d">要点说明，一到两句话，不超过三行。</p></div>
<div class="card"><p class="k">KEYWORD</p><h3>要点标题</h3><p class="d">要点说明，一到两句话，不超过三行。</p></div>
</div>
<p class="close">收束句放在卡片下方，用<span class="hl">金色</span>标出关键词。</p>""", "标签 → 引言标题 → 导语 → 卡片 → 收束句。")

page("glow-bl", head("02 · 版式 · 内容页 B", "左边讲道理，右边给证据。") + """
<div class="two" style="margin-top:20px;">
<div class="col">
<p class="lead" style="font-size:27px;">左栏占 5 份：导语与 3 个编号要点。右栏占 7 份：产品截图、照片或图表。</p>
<div class="spacer"></div>
<div class="kw"><span class="n">01</span><div><h3>要点标题</h3><p class="d">一句说明</p></div></div>
<div class="kw"><span class="n">02</span><div><h3>要点标题</h3><p class="d">一句说明</p></div></div>
<div class="kw" style="padding-bottom:0;"><span class="n">03</span><div><h3>要点标题</h3><p class="d">一句说明</p></div></div>
</div>
<div class="col" style="flex:1.4;"><div class="window"><div class="bar"><i></i><i></i><i></i><span>产品截图统一放在窗口框里</span><b class="live">LIVE</b></div><div class="body"><p class="ph">[截图 / 图片]</p></div></div></div>
</div>""")

page("slate", head("02 · 版式 · 内容页 C", "关键数字，单独占一页。") + """
<div class="spacer"></div>
<div class="kpi">
<div><p class="v">00<small>%</small></p><h3>指标名称</h3><p>一句话说明这个数字从哪来、意味着什么。</p></div>
<div><p class="v">00<small>天</small></p><h3>指标名称</h3><p>一句话说明这个数字从哪来、意味着什么。</p></div>
<div><p class="v">00<small>倍</small></p><h3>指标名称</h3><p>一句话说明这个数字从哪来、意味着什么。</p></div>
</div>
<div class="spacer"></div>
<p class="note">数字用 Manrope Bold，单位用信号金、字号约为数字的 1/3。每个数字必须注明来源和口径。</p>""")

page("light", head("02 · 版式 · 浅色页", "浅色页：用于打印和信息密集的内容。",
                   "结构与深色页完全一致，只换底色和文字色。金色文字改用深金 #B87A0E 以保证可读。") + """
<div class="spacer"></div>
<div class="cards c4">
<div class="card"><p class="k">WHEN</p><h3>打印</h3><p class="d">投标书、方案书、打印讲义。</p></div>
<div class="card"><p class="k">WHEN</p><h3>表格多</h3><p class="d">报价、参数、对比清单。</p></div>
<div class="card"><p class="k">WHEN</p><h3>白天会议室</h3><p class="d">投影偏暗、环境光强时。</p></div>
<div class="card"><p class="k">NOT</p><h3>不要混用</h3><p class="d">一份文稿只用一种：深色或浅色。</p></div>
</div>
<p class="close">标志换成浅底版，<span class="hl">其余规则不变</span>。</p>""")

page("sky", """
<img class="deco" src="assets/deco.svg" alt="" style="width:1100px;right:-260px;top:-80px;">
<p class="eyebrow"><i></i>02 · 版式 · 金句页</p>
<div class="spacer"></div>
<p class="big l1">这里是一句金句，</p>
<p class="big l2">只有一句，<span class="hl">没有别的</span>。</p>
<div class="spacer"></div>
<p class="note">用于开篇、章节之间的停顿。宋体 84 px，最多三行，逐句出现。</p>""")

page("gold nochrome", """
<img class="deco" src="assets/deco.svg" alt="" style="width:1300px;left:50%;top:50%;margin:-650px 0 0 -650px;opacity:.06;">
<p class="eyebrow"><i></i>02 · 版式 · 结尾页</p>
<div class="spacer"></div>
<div style="text-align:center;"><p class="big l1">结尾回到开篇的那句话。</p><p class="big l2" style="color:var(--gray);font-size:60px;">谢谢</p></div>
<div class="spacer"></div>
<div class="end-row"><img class="end-lock" src="assets/lockup-full.svg" alt=""><p class="contact">[官网]　·　[联系方式]　·　github.com/xi-pengfei/czon_agent</p></div>""")

# ================= 03 图形与图表 =================
chapter("03", "图形与图表", "DIAGRAMS & CHARTS", "架构图　流程　时间轴　图表　关键数字")

page("base", head("03 · 图形 · 架构图", "架构图：自上而下，czon 在中间") + """
<div class="spacer"></div>
<div class="arch">
<div class="layer"><div class="name"><b>入口</b><span>ENTRY</span></div><div class="body"><div class="chip">网页工作台</div><div class="chip">手机 App</div><div class="chip">语音设备</div><div class="chip">大屏</div></div></div>
<div class="flowline"></div>
<div class="layer core"><div class="name"><b class="hl">czon agent</b><span>CORE</span></div><div class="body"><div class="chip">对话</div><div class="chip">执行</div><div class="chip">权限</div><div class="chip">审计</div><div class="chip">模型路由</div></div></div>
<div class="flowline"></div>
<div class="layer"><div class="name"><b>技能</b><span>SKILLS</span></div><div class="body"><div class="chip sub">报价</div><div class="chip sub">凭证</div><div class="chip sub">库存查询</div><div class="chip sub">订单同步</div><div class="chip sub">经营分析</div><div class="chip sub">……</div></div></div>
<div class="flowline"></div>
<div class="layer"><div class="name"><b>企业系统</b><span>SYSTEMS</span></div><div class="body"><div class="chip sub">ERP</div><div class="chip sub">HR</div><div class="chip sub">CRM</div><div class="chip sub">SRM</div><div class="chip sub">WMS</div><div class="chip sub">MES</div><div class="chip sub">钉钉 / 企微</div></div></div>
</div>
<div class="spacer"></div>
<p class="note">一级：层名称（黑体 Bold 24）＋英文标签；二级：模块块（22）；三级：子模块（19，灰色）。核心层用金色描边，其余层只用分隔线。各层左右对齐、等高。</p>""", "架构图示例，可直接替换内容。")

ARROW = '<svg class="ar" viewBox="0 0 64 40"><line x1="10" y1="20" x2="50" y2="20" stroke="#F2F1EC" stroke-opacity=".55" stroke-width="2"/><path d="M44 12 L54 20 L44 28" fill="none" stroke="#F2F1EC" stroke-opacity=".8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
KEYAR = '<svg class="ar" viewBox="0 0 64 40"><line x1="10" y1="20" x2="48" y2="20" stroke="#E9A92E" stroke-width="3"/><path d="M46 11 L58 20 L46 29 Z" fill="#E9A92E"/></svg>'
page("glow-bl", head("03 · 图形 · 流程与时间轴", "流程：从左到右，关键一步用金色") + f"""
<div class="spacer"></div>
<div class="flow">
<div class="st"><b>STEP 01</b><h4>步骤名称</h4><p>一句话说明这一步做什么。</p></div>{ARROW}
<div class="st"><b>STEP 02</b><h4>步骤名称</h4><p>一句话说明这一步做什么。</p></div>{KEYAR}
<div class="st key"><b>STEP 03</b><h4>关键步骤</h4><p>整条流程里最重要的一步。</p></div>{ARROW}
<div class="st"><b>STEP 04</b><h4>步骤名称</h4><p>一句话说明这一步做什么。</p></div>
</div>
<div class="spacer"></div>
<div class="steps">
<div class="track"><b></b></div>
<div class="step"><span class="dot"></span><p class="num" style="font-size:44px;">2024</p><h3 style="font-size:28px;">节点事件</h3><p class="d" style="font-size:20px;">时间轴用于里程碑与落地路径。</p></div>
<div class="step"><span class="dot"></span><p class="num" style="font-size:44px;">2025</p><h3 style="font-size:28px;">节点事件</h3><p class="d" style="font-size:20px;">节点用金色圆环，轨道金色渐隐。</p></div>
<div class="step"><span class="dot"></span><p class="num" style="font-size:44px;">2026</p><h3 style="font-size:28px;">节点事件</h3><p class="d" style="font-size:20px;">最多 6 个节点，等距排列。</p></div>
<div class="step"><span class="dot"></span><p class="num" style="font-size:44px;">NEXT</p><h3 style="font-size:28px;">未来规划</h3><p class="d" style="font-size:20px;">未发生的节点可用虚线表示。</p></div>
</div>
<div class="spacer"></div>""")


# --- 图表 ---
def bar_chart():
    vals = [(38, 52), (45, 61), (41, 70), (50, 86)]
    out = ['<svg viewBox="0 0 520 300">']
    for i in range(5):
        y = 260 - i * 55
        out.append(f'<line x1="40" y1="{y}" x2="510" y2="{y}" stroke="#F2F1EC" stroke-opacity="{.25 if i == 0 else .08}"/>')
        out.append(f'<text x="30" y="{y + 5}" fill="#6E7382" font-size="14" text-anchor="end" font-family="Manrope,Arial">{i * 25}</text>')
    for k, (a, b) in enumerate(vals):
        x = 70 + k * 115
        out.append(f'<rect x="{x}" y="{260 - a * 2.2:.0f}" width="34" height="{a * 2.2:.0f}" rx="4" fill="#6E7382"/>')
        out.append(f'<rect x="{x + 40}" y="{260 - b * 2.2:.0f}" width="34" height="{b * 2.2:.0f}" rx="4" fill="#E9A92E"/>')
        out.append(f'<text x="{x + 37}" y="288" fill="#A3A8B3" font-size="15" text-anchor="middle" font-family="Manrope,Arial">Q{k + 1}</text>')
    out.append('<text x="{0}" y="{1}" fill="#F4C46B" font-size="16" font-weight="700" text-anchor="middle" font-family="Manrope,Arial">86</text>'.format(70 + 3 * 115 + 57, 260 - 86 * 2.2 - 10))
    out.append('</svg>')
    return "".join(out)


def line_chart():
    a = [30, 34, 33, 40, 46, 52, 61, 70]
    b = [28, 30, 31, 33, 34, 36, 37, 39]
    def pts(v):
        return " ".join(f"{50 + i * 64},{260 - x * 3}" for i, x in enumerate(v))
    out = ['<svg viewBox="0 0 520 300">']
    for i in range(5):
        y = 260 - i * 55
        out.append(f'<line x1="40" y1="{y}" x2="510" y2="{y}" stroke="#F2F1EC" stroke-opacity="{.25 if i == 0 else .08}"/>')
    out.append('<defs><linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9A92E" stop-opacity=".28"/><stop offset="1" stop-color="#E9A92E" stop-opacity="0"/></linearGradient></defs>')
    out.append(f'<polygon points="50,260 {pts(a)} {50 + 7 * 64},260" fill="url(#ar)"/>')
    out.append(f'<polyline points="{pts(b)}" fill="none" stroke="#5B8DEF" stroke-width="2.5" stroke-linejoin="round"/>')
    out.append(f'<polyline points="{pts(a)}" fill="none" stroke="#E9A92E" stroke-width="3" stroke-linejoin="round"/>')
    out.append(f'<circle cx="{50 + 7 * 64}" cy="{260 - 70 * 3}" r="7" fill="#E9A92E"/><circle cx="{50 + 7 * 64}" cy="{260 - 70 * 3}" r="16" fill="#E9A92E" fill-opacity=".2"/>')
    for i in range(8):
        out.append(f'<text x="{50 + i * 64}" y="288" fill="#A3A8B3" font-size="14" text-anchor="middle" font-family="Manrope,Arial">{i + 1}月</text>')
    out.append('</svg>')
    return "".join(out)


def donut():
    import math
    parts = [(46, GOLD), (24, SKY), (18, TEAL), (12, GRAY)]
    out = ['<svg viewBox="0 0 520 300">']
    cx, cy, r = 150, 150, 105
    c = 2 * math.pi * r
    off = 0
    for v, col in parts:
        ln = c * v / 100
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="30" stroke-dasharray="{ln - 4:.1f} {c - ln + 4:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {cx} {cy})"/>')
        off += ln
    out.append(f'<text x="{cx}" y="{cy + 4}" fill="#F2F1EC" font-size="48" font-weight="700" text-anchor="middle" font-family="Manrope,Arial">46%</text>')
    out.append(f'<text x="{cx}" y="{cy + 34}" fill="#A3A8B3" font-size="16" text-anchor="middle">重点项</text>')
    for k, (v, col) in enumerate(parts):
        y = 80 + k * 46
        out.append(f'<rect x="320" y="{y - 12}" width="14" height="14" rx="3" fill="{col}"/><text x="346" y="{y}" fill="#A3A8B3" font-size="17">类别 {k + 1}</text>'
                   f'<text x="500" y="{y}" fill="#F2F1EC" font-size="17" text-anchor="end" font-family="Manrope,Arial">{v}%</text>')
    out.append('</svg>')
    return "".join(out)


def hbar():
    rows = [("类别一", 88, GOLD), ("类别二", 64, GRAY), ("类别三", 52, GRAY), ("类别四", 37, GRAY), ("类别五", 21, GRAY)]
    out = ['<svg viewBox="0 0 520 300">']
    for k, (n, v, col) in enumerate(rows):
        y = 30 + k * 54
        out.append(f'<text x="0" y="{y + 20}" fill="#A3A8B3" font-size="17">{n}</text>')
        out.append(f'<rect x="90" y="{y + 4}" width="380" height="22" rx="4" fill="#F2F1EC" fill-opacity=".05"/>')
        out.append(f'<rect x="90" y="{y + 4}" width="{380 * v / 100:.0f}" height="22" rx="4" fill="{col}"/>')
        out.append(f'<text x="{90 + 380 * v / 100 + 10:.0f}" y="{y + 21}" fill="{"#F4C46B" if col == GOLD else "#A3A8B3"}" font-size="16" font-family="Manrope,Arial">{v}</text>')
    out.append('</svg>')
    return "".join(out)


def chart(title, sub, svg, legend=""):
    return f'<div class="chart"><h4>{title}</h4><p>{sub}</p>{svg}{legend}</div>'


LEG2 = f'<div class="legend"><span><i style="background:{GOLD}"></i>本期</span><span><i style="background:{GRAY}"></i>上期</span></div>'
LEG3 = f'<div class="legend"><span><i style="background:{GOLD}"></i>重点序列</span><span><i style="background:{SKY}"></i>对比序列</span></div>'
page("base", head("03 · 图表", "图表：去掉一切装饰，只留下数据") + f"""
<div class="spacer"></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:22px;">
{chart("柱状图", "对比：本期用金色，基准用石灰", bar_chart(), LEG2)}
{chart("折线图", "趋势：重点序列加淡金面积", line_chart(), LEG3)}
{chart("环形图", "构成：最多 4 段，中心写结论", donut())}
{chart("条形图", "排名：只高亮第一名", hbar())}
</div>
<div class="row" style="margin-top:30px;gap:60px;">
<div class="col"><div class="rule"><span class="ok">✓</span>网格线 1 px、8% 不透明；坐标文字 14–16 px 灰色；数值标在关键点上。</div></div>
<div class="col"><div class="rule"><span class="no">✕</span>不用 3D、阴影、立体渐变；不用饼图表示超过 4 类的数据。</div></div>
</div>
<p class="note" style="margin-top:14px;">示意数据，仅用于展示样式。</p>""")

# ================= 04 图标 =================
chapter("04", "图标", "ICONS", "线性图标　一个金色节点")

ST = 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
G = "#E9A92E"
ICONS = [
    ("数据", f'<ellipse cx="24" cy="11" rx="14" ry="5" {ST}/><path d="M10 11v26c0 2.8 6.3 5 14 5s14-2.2 14-5V11" {ST}/><path d="M10 24c0 2.8 6.3 5 14 5s14-2.2 14-5" {ST}/><circle cx="34" cy="36" r="2.6" fill="{G}"/>'),
    ("连接", f'<path d="M12 36 24 18 36 12M12 36 36 30M24 18 36 30" {ST}/><circle cx="12" cy="36" r="4" {ST}/><circle cx="24" cy="18" r="4" {ST}/><circle cx="36" cy="30" r="4" {ST}/><circle cx="37" cy="11" r="4" fill="{G}"/>'),
    ("技能", f'<rect x="12" y="18" width="24" height="18" rx="4" {ST}/><path d="M19 10v8M29 10v8M24 36v7" {ST}/><circle cx="24" cy="27" r="3" fill="{G}"/>'),
    ("权限", f'<path d="M24 6 38 11v12c0 9-6 16-14 19-8-3-14-10-14-19V11Z" {ST}/><path d="M24 25v7" {ST}/><circle cx="24" cy="22" r="3.2" fill="{G}"/>'),
    ("审计", f'<rect x="11" y="6" width="24" height="34" rx="3" {ST}/><path d="M17 15h12M17 22h12M17 29h6" {ST}/><circle cx="34" cy="35" r="6" {ST}/><path d="m38.5 39.5 4 4" {ST}/><circle cx="34" cy="35" r="2" fill="{G}"/>'),
    ("角色", f'<circle cx="24" cy="17" r="7" {ST}/><path d="M10 41c0-8 6-13 14-13s14 5 14 13" {ST}/><circle cx="36" cy="10" r="3" fill="{G}"/>'),
    ("额度", f'<path d="M8 34a16 16 0 1 1 32 0" {ST}/><path d="M24 34 32 22" {ST}/><path d="M12 34h0M36 34h0" {ST}/><circle cx="24" cy="34" r="3.4" fill="{G}"/>'),
    ("隔离", f'<rect x="7" y="10" width="15" height="28" rx="3" {ST}/><rect x="26" y="10" width="15" height="28" rx="3" {ST}/><path d="M14.5 18v6M33.5 18v6" {ST}/><circle cx="33.5" cy="31" r="2.6" fill="{G}"/>'),
    ("网页", f'<rect x="6" y="9" width="36" height="30" rx="3" {ST}/><path d="M6 17h36" {ST}/><circle cx="11" cy="13" r="1.4" fill="currentColor"/><circle cx="15.5" cy="13" r="1.4" fill="currentColor"/><path d="M13 26h14M13 32h9" {ST}/><circle cx="34" cy="29" r="3" fill="{G}"/>'),
    ("手机", f'<rect x="15" y="5" width="18" height="38" rx="4" {ST}/><path d="M21 38h6" {ST}/><circle cx="24" cy="20" r="3" fill="{G}"/>'),
    ("语音", f'<rect x="18" y="6" width="12" height="22" rx="6" {ST}/><path d="M12 22c0 7 5 12 12 12s12-5 12-12M24 34v8" {ST}/><circle cx="24" cy="17" r="2.6" fill="{G}"/>'),
    ("大屏", f'<rect x="5" y="8" width="38" height="26" rx="2" {ST}/><path d="M24 34v8M17 42h14M13 27v-5M19 27v-9M25 27v-6" {ST}/><circle cx="33" cy="17" r="3" fill="{G}"/>'),
    ("开源", f'<path d="M16 14 7 24l9 10M32 14l9 10-9 10M27 12l-6 24" {ST}/><circle cx="27" cy="12" r="2.6" fill="{G}"/>'),
    ("私有部署", f'<rect x="8" y="8" width="32" height="13" rx="2.5" {ST}/><rect x="8" y="27" width="32" height="13" rx="2.5" {ST}/><path d="M14 14.5h8M14 33.5h8" {ST}/><circle cx="33" cy="14.5" r="2.4" fill="{G}"/><circle cx="33" cy="33.5" r="1.6" fill="currentColor"/>'),
    ("模型", f'<rect x="13" y="13" width="22" height="22" rx="3" {ST}/><path d="M19 13V7M29 13V7M19 41v-6M29 41v-6M13 19H7M13 29H7M41 19h-6M41 29h-6" {ST}/><circle cx="24" cy="24" r="3.6" fill="{G}"/>'),
    ("流程", f'<circle cx="9" cy="24" r="4" {ST}/><circle cx="24" cy="24" r="4" {ST}/><path d="M13 24h7M28 24h6" {ST}/><path d="m33 19 5 5-5 5" {ST}/><circle cx="41" cy="24" r="0" /><circle cx="24" cy="24" r="1.6" fill="currentColor"/><circle cx="42" cy="24" r="3.4" fill="{G}"/>'),
    ("问数", f'<path d="M8 10h32v22H22l-8 7v-7H8Z" {ST}/><path d="M16 26v-5M22 26v-9M28 26v-7" {ST}/><circle cx="34" cy="17" r="2.6" fill="{G}"/>'),
    ("分析", f'<path d="M7 7v34h34" {ST}/><path d="m13 32 8-9 7 5 11-13" {ST}/><circle cx="39" cy="15" r="3.4" fill="{G}"/>'),
    ("单据", f'<path d="M12 6h18l7 7v29H12Z" {ST}/><path d="M30 6v7h7M17 21h14M17 27h14M17 33h8" {ST}/><circle cx="31" cy="34" r="2.6" fill="{G}"/>'),
    ("同步", f'<path d="M38 18a15 15 0 0 0-27-4M10 30a15 15 0 0 0 27 4" {ST}/><path d="M11 7v7h7M37 41v-7h-7" {ST}/><circle cx="24" cy="24" r="3" fill="{G}"/>'),
    ("智能体", f'<path d="M24 6c1 10 4 15 14 18-10 3-13 8-14 18-1-10-4-15-14-18 10-3 13-8 14-18Z" {ST}/><circle cx="38" cy="10" r="3.2" fill="{G}"/>'),
    ("企业", f'<path d="M7 41h34M10 41V15l12-7v33M22 18h16v23" {ST}/><path d="M15 20v0M15 27v0M15 34v0M28 25h4M28 32h4" {ST}/><circle cx="33" cy="12" r="2.8" fill="{G}"/>'),
    ("安全", f'<rect x="10" y="21" width="28" height="20" rx="3" {ST}/><path d="M16 21v-5a8 8 0 0 1 16 0v5" {ST}/><circle cx="24" cy="31" r="3" fill="{G}"/>'),
    ("订单", f'<path d="M7 9h5l5 23h21l4-15H14" {ST}/><circle cx="19" cy="39" r="2.6" {ST}/><circle cx="35" cy="39" r="2.6" {ST}/><circle cx="29" cy="24" r="2.8" fill="{G}"/>'),
    ("仓储", f'<path d="M6 18 24 8l18 10v23H6Z" {ST}/><path d="M14 41V26h20v15M14 33h20" {ST}/><circle cx="24" cy="18" r="2.6" fill="{G}"/>'),
    ("生产", f'<circle cx="24" cy="24" r="7" {ST}/><path d="M24 6v6M24 36v6M6 24h6M36 24h6M11 11l4 4M33 33l4 4M37 11l-4 4M15 33l-4 4" {ST}/><circle cx="24" cy="24" r="2.6" fill="{G}"/>'),
    ("协同", f'<circle cx="16" cy="18" r="5" {ST}/><circle cx="32" cy="18" r="5" {ST}/><path d="M7 38c0-6 4-10 9-10s9 4 9 10M23 38c0-6 4-10 9-10s9 4 9 10" {ST}/><circle cx="24" cy="10" r="2.6" fill="{G}"/>'),
]
grid = "".join(f'<div class="ic"><svg viewBox="0 0 48 48">{p}</svg><span>{n}</span></div>' for n, p in ICONS)
page("base", head("04 · 图标 · 图标库", "图标：线条和节点，与标志同一种语言") + f"""
<div class="spacer"></div>
<div class="icons">{grid}</div>
<div class="spacer"></div>""", "27 个常用图标。")

big = ICONS[1][1]
page("slate", head("04 · 图标 · 绘制规则", "绘制规则") + f"""
<div class="spacer"></div>
<div class="row" style="gap:60px;align-items:center;">
<div class="box" style="flex:none;width:520px;height:520px;padding:0;position:relative;display:flex;align-items:center;justify-content:center;
background-image:linear-gradient(rgba(242,241,236,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(242,241,236,.06) 1px,transparent 1px);background-size:10.83px 10.83px;">
<div style="position:absolute;inset:43px;border:1px dashed rgba(233,169,46,.5);"></div>
<svg viewBox="0 0 48 48" style="width:520px;height:520px;color:#F2F1EC;">{big}</svg>
<span class="tag" style="position:absolute;left:12px;top:10px;font-family:Manrope,Arial;font-size:15px;color:#F4C46B;">48 × 48 · 安全区 4</span>
</div>
<div class="col">
<div class="rule"><b>网格</b>48 × 48，四周留 4 的安全区。</div>
<div class="rule"><b>线条</b>2.2 线宽（按 48 计），圆头、圆角，不填充。</div>
<div class="rule"><b>金色节点</b>每个图标最多一个金色实心圆点，标出“被点亮”的部分。</div>
<div class="rule"><b>颜色</b>线条用暖白（深底）或墨黑（浅底）；不做多色、不做渐变。</div>
<div class="rule"><b>尺寸</b>常用 48 / 64 / 96 px；同一页图标尺寸一致。</div>
<div class="rule"><b>文件</b>源码在 scripts/build_vi.py 的 ICONS 中，可导出为 SVG。</div>
</div>
</div>
<div class="spacer"></div>""")

# ================= 结尾 =================
page("gold nochrome", """
<img class="deco" src="assets/deco.svg" alt="" style="width:1300px;left:50%;top:50%;margin:-650px 0 0 -650px;opacity:.06;">
<div class="spacer"></div>
<div style="text-align:center;"><p class="big l1">规则让每一页像同一家公司，</p><p class="big l2">留白让每一页像<span class="hl">我们自己</span>。</p></div>
<div class="spacer"></div>
<div class="end-row"><img class="end-lock" src="assets/lockup-full.svg" alt=""><p class="contact">czon 视觉规范 v1.0 · 2026</p></div>""")

n = render("czon 视觉规范", S, css, deck.get("faces", {}), OUT, [ROOT / "deck" / "assets"])
print(f"已生成 {OUT.relative_to(ROOT)}，共 {n} 页")
