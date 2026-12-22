"""服务器版网站：根目录直接就是 v4（参考 OpenAI 驻场工程页的那一版），旧版不再上线。

输出 local/server-dist/，部署时整目录同步到服务器 /var/www/html。
- v4 的 index.html、css、img、icons 放到根目录，"../" 开头的引用改成根目录下的路径。
- 只带上 v4 用到的：assets（图标、客户 logo）、book-fde（联系页）、glossary、v2（“了解更多”指向的产品页）。
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "docs/web"
OUT = ROOT / "local/server-dist"

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)

s = (WEB / "v4/index.html").read_text()
s = re.sub(r'((?:href|src)="|url\(&quot;)\.\./', r"\1", s)
(OUT / "index.html").write_text(s)
for d in ("css", "img", "icons"):
    shutil.copytree(WEB / "v4" / d, OUT / d)
for d in ("assets", "book-fde", "glossary", "v2"):
    shutil.copytree(WEB / d, OUT / d)
for f in ("robots.txt",):
    if (WEB / f).exists():
        shutil.copy(WEB / f, OUT / f)
# 正式上线：允许搜索引擎收录，页面规范地址指向 czon.cn，站点地图只列线上有的页面
SITE = "https://czon.cn/"
for f in OUT.rglob("*.html"):
    t = f.read_text()
    t2 = re.sub(r'<meta name="robots" content="noindex"\s*/?>', "", t)
    if f == OUT / "index.html":
        t2 = t2.replace('<link rel="canonical" href="#"/>', f'<link rel="canonical" href="{SITE}"/>')
        # 搜索引擎站点验证
        t2 = t2.replace("</head>", '<meta name="baidu-site-verification" content="codeva-rXeWm2qGkd" /></head>', 1)
    if t2 != t:
        f.write_text(t2)
# 第二屏动画（嵌在首页里，本身不收录）
(OUT / "x").mkdir()
shutil.copy(WEB / "x/a1.html", OUT / "x/a1.html")
pages = [""] + [f"v2/{p.name}" for p in sorted((OUT / "v2").glob("*.html"))] + ["book-fde/", "glossary/"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                 + "".join(f"<url><loc>{SITE}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
s = (OUT / "index.html").read_text()
left = re.findall(r'(?:href|src)="\.\./[^"]*"', s)
print(OUT, "剩余 ../ 引用：", left)
