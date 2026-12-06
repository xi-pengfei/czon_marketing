#!/usr/bin/env python3
"""效果页：整体风格对比 —— 玻璃拟态 / 麦肯锡风格（含字体）。文案不改，只换 CSS；不改动正式演示 deck/。

    python3 scripts/build_style_preview.py
输出：docs/vi/style/（每个方案一套可翻页的试样；截图由无头浏览器另外生成：{key}-{1..6}.jpg）
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402
from lightfx import conv_css  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck"
OUT = ROOT / "docs" / "vi" / "style"
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)

# ---------- 甲 · 玻璃拟态 ----------
# 原则：玻璃后面必须有东西（有色的光）；模糊 + 提饱和；1px 亮边 + 顶部高光模拟边缘反光；
# 浅底上用白色半透明，深底上用更淡的白；文字对比度不能因透明而下降。
GLASS = """
/* 内容页：珍珠白上铺三团很淡的品牌色光，让玻璃有东西可透 */
section:not(.grad):not(.sky):not(.gold){
  background:
    radial-gradient(900px 700px at 8% 92%, rgba(88,193,203,.30), transparent 70%),
    radial-gradient(1000px 800px at 92% 10%, rgba(114,50,223,.26), transparent 70%),
    radial-gradient(700px 600px at 60% 70%, rgba(74,137,209,.18), transparent 70%),
    var(--paper);
}
section:not(.grad):not(.sky):not(.gold)::after{ opacity:.05; }
.card, .window, .node, .logo{
  background:rgba(255,255,255,.42) !important;
  -webkit-backdrop-filter:blur(28px) saturate(170%); backdrop-filter:blur(28px) saturate(170%);
  border:1px solid rgba(255,255,255,.75) !important; border-radius:26px;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.95), inset 0 -1px 0 rgba(90,60,200,.06), 0 24px 60px rgba(60,40,140,.10) !important;
}
.card::before{ background:var(--strip); opacity:.85; }
.window .bar{ background:rgba(255,255,255,.35); color:var(--ink); border-bottom:1px solid rgba(255,255,255,.7); }
.window .bar i{ background:rgba(91,43,201,.35); }
.window .live{ color:var(--violet); }
.window .body{ background:transparent; }
/* 深色页：玻璃浮在光带之上，透出光带的颜色 */
.grad .card, .sky .card, .gold .card{
  background:rgba(255,255,255,.07) !important; border-color:rgba(255,255,255,.22) !important;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.35), 0 30px 80px rgba(0,0,0,.25) !important;
}
#cover .cover-text{
  align-self:flex-start; padding:56px 72px 60px; border-radius:36px;
  background:rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.20);
  -webkit-backdrop-filter:blur(36px) saturate(160%); backdrop-filter:blur(36px) saturate(160%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.35), 0 40px 100px rgba(0,0,0,.28);
}
section.grad::before, section.sky::before, section.gold::before{ top:48%; height:50%; opacity:.95; }
.end-row{ border-top:none; padding:26px 40px; border-radius:28px;
  background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.2);
  -webkit-backdrop-filter:blur(30px) saturate(160%); backdrop-filter:blur(30px) saturate(160%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.3); }
"""

# ---------- 乙 · 麦肯锡风格 ----------
# 原则：结论式标题（文案本身已是一句话结论）；白底 + 一个深色 + 一个强调色；
# 左对齐、细线分隔、无阴影、无圆角、无装饰；深色页是纯净的深色，不加光。
# 颜色仍用 czon 自己的深紫和紫，不照搬麦肯锡的蓝。
MCK = """
:root{ --deepink:#140A33; }
section{ padding:120px 150px 120px; justify-content:flex-start; }
section:not(.grad):not(.sky):not(.gold){ background:#FFFFFF; }
section::before{ display:none; }
section:not(.grad):not(.sky):not(.gold)::after{ display:none; }
/* 标题区：小号眉标 + 结论式标题 + 一条通栏细线 */
.eyebrow{ font-size:18px; font-weight:400; letter-spacing:.18em; color:var(--sub); margin:0 0 18px; }
.eyebrow i{ display:none; }
section:not(.grad):not(.sky):not(.gold) .epi{ font-size:54px; line-height:1.35; padding-bottom:30px; margin-bottom:28px; border-bottom:1px solid #1B1630; }
.lead{ font-size:26px; }
section:not(.grad):not(.sky):not(.gold) .spacer{ flex:0 1 48px; }
/* 卡片变成分栏：顶上一条粗线，无底色、无阴影、无圆角 */
.cards{ gap:48px; }
.card, .grad .card{ background:transparent; border:none; border-top:3px solid var(--deepink); border-radius:0; box-shadow:none; padding:26px 0 0; }
.card::before{ display:none; }
.card .k{ font-size:16px; letter-spacing:.16em; }
.card h3{ font-size:32px; }
.card .d{ font-size:23px; }
/* 结论句：左侧一条强调色竖线 */
.close{ margin-top:64px; padding:6px 0 6px 28px; border-left:6px solid var(--violet); font-size:30px; }
.kw{ border-top:1px solid rgba(27,22,48,.25); }
.window{ border-radius:0; border:1px solid rgba(27,22,48,.25); box-shadow:none; }
.window .bar{ background:var(--deepink); }
.window .body{ background:#F6F6F8; }
.ph{ border-radius:0; }
.node, .logo{ border-radius:0; box-shadow:none; border-color:rgba(27,22,48,.25); }
.pageno{ font-size:16px; }
/* 深色页：纯净深色 + 细颗粒，不加光带；标志线稿水印保留但更淡 */
section.grad, section.sky, section.gold{ background:var(--grain), var(--deepink); justify-content:center; }
section.grad::before, section.sky::before, section.gold::before{ display:none; }
section.grad::after, section.sky::after, section.gold::after{ opacity:.08; }
.cover-text{ border-left:6px solid var(--gold-on-dark); padding-left:48px; }
.big{ font-size:72px; }
.end-row{ border-top:1px solid rgba(255,255,255,.35); }
"""

# 麦肯锡的标题字 Bower 是定制衬线体，无法使用；用电脑自带的衬线体做近似：英文 Georgia，中文宋体（Mac 为宋体-简）
SERIF = """
:root{ --serif:Georgia,"Songti SC","STSong",SimSun,serif; }
.epi, .big, .cover-sub, .cover-line, .card h3, .kw h3, .step h3, .close{ font-family:var(--serif); }
.epi, .big, .cover-sub{ font-weight:700; letter-spacing:0; }
.card h3, .kw h3{ font-weight:700; }
.close{ font-weight:700; }
"""

OPTIONS = [
    ("now", "对照 · 现在的正式演示", "", "", ""),
    ("glass", "甲 · 玻璃拟态", "Apple 的系统材质（macOS / visionOS，2025 年的 Liquid Glass）；Microsoft Fluent 的 Acrylic 材质",
     "卡片、窗口、封面文字区做成磨砂玻璃：背后有品牌色的光透上来，玻璃本身半透明、模糊、提饱和，边缘一道 1px 亮边和顶部高光。"
     "内容页在白底上铺了三团很淡的青、紫、蓝光，因为玻璃后面没有颜色就看不出是玻璃。"
     "注意：毛玻璃效果依赖浏览器，导出成 PPT 或打印时会退化成普通半透明白块。",
     GLASS),
    ("glass-conv", "甲 + 汇聚光 · 玻璃拟态配“光落进标志的金色节点”", "同甲；光效为“渐变页的光 · 第二轮”里的甲 · 汇聚",
     "玻璃做法同甲，深色页的光换成汇聚光：光从左下一路收拢，落进右下方标志线稿里的金色节点。"
     "汇聚光集中在页面右下，封面的玻璃文字区在左上，背后颜色少，玻璃感比甲弱；尾页底栏横在光的路径上，玻璃透出光的颜色最明显。",
     GLASS + "\n" + conv_css),
    ("mck", "乙 · 麦肯锡风格（字体不变：雅黑 + Arial）", "麦肯锡 2019 年由 Wolff Olins 重做的品牌（深色对白色的强对比）；咨询公司通用的“结论式标题”写法",
     "白底、一个深色、一个强调色；左对齐，标题下一条通栏细线；卡片去掉底色、阴影和圆角，改成顶上一条粗线的分栏；结论句前加一条紫色竖线。"
     "深色页是纯净的深紫 + 细颗粒，不加光带。颜色仍用 czon 的深紫和紫，没有照搬麦肯锡的蓝。我们的标题本来就是一句话结论，正好符合这种写法。",
     MCK),
    ("mck-serif", "乙 2 · 麦肯锡风格 + 衬线标题字", "麦肯锡标题用定制衬线体 Bower，正文用无衬线",
     "排版同乙，只把标题、大字和卡片小标题换成衬线体。Bower 是麦肯锡定制字体，买不到也不能用，这里用电脑自带的衬线体近似：英文 Georgia，中文宋体（Mac 上为宋体-简，Windows 上为中易宋体）。"
     "宋体在投影上笔画偏细，大字号看着有书卷气，小字号会发虚，所以正文仍用雅黑。之前定过“不用衬线体”，这里只是按你的要求看效果。",
     MCK + SERIF),
]

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
slide = {sid: (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]}
pages = [("封面", "cover"), ("开篇", "opening"), ("断层", "gap"), ("产品", "product"), ("场景", "scenes"), ("尾页", "end")]

for key, _, _, _, extra in OPTIONS:
    (OUT / key).mkdir()
    render("czon · 风格试样 " + key, [slide[s] for _, s in pages], css + "\n" + extra + "\n", {}, OUT / key / "index.html", [SRC / "assets"])

secs = []
for key, title, ref, desc, _ in OPTIONS:
    shots = "".join(f'<figure><a href="{key}/#{n}"><img src="{key}-{n}.jpg" alt=""></a><figcaption>{cap}</figcaption></figure>'
                    for n, (cap, _) in enumerate(pages, 1))
    r = f'<p class="ref">参照：{ref}</p>' if ref else ""
    secs.append(f"""<section><h2>{title}</h2>{r}<p class="note">{desc}</p><div class="shots">{shots}</div>
<p class="note"><a href="{key}/">打开可翻页的试样 →</a>（← → 翻页，F 全屏）</p></section>""")
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · 风格对比：玻璃拟态 / 麦肯锡</title><style>
body{{margin:0;background:#F7F6FB;color:#1B1630;font-family:"Microsoft YaHei","PingFang SC",SimHei,sans-serif;}}
main{{max-width:1980px;margin:0 auto;padding:40px 48px 80px;}} a{{color:#5B2BC9;}} a.back{{color:#5D5873;text-decoration:none;font-size:15px;}}
h1{{font-size:34px;margin:10px 0 10px;}} section{{border-top:2px solid #1B1630;padding:22px 0 30px;}} h2{{font-size:24px;margin:0 0 6px;}}
.note{{color:#5D5873;font-size:16px;line-height:1.7;margin:6px 0 14px;max-width:1200px;}} .ref{{color:#5B2BC9;font-size:15px;margin:0 0 4px;}}
.shots{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}}
figure{{margin:0;}} figure img{{width:100%;display:block;border-radius:6px;box-shadow:0 1px 0 rgba(0,0,0,.06);}} figcaption{{color:#5D5873;font-size:14px;margin-top:6px;}}
</style></head><body><main><a class="back" href="../../">← 返回首页</a>
<h1>风格对比：玻璃拟态 / 麦肯锡</h1>
<p class="note">同一套文案、同一套颜色，只换风格。每个方案放了封面、开篇、断层、产品、场景、尾页六张。正式演示没有改动。</p>
{''.join(secs)}</main></body></html>""", encoding="utf-8")
print("ok")
