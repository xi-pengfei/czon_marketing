#!/usr/bin/env python3
"""官网 GEO 体检：每次改完内容、发布之前跑一遍。只读，不改文件。

python3 scripts/geo_check.py            → 检查 docs/web/
python3 scripts/geo_check.py --live     → 另外抓取线上 robots.txt、sitemap.xml、llms.txt 确认可访问

检查项：
  1. 每页有 title、description、canonical、hreflang（三种语言 + x-default 互相指向）
  2. title 不重复；description 长度：中文 40–160 字，英文 70–230 字符
  3. JSON-LD 能解析，且含 Organization 与 WebPage
  4. 站内链接与图片没有断
  5. llms.txt 收录了所有页面；sitemap.xml 收录了所有页面且 lastmod 不早于 90 天前
  6. 页面“最后更新”日期超过 180 天的列出来，提醒复核内容
"""
import datetime as dt
import html
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
WEB = ROOT / "docs" / "web"
SITE = "https://czon.cn"
TODAY = dt.date.today()

errors, warns = [], []
pages = sorted(p for p in WEB.rglob("index.html") if "preview" not in p.relative_to(WEB).parts)   # 预览页 noindex，不参与检查
titles = {}
llms = (WEB / "llms.txt").read_text(encoding="utf-8")
sitemap = (WEB / "sitemap.xml").read_text(encoding="utf-8")

for f in pages:
    rel = f.relative_to(WEB).parent.as_posix()
    rel = "" if rel == "." else rel + "/"
    s = f.read_text(encoding="utf-8")
    t = re.search(r"<title>(.*?)</title>", s)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    c = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    hl = re.findall(r'<link rel="alternate" hreflang="([^"]+)"', s)
    if not t:
        errors.append(f"{rel}: 缺 title")
    else:
        titles.setdefault(t.group(1), []).append(rel)
    if not d:
        errors.append(f"{rel}: 缺 description")
    else:
        n, en = len(html.unescape(d.group(1))), rel.startswith("en/")
        lo, hi = (70, 230) if en else (40, 160)          # 英文按字符计，中文按字计
        if not lo <= n <= hi:
            warns.append(f"{rel}: description {n} {'字符' if en else '字'}（建议 {lo}–{hi}）")
    if not c or c.group(1) != f"{SITE}/{rel}":
        errors.append(f"{rel}: canonical 不对（{c.group(1) if c else '缺失'}）")
    if sorted(hl) != sorted(["zh-CN", "zh-Hant", "en", "x-default"]):
        errors.append(f"{rel}: hreflang 不全 {hl}")
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    try:
        types = {g.get("@type") for b in blocks for g in json.loads(b).get("@graph", [])}
        if not {"Organization", "WebPage"} <= types:
            errors.append(f"{rel}: JSON-LD 缺 Organization 或 WebPage")
    except ValueError as e:
        errors.append(f"{rel}: JSON-LD 解析失败 {e}")
    for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
        u = html.unescape(m.group(1)).split("#")[0].split("?")[0]
        if not u or ":" in u:
            continue
        p = (f.parent / u).resolve()
        if p.is_dir():
            p = p / "index.html"
        if not p.exists():
            errors.append(f"{rel}: 断链 {u}")
    if f"({SITE}/{rel})" not in llms:
        errors.append(f"{rel}: llms.txt 未收录")
    if f"<loc>{SITE}/{rel}</loc>" not in sitemap:
        errors.append(f"{rel}: sitemap.xml 未收录")
    up = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})"', s)
    if up and (TODAY - dt.date.fromisoformat(up.group(1))).days > 180:
        warns.append(f"{rel}: 最后更新 {up.group(1)}，已超过 180 天，复核内容是否过时")

for t, rels in titles.items():
    if len(rels) > 1:
        errors.append(f"title 重复：{t} ← {rels}")
for lm in set(re.findall(r"<lastmod>([\d-]+)</lastmod>", sitemap)):
    if (TODAY - dt.date.fromisoformat(lm)).days > 90:
        warns.append(f"sitemap lastmod {lm} 早于 90 天前：改过内容后记得更新 build_web.py 里的 UPDATED")

if "--live" in sys.argv:
    for path in ("robots.txt", "sitemap.xml", "llms.txt", "llms-full.txt"):
        try:
            code = urllib.request.urlopen(urllib.request.Request(f"{SITE}/{path}", headers={"User-Agent": "site-check/1.0"}), timeout=15).status
        except Exception as e:  # noqa: BLE001
            code = e
        (warns if code == 200 else errors).append(f"线上 {path}: {code}") if code != 200 else None

print(f"检查 {len(pages)} 个页面")
for e in errors:
    print("✗", e)
for w in warns:
    print("!", w)
print("通过" if not errors else f"{len(errors)} 个问题需要修复", f"，{len(warns)} 条提醒" if warns else "")
sys.exit(1 if errors else 0)
