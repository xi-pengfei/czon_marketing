#!/usr/bin/env python3
"""视觉规范 v2 方向稿：3D 星座主视觉 + 字体对比。

字体文件（MiSans、HarmonyOS Sans、得意黑、思源黑体）只在本机用于渲染效果图，不放进仓库。
输出：docs/vi/explore/（效果图 PNG + 说明页）

用法：FONTS=<字体目录> python3 scripts/build_vi_explore.py   （需要本机 Chrome）
"""
import os
import pathlib
import shutil
import subprocess
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "vi" / "explore"
OUT.mkdir(parents=True, exist_ok=True)
TMP = pathlib.Path(os.environ.get("TMPDIR_EXPLORE", "/tmp")) / "czon_explore"
TMP.mkdir(parents=True, exist_ok=True)
F = pathlib.Path(os.environ["FONTS"])
A = ROOT / "deck" / "assets"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FACES = {
    "MiSans": [(F / "mi/MiSans/ttf/MiSans-Regular.ttf", 400), (F / "mi/MiSans/ttf/MiSans-Medium.ttf", 500),
               (F / "mi/MiSans/ttf/MiSans-Semibold.ttf", 600), (F / "mi/MiSans/ttf/MiSans-Bold.ttf", 700),
               (F / "mi/MiSans/ttf/MiSans-Heavy.ttf", 900), (F / "mi/MiSans/ttf/MiSans-Light.ttf", 300)],
    "HarmonyOS": [(F / "hm/HarmonyOS Sans/HarmonyOS_Sans_SC/HarmonyOS_Sans_SC_Regular.ttf", 400),
                  (F / "hm/HarmonyOS Sans/HarmonyOS_Sans_SC/HarmonyOS_Sans_SC_Medium.ttf", 500),
                  (F / "hm/HarmonyOS Sans/HarmonyOS_Sans_SC/HarmonyOS_Sans_SC_Bold.ttf", 700),
                  (F / "hm/HarmonyOS Sans/HarmonyOS_Sans_SC/HarmonyOS_Sans_SC_Black.ttf", 900),
                  (F / "hm/HarmonyOS Sans/HarmonyOS_Sans_SC/HarmonyOS_Sans_SC_Light.ttf", 300)],
    "Smiley": [(F / "sm/SmileySans-Oblique.ttf", 400)],
    "NotoSans": [(F.parent / "fonts" / "NotoSansSC.ttf", "100 900")],
    "Manrope": [(F.parent / "fonts" / "Manrope.ttf", "200 800")],
}
FONTCSS = "".join(f"@font-face{{font-family:'{fam}';src:url('file://{p}');font-weight:{w};}}"
                  for fam, lst in FACES.items() for p, w in lst)


def shoot(name, html, w=1920, h=1080, scale=1):
    src = TMP / f"{name}.html"
    src.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{FONTCSS}"
                   f"html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;}}</style></head><body>{html}</body></html>",
                   encoding="utf-8")
    out = OUT / f"{name}.png"
    if out.exists():
        out.unlink()
    p = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=5000", f"--window-size={w},{h}",
                          f"--force-device-scale-factor={scale}", f"--user-data-dir={TMP}/prof-{name}",
                          f"--screenshot={out}", f"file://{src}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        time.sleep(1)
        if out.exists() and out.stat().st_size > 0:
            time.sleep(1.5)
            break
    p.kill()
    return out.name


def img(n):
    return f"file://{A / n}"


# ---------------- 应用效果图（推荐字体 MiSans） ----------------
FONT = "MiSans,Manrope,sans-serif"   # 字体名不加引号，方便嵌进单引号或双引号的 style 属性
EN = "Manrope,MiSans,sans-serif"
INK, WHITE, GRAY, GOLD = "#16181D", "#F2F1EC", "#A9B3CC", "#E9A92E"


def slide(bg, inner, light=False):
    return (f"<div style=\"position:relative;width:1920px;height:1080px;overflow:hidden;font-family:{FONT};"
            f"color:{INK if light else WHITE};background:url('{img('bg/' + bg)}') center/cover;\">{inner}</div>")


def brand(light=False):
    m = "mark-light.svg" if light else "mark.svg"
    c = INK if light else WHITE
    return (f"<div style='position:absolute;top:56px;right:150px;display:flex;align-items:center;gap:12px;font-family:{EN};"
            f"font-weight:700;font-size:24px;color:{c};'><img src='{img(m)}' style='width:40px;height:40px;'>czon "
            f"<span style='font-weight:400;color:{'#6B7280' if light else GRAY}'>agent</span></div>")


def watermark(light=False):
    return (f"<img src='{img('deco.svg')}' style='position:absolute;right:-180px;bottom:-260px;width:900px;"
            f"opacity:{.10 if light else .07};{'filter:brightness(0);' if light else ''}'>")


def eyebrow(t, light=False):
    return (f"<p style='margin:0 0 26px;font-family:{EN};font-size:22px;font-weight:700;letter-spacing:.26em;"
            f"color:{'#B87A0E' if light else GOLD};display:flex;align-items:center;gap:14px;'>"
            f"<i style='width:10px;height:10px;border-radius:50%;background:{GOLD};box-shadow:0 0 16px 3px rgba(233,169,46,.6)'></i>{t}</p>")


def cards(light=False):
    bgc = "#FFFFFF" if light else "rgba(255,255,255,.06)"
    bd = "rgba(22,24,29,.08)" if light else "rgba(255,255,255,.12)"
    sub = "#5B6170" if light else GRAY
    items = [("DATA", "数据进不来", "业务数据在 ERP、MES、WMS 等系统里，模型看不见。"),
             ("PERMISSION", "权限说不清", "谁能查什么、能做什么，模型不知道。"),
             ("PROCESS", "流程走不通", "一次报价、一张凭证要经过多个系统和审批，模型办不完。")]
    cells = "".join(
        f"<div style='flex:1;background:{bgc};border:1px solid {bd};border-radius:22px;padding:36px 36px 40px;"
        f"{'box-shadow:0 20px 50px rgba(30,45,90,.08);' if light else 'backdrop-filter:blur(14px);'}'>"
        f"<p style='margin:0 0 16px;font-family:{EN};font-size:18px;font-weight:700;letter-spacing:.2em;color:{'#B87A0E' if light else GOLD}'>{k}</p>"
        f"<h3 style='margin:0 0 12px;font-size:34px;font-weight:600;'>{t}</h3><p style='margin:0;font-size:23px;line-height:1.7;color:{sub}'>{d}</p></div>"
        for k, t, d in items)
    return f"<div style='display:flex;gap:24px;'>{cells}</div>"


def content(light=False):
    sub = "#5B6170" if light else GRAY
    return (f"<div style='position:absolute;inset:150px 150px 140px;display:flex;flex-direction:column;'>"
            f"{eyebrow('01 · 断层', light)}"
            f"<h2 style='margin:0 0 22px;font-size:68px;font-weight:600;letter-spacing:.01em;'>通用的智能，解决不了具体的企业。</h2>"
            f"<p style='margin:0;font-size:30px;color:{sub};'>大模型读过整个互联网，却没读过你的一张单据。</p>"
            f"<div style='flex:1'></div>{cards(light)}"
            f"<p style='margin:36px 0 0;font-size:32px;font-weight:500;'>企业需要的不是一个更聪明的聊天框，而是一个"
            f"<span style='color:{'#B87A0E' if light else GOLD}'>懂规矩、能办事</span>的智能体。</p></div>"
            f"<div style='position:absolute;right:150px;bottom:58px;font-family:{EN};font-size:20px;color:#7C8499;letter-spacing:.12em'>03 / 13</div>")


def cover(light=False):
    sub = "#5B6170" if light else GRAY
    return slide("cover-light.jpg" if light else "cover-dark.jpg", f"""
<div style="position:absolute;left:150px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;">
<div style="width:88px;height:4px;border-radius:2px;background:linear-gradient(90deg,{GOLD},transparent);margin-bottom:44px;"></div>
<h1 style="margin:0;font-family:{EN};font-size:170px;font-weight:700;letter-spacing:-.045em;line-height:1;">czon</h1>
<p style="margin:30px 0 0;font-size:50px;font-weight:600;letter-spacing:.06em;">企业智能体</p>
<p style="margin:20px 0 0;font-size:36px;font-weight:300;color:{sub};letter-spacing:.04em;">让数据开口，也让它去做事。</p>
</div>
<p style="position:absolute;left:150px;bottom:90px;margin:0;font-size:22px;color:{sub};letter-spacing:.14em;">公司及产品介绍 · 2026　　AI Native · 先人一步</p>""", light)


def chapter(light=False):
    return slide("chapter-light.jpg" if light else "chapter-dark.jpg", f"""{brand(light)}
<div style="position:absolute;left:150px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;">
<p style="margin:0;font-family:{EN};font-size:240px;font-weight:700;line-height:.9;letter-spacing:-.05em;color:transparent;-webkit-text-stroke:2px {GOLD};">01</p>
<h2 style="margin:34px 0 0;font-size:96px;font-weight:600;">断层</h2>
<p style="margin:18px 0 0;font-family:{EN};font-size:26px;letter-spacing:.3em;color:{'#5B6170' if light else GRAY};">THE GAP</p>
</div>""", light)


def inner(light=False):
    return slide("inner-light.jpg" if light else "inner-dark.jpg", watermark(light) + brand(light) + content(light), light)


def end(light=False):
    sub = "#5B6170" if light else GRAY
    lock = "lockup-full-light.svg" if light else "lockup-full.svg"
    line = "rgba(22,24,29,.12)" if light else "rgba(255,255,255,.12)"
    gold = "#B87A0E" if light else GOLD
    return slide("end-light.jpg" if light else "end-dark.jpg", f"""
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:240px;">
<p style="margin:0;font-size:76px;font-weight:600;letter-spacing:.02em;">数据从不说谎。</p>
<p style="margin:18px 0 0;font-size:76px;font-weight:600;letter-spacing:.02em;">现在，它可以<span style="color:{gold}">开口</span>了。</p></div>
<div style="position:absolute;left:150px;right:150px;bottom:70px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid {line};padding-top:30px;">
<img src="{img(lock)}" style="height:84px;"><p style="margin:0;font-size:24px;color:{sub};">[官网] · [联系方式] · github.com/xi-pengfei/czon_agent</p></div>""", light)


MOCKS = [("m1-cover-dark", cover(), "封面 · 深色"), ("m2-chapter-dark", chapter(), "章节页 · 深色"),
         ("m3-inner-dark", inner(), "内页 · 深色（右下角标志水印）"), ("m4-end-dark", end(), "结尾页 · 深色"),
         ("m5-cover-light", cover(True), "封面 · 浅色"), ("m6-inner-light", inner(True), "内页 · 浅色（右下角标志水印）")]
for name, html, _ in MOCKS:
    shoot(name, html)

REVIEW_SETS = {"dark": [], "light": []}
for theme, light in (("dark", False), ("light", True)):
    for kind, fn in (("cover", cover), ("chapter", chapter), ("inner", inner), ("end", end)):
        n = f"r-{theme}-{kind}"
        shoot(n, fn(light))
        REVIEW_SETS[theme].append(n)
FONT_SETS = {}
for fk, fam in (("misans", "MiSans,Manrope,sans-serif"), ("harmony", "HarmonyOS,Manrope,sans-serif")):
    FONT = fam
    FONT_SETS[fk] = []
    for kind, fn in (("cover", cover), ("inner", inner), ("end", end)):
        n = f"rf-{fk}-{kind}"
        shoot(n, fn())
        FONT_SETS[fk].append(n)
FONT = "MiSans,Manrope,sans-serif"

# ---------------- 字体对比 ----------------
FONTS = [
    ("f1", "思源宋体 / 宋体（现状）", "&quot;Songti SC&quot;,STSong,serif", 600, 400, "传统、文气；在投影上笔画细，远看发虚，和科技产品气质不搭。"),
    ("f2", "思源黑体 Noto Sans SC", "NotoSans,sans-serif", 700, 400, "稳妥、通用；开源免费，但满大街都在用，没有记忆点。"),
    ("f3", "MiSans（推荐）", "MiSans,sans-serif", 600, 400, "小米出品，免费商用；字面开阔、笔画利落，10 个字重，标题用 Semibold、正文用 Regular。"),
    ("f4", "HarmonyOS Sans", "HarmonyOS,sans-serif", 700, 400, "华为出品，免费商用；比 MiSans 更方正理性，字重少一些。"),
    ("f5", "得意黑（仅限大标题点缀）", "Smiley,MiSans,sans-serif", 400, 400, "开源；斜体、个性强，只适合封面口号、海报大字，不适合正文。"),
]


def specimen(fam, hw, bw):
    return (f"<div style='width:1600px;height:560px;box-sizing:border-box;padding:56px 70px;background:url({img('bg/inner-dark.jpg')}) center/cover;color:{WHITE};font-family:{fam};'>"
            f"<p style='margin:0;font-size:72px;font-weight:{hw};line-height:1.25;'>数据在哪里，智能体就在哪里。</p>"
            f"<p style='margin:26px 0 0;font-size:30px;font-weight:{bw};color:{GRAY};line-height:1.7;'>不迁移数据，不推翻系统。czon 通过技能连接 ERP、MES、WMS 等现有系统，<br>查询、汇总、生成单据、跨系统同步，在一次对话里完成。</p>"
            f"<div style='display:flex;gap:56px;margin-top:40px;align-items:baseline;'>"
            f"<span style='font-size:96px;font-weight:{hw};color:{GOLD};font-family:{fam};'>46%</span>"
            f"<span style='font-size:40px;font-weight:{hw};'>问数 · 读数 · 办事 · 流转</span>"
            f"<span style='font-size:28px;font-weight:{bw};color:{GRAY};'>AI Native 先人一步 2026</span></div></div>")


for key, label, fam, hw, bw, _ in FONTS:
    shoot(key, specimen(fam, hw, bw), 1600, 560)

# ---------------- 背景原图缩略 ----------------
for n in ("cover-dark", "chapter-dark", "end-dark", "inner-dark", "cover-light", "chapter-light", "inner-light"):
    shutil.copyfile(A / "bg" / f"{n}.jpg", OUT / f"bg-{n}.jpg")

# ---------------- 说明页 ----------------
mock_html = "".join(f"<figure><img src='{n}.png'><figcaption>{c}</figcaption></figure>" for n, _, c in MOCKS)
font_html = "".join(f"<figure class='wide'><img src='{k}.png'><figcaption><b>{lab}</b>　{note}</figcaption></figure>"
                    for k, lab, _, _, _, note in FONTS)
bg_html = "".join(f"<figure><img src='bg-{n}.jpg'><figcaption>{c}</figcaption></figure>" for n, c in
                  [("cover-dark", "封面：星座在右，金色节点是焦点"), ("chapter-dark", "章节页：贴近镜头的特写，大珠子出血"),
                   ("end-dark", "结尾页：居中、拉远"), ("inner-dark", "内页：只在角落留一点虚化的星座"),
                   ("cover-light", "浅色封面：珍珠白"), ("chapter-light", "浅色章节页"), ("inner-light", "浅色内页")])
(OUT / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon 视觉规范 v2 · 方向稿</title><style>
body{{margin:0;background:#F4F1EA;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;}}
main{{max-width:1240px;margin:0 auto;padding:48px 32px 80px;}} h1{{font-size:40px;margin:0 0 8px;}}
.lead{{color:#55524C;font-size:17px;line-height:1.8;margin:0 0 30px;}}
section{{border-top:2px solid #16181D;padding:22px 0 36px;}} h2{{font-size:26px;margin:0 0 8px;}}
section>p{{color:#55524C;font-size:16px;line-height:1.8;margin:0 0 18px;}}
.g{{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;}} figure{{margin:0;}} figure.wide{{grid-column:1/-1;}}
img{{width:100%;display:block;border-radius:8px;box-shadow:0 0 0 1px rgba(0,0,0,.08);}}
figcaption{{color:#55524C;font-size:15px;margin-top:8px;line-height:1.6;}} a{{color:#55524C;}}
table{{border-collapse:collapse;width:100%;font-size:15px;}} td{{border-top:1px solid #D8D3C8;padding:10px 8px;vertical-align:top;}} td:first-child{{width:180px;font-weight:700;}}
</style></head><body><main>
<a href="../">← 返回视觉规范 v1</a>　·　<a href="../review/"><b>去确认三个问题 →</b></a>
<h1>视觉规范 v2 · 方向稿</h1>
<p class="lead">参考金蝶模板后的调整：<b>背景</b>从“深色渐变 + 点阵”（到处都能看到）改成 czon 独有的 <b>3D 数据星座</b>；<b>标志水印</b>保留并用到内页；<b>字体</b>从宋体换成更现代的无衬线体。确认方向后，再把规范手册和演示整体换成新版。</p>

<section><h2>一、从金蝶模板学到什么</h2>
<table>
<tr><td>独有的主视觉</td><td>金蝶的 3D 云朵 = 金蝶云，别家用不了。我们的对应物是标志里的“数据星座”：同样做成有体积、有景深的 3D 物体，而不是平面线条。</td></tr>
<tr><td>一张图，多种裁切</td><td>金蝶封面、章节页、封底用的是同一套云朵，只是机位和裁切不同。我们也用同一个星座场景：封面看全貌、章节页贴近拍特写、结尾拉远、内页只在角落留一点。</td></tr>
<tr><td>内页克制</td><td>金蝶内页基本是纯底 + 右上角标志，内容才是主角。我们的内页去掉点阵，只保留角落里虚化的星座和右下角的标志水印。</td></tr>
<tr><td>品牌色更饱满</td><td>金蝶敢用整版的品牌蓝。我们把底色从接近黑色，调整为更饱满的深海蓝（#1C3170 → #0B1638），金色只给一个节点。</td></tr>
<tr><td>字体工整统一</td><td>金蝶全套只用微软雅黑，标题加粗、正文常规。我们也收敛为一款中文无衬线体，英文数字配 Manrope。</td></tr>
</table></section>

<section><h2>二、主视觉：3D 数据星座</h2><p>由脚本渲染（scripts/build_bg.py），可以随时换机位、换裁切、出 4K。原图在仓库 素材/背景/。</p>
<div class="g">{bg_html}</div></section>

<section><h2>三、应用效果</h2><p>以下效果图用的是推荐字体 MiSans。</p><div class="g">{mock_html}</div></section>

<section><h2>四、字体对比</h2><p>同一段内容，五种字体。推荐 <b>MiSans</b>：标题 Semibold，正文 Regular，英文与数字仍用 Manrope（和标志字标一致）。MiSans、HarmonyOS Sans 都可免费商用，需要每台做 PPT 的电脑安装；未安装时回退为微软雅黑。</p>
<div class="g">{font_html}</div></section>
</main></body></html>""", encoding="utf-8")
print("ok", OUT)

# ---------------- 审查页：三个待确认问题 ----------------
REV = ROOT / "docs" / "vi" / "review"
REV.mkdir(parents=True, exist_ok=True)
LABEL = {"cover": "封面", "chapter": "章节页", "inner": "内页", "end": "结尾页"}


def col(names, title, note):
    imgs = "".join(f"<figure><img src='../explore/{n}.png'><figcaption>{LABEL[n.split('-')[-1]]}</figcaption></figure>" for n in names)
    return f"<div class='col'><h3>{title}</h3><p class='n'>{note}</p>{imgs}</div>"


(REV / "index.html").write_text(f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon 视觉规范 v2 · 待确认</title><style>
body{{margin:0;background:#F4F1EA;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;}}
main{{max-width:1500px;margin:0 auto;padding:44px 32px 90px;}} h1{{font-size:38px;margin:0 0 8px;}}
.lead{{color:#55524C;font-size:17px;line-height:1.8;margin:0 0 26px;}}
section{{border-top:3px solid #16181D;padding:24px 0 40px;}}
h2{{font-size:28px;margin:0 0 6px;}} h2 span{{display:inline-block;background:#16181D;color:#F4F1EA;font-size:15px;padding:4px 10px;border-radius:4px;margin-right:10px;vertical-align:4px;}}
.q{{color:#55524C;font-size:16px;line-height:1.8;margin:0 0 20px;}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:28px;}}
.col h3{{font-size:22px;margin:0 0 4px;}} .col .n{{color:#55524C;font-size:15px;line-height:1.7;margin:0 0 14px;min-height:52px;}}
figure{{margin:0 0 16px;}} img{{width:100%;display:block;border-radius:8px;box-shadow:0 0 0 1px rgba(0,0,0,.08);}}
figcaption{{color:#7A766E;font-size:14px;margin-top:6px;}}
.rec{{background:#16181D;color:#F4F1EA;border-radius:10px;padding:16px 20px;font-size:16px;line-height:1.8;margin-top:6px;}}
.rec b{{color:#F4C46B;}} .done{{background:#E5EFE6;border-radius:10px;padding:16px 20px;font-size:16px;line-height:1.8;}}
a{{color:#55524C;}}
</style></head><body><main>
<a href="../explore/">← 方向稿全文</a>
<h1>视觉规范 v2 · 待你确认</h1>
<p class="lead">左右并排对比，选好后告诉我每题的答案（例如：1 选深色、2 选 MiSans）。确认后我把规范手册和公司介绍演示整体换成新版。</p>

<section><h2><span>问题 1</span>3D 数据星座：深色还是浅色做主版？</h2>
<p class="q">同一套内容、同一个 3D 星座，只换底色。主版用于大多数场合；另一套作为辅助（例如打印、白天强光会议室）。</p>
<div class="two">
{col(REVIEW_SETS["dark"], "A · 深色（深海蓝）", "投影、大屏、发布会上更有冲击力；金色节点的光最明显。")}
{col(REVIEW_SETS["light"], "B · 浅色（珍珠白）", "更清爽、像金蝶那样“亮”；适合打印和信息多的页面，但金色光感弱一些。")}
</div>
<div class="rec">我的建议：<b>深色做主版</b>，浅色做辅助版。czon 的标志本身就是“暗处被点亮”的意象，深色最能表达；浅色版保留给打印和投标文件。</div>
</section>

<section><h2><span>问题 2</span>字体：MiSans 还是 HarmonyOS Sans？</h2>
<p class="q">两款都可免费商用。左右是同样三页，只换中文字体（英文与数字都用 Manrope）。</p>
<div class="two">
{col(FONT_SETS["misans"], "A · MiSans（小米）", "字面开阔、笔画利落，有 10 个字重，标题和正文层次更细。")}
{col(FONT_SETS["harmony"], "B · HarmonyOS Sans（华为）", "更方正、理性，略显严肃；字重 6 个。")}
</div>
<div class="rec">我的建议：<b>MiSans</b>。字重更全，大标题有力量、正文更舒展，和 Manrope 搭在一起更协调。</div>
</section>

<section><h2><span>问题 3</span>金蝶模板文件</h2>
<div class="done">已处理：文件已从公开仓库移到本地的 <code>素材/内部资料/</code>（这个文件夹不会上传），本机仍可正常打开、我也能继续读取参考。<br>
注意：它在 git 的历史记录里仍能被找到。如果要彻底清除，需要改写仓库历史并强制推送，你同意的话我再做。</div>
</section>
</main></body></html>""", encoding="utf-8")
print("review ok")
