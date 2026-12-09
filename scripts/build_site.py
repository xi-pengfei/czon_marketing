#!/usr/bin/env python3
"""品牌入口统一至 VI；首页由 docs/index.html 维护，不再生成历史方案库。"""
from pathlib import Path
import subprocess, sys
root=Path(__file__).resolve().parent.parent
subprocess.run([sys.executable,str(root/'scripts/build_vi.py')],check=True)
p=root/'docs/logo/index.html';p.parent.mkdir(parents=True,exist_ok=True)
p.write_text('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../vi/"><title>品牌规范</title><a href="../vi/">打开统一品牌与 VI 规范</a></html>')
