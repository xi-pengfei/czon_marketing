const pages=[5,6,7,8,10,11,13,12], icons=[
'M4 5h16v16H4zM4 10h16M8 3v4M16 3v4M8 14h2M14 14h2M8 17h2',
'M5 3h10l4 4v14H5zM14 3v6h5M8 13h8M8 17h5',
'M3 4h7v6H3zM14 14h7v6h-7zM7 10v7h7M13 7h5v4m-3-3 3 3 3-3',
'M2 4h20v13H2zM12 17v4m-5 0h10M6 8h6M6 12h3',
'M5 5h14v16H5zM9 3h6v4H9zm-1 11 3 3 5-6',
'M3 3v18h18M7 16v-5m5 5V5m5 11V9',
'M3 6h12v12H3zM15 10l6-4v12l-6-4z',
'M10 3a7 7 0 1 0 .01 14A7 7 0 0 0 10 3M15 15l6 6M7 10h6M10 7v6']
const icon=i=>'<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round" stroke-linecap="round"><path d="'+icons[i]+'"/></svg>'
let motionOptIn=['#route','#flow'].includes(location.hash),floor=0,prev=0,mouse=[970,570],view=0
function go(n,manual=true){
 if(busy)return
 if(manual)halt()
 if(n!==4)stories[4]=normalStory
 stopStory()
 closeCam();cam=0;shot=err=''
 page=Math.max(1,Math.min(24,n));mode=page>=5&&page<=13
 tab=page===9?3:pages.indexOf(page)
 if(page===9&&d.s===4&&d.photos.at(-1)?.round!==d.round)cam=1
 render()
}
function openTab(i){go(i===3&&(d.s===5||d.s===4&&d.photos.at(-1)?.round===d.round)?9:pages[i],false)}
function resume(){openTab([0,d.approved?2:1,3,3,3,3,4,5,5,7][d.s])}
function reset(playNow=false){previousStation=-1;halt();d=fresh();floor=filter=view=0;doc=1;unit=6;save();go(5);if(playNow)play()}
function approve(){d.approved=true;log('已确认 R-01 B 版，5 道工序，图纸随派工锁定');openTab(2)}
function orders(){return [[1,esc(d.batch),d.s,d.due,2,d.qty,d.issue],[2,'2611',7,'2026-10-30',3,16,'ncr'],[3,'2612',5,'2026-10-31',2,20],[4,'2613',3,'2026-11-01',3,8],[5,'2614',9,'2026-11-02',2,12]]}
function orderInfo(i){
 if(i===1)return openTab(7)
 let [n,b,s,date,f,q]=orders()[i-1]
 modal('生产任务　SG-'+pad(n)+'　'+tag('对照工单','dim'),fields([['产品批次',b],['计划数量',q],['计划完工',date],['生产区域',f+'F']])+flow(s)+kv('当前状态',status(s,orders()[i-1][6])))
}
function queue(){return card(row('<h3>计划台账</h3>',tag('5 项'))+'<input placeholder="搜索计划号或批次" oninput="search(this.value)"><div id="rows">'+orders().map(([n,b,s,date,f,q,iss])=>'<button class="item '+(n===1?'selected':'')+'" onclick="'+(n===1?'planInfo()':'orderInfo('+n+')')+'"><div class="row"><b>PL-'+pad(n)+'　/　'+b+'</b>'+tag(status(s,iss),s===7?(iss==='ncr'?'red':'warn'):s===9?'ok':'dim')+'</div><small>'+date+'　　 '+q+' 件　　 '+f+'F</small></button>').join('')+'</div>')}
function search(q){document.querySelectorAll('.item').forEach(el=>el.hidden=!el.innerText.toLowerCase().includes(q.toLowerCase())&&!el.textContent.toLowerCase().includes(q.toLowerCase()))}
function planInfo(){modal('PL-01　计划明细',fields([['产品','电子组件'],['数量',d.qty],['批次',esc(d.batch)],['计划交期',d.due]])+tbl('工序|责任岗位|交接内容',route.map((n,i)=>[n,['准备','焊接','清洗','质量','调度'][i],['核对齐套','过站影像','自检签字','检验报告','确认归档'][i]])))}
// 楼层工位按路线排布：二楼 01/06/07/Q1，三楼 11/16/17/Q2。
const floorStations={2:['01','06','07','Q1'],3:['11','16','17','Q2']}
function issueOf(n){
 if(n===1){let h=d.history.at(-1)
  if(d.s!==7||!h)return null
  return {no:'YC-'+esc(d.batch)+'-'+pad(d.history.length),type:h.issue==='ncr'?'超差':'资料补正',row:'02　电路板焊接',station:'2F　06 工位',owner:'06 工位操作员 G-06',finder:'检验员 Q-01',time:h.time,cause:h.reason+(h.issue==='ncr'?'，超差 '+h.defect+' 件':''),act:h.issue==='ncr'?'质量部组织不合格品评审，返修或报废':'06 工位补拍，影像追加后复验；实物判定不变',due:'当班处理',live:true}}
 if(n===2)return {no:'YC-2611-01',type:'超差',row:'02　电路板焊接',station:'3F　16 工位',owner:'16 工位操作员',finder:'检验员 Q-02',time:'10-28 14:20',cause:'焊点外观与极性，超差 2 件',act:'质量部组织不合格品评审，返修或报废',due:'24 小时内'}
}
function issueInfo(n){let x=issueOf(n);if(!x)return orderInfo(n)
 modal('异常单　'+x.no+'　'+tag(x.type,x.type==='超差'?'red':'warn'),fields([['生产任务','SG-'+pad(n)],['工序行',x.row],['责任工位',x.station],['责任人',x.owner],['发现岗位',x.finder],['发现时间',x.time],['处置时限',x.due],['状态','待处置']])+kv('异常原因',x.cause)+kv('处置要求',x.act)+(x.live?'<br>'+row(link('查看随工单','traveler()'),act(d.issue==='ncr'?'前往不合格品评审':'退回 06 工位补拍',d.issue==='ncr'?'dismiss();openTab(4)':'dismiss();repair()')):''))}
function board(){
 let all=orders().filter(x=>!floor||x[4]===floor+1),list=all.filter(x=>!filter||x[2]===7),bad=all.filter(x=>x[2]===7)
 let id=([n,,s])=>link(n===1&&!s?'PL-01':'SG-'+pad(n),n===1&&!s?'planInfo()':'orderInfo('+n+')')
 let mark=([n,,s,,,,iss],i)=>s===7&&idx(s)===i?'<button class="cellBtn" onclick="issueInfo('+n+')">'+cell(s,i,iss)+'</button>':cell(s,i,iss)
 let body
 if(view===0)body=tbl('生产任务|楼层|批次|数量|准备|焊接|清洗|过程检验|完工确认|交期',list.map(o=>[id(o),o[4]+'F',o[1],o[5],...route.map((_,i)=>mark(o,i)),o[3].slice(5)]),'compact board')
 else if(view===1)body=tbl('工序|排队|作业中|待检或异常|已完成',route.map((r,i)=>{let at=list.filter(o=>idx(o[2])===i),chip=o=>'<button class="chip '+(o[2]===7?'bad':'')+'" onclick="'+(o[2]===7?'issueInfo':'orderInfo')+'('+o[0]+')">SG-'+pad(o[0])+'</button>'
  return ['<b>'+pad(i+1)+'　'+r+'</b>',at.filter(o=>o[2]===2).map(chip).join('')||'—',at.filter(o=>![2,6,7,8].includes(o[2])).map(chip).join('')||'—',at.filter(o=>[6,7,8].includes(o[2])).map(chip).join('')||'—',list.filter(o=>idx(o[2])>i||o[2]===9).length]}),'compact board')
 else body='<div class="floors">'+[2,3].filter(f=>!floor||f===floor+1).map(f=>'<div><h4>'+f+'F　电子装配</h4><div class="lineup">'+floorStations[f].map((st,i)=>{let o=list.find(x=>x[4]===f&&idx(x[2])===i&&x[2]!==9)
  return '<button class="bay '+(o?o[2]===7?'bad':'busy':'idle')+'" onclick="'+(o?(o[2]===7?'issueInfo':'orderInfo')+'('+o[0]+')':'')+'"><small>'+st+' 工位　'+route[i]+'</small><b>'+(o?'SG-'+pad(o[0]):'空闲')+'</b><span>'+(o?status(o[2],o[6]):'—')+'</span></button>'}).join('')+'</div></div>').join('')+'</div>'
 return card(row('<div class="tools">'+['按工单','按工序','按楼层'].map((a,i)=>btn(a,'view='+i+';render()',view===i?'active':'')).join('')+'<span class="sep"></span>'+['全部楼层','二楼','三楼'].map((a,i)=>btn(a,'floor='+i+';render()',floor===i?'active':'')).join('')+'</div>','<div class="tools">在制 '+all.length+'　　<b class="red">异常 '+bad.length+'</b>'+btn(filter?'显示全部':'仅异常','filter=1-filter;render()',filter?'active':'')+'</div>')+'<br>'+body+(!list.length?'<p>所选范围暂无异常</p>':'')+caption('红色与黄色单元可点开异常单，查看原因、责任工位与处置要求。SG-01 随演示实时变化。'))+'<br>'
 +card(row('<h3>关注任务　'+(d.s?'SG-01':'PL-01')+'　　'+tag(status(d.s),d.s===7?(d.issue==='ncr'?'red':'warn'):'ok')+'</h3>',d.s===7&&d.issue!=='ncr'?act('退回焊接工位补拍','repair()'):d.s===7?act('前往不合格品评审','openTab(4)'):d.s===8?act('确认完工并转入库','next(9,"调度确认完工，待仓储入库",7)'):act('查看当前任务','resume()'))+flow(d.s)+(d.s===7?'<button class="cellBtn alert" onclick="issueInfo(1)">'+(d.issue==='ncr'?'超差 ':'资料补正　')+esc(d.reason)+'　责任工位 2F 06　查看异常单 ›</button>':''))
}
function app(){
 let v=[detail,docs,dispatch,station,quality,board,equipment,archive][tab]
 if((!d.s&&[2,7].includes(tab))||(tab===3&&![2,3,4,5].includes(d.s))||(tab===4&&![6,7].includes(d.s)))v=pending
 return '<div class="product"><nav><div class="sys">'+icon(3)+'制造执行系统</div>'+[0,1,2,3,4,5,7,6].map(i=>([0,3,5].includes(i)?'<small>'+({0:'生产管理',3:'车间作业',5:'运营中心'})[i]+'</small>':'')+btn(icon(i)+nav[i],'openTab('+i+')',tab===i?'active':'')).join('')+'<div class="env">演示环境　'+(stored?'本机已保存':'临时会话')+'</div></nav><div><div class="crumb"><div>电子装配车间　 /　 '+nav[tab]+'</div><div class="tools">'+link('PL-01　'+status(d.s),'resume()')+'　│　<i>'+roles[tab][0]+'</i>'+roles[tab]+'</div></div><article>'+(tab===6?'<div class="meters">'+[['工位终端','23 个'],['摄像头','18 个'],['楼层大屏','2F、3F 各一块'],['中继站','1 个']].map(([k,v])=>'<span>'+k+'　<b>'+v+'</b></span>').join('')+'<small>调研口径，点位与共用关系待勘察</small></div>':'')+v()+'</article></div></div>'
}
function pending(){
 let active=idx(d.s)
 return card(row('<h3>'+nav[tab]+'　/　任务查询</h3>',act('前往'+status(d.s),'resume()'))+fields([['计划单号','PL-01'],['生产任务',d.s?'SG-01':'尚未下达'],['计划数量',d.qty],['当前状态',status(d.s)]])+tbl('工序号|工序名称|责任工位|操作文件|状态',route.map((n,i)=>[pad(i+1),n,['01','06','07','Q1','调度'][i],link('R-01 / '+pad(i+1)+'　B','zoomDoc('+i+')'),cell(d.s,i)]))+caption('此岗位暂无待办。'+(d.s===9?'本批已归档。':'任务到站后可办理。')))+(d.s?link('查阅生产履历','openTab(7)'):'')
}
function render(){
 let dark=page===1
 let headline=stories[page]?.title||(page===8&&d.round>1?'补正作业回到 06 工位，首次影像与判定保留可查':page===9&&d.s===5?'清洗工位接收同一张随工单，可调阅上道影像':page===11&&d.s===8?'复验放行后，调度确认完工并转入库':page===12&&d.received===2?'入库回执与金蝶过账一致，本批工单闭环':titles[page-1])
 let body=mode&&page!==13?progressBar(headline)+app():mode?'<div class="headline"><h2>'+headline+'</h2><small>现场部署　调研口径</small></div>'+app():dark?slide():chrome(headline)+'<div class="stage">'+slide()+'</div>'
 m.innerHTML='<section class="'+(mode?'workspace':dark?'cover dark':'deck')+(prev===page?' still':'')+'">'+body+'<footer><div><img src="'+(dark?W:L)+'">'+brand+'<span class="client">西安甘鑫科技股份有限公司　MES 项目</span></div><div class="tools">'+link('目录','toc()')+link('当前任务','resume()')+link('重置批次','ask(false)')+btn(auto?'Ⅱ　暂停':'▶　播放',auto?'halt();render()':'play()','player')+link('全屏','document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()')+link('←','go(page-1)')+'<span class="pageno">'+pad(page)+' / 24</span>'+link('→','go(page+1)')+'</div></footer></section><div class="rail" style="width:'+page*100/24+'%"></div>'
 prev=page
 if(stories[page]&&!location.search.includes('motion=static')&&(motionOptIn||!matchMedia('(prefers-reduced-motion: reduce)').matches))startStory(auto)
 if(!stories[page]&&!mode&&!dark)enterDeck()
}
function play(){
 if(busy||auto)return
 if(page===24){go(1)}
 if(page<5&&d.s===9){modal('本批已完工', '<p>可查看原有履历，或清空本机演示批次后重新播放。</p>'+btn('查看履历','resume()')+act('清空并从封面播放','reset();go(1);play()'));return}
 auto=true
 if(mode&&page<13&&!(page===9&&cam)&&!(page===11&&[7,8].includes(d.s)))resume()
 else render()
 if(!running)timer=setTimeout(tick,mode?1050:3000)
}
function tick(){
 if(!auto)return
 if(page===24){halt();render();return}
 if(!mode||page===13||page===12&&d.s===9&&d.received===2){
 if(page===4&&d.s)resume();else go(page+1,false);if(running)return;timer=setTimeout(tick,page===5?1750:page>=14?6100:3700);return
 }
 if(busy){timer=setTimeout(tick,200);return}
 let a=$('article .primary')
 if(d.s===6){let i=d.checks.indexOf(0);if(i>=0)a=document.querySelectorAll('.choice')[i].children[i===2&&d.round===1?1:0];else if(!d.report)a=[...document.querySelectorAll('article button')].find(v=>v.textContent==='生成检验记录')}
 if(!a||a.disabled){halt();render();return}
 let r=a.getBoundingClientRect(),box=m.getBoundingClientRect(),scale=box.width/1440
 let x=(r.left+r.width*.55-box.left)/scale,y=(r.top+r.height*.55-box.top)/scale
 let pointer=document.createElement('div');pointer.className='cursor';pointer.innerHTML='<svg width="26" height="32"><path d="M2 2L23 18L14 19L19 28L13 31L9 21L2 27Z" fill="#162539" stroke="white" stroke-width="2"/></svg>'
 m.append(pointer);pointer.animate([mouse,[x,y],[x,y]].map(([a,b],i)=>({transform:'translate('+a+'px,'+b+'px) scale('+(i===2?.85:1)+')',offset:[0,.79,1][i]})),{duration:790,easing:'ease-in-out',fill:'forwards'});mouse=[x,y]
 timer=setTimeout(()=>{if(!auto)return;a.onclick();timer=setTimeout(tick,page===12?3600:busy?2100:page===11?2200:1150)},820)
}
m.addEventListener('click',e=>{if(busy){e.stopPropagation();return}if(auto&&stories[page]&&$(".motion-ready")){halt();if(e.target.closest('.story button,footer button:not(.player)'))return;stopStory();storyControls();e.stopPropagation();return}if(auto){halt();e.stopPropagation();$('.cursor')?.remove();$('.player').textContent='▶　播放'}},true)
onkeydown=e=>{if(e.key==='Escape')dismiss();if($('.modal')||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))return;if(stories[page]&&$('.motion-ready')){
 if(e.code==='Space'){e.preventDefault();toggleStory();return}
 if(e.key==='ArrowRight'&&beat<stories[page].steps.length-1){seekStory(beat+1);return}
 if(e.key==='ArrowLeft'&&beat>0){seekStory(beat-1);return}
}
if(e.key==='ArrowLeft')go(page-1);if(e.key==='ArrowRight')go(page+1);if(e.code==='Space'){e.preventDefault();if(auto){halt();$('.cursor')?.remove();$('.player').textContent='▶　播放'}else play()}}
onresize=fit;fit();if(location.hash==='#route')switchMap(40);else if(location.hash==='#flow')go(4);else if(location.hash==='#demo')resume();else render()
