#!/usr/bin/env python3
"""生成在线展示站（docs/）：首页 + logo 评审页。演示页由 build_deck.py 生成。

用法：python3 scripts/build_site.py
"""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
LOGO_SRC = ROOT / "素材" / "logo"
LOGO_OUT = DOCS / "logo"
LOGO_OUT.mkdir(parents=True, exist_ok=True)

# (标题, 说明, 源图片)  —— 最新的放最前面
ROUNDS = [
    ("定稿 · 标志与带字组合（已按视觉规范 v3 深紫更新）", "标志定稿为第 3、4、5 种（圆角方徽章 / 圆形徽章 / 反色版）；徽章底改为深紫渐变，浅底版节点为墨紫 #1B1630。演示每页右上角用“标志在上 + 一行 AI Native  Data to Done”。带字组合：czon agent（全小写）；AI Native  Data to Done 的上下结构、一行（放大用在内容中）、完整横排、竖排；点阵字标 CZON AGENT（带底点 / 不带底点）。金色光晕已加强。全部文件在仓库 素材/logo/定稿/ 下，文字已转为路径。",
     "定稿/preview.png", "final.png"),
    ("第三轮 · 保留白色节点：在白纸上怎么显示", "白色直接放在白纸上是白叠白，看不见。这里是保留白色的五种做法：深色细描边 / 太空灰描边 / 深色徽章（方、圆）/ 反色版，每种都放在四种底色上。",
     "方案v3/白色节点/preview.png", "v3-white-nodes.png"),
    ("第三轮 · 节点与线条颜色", "同一颜色放在白纸、米白、太空灰底、黑底上的对比，每格标出对比度（≥3 为清楚）。推荐太空灰 #7A7F8A。",
     "方案v3/节点颜色/preview.png", "v3-node-color.png"),
    ("第三轮 · 底色效果图", "V3 在 8 种底色上的场景效果：官网首屏、App 图标、浏览器标签页。",
     "方案v3/底色/效果图/00-总览.png", "v3-bg-mockups.png"),
    ("第三轮 · 基于原稿精修", "V1 精修 / V2 互联 / V3 光芒。已选定 V3 方向。",
     "方案v3/preview.png", "v3.png"),
    ("第二轮 · 抽象符号（已否）", "星火 / 唤醒 / 汇流。反馈：像卡通，不如原稿。",
     "方案v2/preview.png", "v2.png"),
    ("第一轮 · C 字形与字标（已否）", "节点 C / 开口的 C / 数据流 C。反馈：变成了形状，不需要 C 和 zon。",
     "方案/preview.png", "v1.png"),
    ("原稿", "参照对象。", "logo.png", "original.png"),
]

# 动效：直接引用动画 SVG 与 MP4
ANIM = LOGO_SRC / "定稿" / "动效"
for n in ("墨紫", "深紫渐变", "白底"):
    shutil.copyfile(ANIM / f"动效-{n}-循环.svg", LOGO_OUT / f"anim-{n}.svg")
for n in ("墨紫", "深紫渐变"):
    for ext in ("mp4", "gif"):
        shutil.copyfile(ANIM / f"动效-{n}-循环.{ext}", LOGO_OUT / f"anim-{n}.{ext}")
anim_cells = "".join(f'<figure><img src="anim-{n}.svg" alt="{n}"><figcaption>{n}</figcaption></figure>'
                     for n in ("墨紫", "深紫渐变", "白底"))
items = ["""<section><h2>已定 · AI Native / Data to Done 效果（右上角用甲）</h2><p>右上角“标志在上，下方一行 AI Native  Data to Done 居中”，两种字号、两种字重；封面副标题保留原文，顶部小字改为 AI Native · Data to Done。<a href="tagline/">打开效果页 →</a></p></section>""",
         """<section><h2>右上角标语组合的排法（过程稿）</h2><p>“AI Native / 先人一步”两行版看着上下不协调，这里对比了现状和四种经典排法，每种都放进白页和紫页看实际效果。<a href="slogan/">打开对比页 →</a></p></section>""",
         f"""<section><h2>定稿 · 标志动效</h2><p>画面从空白开始，不预设任何线和节点。数据信号从最下面的节点出发，一点一点把图标画出来；内部细线从先亮的节点渐亮到后亮的节点；最后金色节点亮起，光晕绽放并轻轻呼吸，然后淡出回到空白，循环播放。
下载：<a href="anim-深紫渐变.mp4">深紫 MP4</a> · <a href="anim-深紫渐变.gif">深紫 GIF</a> · <a href="anim-墨紫.mp4">墨紫 MP4</a> · <a href="anim-墨紫.gif">墨紫 GIF</a>（动画 SVG 与“播放一次”版本在仓库 素材/logo/定稿/动效/）</p>
<div class="anim">{anim_cells}</div></section>"""]
for title, desc, src, dst in ROUNDS:
    shutil.copyfile(LOGO_SRC / src, LOGO_OUT / dst)
    items.append(f'<section><h2>{title}</h2><p>{desc}</p><a href="{dst}"><img src="{dst}" alt="{title}"></a></section>')

STYLE = """
body{margin:0;background:#F4F1EA;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;}
main{max-width:1200px;margin:0 auto;padding:48px 32px;}
h1{font-size:40px;margin:0 0 8px;} .lead{color:#55524C;font-size:17px;margin:0 0 36px;}
section{border-top:2px solid #16181D;padding:22px 0 40px;} h2{font-size:24px;margin:0 0 6px;}
section p{color:#55524C;font-size:16px;margin:0 0 16px;line-height:1.6;}
img{width:100%;display:block;border-radius:6px;box-shadow:0 0 0 1px rgba(0,0,0,.08);}
a.back{color:#55524C;font-size:15px;text-decoration:none;}
.anim{display:flex;gap:20px;flex-wrap:wrap;} .anim figure{margin:0;} .anim img{width:360px;height:360px;box-shadow:none;border-radius:8px;} figcaption{color:#55524C;margin-top:6px;}
"""

(LOGO_OUT / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · logo 评审</title><style>{STYLE}</style></head><body><main>
<a class="back" href="../">← 返回</a>
<h1>czon logo 评审</h1>
<p class="lead">按时间倒序，最新一轮在最上面。点击图片可查看原图。</p>
{''.join(items)}
</main></body></html>""", encoding="utf-8")

(DOCS / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>czon · 市场物料</title>
<style>
body{{margin:0;min-height:100vh;background:#F4F1EA;color:#16181D;font-family:'PingFang SC','Microsoft YaHei',Arial,sans-serif;display:flex;align-items:center;justify-content:center;}}
main{{max-width:720px;width:100%;padding:48px;}}
h1{{font-family:Arial,sans-serif;font-size:64px;margin:0 0 8px;letter-spacing:-.02em;}}
p{{color:#55524C;font-size:18px;line-height:1.7;}}
a.card{{display:block;border-top:2px solid #16181D;padding:20px 0;color:#16181D;text-decoration:none;font-size:22px;}}
a.card span{{display:block;color:#55524C;font-size:15px;margin-top:6px;}}
a.card:hover{{color:#B23F29;}}
</style></head><body><main>
<h1>czon</h1>
<p>市场物料展示页</p>
<a class="card" href="logo/">logo 评审<span>各轮方案与对比图，最新一轮在最上面</span></a>
<a class="card" href="vi/klein/">上一版甲 + 毛玻璃（已定，已用于正式演示）/ 克莱因蓝 + 金<span>定稿：色带满版 + 毛玻璃；克莱因蓝两色版（过渡 / 晕染 / 毛玻璃 / 拟玻璃态）为过程稿</span></a>
<a class="card" href="vi/style/">风格对比：玻璃拟态 / 麦肯锡（过程稿）<span>同一套文案和颜色，只换风格；玻璃另有配汇聚光一版，麦肯锡另有衬线标题字一版</span></a>
<a class="card" href="vi/light/">渐变页的光 · 第二轮（过程稿）<span>先定原则再出方案：甲 汇聚到标志节点 / 乙 体积光 / 丙 色场</span></a>
<a class="card" href="vi/bg/">渐变页背景 · 效果（过程稿；最终回到上一版甲 + 毛玻璃）<span>横条同款渐变的三个优化方向：斜向光带 / 压暗降饱和 / 底边宽色带</span></a>
<a class="card" href="logo/tagline/">AI Native / Data to Done · 效果（已定甲，已更新到演示）<span>右上角标志在上、一行小字在下 + 封面顶部小字</span></a>
<a class="card" href="logo/slogan/">右上角标语组合 · 排版方案（过程稿）<span>现状 / A 眉题式 / B 双语标准字式 / C 一行竖线 / D 只放标志</span></a>
<a class="card" href="deck/">公司及产品介绍 · 正式版（40 页）<span>时代 → 症结 → 回答 → 场景 → 合作；方向键 / 点击左右翻页，按 F 全屏</span></a>
<a class="card" href="web/">官网预览 · 中英双语<span>以方向 C 为主、A 为辅；多页面，按 GEO 准备（结构化数据、sitemap、llms.txt）；scripts/build_web.py 生成</span></a>
<a class="card" href="site-concept/">官网设计构思 · 第一轮<span>三个首页方向（编辑式 / 产品为主角 / 色带满版）+ 网站结构</span></a>
<a class="card" href="downloads/czon-agent-intro.pptx">公司及产品介绍 · PPT 下载（40 页，约 28 MB）<span>高清底图 + 可编辑标题 + 逐页讲稿 + 4 处动图；由 scripts/export_pptx/build_pptx.py 导出</span></a>
<a class="card" href="downloads/czon-logo-wall-files.zip">形象墙标志文件 · 下载<span>主体组合（标志在上、AI Native 在下）与标志 SVG + 总览图，供设计公司使用</span></a>
<a class="card" href="deck-v1/">公司及产品介绍 · 旧版（存档）<span>v2 定稿前的网页版演示</span></a>
<a class="card" href="vi/">czon 视觉规范 v3（已定 C 方案 · 深紫）<span>标志、色彩、字体、背景、版式、图表与图标的使用规则</span></a>
<a class="card" href="vi/v3/">视觉规范 v3 · 方案对比<span>A 全谱 / B 蓝紫 / C 深紫，已选 C</span></a>
<a class="card" href="vi/review/">视觉规范 v2 · 审查页（3D 方向已否，存档）<span>深色 / 浅色主版、MiSans / HarmonyOS 字体</span></a>
<a class="card" href="vi/explore/">视觉规范 v2 · 方向稿（存档）<span>3D 数据星座主视觉、标志水印、字体对比</span></a>
</main></body></html>""", encoding="utf-8")
print("已生成 docs/index.html 和 docs/logo/")
