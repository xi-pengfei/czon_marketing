# -*- coding: utf-8 -*-
import base64, sys
from pathlib import Path
d = Path(__file__).parent
b64 = lambda n: 'data:image/jpeg;base64,' + base64.b64encode((d / 'img' / n).read_bytes()).decode()
css = (d / 'live.css').read_text(encoding='utf-8').replace('%%station%%', b64('station.jpg'))
html = (d / 'live.html').read_text(encoding='utf-8')
html = html.replace('%%css%%', css).replace('%%js%%', (d / 'live.js').read_text(encoding='utf-8'))
html = html.replace('%%doc%%', b64('doc.jpg')).replace('%%shot%%', b64('shot.jpg'))
out = Path(sys.argv[1]) if len(sys.argv) > 1 else d.parent / '业务演示-工位操作.html'
out.write_text(html, encoding='utf-8')
print(out, len(html))
