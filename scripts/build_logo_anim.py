#!/usr/bin/env python3
"""兼容旧命令：品牌资产统一维护，不再重建废弃版本。"""
from pathlib import Path
print("品牌规范与资产：", Path(__file__).resolve().parent.parent / "vi/README.md")
