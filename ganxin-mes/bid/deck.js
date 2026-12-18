// 讲标页：版式外壳、封面与图表页。业务仿真页（5–13）见 core.js、work.js。
const figs={
 2:'招标公告总体目标的拆解，及评分维度与本方案的对应',
 3:'MES 总体架构：使用部门、岗位终端、八个功能域、平台能力与外部系统',
 4:'一张工单的七次交接，含缺料拦截与检验退回两条异常回路',
 14:'双向追溯：正向确定影响范围，反向还原人、机、料、法、环、测',
 15:'SG-01 工时瀑布，由第 8–10 页的报工事件实时汇总',
 16:'四类接口的数据方向、事件号与回执',
 17:'六库建设与切换窗口',
 18:'实施进度、里程碑与阶段交付物，自合同签订日起算',
 19:'项目组织与阶段责任矩阵',
 20:'分层培训日历与上岗授权关口',
 21:'服务时效与质保周期',
 22:'验收指标的计算口径与取证方式',
 23:'全包范围与现场配套的责任边界',
 24:'联合验收四个场景，覆盖招标总体目标的五段业务'
}
const figNo=n=>Object.keys(figs).map(Number).indexOf(n)+1
function chrome(h){
 const cap=page===4&&stories[4]===fullRoute?'另一份工艺文件：17 道工序按工艺文件三行顺序流转，三次过程检验分别判定':figs[page]||''
 return '<div class="dh"><div><h2>'+h+'</h2><div class="fig"><b>图表 '+figNo(page)+'</b>'+cap+'</div></div><div class="lock"><img src="'+L+'"><small>AI Native 先行一步</small></div></div>'
}
const R=(i,html,cls='',tag='div')=>'<'+tag+' class="rv '+cls+'" style="--i:'+i+'">'+html+'</'+tag+'>'
const N=(v,suffix='')=>'<b class="num" data-n="'+v+'">'+v+'</b>'+suffix
function enterDeck(){
 const still=matchMedia('(prefers-reduced-motion: reduce)').matches
 document.querySelectorAll('.num[data-n]').forEach(el=>{
  const v=+el.dataset.n,i=+(getComputedStyle(el.closest('.rv')||el).getPropertyValue('--i')||0)
  if(still||!v)return
  const t0=performance.now()+i*220+150,dur=900
  el.textContent=0
  const step=t=>{if(!el.isConnected)return;const k=Math.min(1,Math.max(0,(t-t0)/dur));el.textContent=Math.round(v*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(step)}
  requestAnimationFrame(step)
 })
}

const deckPages={1:cover,2:need,3:architecture,15:costPage,17:dataInit,18:schedulePage,19:teamPage,20:trainingPage,21:servicePage,22:acceptPage,23:scopePage,24:closePage}
function slide(){
 if(stories[page])return drawStory()
 return deckPages[page]?deckPages[page]():''
}

function cover(){
 const names=['计划','工艺','派工','准备','焊接','清洗','检验','完工','入库','对账'],s=150
 const pos=[[0,0],[1,0],[2,0],[3,0],[3,1],[2,1],[1,1],[1,2],[2,2],[3,2]].map(([x,y])=>[60+x*s,70+y*s])
 const path='M'+pos.map(p=>p.join(' ')).join('L'),dur=13
 const nodes=pos.map(([x,y],i)=>{const k=(i/9*.86).toFixed(3)
  return '<g transform="translate('+x+' '+y+')"><rect x="-44" y="-21" width="88" height="42" rx="4" fill="#3c2199" stroke="#ffffff70"><animate attributeName="fill" values="#3c2199;#3c2199;#ffd083;#5a40b5;#3c2199" keyTimes="0;'+k+';'+(+k+.02).toFixed(3)+';.97;1" dur="'+dur+'s" repeatCount="indefinite"/></rect><text y="7" text-anchor="middle" font-size="19" fill="#fff">'+names[i]+'</text><text y="-28" x="-44" font-size="12" fill="#ffffffaa" font-family="Arial">'+pad(i+1)+'</text></g>'}).join('')
 const svg='<svg viewBox="0 0 620 520" class="line"><path d="'+path+'" fill="none" stroke="#ffffff55" stroke-width="1.5"/><path d="M'+pos[6][0]+' '+(pos[6][1]-21)+'C'+pos[6][0]+' '+(pos[6][1]-70)+' '+pos[4][0]+' '+(pos[4][1]-70)+' '+pos[4][0]+' '+(pos[4][1]-22)+'" fill="none" stroke="#ffb3c0" stroke-dasharray="4 5" stroke-width="1.4"/><text x="'+(pos[5][0])+'" y="'+(pos[5][1]-58)+'" text-anchor="middle" font-size="13" fill="#ffc7d0">退回补拍</text><path d="M'+pos[9][0]+' '+(pos[9][1]+21)+'V'+(pos[9][1]+60)+'H'+(pos[0][0]-80)+'V'+pos[0][1]+'H'+(pos[0][0]-44)+'" fill="none" stroke="#8fe3dd" stroke-width="1.4" stroke-dasharray="4 5"/><text x="'+(pos[7][0]-40)+'" y="'+(pos[9][1]+52)+'" text-anchor="middle" font-size="13" fill="#a8ece6">回传金蝶：入库数量、工时、废品与在制</text>'+nodes+'<circle r="9" fill="#ffd083" stroke="#2a1366" stroke-width="2"><animateMotion dur="'+dur+'s" repeatCount="indefinite" path="'+path+'" keyPoints="0;1;1" keyTimes="0;.86;1" calcMode="linear"/></circle></svg>'
 return '<div class="hero">'+svg+'<div class="outcomes">'+['进度可查','质量可追','成本可算'].map(t=>'<span>'+t+'</span>').join('')+'</div></div><div class="intro"><div class="kicker">西安甘鑫科技股份有限公司　MES 系统实施服务商投标</div><h1>MES 制造执行系统<br><b>项目实施方案</b></h1><p>一张工单贯穿计划、生产、质量、仓储与财务</p><div class="tools">'+btn('▶　工单流转动画','switchMap(4)','storyJump')+btn('▶　17 道工序动画','switchMap(40)','storyJump')+btn('播放完整方案　▶','play()')+btn('手动翻页　→','go(2)')+'</div><div class="by">知远驭盛　2026 年 12 月</div></div>'
}

function need(){
 const chain=[['计划下达','生产计划部','接收金蝶工单，齐套检查后下达'],['工序派工','生产制造部','按工艺路线派到工位，锁定图纸版次'],['扫码报工','装配、SMT、调试、测试班组','扫码开工与完工，登记数量与工时'],['质量检验','质量管理部','首件、巡检、过程检验与不合格品处置'],['完工入库','仓储物流部门','WMS 入库，向金蝶回传工时与数量']]
 const outs=[['进度可查','每张工单在哪道工序、卡在哪里、责任人是谁','扫码事件、工序状态、楼层看板','第 5–11 页'],['质量可追','任一序列号或来料批号，双向查到人、机、料、法、环、测','检验记录、过站影像、投料绑定','第 10、14 页'],['成本可算','工时按工单、工序、人员归集，回传金蝶核算','报工工时、异常工时、入库回执','第 12、15 页']]
 const score=[['项目实施方案',40,'a','第 3–22 页'],['价格报价',30,'b','第 23 页及商务报价文件'],['项目团队',20,'c','第 19 页及人员履历、证书'],['资质',10,'d','资质证明文件']]
 let cells='',k=0
 score.forEach(([,n,c])=>{for(let j=0;j<n;j++,k++)cells+='<i class="'+c+'" style="animation-delay:'+(.3+k*.012).toFixed(3)+'s"></i>'})
 return '<div class="need"><div><div class="chev5">'+chain.map(([a,b,c],i)=>R(i,'<em>'+pad(i+1)+'</em><b>'+a+'</b><small>'+b+'</small><p>'+c+'</p>','chev')).join('')+'</div>'
  +'<div class="outs">'+outs.map(([a,b,c,p],i)=>R(i+5,'<b>'+a+'</b><p>'+b+'</p><small>记录依据</small><span>'+c+'</span><em>演示　'+p+'</em>','out')).join('')+'</div>'
  +R(8,'建设目标：生产制造环节达到数字化转型三级水平。项目启动时逐项对照评价要求，形成现状、差距、责任人与佐证清单。','goal')+'</div>'
  +R(3,'<h4>评分维度与本方案对应</h4><div class="waffle">'+cells+'</div>'+score.map(([a,n,c,p])=>'<div class="leg"><i class="'+c+'"></i><b>'+a+'</b><strong>'+n+'</strong><small>'+p+'</small></div>').join(''),'score','aside')+'</div>'
}

function architecture(){
 const rows=[
  ['使用部门',['生产制造部','生产计划部门','工艺工程部门','质量管理部','仓储物流部门','设备管理部门','财务部门','信息化运维中心'],'dept'],
  ['岗位终端',['工位机与扫码枪','平板终端','计划、工艺与质量工作台','楼层大屏与管理看板'],'term'],
  ['业务功能',[['基础数据','物料、BOM、路线、工序、工装、设备'],['计划与工单','工单接收、齐套检查、派工排产'],['车间执行','扫码开完工、报工、在制与流转卡'],['质量管理','首件、巡检、过程检验、不合格品、SPC'],['追溯管理','批次与序列号，正反向追溯'],['设备与工装','点检、保养、维修、稼动率'],['线边库与配送','领料、配送签收、线边库存'],['看板与报表','楼层看板、统计分析报表']],'mod'],
  ['平台能力',['组织、权限与审计','版本与审批','条码规则与采集服务','接口管理、重试与对账'],'plat'],
  ['外部系统',['金蝶云星空 ERP','PLM','WMS','测试设备与检测仪器'],'ext']]
 const order=[1,2,3,4,6,7]
 return '<div class="arch">'+rows.map(([t,a,c],r)=>R(4-r,'<b>'+t+'</b><div class="cells '+c+'">'+a.map((v,i)=>Array.isArray(v)?'<span class="'+(order.includes(i)?'path':'')+'" style="--o:'+order.indexOf(i)+'"><strong>'+v[0]+'</strong><small>'+v[1]+'</small></span>':'<span>'+v+'</span>').join('')+'</div>','layer2')).join('')
  +R(5,'<span class="dot"></span>一张工单依次经过计划与工单、车间执行、质量管理、追溯管理、线边库与配送、看板与报表。计划决定做什么，工艺决定按哪一版做；入库回执与工时同步给仓储和财务。','archNote')+'</div>'
}

function laborRows(){
 if(d.labor.length)return d.labor.map(x=>[x.time,x.step,x.station,x.kind,x.min])
 return route.slice(0,3).map((r,i)=>['按定额预估',r,stations[i],'定额',d.qty*std[i]])
}
function costPage(){
 const rows=laborRows(),live=d.labor.length>0,total=rows.reduce((a,r)=>a+r[4],0),abn=rows.filter(r=>r[3]!=='定额').reduce((a,r)=>a+r[4],0)
 const W=700,H=330,max=Math.max(total,1),sc=(H-70)/max,bw=Math.min(96,(W-60)/(rows.length+1)-22)
 let acc=0,bars=rows.map((r,i)=>{const x=40+i*(bw+22),y=H-30-(acc+r[4])*sc,h=r[4]*sc;acc+=r[4]
  return '<g class="rv" style="--i:'+(i+1)+'"><rect x="'+x+'" y="'+y+'" width="'+bw+'" height="'+Math.max(h,2)+'" class="'+(r[3]==='定额'?'std':'abn')+'"/><text x="'+(x+bw/2)+'" y="'+(y-8)+'" class="v">'+r[4]+'</text><text x="'+(x+bw/2)+'" y="'+(H-8)+'" class="k">'+r[1].replace('电路板','')+(r[3]!=='定额'?'　'+r[3]:'')+'</text>'+(i<rows.length?'<path d="M'+(x+bw)+' '+y+'H'+(x+bw+22)+'" class="link"/>':'')+'</g>'}).join('')
 const tx=40+rows.length*(bw+22)
 bars+='<g class="rv" style="--i:'+(rows.length+1)+'"><rect x="'+tx+'" y="'+(H-30-total*sc)+'" width="'+bw+'" height="'+total*sc+'" class="tot"/><text x="'+(tx+bw/2)+'" y="'+(H-38-total*sc)+'" class="v">'+total+'</text><text x="'+(tx+bw/2)+'" y="'+(H-8)+'" class="k">合计</text></g>'
 return '<div class="cost"><div class="kpis">'+[['批次 '+esc(d.batch),d.qty,' 件'],['定额工时',total-abn,' 分钟'],['异常工时',abn,' 分钟'],['人工成本测算',total,' 元']].map(([k,v,u],i)=>R(i,'<small>'+k+'</small>'+N(v,'<span>'+u+'</span>'),'kpi')).join('')+'</div>'
  +'<div class="costBody"><svg viewBox="0 0 '+W+' '+H+'" class="fall"><path d="M30 '+(H-30)+'H'+(W-10)+'" class="axis"/>'+bars+'</svg>'
  +R(2,'<h4>'+(live?'报工事件　来自本次演示':'尚未报工　按定额预估')+'</h4>'+tbl('时间|工序|工位|类型|分钟',rows,'compact')+'<p class="rule2">定额工时 = 完成数量 × 单件定额；补拍复验单独归集为资料补正，不重复计算原工序。</p>','events')+'</div>'
  +R(6,'测算口径：单件定额准备 2、焊接 12、清洗 3 分钟，费率 60 元/小时，均为测算假设，以工艺与财务核定为准。工时按工单回传金蝶，产品成本由金蝶核算。','goal')+'</div>'
}

function dataInit(){
 const libs=[['物料库','计划、仓储','编码、单位、替代料统一'],['BOM 库','工艺、计划','与金蝶 BOM 版本一致'],['工艺路线库','工艺','工序顺序、扫码点、检验点'],['工序与工时定额库','工艺、生产','单件定额按工序核定'],['设备台账','设备','编号、点检周期、采集方式'],['检验标准库','质量','检验项、判定规则、抽样方案']]
 const cut=[['T-15','冻结编码','临时编码停止新增'],['T-10','盘点在制','按工单、批次、工位逐项盘点'],['T-5','导入演练','测试环境全量导入，核对差异'],['T-1','期初签认','生产、仓储、财务签认差异清单'],['T0','新单切换','新工单进入 MES，在制按盘点续接']]
 return '<div class="init"><div class="libs">'+libs.map(([a,b,c],i)=>R(i,'<em>'+pad(i+1)+'</em><b>'+a+'</b><small>'+b+'</small><p>'+c+'</p>','lib')).join('')+'</div>'
  +'<div class="cut"><h4>'+R(6,'切换窗口','','span')+'</h4><div class="cutline">'+cut.map(([t,a,b],i)=>R(7+i,'<i></i><em>'+t+'</em><b>'+a+'</b><p>'+b+'</p>','cstep')).join('')+'</div>'
  +R(12,'<b>关口</b>差异未签认不切换。切换失败可回退纸质随工单，差异清单保留至关闭。','gate')+'</div></div>'
}

function schedulePage(){
 // 以半月为刻度，共 12 格。
 const ph=[['需求调研与蓝图设计','项目经理',0,2,'调研报告、蓝图方案、验收口径'],['系统部署与数据初始化','实施顾问',2,6,'部署记录、六库数据、期初账'],['条码与数据采集实施','现场工程师',4,7,'条码规则、点位表、采集测试记录'],['ERP/PLM/WMS 接口联调','接口负责人',3,8,'接口清单、字段说明、联调记录'],['试运行','业务负责人',8,10,'指标统计、整改复测记录'],['上线验收与驻场','项目经理',10,12,'上线报告、驻场日报、验收报告']]
 const ms=[[2,'M1 蓝图签认'],[6,'M2 六库签认'],[8,'M3 具备试运行条件'],[10,'M4 指标达标'],[12,'M5 上线验收']]
 return '<div class="gantt2"><div class="ghead"><span>阶段</span><span>牵头</span><div class="months">'+[1,2,3,4,5,6].map(n=>'<span>第 '+n+' 月</span>').join('')+'</div><span>阶段交付物</span></div>'
  +ph.map(([a,b,s,e,o],i)=>'<div class="grow2"><b>'+pad(i+1)+'　'+a+'</b><span>'+b+'</span><div class="months track2"><i class="bar '+(i>3?'late':'')+'" style="left:'+s/12*100+'%;width:'+(e-s)/12*100+'%;animation-delay:'+(.2+i*.22)+'s"></i>'+(i===5?'<i class="stay" style="left:'+10/12*100+'%;width:'+2/12*100+'%"></i>':'')+'</div><small>'+o+'</small></div>').join('')
  +'<div class="grow2 msrow"><b>里程碑</b><span></span><div class="months track2">'+ms.map(([x,t],i)=>'<span class="ms rv'+(i%2?' low':'')+'" style="left:'+x/12*100+'%;--i:'+(7+i)+'"><i></i><em>'+t+'</em></span>').join('')+'<i class="today"></i></div><small></small></div></div>'
  +'<div class="ctl">'+[['进度管控','周例会与周报，双周关键路径复盘；每阶段评审签认后进入下一阶段。'],['接口延期','样例报文先行做契约测试，增派接口资源；实联系统通过后才进入试运行。'],['数据延期','按物料、BOM、路线分批导入，先保试点产品线。'],['试运行不达标','整改后复测，不压缩试运行期；驻场不足一个月顺延至满。']].map(([a,b],i)=>R(10+i,'<b>'+a+'</b><p>'+b+'</p>','c4')).join('')+'</div>'
}

function teamPage(){
 const us=[['项目经理','1','统筹进度、范围、驻场与风险升级'],['MES 实施顾问','2','生产物流、工艺质量与初始化'],['接口开发','2','业务接口与现场采集，交叉复核'],['技术支持','1','驻场排障、运维移交'],['培训讲师','1','课程、考核与知识移交']]
 const them=[['项目负责人','主持阶段评审，裁决重大变更'],['关键用户','计划、工艺、生产、质量、仓储、设备、财务各 1 人'],['信息化运维','接口、权限与服务器环境']]
 const phases=['蓝图','部署','条码','接口','试运行','验收']
 const raci=[[2,1,1,1,1,2],[2,2,2,1,2,1],[0,1,2,2,1,0],[0,1,1,1,2,2],[1,0,0,0,2,1]]
 return '<div class="team"><div class="org">'+R(0,'<h4>知远驭盛项目组　拟配置 7 人</h4>'+us.map(([a,n,b])=>'<div class="pr"><b>'+a+'</b><strong>'+n+'</strong><small>'+b+'</small></div>').join(''),'side')
  +R(1,'<span>周例会</span><span>阶段签认</span><span>问题升级</span>','bridge')
  +R(2,'<h4>甘鑫协同</h4>'+them.map(([a,b])=>'<div class="pr"><b>'+a+'</b><small>'+b+'</small></div>').join(''),'side them')+'</div>'
  +R(3,'<h4>阶段责任矩阵</h4><table class="raci"><thead><tr><th></th>'+phases.map(p=>'<th>'+p+'</th>').join('')+'</tr></thead><tbody>'+us.map(([a],r)=>'<tr><td>'+a+'</td>'+raci[r].map((v,c)=>'<td><i class="h'+v+'" style="animation-delay:'+(.8+(r*6+c)*.03).toFixed(2)+'s"></i></td>').join('')+'</tr>').join('')+'</tbody></table><div class="hk"><span><i class="h2"></i>主责</span><span><i class="h1"></i>参与</span></div><p class="rule2">核心岗位设 A/B 角；人员变动提前两周并行交接，经甘鑫确认后生效。</p>','matrix')+'</div>'
}

function trainingPage(){
 const who=[['系统管理员','管理层',[0,2,2,1,1]],['关键用户','管理层',[1,2,2,1,0]],['班组长','管理层',[0,0,2,2,1]],['一线操作人员','操作层',[0,0,1,2,2]]]
 const what=['权限、备份恢复、接口重试','计划、工艺、质量、仓储、设备、财务分岗','排产、在制、异常处置、看板','开工、报工、报检、异常上报']
 return '<div class="train">'+R(0,'<div class="cal"><div class="ch"><span>对象</span>'+[2,3,4,5,6].map(n=>'<span>第 '+n+' 月</span>').join('')+'<span>内容</span></div>'+who.map(([a,l,v],r)=>'<div class="cr"><b>'+a+'<small>'+l+'</small></b>'+v.map((x,c)=>'<span><i class="t'+x+'" style="animation-delay:'+(.4+(r*5+c)*.05).toFixed(2)+'s"></i></span>').join('')+'<small>'+what[r]+'</small></div>').join('')+'<div class="hk"><span><i class="t2"></i>集中培训与实操</span><span><i class="t1"></i>复训与跟班</span></div></div>','calw')
  +'<div class="gatecol">'+R(2,'<h4>上岗授权</h4>'+['课堂讲解','上机实操','考核：实操 90 分以上，关键步骤全部正确','授权上岗'].map((t,i)=>'<div class="gs"><em>'+pad(i+1)+'</em>'+t+'</div>').join('')+'<div class="loop">未通过：复训后复测</div>','gate2')
  +R(4,'<div class="donut"><svg viewBox="0 0 120 120"><circle r="50" cx="60" cy="60" class="bg"/><circle r="50" cx="60" cy="60" class="fg" pathLength="100"/></svg><div>'+N(60,'%')+'<small>一线操作人员占注册用户比例下限</small></div></div>','dn')
  +R(5,'留存签到表、成绩台账、岗位操作手册与操作视频。','goal')+'</div></div>'
}

function servicePage(){
 return '<div class="svc">'+R(0,'<h4>服务周期</h4><div class="life"><span class="a" style="flex:1">上线<small>驻场不少于 1 个月</small></span><span class="b" style="flex:.5">验收合格</span><span class="c" style="flex:4">质保 12 个月<small>远程与现场服务，月度巡检，季度恢复演练</small></span></div>','lifeW')
  +R(1,'<h4>一般问题时效</h4><div class="ruler"><div class="ticks">'+[0,2,4,8,12,16,20,24].map(h=>'<span style="left:'+h/24*100+'%">'+h+' h</span>').join('')+'</div><i class="fill"></i><em class="m1" style="left:'+2/24*100+'%"><b>2 小时内响应</b>服务专员受理，确认影响岗位与工单</em><em class="m2" style="left:100%"><b>24 小时内解决</b>技术负责人修复，业务用户验证关闭</em></div>','rulerW')
  +'<div class="chan">'+[['驻场顾问','上线后跟班，日清未结问题，周会复核'],['服务专员','统一受理，记录受理、响应与关闭时间'],['远程支持','日志与接口积压诊断，补发与对账'],['停线或数据异常','立即升级项目经理，隔离影响，批准后启用应急记录']].map(([a,b],i)=>R(3+i,'<b>'+a+'</b><p>'+b+'</p>','c4'+(i===3?' hot':''))).join('')+'</div></div>'
}

function acceptPage(){
 const k=[['工单闭环率','报工完整、质检放行、入库与金蝶对账一致的到期工单','应结工单','ERP 工单、MES 记录、WMS 回执三方对照'],['报工及时率','约定时限内提交的报工次数','应报工次数','实际完工时间与提交时间比对，补录单列'],['追溯准确率','正反向核对均正确的抽检样本','抽检样本总数','质量部门盲抽序列号与物料批号']]
 return '<div class="acc"><div class="fx">'+k.map(([a,n,dn,e],i)=>R(i,'<h4>'+a+'</h4><div class="frac"><span>'+n+'</span><i></i><span>'+dn+'</span></div><small>取证</small><p>'+e+'</p>','fcard')).join('')+'</div>'
  +'<div class="steps4">'+[['历史抽样','抽取历史工单建立基线'],['蓝图签认','确定目标值、抽样量、统计周期与撤单规则'],['试运行统计','不少于 1 个月，以原始数据复算'],['整改复测','未达标项整改后复测，再签收']].map(([a,b],i)=>R(4+i,'<em>'+pad(i+1)+'</em><b>'+a+'</b><p>'+b+'</p>','s4')).join('')+'</div></div>'
}

function scopePage(){
 const blocks=[['软件','MES 许可与用户范围、部署环境、二次开发'],['实施','六库与初始化、条码规则、设备采集、四类接口'],['测试','单元、集成、接口联调、试运行指标复算'],['培训','分层课程、实操考核、操作手册与视频'],['维护','驻场支持、质保期远程与现场服务']]
 return '<div class="scope">'+R(0,'<div class="pack"><h4>全包范围</h4>'+blocks.map(([a,b],i)=>'<div class="blk" style="animation-delay:'+(.3+i*.15)+'s"><b>'+a+'</b><p>'+b+'</p></div>').join('')+'<div class="seal">约定范围内不另行增收费用</div></div>','packW')
  +R(2,'<h4>需双方逐项确认的边界</h4>'+tbl('项目|确认内容',[['工位终端与扫码枪','型号、数量、现有设备复用'],['相机与网络','点位、布线、交换机与供电'],['第三方接口','金蝶、PLM、WMS 接口许可与配合'],['仪器采集','协议、通讯方式与原厂配合']],'compact')+'<p class="rule2">投标总价、付款节点以正式商务报价文件为准。</p>','edge')+'</div>'
}

function closePage(){
 const sc=[['计划到开工','导入一单，制造缺料后补齐，扫码接单','齐套前拦截，补齐后工位收到正确版次'],['生产到质量','录入异常，隔离、处置、复验，查询原记录','异常有责任人、处置结论和复验依据'],['放行到入库','人为制造回执超时，重试后核对库存与工时','无重复过账，数量和工时差异可解释'],['追溯到移交','盲抽一件成品和一批物料，用户独立反查','生产、质量、仓储、财务和运维共同签认']]
 return '<div class="close"><div class="sc4">'+sc.map(([a,b,c],i)=>R(i,'<em>'+pad(i+1)+'</em><b>'+a+'</b><p>'+b+'</p><small>通过依据</small><span>'+c+'</span>','sc')).join('')+'</div>'
  +R(5,'<p>我们交付的结果，要让计划员能解释缺料，质量员能定位影响范围，财务能从金蝶回到原始工时。</p><small>建议启动会确定试点型号、接口负责人、历史数据截止时点与指标目标值。</small>','quote')+'</div>'
}
