# -*- coding: utf-8 -*-
# 把 v2 源文件、样式和图片内嵌为一个离线 HTML。用法：python3 build.py [输出路径]
import base64, sys
from pathlib import Path
d = Path(__file__).parent
def b64(p, mime):
    return 'data:' + mime + ';base64,' + base64.b64encode(p.read_bytes()).decode()
img = {n: b64(d / 'img' / (n + '.jpg'), 'image/jpeg') for n in ('doc', 'shot', 'station')}
html = (d / 'index.html').read_text(encoding='utf-8')
for f in ('deck.css', 'kd.css', 'cz.css', 'core.js', 'ch-main.js', 'ch-a.js', 'ch-b.js', 'slides.js'):
    html = html.replace('%%' + f + '%%', (d / f).read_text(encoding='utf-8'))
html = html.replace('%%station%%', img['station'])
for n in ('doc', 'shot'):
    html = html.replace('%%' + n + '%%', img[n])
badge = b64(d / 'img' / 'badge.svg', 'image/svg+xml')
html = html.replace('%%logo%%', b64(d.parent / 'mark-light.svg', 'image/svg+xml')).replace('%%mark-light%%', badge).replace('%%mark%%', badge)
out = Path(sys.argv[1]) if len(sys.argv) > 1 else d.parent / 'MES实施方案-讲标稿.html'
out.write_text(html, encoding='utf-8')
print(out, len(html))
