// 讲标页：静态页、演示页与翻页。
const R=(i,html,cls='',tag='div',st='')=>`<${tag} class="rv ${cls}" style="--i:${i};${st}">${html}</${tag}>`;
const head=(h,cap)=>`<header class="sh"><div><h2>${h}</h2>${cap?`<p class="cap"><b>${cap[0]}</b>${cap[1]}</p>`:''}</div><div class="brand"><img src="${LOGO}" alt=""><b>AI Native 先行一步</b><small>czon.cn</small></div></header>`;
const pad=n=>String(n).padStart(2,'0');
const jump=id=>`go(${'PAGES.findIndex(p=>p.id===\''+id+'\')+1'})`;

const PAGES=[];
const add=(id,title,part,fn,demo)=>PAGES.push({id,title,part,fn,demo});

/* 01 封面 */
add('cover','封面','',()=>{
 const R2=[['计划','金蝶下达'],['编制','工艺路线'],['工位','看图作业'],['拍照','逐件上传'],['检验','逐件判定'],['看板','异常标红'],['回写','金蝶完工']];
 const cx=280,cy=280,r=210;
 const nodes=R2.map((n,i)=>{const a=-Math.PI/2+i*2*Math.PI/7,x=cx+r*Math.cos(a),y=cy+r*Math.sin(a);return `<g class="rv" style="--i:${i+3}"><circle cx="${x}" cy="${y}" r="44" fill="rgba(255,255,255,.08)" stroke="rgba(255,255,255,.35)"/><text x="${x}" y="${y-2}" text-anchor="middle" font-size="19" fill="#fff" font-weight="600">${n[0]}</text><text x="${x}" y="${y+18}" text-anchor="middle" font-size="11" fill="rgba(255,255,255,.65)">${n[1]}</text></g>`}).join('');
 return `<div class="sl cover"><div class="cvL">${R(0,'西安甘鑫科技股份有限公司　MES 系统实施服务商投标','kk')}${R(1,'<h1>MES 制造执行系统<br><b>实施方案</b></h1>','','div')}${R(2,'<p>一张生产订单，从金蝶下达到工位完工，<br>每一步都有记录、照片和责任人。</p>')}
  ${R(3,`<div class="go"><button class="p" onclick="${jump('main')}">▶　观看主线演示</button><button onclick="go(2)">按顺序讲解　→</button></div>`)}${R(4,`<div class="by"><img src="${MARK}" alt="">西安财纵软件科技有限公司　2026 年 12 月</div>`)}</div>
  <svg class="cvR" viewBox="0 0 560 560"><circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="1.5"/><circle r="8" fill="#ffd083"><animateMotion dur="14s" repeatCount="indefinite" path="M${cx} ${cy-r}A${r} ${r} 0 1 1 ${cx-.1} ${cy-r}"/></circle>${nodes}<text x="${cx}" y="${cy-6}" text-anchor="middle" font-size="40" font-weight="700" fill="#fff">MES</text><text x="${cx}" y="${cy+24}" text-anchor="middle" font-size="14" fill="rgba(255,255,255,.7)">17 道工序　10 件　批号 2612-02</text></svg></div>`},0);

/* 02 目录 */
add('agenda','汇报内容','',()=>{const A=[['理解与范围','现场纸质随工单的现状，招标八个功能域和使用部门','agenda2'],['产品与架构','五层技术架构、现场部署、AI 助手','arch'],['业务演示','一条主线、七条支线，同一张订单走完全部功能','dmap'],['系统集成','金蝶、PLM、WMS、检测设备接口，同类集成案例','intg'],['实施与服务','六阶段全流程、进度、分工、培训、售后与验收','phases']];
 return `<div class="sl">${head('汇报分五部分：先讲理解，再看系统，最后讲怎么落地')}<div class="body">${R(0,'<p style="font-size:17px;color:#55516d;line-height:1.7;max-width:900px">演示全程使用同一张生产订单：通用发控单元数据记录组件，批号 2612-02，10 件，按工艺规程 Q/GX.K25019.PC.01 的 17 道工序流转。</p>')}
 <div class="agenda">${A.map((a,i)=>R(i+1,`<em>${pad(i+1)}</em><b>${a[0]}</b><p>${a[1]}</p><small>第 ${PAGES.findIndex(p=>p.id===a[2])+1} 页起</small>`,'ag','div','" onclick="'+jump(a[2])+'"')).join('')}</div></div></div>`});

/* 03 现场理解 */
add('site','现场理解','理解与范围',()=>{const fl=st=>st.startsWith('1F')?'f1':st.startsWith('3F')||st==='成品库'?'f3':'f2';
 const mk={8:'图',9:'质'};
 const chips=ROUTE.map((r,i)=>`<div class="pq ${fl(r[1])}${r[0].includes('检')?' qn':''}"><em>${no(i)}</em><b>${r[0]}</b><small>${r[1]}${r[2]?'　拍照':''}</small>${mk[i]?`<i class="mk">${mk[i]}</i>`:''}</div>`);
 const rows=[chips.slice(0,6),chips.slice(6,12).reverse(),chips.slice(12)];
 return `<div class="sl">${head('纸质随工单串起 17 道工序，图纸、照片与检验结果仍停留在纸面',['图 1','现场调研结论：一张随工单跟随产品走完三层楼 17 道工序'])}<div class="body"><div class="site">
 ${R(0,`<div class="flw"><div class="fh"><b>现状流转</b><span><i class="f2"></i>2F 电子装配</span><span><i class="f1"></i>1F 检验</span><span><i class="f3"></i>3F 装配与包装</span><span><i class="qn"></i>检验节点 5 个</span></div>
  <div class="snk">${rows.map((r,i)=>`<div class="sr r${i}">${r.join('<span class="ar"></span>')}</div>`).join('<div class="turn t'+'"></div>')}</div>
  <div class="pp"><div><h5>纸面上记录的</h5><p>工序签字、日期、完成数量；专检栏的合格、超差、废品数量和检验章</p></div><div class="no"><h5>纸面上缺失的</h5><p>过站时间、工序照片、缺陷描述与处置过程、实际工时、辅料批号、测试原始值</p></div></div></div>`,'','div','height:100%')}
 <div style="display:flex;flex-direction:column;gap:14px;min-height:0">
 <div class="find">${[['进度','工序完成靠签字，订单走到哪一道、卡在哪里，需要到现场询问。','主线演示第 4、12 步',''],['图纸','工艺规程纸质随单流转，工位翻页查找，换版后新旧版本可能并存。','工艺与基础数据支线','图'],['质量','专检栏只记合格、超差、废品数量，缺少照片、缺陷描述和处置过程。','不合格品处置支线','质'],['工时','“工时定额”一栏多为空白，工时和成本无法按工序归集。','统计与 AI 助手支线','']].map((f,i)=>R(i+2,`<b>${f[3]?`<i class="mk">${f[3]}</i>`:''}${f[0]}</b><p>${f[1]}</p><small>${f[2]}</small>`,'f')).join('')}</div>
 ${R(6,'<b style="font-size:16px">现场提出的四项要求</b><div class="req">'+[['工位屏','每道工序配工位屏，按流转显示当前工序和图纸'],['摄像头','工位配摄像头，关键工序完工拍照留存'],['检验上传','检验结果在系统内逐项上传'],['楼层大屏','显示每张工单、每道工序的状态']].map((q,i)=>`<div><em>0${i+1}</em><p><b>${q[0]}</b><span>${q[1]}</span></p></div>`).join('')+'</div>','box','div','flex:1')}</div></div></div></div>`});

/* 04 建设范围 */
add('agenda2','建设范围','理解与范围',()=>{const D=[['01','基础数据','物料、BOM、工艺路线、工序、工装、设备台账','craft'],['02','计划与工单','金蝶工单接收、齐套检查、派工排产','kit'],['03','车间执行与报工','扫码开工完工、报工、在制与电子随工单','main'],['04','质量管理','首件、巡检、过程检验、不合格品、SPC','ncr'],['05','追溯管理','批次与序列号，人机料法环测正反向追溯','trace'],['06','设备与工装','点检、保养、维修、稼动率','equip'],['07','线边库与配送','领料、配送签收、线边库存','kit'],['08','看板与报表','楼层看板、工时、运行指标','report']];
 return `<div class="sl">${head('八个功能域覆盖从金蝶下达到完工入库，一线人员以工位终端操作为主',['图 2','招标公告“功能范围”八项与使用部门、现场终端的对应；点击功能域可直接进入演示'])}<div class="body"><div class="scope2">
 ${R(0,'<h5>使用部门</h5>'+['生产制造部','生产计划部门','工艺工程部门','质量管理部','仓储物流部门','设备管理部门','财务部门','信息化运维中心'].map(t=>`<div class="it">${t}</div>`).join(''),'col')}
 <div><div class="doms">${D.map((d,i)=>R(i+1,`<em>${d[0]}</em><b>${d[1]}</b><p>${d[2]}</p><span class="lk">演示：${PAGES.find(p=>p.id===d[3])?.title||''}　→</span>`,'dom','div','" onclick="'+jump(d[3])+'"')).join('')}</div>
  ${R(9,'<div class="term">'+[['23','工位与检验终端'],['18','工位摄像头'],['2','楼层大屏'],['60%','一线用户占比下限']].map(t=>`<span><b>${t[0]}</b>${t[1]}</span>`).join('')+'</div>')}</div>
 ${R(10,'<h5>外部系统</h5>'+[['金蝶云星空','工单、物料、BOM'],['PLM','工艺与图纸'],['WMS','领料与入库'],['检测设备','OPC UA、串口、文件']].map(t=>`<div class="it"><span>${t[0]}</span><small>${t[1]}</small></div>`).join(''),'col')}</div></div></div>`});

/* 05 技术架构 */
add('arch','产品技术架构','产品与架构',()=>{const L=[['终端层',['工位终端<small>触摸一体机，浏览器访问</small>','扫码枪<small>工单、物料、工卡</small>','工位摄像头<small>逐件拍照、实时画面</small>','检验终端<small>照片调阅、逐件判定</small>','楼层大屏<small>在制看板</small>','办公电脑与移动端<small>计划、工艺、质量、管理</small>']],
  ['应用层',['基础数据','计划与工单','车间执行','质量管理','追溯管理','设备与工装','线边库与配送','看板与报表']],
  ['平台层',['组织、权限与审计','工艺版本与审批流','条码规则与标签打印','消息与待办','报表与看板引擎','<b>AI 助手</b><small>按用户权限查询，写操作需确认</small>']],
  ['数据与集成层',['接口网关<small>金蝶 WebAPI、PLM、WMS</small>','设备采集<small>OPC UA、串口、文件、Modbus</small>','事件队列<small>去重、重试、对账</small>','影像存储<small>照片按工序归档</small>','业务数据库<small>主备同步</small>']],
  ['基础设施',['甘鑫机房本地部署','Linux 服务器与容器','每日备份与恢复演练','内网访问，不连公网']]];
 return `<div class="sl">${head('五层架构：终端在现场，业务在平台，集成与采集走统一接口',['图 3','MES 产品技术架构'])}<div class="body"><div class="arch"><div class="lay">${L.map((l,i)=>R(i,`<b>${l[0]}</b><div class="cs" style="grid-template-columns:repeat(${l[1].length},1fr)">${l[1].map(c=>`<span class="${/AI 助手/.test(c)?'hl':''}">${c}</span>`).join('')}</div>`,'ly'+(i===2?' ai2':''))).join('')}</div>
 ${R(6,'<h4 class="t">关键技术指标</h4>'+[['架构','B/S，工位终端免安装'],['部署','本地机房，内网运行'],['并发','覆盖 23 个终端同时作业'],['响应','工位操作 1 秒内响应'],['影像','每件每工序独立存档，按批次查询'],['接口','事件号去重，失败自动重试'],['可用性','数据库主备，断网时工位本地暂存、恢复后补传'],['安全','账号到人、操作留痕、等保二级要求设计']].map(r=>`<div class="r"><span>${r[0]}</span><b>${r[1]}</b></div>`).join(''),'spec')}</div></div></div>`});

/* 06 部署 */
add('deploy','现场部署','产品与架构',()=>{const f2=Array.from({length:16},(_,i)=>`<i class="${[1,6,8,10].includes(i)||i<14?'c':''}">2F-${pad(i+1)}</i>`).join('');
 return `<div class="sl">${head('三层楼 23 个终端、18 个摄像头和 2 块大屏，接入一套本地服务',['图 4','现场部署与网络；点位按调研口径，蓝图阶段逐点复核'])}<div class="body"><div class="dep"><div>
 ${R(0,`<b>3F</b><div class="ln"><h6>装配、筛选、标识、包装<small>6 个工位终端　大屏 1 块</small></h6><div class="dots">${['3F-01','3F-02','3F-03','3F-04','3F-05','3F-06'].map((s,i)=>`<i class="${i<4?'c':''}">${s}</i>`).join('')}<i class="tv">3F 楼层大屏</i></div></div>`,'flr')}
 ${R(1,`<b>2F</b><div class="ln"><h6>电子装配：准备、回流焊、测试、三防、点胶<small>16 个工位终端　大屏 1 块</small></h6><div class="dots">${f2}<i class="tv">2F 楼层大屏</i></div></div>`,'flr')}
 ${R(2,`<b>1F</b><div class="ln"><h6>检验与成品库<small>检验终端 1 个　中继站 1 个</small></h6><div class="dots"><i class="qc">1F-QC</i><i>中继站</i><i>成品库</i></div></div>`,'flr')}
 ${R(3,'<div class="leg"><span><i></i>配置摄像头的工位，共 18 个</span><span>工位终端：触摸一体机，配扫码枪</span></div>')}</div>
 ${R(4,'<h4 class="t">机房与网络</h4>'+[['应用服务器','2 台，互为备份'],['数据库服务器','主备 2 台'],['影像存储','按 18 路摄像头、逐件拍照配置，保存 3 年'],['网络','车间有线为主，各楼层接入交换机'],['访问','工位与办公电脑经内网浏览器访问'],['金蝶与 WMS','同网段接口调用']].map(r=>`<div class="r"><span>${r[0]}</span><b>${r[1]}</b></div>`).join('')+'<p style="font-size:12.5px;color:#55516d;line-height:1.7;margin-top:14px">楼层断网时，工位终端本地暂存报工、照片和检验结果，网络恢复后按事件号补传，不重复、不丢失。</p>','spec')}</div></div></div>`});

/* 07 AI 助手 */
add('ai','AI 助手','产品与架构',()=>`<div class="sl">${head('AI 助手用提问人的权限查询，起草的操作须本人确认后执行',['图 5','MES 内置 AI 助手的能力与边界'])}<div class="body"><div class="aip">
 ${R(0,'<h4 class="t">能做什么</h4><ul>'+[['问进度','“0037 到哪了，能按期完工吗”'],['查追溯','“这批胶粘剂用在哪些产品上”'],['解释异常','“本周点胶超差为什么多了”'],['起草操作','提醒、派工调整、检验排序，确认后执行']].map(l=>`<li><b>${l[0]}</b><span>${l[1]}</span></li>`).join('')+'</ul>')}
 ${R(1,'<h4 class="t">边界</h4><ul>'+[['权限同提问人','看不到的数据，助手也查不到'],['回答带依据','列出查询了哪些单据和记录'],['写操作须确认','任何修改都由本人点击确认，记入操作日志'],['本地部署','模型与数据在甘鑫内网，不出厂区']].map(l=>`<li><b>${l[0]}</b><span>${l[1]}</span></li>`).join('')+'</ul>')}
 ${R(2,`<div class="chat"><div class="u">MO2612-0037 现在到哪了？能按 12-30 完工吗？</div><div class="a">当前在 <b>110 装配</b>，已完成 10 道工序。007 号点胶溢出已返修，复检合格。剩余工序预计 <b>12-28</b> 完工，可按期。需注意 12-26 检验3 当天还有 2 批任务。<div class="src"><span>生产任务 PT2612-0037</span><span>NCR2612-0007</span><span>检验排班</span></div></div><div class="u">帮我提醒 1F-QC，12-26 先检 0037</div><div class="a">已起草“调整检验排序”，确认后执行。<div style="display:flex;gap:6px;margin-top:8px"><span class="chip so" style="background:#5b35e0;color:#fff;border-radius:6px;padding:2px 10px;font-size:12px">确认</span><span style="border:1px solid #e4e4e7;border-radius:6px;padding:2px 10px;font-size:12px">取消</span></div></div></div><p style="font-size:12.5px;color:#77738f;margin-top:10px;cursor:pointer" onclick="${jump('report')}">完整操作见“统计与 AI 助手”演示　→</p>`)}</div></div></div>`);

/* 08 演示地图 */
add('dmap','演示导览','业务演示',()=>{const M=['订单下达','接收订单','编制任务','下发工位','接收任务','看图作业','物料辅料','拍照上传','完工流转','查看照片','判定上传','车间看板','回写金蝶'];
 const BR=[['kit','齐套与排产','缺料拦截，配送到线边后再开工',0,20,1],['craft','工艺与基础数据','工艺规程受控，换版推送工位',300,20,2],['equip','设备与测试数据','点检、自动采集、稼动率',640,20,5],['spc','质量分析','合格率、缺陷分布、SPC 预警',1000,20,10],['ncr','不合格品处置','评审、返修、复检全程留痕',420,410,10],['trace','追溯','反查一件，正查一批，冻结锁库',760,410,11],['report','统计与 AI 助手','工时归集、运行指标、对话查询',1078,410,12]];
 const w=1328/13;
 return `<div class="sl">${head('一条主线、七条支线，同一张订单演示 MES 全部功能域',['图 6','演示导览；点击主线或任一支线进入演示'])}<div class="body"><div class="dmap">
 <svg>${BR.map(b=>{const x=b[5]*w+w/2,y0=b[4]<200?b[4]+104:b[4],y1=b[4]<200?250:320;return `<path d="M${b[3]+125} ${y0}C${b[3]+125} ${(y0+y1)/2} ${x} ${(y0+y1)/2} ${x} ${y1}" fill="none" stroke="#c9bcf6" stroke-width="1.5" stroke-dasharray="4 4"/>`}).join('')}</svg>
 <div class="lbl">主线：生产订单 ${MO} 从金蝶下达到回写，13 步</div>
 <div class="main">${M.map((m,i)=>R(i*.4,`${m}<small>${pad(i+1)}</small>`,'','span','" onclick="'+jump('main')+'"')).join('')}</div>
 ${BR.map((b,i)=>R(6+i,`<em>支线 ${'ABCDEFG'[i]}</em><b>${b[1]}</b><p>${b[2]}</p>`,'br','div',`left:${b[3]}px;top:${b[4]}px" onclick="${jump(b[0])}`)).join('')}
 </div></div></div>`});

/* 09–16 演示页 */
const DEMOS=[['main','主线','完整流程'],['craft','支线 A','工艺与基础数据'],['kit','支线 B','齐套与排产'],['ncr','支线 C','不合格品处置'],['trace','支线 D','追溯'],['equip','支线 E','设备与测试数据'],['spc','支线 F','质量分析'],['report','支线 G','统计与 AI 助手']];
DEMOS.forEach(([id,tg,t])=>add(id,t,'业务演示',()=>`<div class="sl"><div class="dTop"><span class="tg">${tg}</span><h2>${CH[id].title}</h2><div class="ctl"><button id="bPrev">上一步</button><button id="bPlay" class="pp">暂停</button><button id="bNext">下一步</button><button id="bAgain">重播</button></div></div><nav class="rail" id="rail"></nav><aside class="note" id="note"></aside><main class="view" id="view"></main></div>`,id));

/* 17 系统集成 */
add('intg','系统集成','系统集成',()=>{const rows=[['金蝶云星空','生产订单、物料、BOM','金蝶 → MES','订单审核下达、主数据变更','WebAPI'],['金蝶云星空','开工、完工汇报','MES → 金蝶','首道开工、末道完工','WebAPI'],['金蝶云星空','报工工时、合格与不合格数量、在制','MES → 金蝶','完工时、每日 22:00','WebAPI'],['PLM','工艺路线、工艺规程、作业指导书','PLM → MES','发布、换版','接口或文件'],['WMS','领料单、配送需求','MES → WMS','齐套检查后','接口'],['WMS','配送签收、完工入库、锁库回执','WMS → MES','签收、入库、冻结','接口'],['检测设备','测试值、炉温曲线、测试报告','设备 → MES','逐件、逐批','串口、OPC UA、文件']];
 return `<div class="sl">${head('与金蝶、PLM、WMS 和检测设备对接，逐项约定字段、方向与回执',['图 7','集成总览与接口清单'])}<div class="body"><div class="intg">
 ${R(0,`<div class="hub"><svg viewBox="0 0 420 330"><path d="M90 60C150 60 160 140 210 160"/><path class="flowd" d="M90 60C150 60 160 140 210 160"/><path d="M330 60C270 60 260 140 210 160"/><path class="flowd" d="M210 160C260 140 270 60 330 60"/><path d="M90 270C150 270 160 190 210 165"/><path class="flowd" d="M90 270C150 270 160 190 210 165"/><path d="M330 270C270 270 260 190 210 165"/><path class="flowd" d="M210 165C260 190 270 270 330 270"/></svg><div class="c">MES<small>接口网关</small></div><div class="s" style="left:10px;top:30px">金蝶云星空<small>订单 ⇄ 完工</small></div><div class="s" style="left:278px;top:30px">PLM<small>工艺与图纸 →</small></div><div class="s" style="left:10px;top:240px">检测设备<small>测试数据 →</small></div><div class="s" style="left:278px;top:240px">WMS<small>领料 ⇄ 入库</small></div></div>
  <div class="mech" style="grid-template-columns:1fr 1fr">${[['事件号去重','同一事件重复推送只记一次'],['失败重试','超时自动重试，超限转人工'],['每日对账','数量、工时与金蝶逐单核对'],['接口日志','每条报文可查询、可补发']].map(m=>`<div><b>${m[0]}</b>${m[1]}</div>`).join('')}</div>`)}
 ${R(1,`<table class="tb"><tr><th>系统</th><th>数据</th><th>方向</th><th>触发</th><th>方式</th></tr>${rows.map(r=>`<tr><td class="g">${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td><td>${r[4]}</td></tr>`).join('')}</table><p style="font-size:12.5px;color:#55516d;margin-top:12px;line-height:1.7">每个接口交付接口清单、字段说明和联调记录。联调按“样例报文、测试环境、正式环境”三轮进行，正式环境用真实订单走通后进入试运行。</p>`)}</div></div></div>`});

/* 18 集成案例 */
add('case','集成案例：庆安智航','系统集成',()=>`<div class="sl">${head('同类集成案例：庆安智航工业设备数据采集，与 MES、ERP、WMS 打通',['图 8','西安庆安智航通用设备有限公司　工业设备数据采集项目'])}<div class="body"><div class="case"><div style="display:flex;flex-direction:column;gap:14px">
 ${R(0,'<b style="font-size:16px">客户</b><p style="font-size:13px;color:#55516d;line-height:1.7;margin-top:6px">西安庆安智航通用设备有限公司，隶属中航机载体系，国家高新技术企业、专精特新中小企业。车间设备品牌多、协议杂、年代跨度大。</p>','box')}
 ${R(1,'<div class="big3"><div><b>116</b><small>条设备登记</small></div><div><b>约 125</b><small>路采集通道</small></div><div><b>8</b><small>类设备</small></div></div>')}
 ${R(2,'<h4 class="t">接入的控制系统与协议</h4><p style="font-size:13px;color:#3d3858;line-height:1.8">发那科 FANUC 0i 系列（FOCAS 网口直连）；广州数控、亚数；台达、三菱、西门子、欧姆龙、汇川、信捷 PLC（RS485、RS232、网口）；注塑机盟立、利广控制器；雕刻机 HMI 接口；老旧设备 IO 与传感器采集。</p>')}
 ${R(3,'<h4 class="t">11 周实施</h4><div class="wk">'+[['调研与点位确认',1],['硬件与网络',2],['采集调试',4],['平台与系统对接',2],['验收与培训',2]].map(w=>`<i style="flex:${w[1]}">${w[0]}</i>`).join('')+'</div>')}</div>
 <div style="display:flex;flex-direction:column;gap:14px">${R(4,'<h4 class="t">五层架构，数据从设备走到业务系统</h4><div class="five">'+[['应用层','MES　ERP　WMS　车间大屏　班组移动端　统计报表',1],['平台层','设备台账、状态监控、OEE 与稼动率、报警、程序管理'],['数据层','汇聚、标准化、本地缓存；关系库与时序库分类存储'],['边缘层','工业网关协议解析，断网缓存，恢复后补传'],['设备层','数控机床、PLC 与自动化专机、注塑、冷镦、雕刻、老旧设备']].map(f=>`<div class="${f[2]?'hl':''}"><b>${f[0]}</b><span>${f[1]}</span></div>`).join('')+'</div>')}
 ${R(5,'<h4 class="t">与业务系统的对接</h4><div class="mech">'+[['MES','设备状态与产量用于排产和进度；工单、产量、质量数据自动回传'],['ERP','产量与能耗用于成本核算，替代人工录入'],['WMS','产量与完工数据驱动入库，阀体 SN 全工序追溯'],['验收方式','联网覆盖、采集准确率、断网补传和端到端数量核对']].map(m=>`<div><b>${m[0]}</b>${m[1]}</div>`).join('')+'</div>')}
 ${R(6,'<b>与本项目的关系</b>　甘鑫的测试台、回流焊炉、阻抗测试仪、温循箱接入，以及向金蝶回传工时与数量，沿用同一套采集网关、接口网关和对账方法。','box')}</div></div></div></div>`);

/* 19 实施全流程 */
add('phases','实施全流程','实施与服务',()=>{const P6=[['需求调研与蓝图设计','第 1 月',['八个部门访谈，现场跟单','17 道工序与随工单逐行映射','六库现状盘点','确定验收指标口径'],'调研报告、蓝图方案、指标口径','甘鑫项目负责人签认蓝图'],['系统部署与主数据初始化','第 2–3 月',['服务器与网络部署','六库建设与导入','历史在制与库存清理','期初账签认'],'部署记录、六库数据、期初账','关键用户签认六库'],['条码与数据采集实施','第 2–4 月',['条码规则与标签模板','23 个终端、18 个摄像头安装','测试设备点位调试','采集数据逐项比对'],'条码规则、点位表、采集测试记录','设备与质量签认点位'],['ERP/PLM/WMS 接口联调','第 2–4 月',['接口清单与字段说明','样例报文联调','测试环境联调','正式环境真实订单走通'],'接口清单、字段说明、联调记录','信息化运维签认'],['试运行','第 5 月',['新工单全部进入 MES','每日指标统计','问题清单日清','周例会复盘'],'指标统计、整改与复测记录','生产、质量、财务签认'],['上线验收交付','第 6 月',['正式上线与驻场','三项指标复算','运维移交','资料归档'],'上线报告、驻场日报、验收报告','甘鑫验收小组签认']];
 return `<div class="sl">${head('六个阶段覆盖实施全流程，每个阶段都有交付物和甘鑫签认',['图 9','实施全流程；阶段名称与招标公告一致'])}<div class="body"><div class="ph6">${P6.map((p,i)=>R(i,`<em>${pad(i+1)}</em><b>${p[0]}</b><span class="w">${p[1]}</span><ul>${p[2].map(l=>`<li>${l}</li>`).join('')}</ul><div class="o"><span>交付物</span>${p[3]}</div><div class="sg">${p[4]}</div>`,'p')).join('')}</div></div></div>`});

/* 20 基础数据 */
add('init','基础数据与切换','实施与服务',()=>{const libs=[['物料库','计划、仓储','编码、单位、替代料与金蝶一致'],['BOM 库','工艺、计划','与金蝶 BOM 版本一致'],['工艺路线库','工艺','工序顺序、工位、拍照点、检验点'],['工序与工时定额库','工艺、生产','单件标准工时按工序核定'],['设备台账','设备','编号、点检周期、采集方式'],['检验标准库','质量','检验项、实物或记录、判定规则']];
 const cut=[['T-15','冻结编码','临时编码停止新增'],['T-10','盘点在制','按工单、批次、工位逐项盘点'],['T-5','导入演练','测试环境全量导入，核对差异'],['T-1','期初签认','生产、仓储、财务签认差异清单'],['T0','新单切换','新工单进入 MES，在制按盘点续接']];
 return `<div class="sl">${head('先建六库、盘清在制，再把新工单切换到 MES',['图 10','基础数据建设与切换窗口'])}<div class="body"><div class="libs">${libs.map((l,i)=>R(i,`<em>${pad(i+1)}</em><b>${l[0]}</b><small>${l[1]}</small><p>${l[2]}</p>`,'lib')).join('')}</div>
 ${R(6,'<h4 class="t" style="margin-top:34px">切换窗口</h4>')}<div class="cutl">${cut.map((c,i)=>R(7+i,`<i></i><em>${c[0]}</em><b>${c[1]}</b><p>${c[2]}</p>`,'cst')).join('')}</div>
 ${R(12,'<b>关口</b>差异未签认不切换。切换失败可回退纸质随工单，差异清单保留至关闭。','gate')}
 <div class="c4" style="grid-template-columns:repeat(3,1fr)">${[['历史数据清理','停用编码归档，重复物料合并，BOM 与金蝶逐版核对'],['导入校验','编码唯一、单位一致、工序与工位齐全，校验不通过不入库'],['责任签认','每个库指定数据责任人，变更走审批，留存版本']].map((c,i)=>R(13+i,`<b>${c[0]}</b>${c[1]}`)).join('')}</div></div></div>`});

/* 21 条码与采集 */
add('barcode','条码与数据采集','实施与服务',()=>`<div class="sl">${head('条码覆盖订单、产品、物料、工位和人员，检测设备按协议分类接入',['图 11','条码规则与数据采集实施'])}<div class="body"><div class="bc">
 ${R(0,`<h4 class="t">条码规则</h4><table class="tb"><tr><th>对象</th><th>编码</th><th>载体</th><th>扫码场景</th></tr>${[['生产任务','PT + 年月 + 流水','电子随工单二维码','工位接收任务'],['产品序号','批号 + 序号','产品标签','逐件报工、检验、追溯'],['物料批次','WMS 来料批号','物料标签','上料、齐套、追溯'],['辅料','FL + 年月 + 流水','辅料瓶签','工位登记用量'],['工位','楼层 + 工位号','工位牌','终端绑定'],['人员','工号','工卡','刷卡确认'],['设备','设备编号','设备铭牌','点检、维修']].map(r=>`<tr><td class="g">${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td></tr>`).join('')}</table>`)}
 ${R(1,`<h4 class="t">数据采集</h4><table class="tb"><tr><th>来源</th><th>方式</th><th>数据</th><th>频率</th></tr>${[['测试台','串口','工作电流、电压、绝缘电阻','逐件'],['回流焊炉','OPC UA','炉温曲线、链速','逐批'],['阻抗测试仪','文件','测试报告','逐件'],['温循试验箱','网口','温度曲线、循环次数','逐批'],['工位摄像头','抓拍','过站照片','逐件'],['扫码枪','USB','条码事件','实时']].map(r=>`<tr><td class="g">${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td></tr>`).join('')}</table>
 <div class="c4" style="grid-template-columns:1fr 1fr">${[['点位确认','每台设备形成点位表，设备、质量双方签认'],['采集验证','每台设备抽 20 件，与设备原始记录逐项比对']].map(c=>`<div><b>${c[0]}</b>${c[1]}</div>`).join('')}</div>`)}</div></div></div>`);

/* 22 进度计划 */
add('plan','进度计划','实施与服务',()=>{const ph=[['需求调研与蓝图设计','项目经理',0,2,'调研报告、蓝图方案、验收口径'],['系统部署与数据初始化','实施顾问',2,6,'部署记录、六库数据、期初账'],['条码与数据采集实施','现场工程师',4,7,'条码规则、点位表、采集测试记录'],['ERP/PLM/WMS 接口联调','接口负责人',3,8,'接口清单、字段说明、联调记录'],['试运行','业务负责人',8,10,'指标统计、整改复测记录'],['上线验收与驻场','项目经理',10,12,'上线报告、驻场日报、验收报告']];
 const ms=[[2,'M1 蓝图签认'],[6,'M2 六库签认'],[8,'M3 具备试运行条件'],[10,'M4 指标达标'],[12,'M5 上线验收']];
 return `<div class="sl">${head('六个月完成六个阶段，试运行与上线驻场各留足一个月',['图 12','实施进度、里程碑与管控措施，自合同签订日起算'])}<div class="body"><div class="gt">
 <div class="gh"><span>阶段</span><span>牵头</span><div class="mo">${[1,2,3,4,5,6].map(n=>`<span>第 ${n} 月</span>`).join('')}</div><span>交付物</span></div>
 ${ph.map((p,i)=>`<div class="gr"><b>${pad(i+1)}　${p[0]}</b><span>${p[1]}</span><div class="trk"><i class="bar grow ${i>3?'l':''}" style="--i:${i};left:${p[2]/12*100}%;width:${(p[3]-p[2])/12*100}%"></i></div><small>${p[4]}</small></div>`).join('')}
 <div class="gr" style="height:52px"><b>里程碑</b><span></span><div class="trk">${ms.map((m,i)=>`<i class="ms rv" style="--i:${6+i};left:${m[0]/12*100}%"></i><span class="mt2 rv" style="--i:${6+i};left:${m[0]/12*100}%">${m[1]}</span>`).join('')}</div><small></small></div></div>
 <div class="c4">${[['进度管控','周例会与周报，双周关键路径复盘；阶段评审签认后进入下一阶段'],['接口延期','样例报文先行做契约测试，增派接口资源；正式环境走通才进入试运行'],['数据延期','按物料、BOM、路线分批导入，先保证试点产品线'],['试运行不达标','整改后复测，不压缩试运行；驻场不足一个月顺延至满']].map((c,i)=>R(10+i,`<b>${c[0]}</b>${c[1]}`)).join('')}</div></div></div>`});

/* 23 责任分工 */
add('team','责任分工','实施与服务',()=>{const us=[['项目经理','1','统筹进度、范围、驻场与风险升级'],['MES 实施顾问','2','生产物流、工艺质量与初始化'],['接口开发','2','业务接口与现场采集，交叉复核'],['技术支持','1','驻场排障、运维移交'],['培训讲师','1','课程、考核与知识移交']];
 const them=[['项目负责人','主持阶段评审，裁决重大变更'],['关键用户','计划、工艺、生产、质量、仓储、设备、财务各 1 人'],['信息化运维','接口、权限与服务器环境']];
 const raci=[[2,1,1,1,1,2],[2,2,2,1,2,1],[0,1,2,2,1,0],[0,1,1,1,2,2],[1,0,0,0,2,1]];
 return `<div class="sl">${head('双方对等设岗，每个阶段都有执行人、签认人和替补',['图 13','项目组织与阶段责任矩阵'])}<div class="body"><div class="team">
 ${R(0,'<h4 class="t">财纵软件项目组　7 人</h4>'+us.map(u=>`<div class="pr"><div><b>${u[0]}</b><small>${u[2]}</small></div><strong>${u[1]}</strong></div>`).join(''))}
 ${R(1,'<span>周例会</span><span>阶段签认</span><span>问题升级</span>','bridge')}
 ${R(2,'<h4 class="t">甘鑫协同</h4>'+them.map(u=>`<div class="pr"><div><b>${u[0]}</b><small>${u[1]}</small></div></div>`).join(''))}
 ${R(3,`<h4 class="t">阶段责任矩阵</h4><table class="raci"><tr><th></th>${['蓝图','部署','条码','接口','试运行','验收'].map(p=>`<th>${p}</th>`).join('')}</tr>${us.map((u,r)=>`<tr><td>${u[0]}</td>${raci[r].map(v=>`<td>${v?`<i class="dt ${v===2?'f':'h'}"></i>`:''}</td>`).join('')}</tr>`).join('')}</table><p style="font-size:12px;color:#77738f;margin-top:10px"><i class="dt f" style="vertical-align:-2px"></i> 主责　<i class="dt h" style="vertical-align:-2px"></i> 参与　核心岗位设 A/B 角，人员变动提前两周并行交接，经甘鑫确认后生效。</p>`)}</div></div></div>`});

/* 24 培训 */
add('train','培训方案','实施与服务',()=>{const who=[['系统管理员','管理层',[0,2,2,1,1],'权限、备份恢复、接口重试'],['关键用户','管理层',[1,2,2,1,0],'计划、工艺、质量、仓储、设备、财务分岗'],['班组长','管理层',[0,0,2,2,1],'排产、在制、异常处置、看板'],['一线操作人员','操作层',[0,0,1,2,2],'接收任务、看图、拍照、报工、报检']];
 return `<div class="sl">${head('分层培训、实操考核，一线人员考核通过后授权上岗',['图 14','分层培训日历与上岗授权关口'])}<div class="body"><div class="tr2">${R(0,`<div class="cal"><div class="ch"><span>对象</span>${[2,3,4,5,6].map(n=>`<span>第 ${n} 月</span>`).join('')}<span>内容</span></div>${who.map(w=>`<div class="cr"><b>${w[0]}<small>${w[1]}</small></b>${w[2].map(v=>`<i class="${v===2?'a':v===1?'b':''}"></i>`).join('')}<small style="font-size:12.5px;color:#3d3858">${w[3]}</small></div>`).join('')}</div><p style="font-size:12px;color:#77738f;margin-top:10px">深色为集中培训与实操，浅色为复训与跟班。一线培训在工位终端上进行，按本人工序练习。</p>`)}
 <div style="display:flex;flex-direction:column;gap:12px">${R(1,'<h4 class="t" style="color:#fff">上岗授权</h4>'+['课堂讲解','上机实操','考核：实操 90 分以上，关键步骤全部正确','授权上岗'].map((s,i)=>`<div style="padding:8px 0;border-top:1px solid rgba(255,255,255,.15);font-size:13.5px"><b style="color:#ffd083;margin-right:8px">${pad(i+1)}</b>${s}</div>`).join('')+'<div style="font-size:12px;color:#ffb3c0;margin-top:6px">未通过：复训后复测</div>','box dk')}
 ${R(2,'<b style="font-size:30px;color:#5b35e0">60%</b><p style="font-size:13px;color:#55516d">一线操作人员占注册用户比例下限，培训覆盖全部角色，操作层与管理层分开组织。</p>','box')}${R(3,'<p style="font-size:13px;color:#55516d;line-height:1.7">留存签到表、成绩台账、岗位操作手册与操作视频。</p>','box w')}</div></div></div></div>`});

/* 25 售后 */
add('svc','售后服务','实施与服务',()=>`<div class="sl">${head('上线驻场不少于一个月，一般问题 2 小时响应、24 小时解决，专人长期对接',['图 15','服务周期、时效与服务渠道'])}<div class="body">
 ${R(0,'<h4 class="t">服务周期</h4><div class="life"><span style="flex:1.2;background:#5b35e0">上线驻场<small>不少于 1 个月</small></span><span style="flex:.6;background:#1f1840">验收合格</span><span style="flex:4;background:#3f8cff">质保 12 个月<small>远程与现场服务，月度巡检，季度恢复演练</small></span><span style="flex:1.4;background:#8d89a6">长期维护<small>年度服务协议</small></span></div>')}
 ${R(1,`<h4 class="t" style="margin-top:22px">一般问题时效</h4><div class="ruler"><div class="bg"></div><div class="fl grow" style="--i:2"></div>${[0,2,4,8,12,16,20,24].map(h=>`<span class="tk" style="left:${h/24*100}%">${h} h</span>`).join('')}<div class="m" style="left:${2/24*100}%"><b>2 小时内响应</b>服务专员受理，确认影响岗位与工单</div><div class="m" style="right:0;text-align:right"><b>24 小时内解决</b>技术负责人修复，业务用户验证关闭</div></div>`)}
 <div class="c4">${[['专属服务经理','一对一对接，统一受理、跟踪与回访'],['驻场顾问','上线后跟班，日清未结问题，周会复核'],['远程支持','日志与接口积压诊断，补发与对账'],['停线或数据异常','立即升级项目经理，隔离影响，批准后启用应急记录']].map((c,i)=>R(3+i,`<b>${c[0]}</b>${c[1]}`,i===3?'hot':'')).join('')}</div></div></div>`);

/* 26 验收 */
add('accept','验收指标','实施与服务',()=>{const k=[['工单闭环率','报工完整、质检放行、入库与金蝶对账一致的到期工单','应结工单','ERP 工单、MES 记录、WMS 回执三方对照'],['报工及时率','约定时限内提交的报工次数','应报工次数','实际完工时间与提交时间比对，补录单列'],['追溯准确率','正反向核对均正确的抽检样本','抽检样本总数','质量部门盲抽序列号与物料批号']];
 return `<div class="sl">${head('验收前锁定三项指标的口径、分母与取证方式',['图 16','试运行验收指标'])}<div class="body"><div class="acc3">${k.map((x,i)=>R(i,`<h5>${x[0]}</h5><div class="frac"><span>${x[1]}</span><i></i><span>${x[2]}</span></div><small>取证</small><p>${x[3]}</p>`,'k')).join('')}</div>
 <div class="c4" style="margin-top:30px">${[['历史抽样','抽取历史工单建立基线'],['蓝图签认','确定目标值、抽样量、统计周期与撤单规则'],['试运行统计','不少于 1 个月，以原始数据复算'],['整改复测','未达标项整改后复测，再签收']].map((c,i)=>R(4+i,`<b>${pad(i+1)}　${c[0]}</b>${c[1]}`)).join('')}</div></div></div>`});

/* 27 报价范围 */
add('price','报价范围','实施与服务',()=>`<div class="sl">${head('软件、实施、测试、培训、维护纳入全包范围，约定范围内不另行收费',['图 17','全包范围与现场配套的责任边界'])}<div class="body"><div class="sc2">
 ${R(0,'<h4 class="t">全包范围</h4><div class="pk">'+[['软件','MES 许可与用户范围、部署环境、二次开发'],['实施','六库与初始化、条码规则、设备采集、四类接口'],['测试','单元、集成、接口联调、试运行指标复算'],['培训','分层课程、实操考核、操作手册与视频'],['维护','驻场支持、质保期远程与现场服务']].map(p=>`<div><b>${p[0]}</b><p>${p[1]}</p></div>`).join('')+'</div><div class="seal">约定范围内不另行增收费用</div>')}
 ${R(1,'<h4 class="t">现场配套的确认清单</h4><table class="tb"><tr><th>项目</th><th>确认内容</th></tr>'+[['工位终端与扫码枪','型号、数量、现有设备复用'],['摄像头与网络','点位、布线、交换机与供电'],['第三方接口','金蝶、PLM、WMS 接口许可与配合'],['仪器采集','协议、通讯方式与原厂配合']].map(r=>`<tr><td class="g">${r[0]}</td><td>${r[1]}</td></tr>`).join('')+'</table><p style="font-size:12.5px;color:#55516d;margin-top:12px">投标总价与付款节点见商务报价文件。</p>')}</div></div></div>`);

/* 28 结束 */
add('end','结束','',()=>`<div class="sl cover end"><div class="q">${R(0,'<p>一张生产订单从金蝶下达，到工位完工、检验放行、回写金蝶，<br>每一步都有记录、照片和责任人。</p>')}${R(1,'<small>计划员能解释缺料，质量员能定位影响范围，财务能从金蝶回到原始工时。<br>西安财纵软件科技有限公司　西安甘鑫科技股份有限公司 MES 项目</small>')}</div></div>`);

/* ---------- 翻页 ---------- */
let page=1;
function fit(){scale=Math.min(innerWidth/1440,innerHeight/810);$('#stage').style.transform=`translate(${(innerWidth-1440*scale)/2}px,${(innerHeight-810*scale)/2}px) scale(${scale})`}
function go(n,step){n=Math.max(1,Math.min(PAGES.length,n));stopDemo();page=n;const P=PAGES[n-1];$('#toc').hidden=true;
 $('#slide').innerHTML=P.fn();$('#fNo').textContent=n+' / '+PAGES.length;$('#foot').classList.toggle('dark',!P.part&&P.id!=='agenda');
 history.replaceState(null,'','#'+n+(step?'.'+step:''));
 if(P.demo){CUR=CH[P.demo];paused=false;syncPlay();rail();
  $('#bPlay').onclick=()=>{if(ended){paused=false;syncPlay();play(0);return}paused=!paused;syncPlay()};
  $('#bPrev').onclick=()=>play(idx-1);$('#bNext').onclick=()=>play(idx+1);$('#bAgain').onclick=()=>{paused=false;syncPlay();play(0)};
  play((step||1)-1)}
}
function toc(){const t=$('#toc');if(!t.hidden){t.hidden=true;return}t.innerHTML=PAGES.map((p,i)=>`<button class="${i+1===page?'on':''}" onclick="go(${i+1})"><small>${pad(i+1)}　${p.part}</small>${p.title}</button>`).join('');t.hidden=false}
$('#fPrev').onclick=()=>go(page-1);$('#fNext').onclick=()=>go(page+1);$('#fNo').onclick=toc;
addEventListener('keydown',e=>{const P=PAGES[page-1];
 if(e.key==='Escape'){$('#toc').hidden=true;return}
 if(e.key==='g'||e.key==='G'){toc();return}
 if(P.demo){
  if(e.key===' '){e.preventDefault();$('#bPlay').click();return}
  if(e.key==='ArrowRight'){if(idx>=CUR.steps.length-1&&ended)go(page+1);else{paused=false;syncPlay();play(idx+1)}return}
  if(e.key==='ArrowLeft'){if(idx===0)go(page-1);else play(idx-1);return}
 }
 if(['ArrowRight','ArrowDown','PageDown',' '].includes(e.key)){e.preventDefault();go(page+1)}
 if(['ArrowLeft','ArrowUp','PageUp'].includes(e.key)){e.preventDefault();go(page-1)}
});
addEventListener('resize',fit);fit();
{const h=location.hash.slice(1).split('.');go(+h[0]||1,+h[1]||0)}
