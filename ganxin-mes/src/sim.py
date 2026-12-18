from pathlib import Path
from base64 import b64encode
d=Path(__file__).parent
s=(d/'sim.html').read_text()
for key,file in [('SAMPLE','sample'),('SHOP','workshop')]:
 s=s.replace('__'+key+'__','data:image/png;base64,'+b64encode((d/(file+'.png')).read_bytes()).decode())
Path('甘鑫科技-MES业务仿真.html').write_text(s)
