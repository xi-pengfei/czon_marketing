from pathlib import Path
import base64
D=Path(__file__).parent
s=(D/'base.html').read_text().replace('</style>',(D/'new.css').read_text()+'</style>')
s=s[:s.index('function go(')]+(D/'extra.js').read_text()+s[s.index('function reset('):]
s=s.replace("function reset(){","function reset(){phase=role=0;staged=paused=false;tab={};floor=2;station=cam=6;").replace('展开这批产品　→','查看建设重点　→').replace('sn=7;go(2)','sn=7;go(8)').replace("sn===7&&!state?'进入过程检验　→'","sn===7&&!state?'进入工位 06　→'").replace("sn===7&&!state?'go(3)'","sn===7&&!state?'go(12)'")
s=s.replace('switch(page){\ncase 0:', 'switch(page){\ndefault:body=more();break\ncase 0:').replace("查看批次看板　→','go(6)')}","查看楼层看板　→','go(16)')}${sn===7?action('影像凭证 ↗','go(13)'):''}").replace("工位 06 · 随工单 V1.2 · 操作员 A'","工位 06 · 随工单 V1.2 · 操作员 A · '+(sn===7?'E-007':'SN '+pad(sn))")
s=s.replace('go(page+1)','jump(pos()+1)').replace('go(page-1)','jump(pos()-1)').replace('0${page+1}　/　08','${num(pos()+1)}　/　${order.length}').replace('(page+1)*12.5','(pos()+1)*100/order.length').replace("btn('→','jump(pos()+1)','')","btn(page===7?'回首页':'下一页 →',page===7?'go(0)':'jump(pos()+1)','next')").replace('模拟数据　 ·　 内部交流','${pos()<3?"01　现场与目标":pos()<7?"02　产品与计划":pos()<14?"03　执行与追溯":pos()<17?"04　现场管理":"05　部署与验收"}　 /　 模拟数据')
s=s.replace("'<aside>'","'<aside class=\"'+overlay+'\">'").replace("titles.map((t,i)=>btn('0'+(i+1)+'　 '+t,'go('+i+')',''))","order.map((v,i)=>btn(num(i+1)+'　 '+titles[v],'go('+v+')',page===v?'active':''))")
for key,path,mime in [('PHOTO','workshop.png','png'),('MARK','mark.svg','svg+xml')]:
 data='data:image/'+mime+';base64,'+base64.b64encode((D/path).read_bytes()).decode()
 if key=='PHOTO':s=s.replace('src="PHOTO"','src="${document.getElementById(\'bg\').src}"').replace("url('PHOTO')","var(--photo)").replace('const m=document','document.documentElement.style.setProperty("--photo","url("+document.getElementById("bg").src+")");const m=document').replace('<main></main>','<img hidden id="bg" src="'+data+'"><main></main>')
 else:s=s.replace(key,data)
Path('甘鑫科技-MES完整方案.html').write_text(s)
