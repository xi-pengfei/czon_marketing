// 业务内核：一张随工单 SG-01 沿五行工序流转。所有画面都从 d 派生，自动播放与手动操作走同一组函数。
const stations=['01','06','07','Q1','调度'],operators=['G-01','G-06','G-07','Q-01','调度员'],std=[2,12,3]
const handoff=['06 工位　电路板焊接','07 工位　电路板清洗','Q1　过程检验','调度　完工确认','仓储　成品入库']
// 检验项分两类：实物项影响合格、超差、废品数量；记录项只触发资料补正，不计不合格品。
const tests=[['焊点外观与极性','实物'],['序号与随工记录一致','记录'],['过站影像可辨识','记录']]
const good=()=>d.qty-d.scrap
const minutes=()=>d.labor.reduce((a,x)=>a+x.min,0)

function status(s,issue=d.issue){
 if(s===7)return issue==='ncr'?'不合格品评审':'资料补正'
 return ['计划草稿','待派工','待接收','准备','电路板焊接','电路板清洗','待检验','','待完工','已完成'][s]
}
function cell(s,i,issue=d.issue){
 if(idx(s)>i)return tag('完成','ok')
 if(idx(s)<i)return '<span class="na">—</span>'
 if(s===7)return tag(issue==='ncr'?'超差':'补正',issue==='ncr'?'red':'warn')
 return tag(s===6?'待检':s===2?'待接收':s===8?'待确认':'作业中')
}

function scanStart(){d.started=now();next(3,'01 工位扫码接单 SG-01，批次 '+d.batch+'，'+d.qty+' 件',3)}
function report(i){
 if(d.self!==1||(d.done??d.qty)!==d.qty)return
 const redo=i===1&&d.round>1&&d.redo
 if(redo==='doc')d.labor.push({step:route[1],station:'06',min:15,kind:'资料补正',round:d.round,time:now()})
 else if(redo==='ncr')d.labor.push({step:route[1],station:'06',min:(d.history.at(-1)?.defect||1)*std[1],kind:'返修',round:d.round,time:now()})
 else d.labor.push({step:route[i],station:stations[i],min:d.qty*std[i],kind:'定额',round:d.round,time:now()})
 d.done=null;d.self=1
 if(redo==='doc')return next(6,'补拍完成，影像 E-'+pad(d.photos.length)+' 追加到第 02 行，实物未返工，直接送 Q1 复验',4)
 next([4,5,6][i],[
  '准备完成 '+d.qty+' 件，自检合格，交 06 工位',
  '焊接完成 '+d.qty+' 件，影像 E-'+pad(d.photos.length)+' 归档，交 07 工位',
  '清洗完成 '+d.qty+' 件，自检合格，送 Q1 检验'][i],[3,3,4][i])
}
function upload(){if(busy)return;busy=true;render();setTimeout(()=>{d.photos.push({url:shot||'',time:now(),round:d.round});busy=false;cam=0;shot='';log('影像 E-'+pad(d.photos.length)+' 回传至 SG-01 第 02 行，'+(d.round>1?'追加保存，首次影像保留':'等待签字报工'));render()},1100)}
function snap(){cam=2;render()}
const blurred=a=>!a.url&&a.round===1
function showPic(i){let a=d.photos[i];modal('E-'+pad(i+1)+'　SG-01 第 02 行　电路板焊接','<img style="'+(blurred(a)?'filter:blur(5px)':'')+'" src="'+(a.url||pcb)+'">'+kv('拍摄','06 工位　'+a.time+'　第 '+a.round+' 次')+kv('用途',a.round>1?'补拍证据，追加保存':'首次过站影像，复验后仍保留'))}

function station(){
 let s=d.s,i=idx(s),c=cam,has=d.photos.at(-1)?.round===d.round,weld=i===1
 let qty=d.done??d.qty,ok=qty===d.qty&&d.self===1&&(!weld||has),redo=weld&&d.round>1
 let action
 if(s===2)action=act('扫码开工　SG-01','scanStart()')
 else if(weld&&!has)action=c===0?act(redo?'拍摄补正影像':'完工，拍摄过站影像','page=9;cam=1;render()'):c===1?act('拍摄并预览','snap()'):act(busy?'正在回传…':'确认回传至本工序','upload()',busy)+(busy?'<div class="track"><i></i></div>':link('重新拍摄','cam=1;shot="";render()'))
 else action=act(redo&&d.redo==='doc'?'签字确认，送 Q1 复验':['签字报工，交 06 焊接','签字报工，交 07 清洗','签字报工，送 Q1 检验'][i],'report('+i+')',!ok)
 let img=c===1||c===2
 let view=img?(stream?'<video autoplay muted playsinline></video>':'<img style="'+(!shot&&d.round===1&&c===2?'filter:blur(5px)':'')+'" src="'+(shot||pcb)+'">')+'<label>'+(c===2?'待确认　回传后归属 SG-01 第 02 行':'取景中　对准板卡序号区')+'</label>'
  :has&&weld?'<img style="'+(blurred(d.photos.at(-1))?'filter:blur(5px)':'')+'" src="'+(d.photos.at(-1).url||pcb)+'"><label>已归档　E-'+pad(d.photos.length)+'　SG-01 第 02 行</label>':docView(i)
 let conds=[['完成数量等于批量',qty===d.qty],['自检合格',d.self===1]]
 if(weld)conds.push([redo?'补正影像已追加':'过站影像已回传',has])
 const form=s===2?kv('操作者','待扫工牌')+kv('开工条件','齐套已签收，版次已锁定')
  :'<div class="entry"><label><small>完成数量</small><input type="number" min="0" max="'+d.qty+'" value="'+qty+'" onchange="d.done=Math.max(0,Math.min(d.qty,Math.floor(+this.value)||0));save();render()"></label><div><small>自检</small><div class="seg">'+[[1,'合格'],[-1,'不合格']].map(([v,t])=>btn(t,'d.self='+v+';save();render()',d.self===v?(v>0?'ok on':'red on'):'')).join('')+'</div></div></div>'
  +'<div class="conds">'+conds.map(([t,v])=>'<span class="'+(v?'met':'')+'">'+(v?'✓':'○')+'　'+t+'</span>').join('')+'</div>'
  +(qty!==d.qty?'<p class="warn">分批报工的累计与剩余规则在蓝图阶段确认，本演示按整批流转。</p>':d.self!==1?'<p class="warn">自检不合格请提交异常，由班组长确认后处理。</p>':'')
 return '<div class="monitor">'+row('<b>工位 '+stations[i]+'　'+route[i]+'　SG-01</b>','<span class="who">'+(s===2?'未登录':operators[i]+'　操作员')+'</span>'+btn('放大图纸','zoomDoc('+i+')'),'head')
  +'<div class="screen"><div class="media '+(c===2?'shutter':'')+'">'+view+'</div><div class="card"><h3>'+(img?c===2?'确认本次影像':'拍摄过站影像':s===2?'待接收':redo?'补正作业':'工序报工')+'</h3>'
  +kv('批次 / 序号',esc(d.batch)+'　001～'+end())+kv('作业文件','R-01 / '+pad(i+1)+'　B 版')+form
  +kv('下一站',redo&&d.redo==='doc'?'Q1　过程检验（复验）':handoff[i])+(i===2?link('查阅上道影像 E-'+pad(d.photos.length),'showPic(d.photos.length-1)'):'')+'<div class="controls">'+action+'</div></div></div></div>'
}

function qa(n,v){if(d.s!==6)return;d.checks[n]=v;d.defect=d.checks[0]===-1?Math.max(1,d.defect):0;save();render()}
function verdict(){
 if(d.checks.includes(0))return ['待判定','dim']
 if(d.checks[0]===-1)return ['不合格　超差 '+d.defect+' 件，转不合格品评审','red']
 if(d.checks.includes(-1))return ['暂缓放行　资料补正，不计入不合格品','warn']
 return ['合格放行 '+good()+' 件','ok']
}
function judge(){
 const ncr=d.checks[0]===-1,doc=d.checks[1]===-1||d.checks[2]===-1
 d.reason=tests.filter((t,i)=>d.checks[i]===-1).map(t=>t[0]).join('、')
 d.issue=ncr?'ncr':doc?'doc':''
 d.history.push({time:now(),round:d.round,checks:[...d.checks],attachment:d.report,defect:ncr?d.defect:0,scrap:0,issue:d.issue,reason:d.reason})
 next(d.issue?7:8,ncr?'检验不合格：'+d.reason+'，超差 '+d.defect+' 件，转不合格品评审':doc?'暂缓放行：'+d.reason+'，资料补正，不计不合格品':'检验合格放行 '+good()+' 件',5)
}
function repair(){
 d.redo=d.issue||'doc';d.round++;d.checks=[0,0,0];d.defect=0;d.report='';d.repair=true;d.issue=''
 next(4,d.redo==='ncr'?'超差品返修，退回 06 工位重新作业，原判定保留':'退回 06 工位补拍，首次影像与判定保留',3)
}
function scrapIt(){
 const n=d.defect;d.scrap+=n;d.history.at(-1).scrap=n;d.issue='';d.defect=0
 next(8,'不合格品评审：报废 '+n+' 件，合格 '+good()+' 件放行',5)
}
function quality(){
 let f=d.photos.at(-1),[v,c]=verdict(),last=d.history.at(-1),hold=d.s===7
 let checks=tests.map(([t,k],i)=>row('<span class="'+(d.checks[i]<0?'red':'')+'">'+tag(k,k==='实物'?'':'dim')+'　'+t+'</span>','<div class="choice">'+[1,-1].map(n=>btn(n===1?'合格':'不合格','qa('+i+','+n+')',d.checks[i]===n?n===1?'ok':'red':'',d.s!==6)).join('')+'</div>','row rule')).join('')
 let count=hold?[d.qty-last.defect,last.defect,0]:[good()-d.defect,d.defect,d.scrap]
 let defectInput=d.s===6&&d.checks[0]===-1?'<input class="num" type="number" min="1" max="'+good()+'" value="'+d.defect+'" onchange="d.defect=Math.max(1,Math.min(good(),Math.floor(+this.value)||1));save();render()">':'<b>'+count[1]+'</b>'
 let foot=hold&&d.issue==='ncr'?row(tag('超差 '+last.defect+' 件待评审','red'),'<div class="tools">'+btn('返修后复检','repair()')+act('判定报废 '+last.defect+' 件','d.defect='+last.defect+';scrapIt()')+'</div>')
  :hold?row(tag('资料补正','warn'),act('退回 06 工位补拍','repair()'))
  :row(tag(d.report?'已附检验记录':'待上传检验记录',d.report?'ok':'dim'),act(d.checks.includes(-1)?'提交判定':'签核放行','judge()',!d.report||d.checks.includes(0)))
 return split(card(row('<h3>第 02 行　焊接影像</h3>',link('查看原图','showPic(d.photos.length-1)'))+'<img class="pic" style="'+(blurred(f)?'filter:blur(5px)':'')+'" src="'+(f.url||pcb)+'">'+kv('影像编号','E-'+pad(d.photos.length)+(d.photos.length>1?'　共 '+d.photos.length+' 张':''))+kv('归属','SG-01　第 02 行　06 工位')+kv('拍摄时间',f.time)),
  card(row('<h3>过程检验　Q1</h3>',tag('第 '+d.round+' 次　受检 '+good()+' 件'))+checks
  +'<div class="counts"><div><small>合格</small><b>'+count[0]+'</b></div><div><small>超差品</small>'+defectInput+'</div><div><small>废品</small><b>'+count[2]+'</b></div><div class="verdict '+(hold?(d.issue==='ncr'?'red':'warn'):c)+'"><small>结论</small><b>'+(hold?(d.issue==='ncr'?'不合格品评审中':'暂缓放行，资料补正'):v)+'</b></div></div>'
  +row('<label class="file">上传检验附件<input type="file" accept="image/*" onchange="file(this,2)" '+(d.s!==6?'disabled':'')+'></label>',btn('生成检验记录','d.report="demo";save();render()','',d.s!==6),'row rule')+foot
  +caption('记录项不合格只触发资料补正；实物项不合格才计入超差品。复验追加记录，不覆盖首次判定。')),'400px 1fr')
}

function traveler(){
 const done=i=>idx(d.s)>i||d.s===9
 const photos=d.photos.map((a,i)=>'E-'+pad(i+1)+(a.round>1?'（补拍）':'（首次）')).join('、')||'—'
 const at=i=>d.labor.filter(x=>x.step===route[i]).at(-1)
 const rows=route.slice(0,3).map((t,i)=>[pad(i+1),t,stations[i],std[i]+' 分/件',done(i)?'合格':'—',done(i)?operators[i]:'—',at(i)?.time||'—',done(i)?d.qty:'—',i===1?photos:'—'])
 rows.push(['04','过程检验 1','Q1','—',d.history.length?'专检':'—',d.history.length?'Q-01':'—',d.history.at(-1)?.time||'—',d.history.length?good():'—','检验记录 '+d.history.length+' 份'])
 modal('SG-01　生产随工单',fields([['表号','QR CX15-03-A'],['随工单编号','SG-01'],['来源计划','PL-01'],['产品批次号',esc(d.batch)],['产品序号','001～'+end()],['产品数量',d.qty],['工艺规程 / 版次','R-01 / B'],['计划完工时间',d.due]])
  +tbl('工序号|工序名称|工位|工时定额|自检|操作者|时间|完成数量|附件',rows,'compact')
  +'<br>'+tbl('专检次序|受检|合格|超差品|废品|结论|检验员|时间',d.history.map(h=>[h.round,d.qty,d.qty-h.defect-(h.scrap||0),h.defect,h.scrap||0,h.issue==='doc'?'资料补正':h.issue==='ncr'?'不合格品评审':'放行','Q-01',h.time]),'compact')
  +caption('签审栏（编制、校对、批准）与检验章的电子化方式，由质量部门在蓝图阶段确认。'))
}
function archive(){
 return (d.s===9?'<div class="receipt">'+receive()+'</div>':'')+split(card(row('<h3>SG-01　批次 '+esc(d.batch)+'</h3>','<div>'+link('随工单','traveler()')+btn('导出记录','download()')+'</div>')+flow(d.s)
  +fields([['生产计划','PL-01'],['合格 / 报废',good()+' / '+d.scrap],['文件版次','R-01 B'],['当前状态',status(d.s)]])
  +'<div class="scroll">'+(d.photos.map((a,i)=>row('<img class="thumb" style="'+(blurred(a)?'filter:blur(4px)':'')+'" src="'+(a.url||pcb)+'">','<span>E-'+pad(i+1)+'　第 02 行　第 '+a.round+' 次　'+a.time+'</span>'+btn('原图','showPic('+i+')'),'row rule')).join('')||'<p>暂无过站影像</p>')
  +d.history.map((h,i)=>kv('检验 '+(i+1)+'　'+(h.issue==='doc'?'资料补正':h.issue==='ncr'?'超差 '+h.defect+' 件':'合格放行'),link('查看判定','historyRow('+i+')'))).join('')+'</div>'
  +caption('按随工单与批次归集。逐件序列号绑定在条码与采集阶段实施。')),logs())
}
function historyRow(i){let h=d.history[i];modal('第 '+(i+1)+' 次检验　'+h.time,tbl('检验项|类别|判定',tests.map(([t,k],j)=>[t,k,h.checks[j]===1?'合格':'<b class="red">不合格</b>']))+kv('超差品 / 报废',h.defect+' / '+(h.scrap||0)+' 件')+kv('处置',h.issue==='doc'?'资料补正：06 工位补拍，影像追加':h.issue==='ncr'?'不合格品评审':'放行')+(h.attachment&&h.attachment!=='demo'?'<img src="'+h.attachment+'">':''))}
function result(){modal('检验记录',tbl('检验项|判定',tests.map(([a],i)=>[a,d.checks[i]===1?'合格':d.checks[i]===-1?'不合格':'待判定'])))}

function equipment(){
 const strip=[['运行',410,'run'],['保养',30,'pm'],['故障',25,'down'],['待料',15,'wait']]
 return split(card('<h3>设备与工装台账　2F 电子装配</h3><br>'+tbl('编号|名称|工位|点检|保养到期|状态',[['SMT-01','贴片机','SMT 线','开班点检已确认','01-15',tag('运行','ok')],['T-06','测试台','06','采集连通正常','02-03',tag('运行','ok')],['J-07','装配工装','07','校验到期','12-18',tag('停用待校','red')],['CAM-06','过站相机','06','清晰度复核','—',tag('待勘察','dim')]],'compact')+caption('点检异常即报修，维修后复核放行；工装逾期自动限制领用。'))
  ,card('<h3>SMT-01　本班稼动</h3><div class="shift">'+strip.map(([k,v,c])=>'<i class="'+c+'" style="flex:'+v+'"></i>').join('')+'</div><div class="shiftKey">'+strip.map(([k,v,c])=>'<span class="'+c+'">'+k+' '+v+' 分</span>').join('')+'</div>'+kv('计划可用时间','480 分')+kv('稼动率','410 ÷ 480 = <b>85.4%</b>')+caption('停机按保养、故障、待料分类，班组长按班次复核。')),'1fr 400px')
}

// （试制）生产计划的“生产计划要求”明细：工作内容、完成时间、负责部门、负责人。
function planRows(){
 const r=[['1','备料齐套','10-08','仓储物流','仓管员'],['2','电路板焊接','10-09','生产制造','焊接班组长'],['3','清洗与过程检验','10-12','质量管理','检验员'],['4','调试、壳体安装、灌封','10-24','生产制造','装配班组长'],['5','完工入库','10-30','仓储物流','仓管员']]
 return '<div class="planReq">'+tbl('序号|工作内容|完成时间|负责部门|负责人',r,'compact')+'</div>'
}
