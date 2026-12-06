#!/usr/bin/env python3
"""演示 v2（重构版，待定稿）：deck-v2/ → docs/deck-v2/index.html。样式 = deck/deck.css + deck-v2/extra.css。

用法：python3 scripts/build_deck_v2.py
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck-v2"
OUT = ROOT / "docs" / "deck-v2" / "index.html"
OUT.parent.mkdir(parents=True, exist_ok=True)

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (ROOT / "deck" / "deck.css").read_text(encoding="utf-8") + "\n" + (SRC / "extra.css").read_text(encoding="utf-8")
sections = [(SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]]
n = render(deck["title"], sections, css, {}, OUT, [ROOT / "deck" / "assets"])
# 右上角改用横版标志（标志 + czon agent），比“标志 + 小字标语”更醒目
h = OUT.read_text(encoding="utf-8")
h = h.replace('src="assets/slogan-stack-light.svg"', 'src="assets/lockup-light.svg"').replace('src="assets/slogan-stack.svg"', 'src="assets/lockup.svg"')
OUT.write_text(h, encoding="utf-8")
shutil.copytree(SRC / "assets", OUT.parent / "assets", dirs_exist_ok=True)
print(f"已生成 {OUT.relative_to(ROOT)}，共 {n} 页")
