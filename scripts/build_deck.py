#!/usr/bin/env python3
"""把 deck/ 下的演示源文件打包成一个可独立运行的网页：docs/deck/index.html。

用法：python3 scripts/build_deck.py
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from deckkit import render  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck"
OUT = ROOT / "docs" / "deck-v1" / "index.html"  # 旧版存档；正式版由 build_deck_v2.py 生成到 docs/deck/

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
sections = [(SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]]
n = render(deck["title"], sections, css, deck.get("faces", {}), OUT, [SRC / "assets"])
print(f"已生成 {OUT.relative_to(ROOT)}，共 {n} 页")
