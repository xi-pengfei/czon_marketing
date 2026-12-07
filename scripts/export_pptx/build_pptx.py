#!/usr/bin/env python3
"""把正式版网页演示（docs/deck/）导出为 PowerPoint：每页一张高清底图 + 可编辑的标题、副标题文字 + 讲稿备注；
会动的几处（封面与结尾的标志、数据墙、图纸墙）叠一张 GIF 动图，放映时播放一遍后停在最后一帧。

用法（需要 Google Chrome 与 python-pptx）：
    python3 scripts/export_pptx/anim_gifs.py      # 先录动图（可选；没有动图时只用静态底图）
    python3 scripts/export_pptx/build_pptx.py [输出路径]
默认输出到 交付/czon agent 公司及产品介绍.pptx（不提交到仓库）。
"""
import io
import json
import pathlib
import re
import subprocess
import sys
import time

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

ROOT = pathlib.Path(__file__).resolve().parents[2]
DECK = ROOT / "docs" / "deck"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "交付" / "czon agent 公司及产品介绍.pptx"
TMP = ROOT / "交付" / ".build"
EMU_PX = 12192000 / 1920          # 1 px（1920 宽画布）对应的 EMU
PT_PX = 0.5                       # 1 px 对应的磅数（13.333 英寸 = 1920 px）
GIF = TMP / "gif"
SCALE = 1.5                       # 底图倍率：2880 × 1620

HIDE = """<style id="__hide">
section > .epi, section > .ans, section > .lead, section > .ch, section > .ch *, section > .big, section > .qline,
.open2 .pre, .open2 .main, .open2 .main *, .cover-text > *, .end2 .el > .big, .end2 .el > .big *, .brand .bt, section > .ans *, section > .epi *, section > .lead *
{ color:transparent !important; -webkit-text-fill-color:transparent !important; text-shadow:none !important; }
</style>"""


def chrome(args, timeout=60):
    return subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=1920,1080",
                           "--virtual-time-budget=7000", *args], capture_output=True, text=True, timeout=timeout)


def prepare():
    html = (DECK / "index.html").read_text(encoding="utf-8")
    js = (pathlib.Path(__file__).parent / "measure.js").read_text(encoding="utf-8")
    (DECK / "_m.html").write_text(html.replace("</body>", f"<script>{js}</script></body>"), encoding="utf-8")
    (DECK / "_h.html").write_text(html.replace("</head>", HIDE + "</head>"), encoding="utf-8")
    # 动态标志在无头截图中不稳定，导出时换成静态标志
    anim = DECK / "assets" / "mark-anim.svg"
    keep = anim.read_bytes()
    anim.write_bytes((ROOT / "deck" / "assets" / "mark.svg").read_bytes())
    return anim, keep


def measure(n):
    r = chrome(["--dump-dom", f"file://{DECK}/_m.html#{n}"])
    m = list(re.finditer(r'<pre id="__out">(\{.*?)</pre>', r.stdout, re.S))
    m = m[-1] if m else None
    if not m:
        raise RuntimeError(f"第 {n} 页测量失败")
    s = m.group(1).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
    return json.loads(s)


def shoot(n, path):
    png = path.with_suffix(".png")
    png.unlink(missing_ok=True)
    p = subprocess.Popen([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=1920,1080",
                          f"--force-device-scale-factor={SCALE}", "--virtual-time-budget=7000",
                          f"--screenshot={png}", f"file://{DECK}/_h.html#{n}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        if png.exists() and png.stat().st_size:
            break
        time.sleep(1)
    time.sleep(.5)
    p.kill()
    Image.open(png).convert("RGB").save(path, quality=90, optimize=True)
    png.unlink()


def rgba(s):
    v = [float(x) for x in re.findall(r"[\d.]+", s)]
    return RGBColor(int(v[0]), int(v[1]), int(v[2])), (v[3] if len(v) > 3 else 1.0)


def set_fonts(run, latin):
    rPr = run._r.get_or_add_rPr()
    for tag, face in (("a:latin", latin), ("a:ea", "Microsoft YaHei"), ("a:cs", "Microsoft YaHei")):
        el = rPr.find(qn(tag))
        if el is None:
            el = rPr.makeelement(qn(tag), {})
            rPr.append(el)
        el.set("typeface", face)


def normalize(m):
    """测量时视口可能不是 1920×1080，演示会等比缩放；把几何坐标换算回 1920 宽画布（字号、行高取自 CSS，本身未缩放）。"""
    sec = m["sec"]
    k = 1920 / sec["w"]
    for item in m["items"]:
        b = item["box"]
        b["l"], b["t"], b["w"], b["h"] = (b["l"] - sec["l"]) * k, (b["t"] - sec["t"]) * k, b["w"] * k, b["h"] * k
        for l in item["lines"]:
            l["left"], l["right"] = (l["left"] - sec["l"]) * k, (l["right"] - sec["l"]) * k
            l["top"], l["h"] = (l["top"] - sec["t"]) * k, l["h"] * k
    return m


def add_text(slide, item):
    lines = item["lines"]
    lh = item["lh"]
    left = min(l["left"] for l in lines)
    right = max(l["right"] for l in lines)
    top = lines[0]["top"] - (lh - lines[0]["h"]) / 2
    width = (right - left) * 1.08 + 8
    if item["align"] == "center":
        left, width = item["box"]["l"], item["box"]["w"]
    height = lh * len(lines)
    tb = slide.shapes.add_textbox(Emu(int(left * EMU_PX)), Emu(int(top * EMU_PX)), Emu(int(width * EMU_PX)), Emu(int(height * EMU_PX)))
    tb.name = f"文字 · {item['sel']}"
    tf = tb.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    bodyPr = tf._txBody.find(qn("a:bodyPr"))
    for k in ("spAutoFit", "normAutofit", "noAutofit"):
        for e in bodyPr.findall(qn(f"a:{k}")):
            bodyPr.remove(e)
    bodyPr.append(bodyPr.makeelement(qn("a:noAutofit"), {}))
    p = tf.paragraphs[0]
    p.line_spacing = Pt(lh * PT_PX)
    if item["align"] == "center":
        from pptx.enum.text import PP_ALIGN
        p.alignment = PP_ALIGN.CENTER
    for i, line in enumerate(lines):
        if i:
            p.add_line_break()
        for r in line["runs"]:
            run = p.add_run()
            run.text = r["text"]
            f = run.font
            f.size = Pt(r["size"] * PT_PX)
            f.bold = r["bold"]
            col, a = rgba(r["color"])
            f.color.rgb = col
            if a < 0.99:
                sf = run._r.get_or_add_rPr().find(qn("a:solidFill"))
                clr = sf[0]
                clr.append(clr.makeelement(qn("a:alpha"), {"val": str(int(a * 100000))}))
            set_fonts(run, "Arial" if r["font"].strip().lower().startswith("arial") else "Microsoft YaHei")
            if r["ls"] not in ("normal", "0px"):
                run._r.get_or_add_rPr().set("spc", str(int(float(r["ls"].replace("px", "")) * PT_PX * 100)))


def main():
    order = json.loads((ROOT / "deck-v2" / "deck.json").read_text(encoding="utf-8"))["order"]
    notes = json.loads((ROOT / "deck-v2" / "notes.json").read_text(encoding="utf-8"))
    TMP.mkdir(parents=True, exist_ok=True)
    anim, keep = prepare()
    data = []
    try:
        for n, sid in enumerate(order, 1):
            m = normalize(measure(n))
            if m["id"] != sid:
                raise RuntimeError(f"第 {n} 页应为 {sid}，测得 {m['id']}")
            img = TMP / f"{n:02d}-{sid}.jpg"
            shoot(n, img)
            data.append((sid, m, img))
            print(f"{n:02d} {sid}：{len(m['items'])} 段可编辑文字", flush=True)
    finally:
        anim.write_bytes(keep)
        for f in ("_m.html", "_h.html"):
            (DECK / f).unlink(missing_ok=True)

    gifs = json.loads((GIF / "meta.json").read_text(encoding="utf-8")) if (GIF / "meta.json").exists() else {}
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
    blank = prs.slide_layouts[6]
    for sid, m, img in data:
        s = prs.slides.add_slide(blank)
        pic = s.shapes.add_picture(str(img), 0, 0, prs.slide_width, prs.slide_height)
        pic.name = "页面底图"
        if sid in gifs and (GIF / f"{sid}.gif").exists():
            l, t, w, h = gifs[sid]["box"]
            g = s.shapes.add_picture(str(GIF / f"{sid}.gif"), Emu(int(l * EMU_PX)), Emu(int(t * EMU_PX)),
                                     Emu(int(w * EMU_PX)), Emu(int(h * EMU_PX)))
            g.name = "动图"
        for item in m["items"]:
            add_text(s, item)
        s.notes_slide.notes_text_frame.text = notes.get(sid, "")
    cp = prs.core_properties
    cp.title, cp.author, cp.subject = "czon agent 公司及产品介绍", "知远驭盛", "企业级智能体"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT)
    print(f"已生成 {OUT}（{OUT.stat().st_size / 1e6:.1f} MB，{len(data)} 页）")


if __name__ == "__main__":
    main()
