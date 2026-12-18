// One directed edge per handoff. The same definitions feed the slide, navigation and print frame.
const stories={
 4:{
  title:'从金蝶下单到入库对账，一笔工单如何流转？',name:'工单流转',
  summary:'缺料时先补齐。检验退回后保留原记录，复验放行才能入库，最后核对金蝶回执。',
  nodes:[[92,154,172,'金蝶云星空','MO-2601',0],[368,154,172,'计划与调度','PL-01',2],[644,154,172,'焊接工位','SG-01　06 工位',3],[920,154,172,'过程检验','质检岗 Q1',4],[1196,154,172,'成品入库','WMS',8]],
  edges:[
   [0,1,'M178 154H274','工单',230,131],
   [1,2,'M454 154H550','派工',506,131],
   [2,3,'M730 154H826','送检',782,131],
   [3,2,'M920 206V259Q920 271 908 271H656Q644 271 644 259V214','影像不清，退回补拍',782,248,'red'],
   [3,4,'M1006 154H1102','放行',1058,131],
   [4,0,'M1196 102V55Q1196 43 1184 43H104Q92 43 92 55V94','回传入库数量、工时、废品与在制',644,20,'green']
  ],
  steps:[
   [0,'接收工单','计划员发现缺料','金蝶下达 {q} 件任务，连接件只有 {less} 件。齐套检查拦住派工，仓库收到补料需求。'],
   [1,'补齐派工','补料签收，派至工位','补齐 1 件后，计划 PL-01 生成生产任务 SG-01。准备完成后，06 工位调出 B 版操作图。'],
   [2,'拍照送检','影像跟着工单走','焊接人员确认数量并上传照片 E-01。清洗完成后，检验员直接从工序记录调阅照片。'],
   [3,'异常退回','检验员退回补拍','首次影像模糊，质量岗暂缓放行。异常原因和原图留在工单中，06 工位收到补拍任务。'],
   [2,'补拍复验','保留原图，再次送检','新照片 E-02 追加到同一道工序，检验员能同时查到两次影像和首次判定。','复验'],
   [4,'放行入库','复验通过，仓库收货','调度确认完工，仓库核对 {q} 件实物。WMS 生成入库回执 RK-01，等待金蝶确认。'],
   [5,'回传对账','金蝶收到入库回执','按工单核对入库 {q} 件、废品 0 件、在制 0 件，同时汇总报工工时。重复回执只记一次。']
  ]
 },
 14:{
  title:'从来料查影响范围，从成品反查生产履历',name:'双向追溯',
  summary:'正向确认受影响的成品和库存位置，反向核对人员、设备、用料、工艺、环境与测试记录。本图按单件绑定说明，现场以采集粒度为准。',
  nodes:[[117,150,210,'来料批号','M-108',1],[468,150,210,'工序投料','SG-01　06 工位',3],[820,150,210,'成品序列号','SN-001',7],[1171,150,210,'入库回执','RK-01',5]],
  edges:[
   [0,1,'M222 121H355','投料记录',293,97],
   [1,2,'M573 121H707','装配绑定',644,97],
   [2,3,'M925 121H1058','入库去向',996,97],
   [3,2,'M1066 179H933','抽查单件',996,211,'green'],
   [2,1,'M715 179H581','回查工位',644,211,'green'],
   [1,0,'M363 179H230','定位料批',293,211,'green']
  ],
  steps:[
   [0,'查料批','正向追溯　从料批找投料记录','假设来料 M-108 需要复核。按领料、配送和实际投料记录，找出使用过这批料的工单。'],
   [1,'找成品','正向追溯　确定涉及的成品','按投料时建立的绑定关系检索成品序列号。这里选取其中一件 SN-001。'],
   [2,'查去向','正向追溯　核对库存去向','沿入库单核对在制、在库与已出库范围，生成待隔离清单。本例回执为 RK-01。'],
   [3,'抽单件','反向追溯　从仓库抽一件成品','质量人员从入库回执中选取 SN-001，核对实物条码与系统记录。'],
   [4,'查工序','反向追溯　还原当时的工序','从成品序列号回查 SG-01，调阅人员、设备、作业版次、环境记录、测试值和影像。'],
   [5,'溯源头','反向追溯　核实物料来源','追溯到原料批号 M-108。若现场只采集到批次，则按批次划定范围，不推断单件关系。']
  ]
 },
 16:{
  title:'工单、图纸、物料和测试数据怎样进出 MES？',name:'系统集成',
  summary:'四类接口分别核对字段、事件号和回执。超时先查单，再补发。交付接口清单、字段说明和联调记录。',
  nodes:[[134,79,242,'金蝶云星空','ERP',0],[134,234,242,'工艺文件','PLM',1],[644,156,256,'制造执行系统','MES　SG-01',3],[1154,79,242,'仓储物流','WMS',8],[1154,234,242,'测试与检测仪器','OPC UA / 串口 / 文件',9]],
  edges:[
   [0,2,'M255 58H558Q570 58 570 70V96','生产工单、物料、BOM',393,34],
   [1,2,'M255 234H440Q452 234 452 222V190Q452 178 464 178H508','工艺路线、图纸、指导书',348,211],
   [2,3,'M706 104V70Q706 58 718 58H1025','领料与配送申请',864,34],
   [3,2,'M1033 102H840Q828 102 828 114V125Q828 137 816 137H780','配送、出入库回执',937,132,'green'],
   [4,2,'M1033 234H849Q837 234 837 222V189Q837 177 825 177H780','序列号、测值、时间',937,211],
   [2,0,'M516 137H462Q450 137 450 125V114Q450 102 438 102H263','报工与入库回传',350,132,'green']
  ],
  steps:[
   [0,'接收工单','金蝶下达生产任务','以工单行号关联物料、BOM 版本和计划数量。重复接收时先核对来源，避免重复建单。'],
   [1,'同步工艺','PLM 发送受控文件','按型号、工序和生效版次取得图纸、工艺路线与作业指导书。历史任务保留原版次。'],
   [2,'申请领料','MES 发起配送申请','按 BOM 展开需求，扣减线边可用库存，将缺口及需求工位发送给 WMS。'],
   [3,'签收配送','WMS 返回实发批次和数量','按单核对领料与签收。本接口也处理退料、分批入库和成品出库回执。'],
   [4,'采集测试','设备上传原始检测值','按设备条件选择 OPC UA、串口或文件采集。序列号无法匹配时，先转入待核清单。'],
   [5,'回写金蝶','MES 汇总实际执行结果','汇总工时、入库、废品和在制，按约定周期回传。超时先查回执，再决定是否补发。']
  ]
 }
}
for(const n in stories)titles[n-1]=stories[n].title
const palettes={main:'#5728bd',green:'#00786d',red:'#bd3642',quiet:'#adb2c3'}
// A separate route example from the process sheet. It is not the shortened SG-01 demo.
const routeSteps=[
 ['准备','生产接收任务，核对适用的工艺规程、版次与批次。'],
 ['回流焊','工位调出本工序作业文件，记录人员、时间和完成数量。'],
 ['入厂检验','检验岗位核对来料记录与本批数量，填写检验结果。'],
 ['阻抗测试','按序列号关联测试结果，保留仪器编号、时间与原始记录。'],
 ['软件灌装','核对适用版本，将实际版本和操作记录关联到产品。'],
 ['测试','保存本次测试的原始结果，异常件保留复测历史。'],
 ['三防','作业完成后记录自检与签名，交给检验岗位。'],
 ['检验 1','逐项记录检验结论。首个过程检验放行后，下一站是点胶加固。'],
 ['点胶加固','工位屏调出当前工序的操作图，按要求留存作业记录。'],
 ['检验 2','核对点胶加固结果，单独记录本次判定，不覆盖检验 1。'],
 ['装配','登记装配人员和完成数量，绑定实际投入的批次与成品。'],
 ['检验 3','装配完成后复核本工序要求，记录合格、超差和废品数量。'],
 ['环境应力筛选','按产品关联筛选记录、设备编号与结果，转交质量岗位。'],
 ['质量一致性检验','汇总前序检验与筛选记录，质量人员确认是否放行。'],
 ['产品标识','核对实物标识与系统序列号，保留对应关系。'],
 ['包装','核对包装清单和产品数量，准备交仓。'],
 ['入库','仓储确认收货数量，登记入库回执，完成本条工艺路线。']
]
const normalStory=stories[4]
const fullRoute={title:'同一张任务单，怎样走完 17 道工序？',name:'17 道工序',summary:'另一份工艺文件的路线，三个过程检验点分别判定并保留结果，质量一致性检验通过后方可标识、包装和入库。',steps:[],edges:[],nodes:[]}
routeSteps.forEach(([name,note],i)=>{
 const row=i<7?0:i<13?1:2
 const col=row===0?i:row===1?13-i:i-12
 const x=92+184*col,y=47+102*row
 fullRoute.nodes.push([x,y,148,name])
 const [a,b]=fullRoute.nodes[i-1]||[0,y]
 const path=!i?'M0 47H10':a===x?'M'+x+' '+(b+31)+'V'+(y-39):a<x?'M'+(a+74)+' '+y+'H'+(x-82):'M'+(a-74)+' '+y+'H'+(x+82)
 fullRoute.edges.push([i-1,i,path,'',0,0,/检验|入库/.test(name)?'green':'main'])
 fullRoute.steps.push([i,name,name,note])
})
function switchMap(n){
 motionOptIn=true
 stories[4]=n===40?fullRoute:normalStory
 go(n===40?4:n)
}
function processStop([x,y,w,label],j){
 const check=label.includes('检验')
 return '<g data-stop="'+j+'" transform="translate('+x+' '+y+')"><rect class="stopBox" x="-74" y="-31" width="148" height="62" rx="5"/><text y="-9" font-size="14" fill="currentColor">'+pad(j+1)+(check?'　质量岗':'')+'</text><text fill="currentColor" font-size="18.5" y="17" font-weight="600">'+label+'</text></g>'
}
const mapIcons={8:'M2 21V8L12 3L22 8V21H2ZM6 21V11H18V21M6 15H18M6 18H18',9:'M3 5H21V18H3ZM8 21H16M6 12H9L11 8L14 15L16 12H19'}

const storyDelay=3500
let beat=0, storyTimer, running=false, previousStation=-1
function drawStory(){
 const story=stories[page],full=story===fullRoute,id='mes'+page
 const path=(a,i)=>{
  const [from,to,line,label,x,y,hue='main']=a
  const col=palettes[hue],width=label?label.length*16+12:0
  return '<g data-line="'+i+'" style="--ink:'+col+'"><path class="baseEdge" d="'+line+'" marker-end="url(#'+id+'-'+hue+')"/><rect x="'+(x-width/2)+'" y="'+(y-13)+'" width="'+width+'" height="25" fill="white"/><text class="edgeWord" x="'+x+'" y="'+(y+6)+'">'+label+'</text><path class="drawEdge" aria-hidden="true" d="'+line+'" pathLength="1"/><g class="parcel" aria-hidden="true" style="offset-path:path(\''+line+'\')"><circle r="13" fill="#ffcc68" stroke="#392751" stroke-width="1.8"/><path d="M-5 -7H2L5 -4V7H-5Z M-2 -1H2M-2 3H2" fill="none" stroke="#392751" stroke-width="1.7"/></g></g>'
 }
 const box=([x,y,w,label,sub,i],j)=>'<g data-stop="'+j+'" transform="translate('+x+' '+y+')"><rect class="stopBox" x="'+(-w/2)+'" y="-52" width="'+w+'" height="104" rx="6"/><g transform="translate(-11 -42) scale(1.22)" stroke="currentColor" stroke-width="1.7" fill="none"><path d="'+(mapIcons[i]||icons[i])+'"/></g><text class="stopName" y="10">'+label+'</text><text class="stopSub" y="36">'+sub+'</text></g>'
 const arrows=Object.entries(palettes).map(([name,color])=>'<marker id="'+id+'-'+name+'" markerWidth="8" markerHeight="10" orient="auto" refX="7" refY="5" markerUnits="userSpaceOnUse"><path d="M0 0L8 5L0 10Z" fill="'+color+'"/></marker>').join('')
 const overview='<svg viewBox="0 0 1288 297" role="img" aria-labelledby="'+id+'-title '+id+'-desc"><title id="'+id+'-title">'+story.title+'</title><desc id="'+id+'-desc">'+story.summary+'</desc><defs>'+arrows+'</defs>'+story.edges.map(path).join('')+story.nodes.map(full?processStop:box).join('')+'</svg>'
 const script=story.steps.map(([e,t,title,desc],i)=>'<div class="storyText" data-beat="'+i+'"><b>'+title+'</b><span>'+desc.replaceAll('{q}',d.qty).replaceAll('{less}',d.qty-1)+'</span></div>').join('')
 const stops=story.steps.map((a,i)=>btn(full?pad(i+1):'<span>'+pad(i+1)+'</span> '+a[1],'seekStory('+i+')','chapter')).join('')
 return '<div class="story '+(full?'route17':'')+'" data-motion-root data-motion-mode="step" data-frame="static"><div class="storyTabs">'+[normalStory,fullRoute,stories[14],stories[16]].map((a,i)=>btn(a.name,'switchMap('+[4,40,14,16][i]+')',story===a?'here':'')).join('')+'<small>'+(full?'另一份工艺文件　按三行顺序演示':'批次　'+esc(d.batch)+'　　 '+d.qty+' 件　离线演示')+'</small></div>'+overview+'<div class="storySummary">'+story.summary+'</div><div class="storyPanel"><div class="storyCount"></div><div class="storyCopy" aria-live="polite">'+script+'</div><div class="storyButtons">'+btn('上一步','seekStory(beat-1)')+btn('暂停','toggleStory()','storyToggle')+btn('下一步','seekStory(beat+1)')+btn('重播','startStory()')+'</div></div><div class="chapters">'+stops+'</div></div>'
}
function stopStory(){
 clearTimeout(storyTimer);running=false
}
function storyControls(){
 const count=stories[page].steps.length
 const root=$('.story')
 root.classList.toggle('paused',!running)
 $('.storyToggle').textContent=running?'Ⅱ 暂停':beat===count-1?'▶ 重播':'▶ 继续'
 $('.storyButtons button:first-child').disabled=beat===0
 $('.storyButtons button:nth-child(3)').disabled=beat===count-1
 $('.player').textContent=auto?'Ⅱ 暂停全稿':'▶ 连播全稿'
}
function paintStep(){
 const s=stories[page],step=s.steps[beat],edge=s.edges[step[0]],root=$('.story')
 root.dataset.frame=beat===s.steps.length-1?'end':beat+1
 root.style.setProperty('--ink',palettes[edge[6]||'main'])
 root.querySelectorAll('[data-line]').forEach((el,i)=>{
  let active=i===step[0],done=s.steps.slice(0,beat).some(a=>a[0]===i)
  el.setAttribute('class',active?'onLine':done?'ran':'')
  el.querySelector('.edgeWord').textContent=active&&step[4]||s.edges[i][3]
 })
 root.querySelectorAll('[data-stop]').forEach((el,i)=>el.setAttribute('class',i===edge[1]?'recipient':i===edge[0]?'sender':s===fullRoute&&i<beat?'through':''))
 root.querySelectorAll('[data-beat]').forEach((el,i)=>el.classList.toggle('current',i===beat))
 root.querySelectorAll('.chapter').forEach((el,i)=>{el.classList.toggle('passed',i<beat);el.setAttribute('aria-current',i===beat?'step':'false')})
 $('.storyCount').innerHTML=pad(beat+1)+'<small> / '+pad(s.steps.length)+'</small>'
 storyControls()
}
function armStory(){
 clearTimeout(storyTimer)
 if(!running)return
 storyTimer=setTimeout(()=>{
  if(!stories[page]||!running)return
  if(beat+1<stories[page].steps.length){$('.story').classList.remove('settled');beat++;paintStep();armStory()}
  else if(auto&&stories[page]===normalStory){stories[4]=fullRoute;render()}
  else{stopStory();storyControls();if(auto)tick()}
 },stories[page]===fullRoute?(/检验/.test(routeSteps[beat][0])?2800:2050):storyDelay)
}
function startStory(whole=false){
 if(!whole)halt()
 stopStory();beat=0;running=true
 $('.story').classList.remove('settled');$('.story').classList.add('motion-ready')
 paintStep();armStory()
}
function seekStory(i){
 halt();stopStory();beat=Math.min(stories[page].steps.length-1,Math.max(0,i))
 paintStep()
 // A manual step completes its own transfer and waits for the speaker.
 $('.story').classList.add('settled')
}
function toggleStory(){
 halt()
 if(!running&&beat===stories[page].steps.length-1)return startStory()
 if(running){stopStory();storyControls()}
 else{running=true;storyControls();armStory()}
}
function liveStation(){
 return [0,d.approved?2:1,3,3,4,5,6,6,7,d.received===2?9:8][d.s]
}
function progressBar(headline=''){
 const now=liveStation(),past=previousStation<0?now:previousStation
 const labels=['计划','工艺','派工','准备','焊接','清洗','检验','完工','入库','对账']
 const sign=d.s===7?status(7):d.s===4&&d.round>1?(d.redo==='ncr'?'返修作业':'资料补正，补拍'):d.s===4&&cam?'影像留证':d.s===9?['等待入库','已入库，待对账','金蝶对账完成'][d.received||0]:status(d.s)
 const change=now<past&&d.round>1
 previousStation=now
 return '<div class="orderRail '+(d.s===7||change?'back':'')+'"><div class="orderHead"><div class="orderStatus"><b>'+pad(page)+'</b><b>'+(d.s?'SG-01':'PL-01')+'</b><span>'+sign+'</span></div><h2>'+headline+'</h2></div><div class="orderPath" style="--pos:'+now+';--prev:'+past+'">'+labels.map((name,i)=>'<span class="'+(now===i?'now':now>i?'done':'')+'">'+name+'</span>').join('')+'<i></i></div>'+btn('查看流转图　↗','go(4)')+'</div>'
}
