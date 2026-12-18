from pathlib import Path
from base64 import b64encode
D=Path(__file__).parent
s=(D.parent/'sim.html').read_text()
s=s[:s.index('function drawing()')]+(D/'work.js').read_text()+s[s.index('async function realCam'):]
s=s[:s.index('function tick()')]+(D/'auto.js').read_text()+s[s.index('function path()'):]
s=s.replace('gxTrial3','gxNative4').replace('桌面采集盒（仿真件）','微型液晶显示器').replace('桌面采集盒','微型液晶显示器').replace('DEMO–A17','DEMO-LCD').replace('DWG-A17','DEMO-LCD').replace('</style>',(D/'vi.css').read_text()+'</style>',1)
s=s.replace('const m=document',"""const logo='__MARK__',light='__LIGHT__',animated='__ANIM__'
const m=document""").replace('m.innerHTML=`<header><div class="flex"><b>甘鑫科技','m.className=view===0?"cover":"";m.innerHTML=`<header><div class="flex"><img class="logo" src="${!view?logo:light}"><b>甘鑫科技')
s=s.replace('<img src="${shop}"><div><small>','<img src="${sample}"><div><div class="stamp"><img src="${logo}">AI Native 先行一步</div><small>').replace('从任务下达到<br>单件交付','从任务下达到<br><b>单件交付</b>').replace('从任务下达到<br>单件质量追溯','从任务下达到<br><b>单件质量追溯</b>').replace('以一件试制样品为例，演示生产、工位和质量部门如何共用一份随工记录。','以微型液晶显示器为例，跟随一件试制品走过<br>派工、看图、拍照、检验和归档。').replace('<small>陕西知远驭盛科技有限公司　　 2026 年 12 月</small></div>','<div class="foot">陕西知远驭盛科技有限公司　　 2026 年 12 月</div></div><span class="label">品名取自客户试制计划　 /　 画面为仿真示意</span>')
s=s.replace('依据：现场试制生产计划、生产随工单和检验需求。工单拆分及工位编号为仿真假设。','依据为客户《试制生产计划》中的品名与数量。型号、图纸、样件外观、工位与工单拆分均为仿真示例。')
s=s.replace('timer=setTimeout(tick,1800)','timer=setTimeout(tick,1200)').replace('if(auto){halt();render();e.stopPropagation()}','if(auto){halt();render();e.stopPropagation()}').replace('开启本机摄像头','开启本机摄像头')
for k,f in [('SAMPLE','display.png'),('SHOP','station.png'),('MARK','mark.svg'),('LIGHT','mark-light.svg'),('ANIM','mark-anim.svg')]:
 s=s.replace('__'+k+'__','data:image/'+('png' if f.endswith('png') else 'svg+xml')+';base64,'+b64encode((D/f).read_bytes()).decode())
Path('甘鑫科技-Native单工位仿真.html').write_text(s)
