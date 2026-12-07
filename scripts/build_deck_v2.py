#!/usr/bin/env python3
"""正式版演示（v2）：deck-v2/ → docs/deck/index.html；docs/deck-v2/ 保留为跳转页。样式 = deck/deck.css + deck-v2/extra.css。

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
OUT = ROOT / "docs" / "deck" / "index.html"
OUT.parent.mkdir(parents=True, exist_ok=True)

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (ROOT / "deck" / "deck.css").read_text(encoding="utf-8") + "\n" + (SRC / "extra.css").read_text(encoding="utf-8")
sections = [(SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8") for sid in deck["order"]]
n = render(deck["title"], sections, css, {}, OUT, [ROOT / "deck" / "assets"])
shutil.copytree(SRC / "assets", OUT.parent / "assets", dirs_exist_ok=True)
print(f"已生成 {OUT.relative_to(ROOT)}，共 {n} 页")

# 旧地址 docs/deck-v2/ 跳转到正式版
old = ROOT / "docs" / "deck-v2"
if old.exists():
    shutil.rmtree(old)
old.mkdir(parents=True)
(old / "index.html").write_text('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>czon agent 公司及产品介绍</title>'
                                '<script>location.replace("../deck/"+location.hash)</script><meta http-equiv="refresh" content="0; url=../deck/"></head>'
                                '<body><a href="../deck/">已移至正式版</a></body></html>', encoding="utf-8")
