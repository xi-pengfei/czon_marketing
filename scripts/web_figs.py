#!/usr/bin/env python3
"""把演示里的图表、界面截成官网用图：动画停在最后一帧，按元素裁切，2 倍清晰度，存 WebP。

用法：python -I scripts/web_figs.py [名称…]   → web/assets/figs/<名称>.webp
需先生成演示：docs/deck/index.html。图里的文字在官网正文里另有 HTML 文字（标题、导语、图注），供搜索与大模型读取。
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys
import time

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
DECK = ROOT / "docs" / "deck"
OUT = ROOT / "web" / "assets" / "figs"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SCALE = 2
MAX_W = 2400

STAGE = "section.active .stage"
# 名称: (演示页 id, 选择器)
FIGS = {
    "product-ui": ("product", STAGE), "value": ("value", STAGE), "trend": ("trend", STAGE), "action": ("action", STAGE),
    "wall": ("wall", STAGE), "context": ("context", STAGE), "fails": ("fails", STAGE), "iceberg": ("iceberg", STAGE),
    "os": ("os", STAGE), "arch": ("arch", STAGE), "harness": ("harness", STAGE), "connect": ("connect", STAGE),
    "skills": ("skills", STAGE), "extend": ("extend", STAGE), "metric": ("metric", STAGE), "permission": ("permission", STAGE),
    "boundary": ("boundary", STAGE), "trust": ("trust", STAGE), "entry": ("entry", STAGE), "fde": ("fde", STAGE),
    "delivery": ("delivery", STAGE), "kitting": ("kitting", STAGE), "margin": ("margin", STAGE), "flow": ("flow", STAGE),
    "cad": ("cad", STAGE), "economics": ("economics", STAGE), "open": ("open", "section.active .house"),
    "xinchuang": ("xinchuang", STAGE), "github": ("github", STAGE), "ready": ("ready", STAGE), "start": ("start", STAGE),
}

SCRIPT = """<script>
(function(){
  var sel = new URLSearchParams(location.search).get('sel');
  setTimeout(function(){
    document.getAnimations().forEach(function(a){ try { a.finish(); } catch(e) { a.pause(); a.currentTime = 1e7; } });
    var sec = document.querySelector('section.active'), el = sec.querySelector(sel.replace('section.active ', '')) || document.querySelector(sel);
    var s = sec.getBoundingClientRect(), r = el.getBoundingClientRect();
    var pre = document.createElement('pre'); pre.id = '__rect';
    pre.textContent = JSON.stringify({sl:s.left, st:s.top, sw:s.width, l:r.left, t:r.top, w:r.width, h:r.height});
    pre.style.display = 'none'; document.body.appendChild(pre);
  }, 2500);
})();
</script>"""


def chrome(args, out=None):
    cmd = [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=1920,1080",
           f"--force-device-scale-factor={SCALE}", "--virtual-time-budget=9000", *args]
    if out is None:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=120).stdout
    out.unlink(missing_ok=True)
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(160):
        if out.exists() and out.stat().st_size:
            break
        time.sleep(.5)
    time.sleep(.3)
    p.kill()


def one(name, page, order):
    sid, sel = FIGS[name]
    n = order.index(sid) + 1
    url = f"file://{page}?sel={sel.replace(' ', '%20')}#{n}"
    dom = chrome(["--dump-dom", url])
    r = json.loads(re.findall(r'<pre id="__rect"[^>]*>(\{.*?\})</pre>', dom)[-1].replace("&quot;", '"'))
    k = 1920 / r["sw"]
    box = [(r["l"] - r["sl"]) * k, (r["t"] - r["st"]) * k, r["w"] * k, r["h"] * k]
    png = OUT / f"_{name}.png"
    chrome([f"--screenshot={png}", url], png)
    im = Image.open(png).convert("RGB")
    crop = tuple(int(round(v * SCALE)) for v in (box[0], box[1], box[0] + box[2], box[1] + box[3]))
    im = im.crop(crop)
    if im.width > MAX_W:
        im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
    im.save(OUT / f"{name}.webp", quality=84, method=6)
    png.unlink()
    return name, im.size, (OUT / f"{name}.webp").stat().st_size


def main():
    order = json.loads((ROOT / "deck-v2" / "deck.json").read_text(encoding="utf-8"))["order"]
    html = (DECK / "index.html").read_text(encoding="utf-8")
    html = html.replace("prefers-reduced-motion: reduce", "prefers-reduced-motion: no-such-value")
    page = DECK / "_f.html"
    page.write_text(html.replace("</body>", SCRIPT + "</body>"), encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    names = [n for n in FIGS if not sys.argv[1:] or n in sys.argv[1:]]
    sizes = {}
    try:
        with cf.ThreadPoolExecutor(4) as ex:
            for name, size, b in ex.map(lambda nm: one(nm, page, order), names):
                sizes[name] = size
                print(f"{name}: {size[0]}×{size[1]}, {b / 1e3:.0f} KB", flush=True)
    finally:
        page.unlink(missing_ok=True)
    meta = OUT / "sizes.json"
    old = json.loads(meta.read_text()) if meta.exists() else {}
    old.update({k: list(v) for k, v in sizes.items()})
    meta.write_text(json.dumps(old, indent=1))


if __name__ == "__main__":
    main()
