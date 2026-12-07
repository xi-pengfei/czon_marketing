#!/usr/bin/env python3
"""把网页演示里会动的几处录成 GIF，供 build_pptx.py 叠在底图上。

做法：临时页面里暂停所有动画，逐帧把时间拨到 t，用无头 Chrome 截图，只裁动的那一块，再合成 GIF。
GIF 只播放一遍并停在最后一帧（最后一帧停留 60 秒，即使播放器循环也基本看不出来）。

用法：python3 scripts/export_pptx/anim_gifs.py   → 交付/.build/gif/*.gif
"""
import concurrent.futures as cf
import json
import pathlib
import re
import shutil
import subprocess
import sys
import time

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
DECK = ROOT / "docs" / "deck"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = ROOT / "交付" / ".build" / "gif"
SCALE = 1.25                      # 截图倍率；单个片段可用 scale 覆盖

# 页码（从 1 起）、要裁的元素、动画时长（秒）
ONLY = set(sys.argv[1:])         # 只重录指定片段，例如 wall cad
CLIPS = {
    "cover": {"sel": ".cover-mark", "dur": 7.0, "pad": 12, "fps": 12},
    "wall": {"sel": "section.active .stage", "dur": 6.3, "pad": 0, "fps": 10, "scale": 1.0},
    "cad": {"sel": "section.active .stage", "dur": 6.7, "pad": 0, "fps": 10, "scale": 1.0},
    "end": {"sel": ".end-mark", "dur": 7.0, "pad": 12, "fps": 12},
}

SCRIPT = """<script>
(function(){
  var q = new URLSearchParams(location.search), t = parseFloat(q.get('t') || '0') * 1000, sel = q.get('sel');
  setTimeout(function(){
    document.getAnimations().forEach(function(a){ a.pause(); a.currentTime = t; });
    var sec = document.querySelector('section.active'), el = document.querySelector(sel);
    var s = sec.getBoundingClientRect(), r = el.getBoundingClientRect();
    var pre = document.createElement('pre'); pre.id = '__rect';
    pre.textContent = JSON.stringify({sl:s.left, st:s.top, sw:s.width, l:r.left, t:r.top, w:r.width, h:r.height});
    pre.style.display = 'none'; document.body.appendChild(pre);
  }, 1500);
})();
</script>"""


def page_html():
    html = (DECK / "index.html").read_text(encoding="utf-8")
    html = html.replace("prefers-reduced-motion: reduce", "prefers-reduced-motion: no-such-value")
    svg = (DECK / "assets" / "mark-anim.svg").read_text(encoding="utf-8")
    svg = re.sub(r"^<\?xml[^>]*>\s*", "", svg)
    for cls in ("cover-mark", "end-mark"):
        html = re.sub(rf'<img class="{cls}" src="assets/mark-anim\.svg"[^>]*>',
                      lambda m, c=cls: svg.replace("<svg", f'<svg class="{c}"', 1), html)
    return html.replace("</body>", SCRIPT + "</body>")


def chrome(args, out=None, scale=SCALE):
    cmd = [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=1920,1080",
           f"--force-device-scale-factor={scale}", "--virtual-time-budget=4000", *args]
    if out is None:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=90).stdout
    out.unlink(missing_ok=True)
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(120):
        if out.exists() and out.stat().st_size:
            break
        time.sleep(.5)
    time.sleep(.3)
    p.kill()


def main():
    meta_f = OUT / "meta.json"
    order = json.loads((ROOT / "deck-v2" / "deck.json").read_text(encoding="utf-8"))["order"]
    page = DECK / "_a.html"
    page.write_text(page_html(), encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    meta = json.loads(meta_f.read_text(encoding="utf-8")) if meta_f.exists() else {}
    try:
        for sid, c in CLIPS.items():
            if ONLY and sid not in ONLY:
                continue
            n = order.index(sid) + 1
            url = lambda t: f"file://{page}?t={t:.3f}&sel={c['sel'].replace(' ', '%20')}#{n}"
            dom = chrome(["--dump-dom", url(c["dur"])])
            r = json.loads(re.findall(r'<pre id="__rect"[^>]*>(\{.*?\})</pre>', dom)[-1].replace("&quot;", '"'))
            k = 1920 / r["sw"]                         # 测量视口与 1920 画布的比例
            box = [(r["l"] - r["sl"]) * k - c["pad"], (r["t"] - r["st"]) * k - c["pad"],
                   r["w"] * k + 2 * c["pad"], r["h"] * k + 2 * c["pad"]]
            frames_dir = OUT / f"_{sid}"
            frames_dir.mkdir(exist_ok=True)
            fps, sc = c["fps"], c.get("scale", SCALE)
            ts = [i / fps for i in range(int(c["dur"] * fps) + 1)]
            with cf.ThreadPoolExecutor(6) as ex:
                list(ex.map(lambda it: chrome([f"--screenshot={frames_dir / f'{it[0]:03d}.png'}", url(it[1])],
                                              frames_dir / f"{it[0]:03d}.png", sc), enumerate(ts)))
            crop = tuple(int(round(v * sc)) for v in (box[0], box[1], box[0] + box[2], box[1] + box[3]))
            frames = [Image.open(frames_dir / f"{i:03d}.png").convert("RGB").crop(crop) for i in range(len(ts))]
            pal = frames[-1].quantize(colors=255, method=Image.Quantize.MEDIANCUT)
            q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
            gif = OUT / f"{sid}.gif"
            q[0].save(gif, save_all=True, append_images=q[1:], optimize=True,
                      duration=[round(1000 / fps)] * (len(q) - 1) + [60000], disposal=1)
            frames[-1].save(OUT / f"{sid}-last.png")
            shutil.rmtree(frames_dir)
            meta[sid] = {"page": n, "box": box}
            print(f"{n:02d} {sid}: {len(q)} 帧, {gif.stat().st_size / 1e6:.1f} MB, 区域 {[round(v) for v in box]}", flush=True)
    finally:
        page.unlink(missing_ok=True)
    meta_f.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
