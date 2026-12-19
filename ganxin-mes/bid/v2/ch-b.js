// 支线 E–G：设备与测试数据、质量分析、统计与 AI 助手。
const TV=[[182.6,5.01,520],[179.4,4.99,610],[185.1,5.02,480],[181.0,5.00,550],[183.3,5.01,590],[178.8,4.98,505],[186.2,5.03,470],[180.5,5.00,560],[184.0,5.02,530],[182.1,4.99,575]];
function lineChart(w,h,pts,o={}){// pts: [x,y]，已换算到画布
 const d='M'+pts.map(p=>p.map(v=>v.toFixed(1)).join(' ')).join('L');
 return `<path class="ln draw" id="${o.id||''}" d="${d}"/>`+(o.dots?pts.map((p,i)=>`<circle class="dot ${o.bad&&o.bad(i)?'bad':''}" cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="3" style="opacity:0;transition:opacity .3s ${(i*0.07).toFixed(2)}s"/>`).join(''):'');
}
/* ---------- E 设备与测试数据 ---------- */
CH.equip={title:'设备与测试数据：点检、自动采集和稼动率归到同一张任务',groups:['工位终端','设备采集','设备管理'],
 build(){
  const st=`<section class="scene on" id="sc-e1"><div class="stn"><div class="ts">${tsTop('2F-05　测试','工位终端','<span><span class="dot"></span>在线</span><span>测试台 ATE-05</span><span class="op">操作者 A0215</span><span>2026-12-22</span>')}
   <div class="tsBody"><div class="pane on" id="eChk" style="padding:16px;gap:14px"><div class="card" style="flex:1;display:flex;flex-direction:column"><b style="font-size:17px">班前点检　ATE-05 测试台</b><div style="font-size:13px;color:#8a8a93;margin-top:4px">点检通过后才能接收测试任务</div>
     <div class="pts" style="margin-top:12px">${['测试台上电自检通过','测试夹具 FX-05 外观完好，探针无弯折','计量校准在有效期内（至 2027-03-15）','防静电腕带与接地检测合格'].map((s,i)=>`<div id="ek${i}"><i></i>${s}</div>`).join('')}</div>
     <button class="btn" id="eOk" style="margin-top:auto">点检完成</button></div>
    <div class="card" style="width:380px;display:flex;flex-direction:column;gap:10px"><b style="font-size:17px">设备信息</b><div class="kv" style="margin-top:0"><span>设备编号</span><b>ATE-05</b><span>采集方式</span><b>RS-232 串口</b><span>测试程序</span><b>TP-K25019 V2.3</b><span>上次保养</span><b>2026-12-01</b><span>状态</span><b id="eSt" style="color:#b26a00">待点检</b></div></div></div>
    <div class="pane" id="eTest" style="padding:16px;gap:14px;flex-direction:column"><div style="display:flex;align-items:center;gap:10px"><b style="font-size:17px">${MO}　060 测试</b><span class="chip" style="background:#e6effb;color:#135fc8;height:26px;font-size:13px;padding:0 10px;border-radius:7px">ATE-05 自动采集</span><span style="margin-left:auto;color:#8a8a93;font-size:14px">已采集 <b id="eN">0</b> / 10</span></div>
     <div class="card" style="padding:4px 10px;flex:1"><table class="mt"><tr><th>序号</th><th class="num">工作电流 mA<br><small>160–200</small></th><th class="num">输出电压 V<br><small>4.95–5.05</small></th><th class="num">绝缘电阻 MΩ<br><small>≥100</small></th><th>结果</th></tr>${TV.map((v,i)=>`<tr id="et${i}"><td>${sn(i)}</td><td class="num"></td><td class="num"></td><td class="num"></td><td></td></tr>`).join('')}</table></div></div></div></div></div></section>`;
  // 炉温曲线
  const W=600,H=230,X=s=>40+s/300*540,Y=c=>H-24-(c-20)/240*(H-40);
  const prof=[];for(let s=0;s<=300;s+=6){let c=s<90?25+s*1.6:s<180?169+(s-90)*.25:s<225?191.5+(s-180)*1.15:s<240?243-(s-225)*.3:238.5-(s-240)*2.6;prof.push([X(s),Y(Math.max(c,40))])}
  const oven=pane('eOven',`<div class="czH"><h3>回流焊炉温曲线　2F-02</h3>${chip('OPC UA 采集','bl')}<span class="s">按批次自动关联　批号 ${LOT}　12-21 09:40</span></div>
   <div style="display:flex;gap:10px;flex:1;min-height:0"><div class="ccard pad" style="flex:1"><svg class="ch" viewBox="0 0 ${W} ${H}" style="width:100%">
    ${[50,100,150,200,250].map(c=>`<path class="ax" d="M40 ${Y(c)}H${W-20}"/><text x="34" y="${Y(c)+3}" text-anchor="end">${c}</text>`).join('')}
    <path class="lim" d="M40 ${Y(250)}H${W-20}M40 ${Y(235)}H${W-20}"/><text x="${W-22}" y="${Y(250)-4}" text-anchor="end" fill="#e5484d">峰值上限 250</text><text x="${W-22}" y="${Y(235)+12}" text-anchor="end" fill="#e5484d">峰值下限 235</text>
    ${['预热','恒温','回流','冷却'].map((z,i)=>`<text x="${X([45,135,205,270][i])}" y="${H-6}" text-anchor="middle">${z}</text>`).join('')}
    ${lineChart(W,H,prof,{id:'eLine'})}</svg></div>
    <div style="width:250px;display:flex;flex-direction:column;gap:8px">${[['峰值温度','243.0 ℃','235–250'],['液相线以上时间','62 秒','45–75'],['恒温区时长','90 秒','60–120'],['链速','78 cm/min','设定值']].map(r=>`<div class="ccard pad"><small style="color:#8a8a93">${r[0]}</small><div style="font-size:19px;font-weight:700">${r[1]}</div><small style="color:#1f9d5c">规格 ${r[2]}　合格</small></div>`).join('')}</div></div>`,1);
  const eq=[['2F-02','回流焊炉','OPC UA','运行',86],['2F-03','阻抗测试仪','文件','故障',61],['2F-04','程序灌装器','串口','运行',74],['2F-05','测试台 ATE-05','串口','运行',81],['2F-06','三防涂覆机','网口','待机',58],['3F-02','温循试验箱','网口','运行',92]];
  const dev=pane('eDev',`<div class="czH"><h3>设备状态</h3><span class="s">今日 08:00 至 14:00</span><span class="r">${chip('运行 4','ok')}${chip('待机 1')}${chip('故障 1','da')}</span></div>
   <div class="ccard">${ctable([['编号',56],['设备',110],['采集',64],['状态',70],['稼动率'],['点检',60],['保养到期',80]],eq.map((e,i)=>`<tr id="ed${i}" class="${e[3]==='故障'?'bad':''}"><td>${e[0]}</td><td>${e[1]}</td><td>${e[2]}</td><td id="es${i}">${chip(e[3],e[3]==='运行'?'ok':e[3]==='故障'?'da':'')}</td><td><div class="bars"><div class="b" style="grid-template-columns:1fr 40px"><div class="tr"><i class="${e[4]<65?'wa':''}" style="width:${e[4]}%"></i></div><em>${e[4]}%</em></div></div></td><td>${chip('已点检','ok')}</td><td>${['01-05','12-28','01-12','01-01','12-26','01-20'][i]}</td></tr>`).join(''))}</div>
   <div class="ccard pad" id="eWx" style="opacity:.3;transition:opacity .4s"><h4>维修工单　WX2612-031<span class="s">2F-03 阻抗测试仪　报警 E-217 测试数据文件未生成</span></h4><div class="flow" style="margin-top:12px">${['自动报修','设备员接单','维修','试测验证','恢复运行'].map((s,i)=>`<span id="ew${i}"><i></i>${s}</span>${i<4?`<em id="ewe${i}"></em>`:''}`).join('')}</div></div>`);
  return st+`<section class="scene" id="sc-e2">${czShell({nav:'设备',crumb:['设备','采集与状态'],user:['设','设备员'],body:oven+dev,toast:'eToast'})}</section>`},
 steps:[
 {g:0,l:'班前点检',who:['操作者','2F-05 工位终端','MES 工位端'],h:'点检通过，工位才能接收任务',p:'测试工位开班先做点检：测试台自检、夹具、计量校准有效期、防静电。任一项不通过，工位不能接收任务，并自动报修。',was:'纸质点检表挂在设备旁，填写与否无人核对。',next:'测试数据自动采集',dur:8000,
  async run(t){show('sc-e1');$('#eChk').classList.add('on');$('#eTest').classList.remove('on');await t.wait(900);for(let i=0;i<4;i++){await t.click('#ek'+i,500);$('#ek'+i).classList.add('ok')}await t.click('#eOk');$('#eSt').textContent='可用';$('#eSt').style.color='#1f9d5c';await t.wait(1000)}},
 {g:0,l:'测试采集',who:['测试台 ATE-05','串口 RS-232','MES 工位端'],h:'测试数据逐件自动进入随工单',p:'MES 通过串口读取测试台结果，逐件写入随工单 060 行，自动对照上下限判定。操作者不再抄写测试值。',was:'测试值抄在纸上或存在测试台本机，与产品序号对不上。',next:'回流焊炉温曲线',dur:10000,
  async run(t){show('sc-e1');$('#eChk').classList.remove('on');$('#eTest').classList.add('on');await t.wait(700);
   for(let i=0;i<10;i++){const r=$('#et'+i).children;const v=TV[i];r[1].textContent=v[0].toFixed(1);r[2].textContent=v[1].toFixed(2);r[3].textContent=v[2];r[4].innerHTML='<b style="color:#1f9d5c">合格</b>';$('#et'+i).classList.add('add');$('#eN').textContent=i+1;await t.wait(380)}await t.wait(1000)}},
 {g:1,l:'炉温曲线',who:['工艺员','办公电脑','MES 设备'],h:'设备过程数据按批次关联',p:'回流焊炉通过 OPC UA 上传炉温曲线，MES 按过站时间关联到批次。峰值温度、液相线以上时间等关键参数自动对照工艺规格。',was:'炉温曲线留在设备电脑中，与批次没有对应关系。',next:'设备状态与维修',dur:8000,
  async run(t){show('sc-e2');showP('eOven','eDev');await t.wait(300);$('#eLine').classList.add('on');await t.wait(3800)}},
 {g:2,l:'状态维修',who:['设备员','办公电脑','MES 设备'],h:'设备故障自动报修，修复后试测验证',p:'设备状态和稼动率按采集数据统计。阻抗测试仪报警后自动生成维修工单，设备员接单维修，试测通过才恢复运行。',was:'故障靠电话报修，维修时长和原因没有记录。',next:'本段结束',dur:10000,
  async run(t){show('sc-e2');showP('eDev','eOven');await t.wait(800);await t.move('#ed1',900);$('#eWx').style.opacity=1;for(let i=0;i<5;i++){await t.wait(650);$('#ew'+i).classList.add('ok');if(i<4)$('#ewe'+i).classList.add('ok')}
   $('#es1').innerHTML=chip('运行','ok');$('#ed1').classList.remove('bad');await t.toast('#eToast','2F-03 恢复运行','维修 38 分钟　原因：数据文件目录权限被修改　已试测 1 件合格',3000)}}
 ]};

/* ---------- F 质量分析 ---------- */
const XB=[181.2,182.0,180.6,181.8,182.4,181.1,180.9,182.2,181.5,180.8,181.9,182.6,181.3,180.7,181.6,182.1,181.0,181.4,181.9,182.3,182.8,183.4,183.9,184.5,185.2];
CH.spc={title:'质量分析：检验与测试数据自动形成合格率、缺陷分布和 SPC',groups:['质量看板','SPC 与预警'],
 build(){
  const fp=[['入厂检验',99.2],['检验1',98.4],['检验2',96.1],['检验3',99.0],['一致性检验',100]];
  const pa=[['点胶溢出',11],['三防漏涂',6],['焊点空洞',4],['标识模糊',2],['紧固件松动',1]];
  const dash=pane('fDash',`<div class="czH"><h3>质量分析</h3><span class="s">12 月　K25019　共 18 批 180 件</span><span class="r">${chip('按工序','pu')}${chip('按产品')}${chip('按班组')}</span></div>
   <div style="display:flex;gap:10px"><div class="ccard pad" style="flex:1"><h4>一次合格率<span class="s">按检验工序</span></h4><div class="bars" style="margin-top:12px">${fp.map((r,i)=>`<div class="b"><span>${r[0]}</span><div class="tr"><i class="${r[1]<97?'wa':'ok'}" data-w="${(r[1]-90)*10}"></i></div><em>${r[1]}%</em></div>`).join('')}</div></div>
   <div class="ccard pad" style="flex:1"><h4>缺陷分布<span class="s">共 24 项</span></h4><div class="bars" style="margin-top:12px">${pa.map(r=>`<div class="b"><span>${r[0]}</span><div class="tr"><i class="${r[0]==='点胶溢出'?'da':''}" data-w="${r[1]/11*100}"></i></div><em>${r[1]}</em></div>`).join('')}</div></div></div>
   <div class="ccard pad" style="display:flex;gap:26px">${[['检验记录','1,286 条'],['过站照片','2,904 张'],['测试数据','5,400 项'],['不合格品评审','24 单　平均关闭 1.6 天']].map(r=>`<div><small style="color:#8a8a93">${r[0]}</small><div style="font-size:18px;font-weight:700">${r[1]}</div></div>`).join('')}</div>`,1);
  const W=640,H=230,X=i=>46+i*(W-70)/24,Y=v=>H-26-(v-177)/(188-177)*(H-46);
  const pts=XB.map((v,i)=>[X(i),Y(v)]);
  const spc=pane('fSpc',`<div class="czH"><h3>SPC　060 测试　工作电流</h3>${chip('X̄-R 图','pu')}<span class="s">每批 5 件为一组，共 25 组　规格 160–200 mA</span></div>
   <div style="display:flex;gap:10px;flex:1;min-height:0"><div class="ccard pad" style="flex:1"><svg class="ch" viewBox="0 0 ${W} ${H}" style="width:100%">${[178,180,182,184,186].map(v=>`<path class="ax" d="M46 ${Y(v)}H${W-20}"/><text x="40" y="${Y(v)+3}" text-anchor="end">${v}</text>`).join('')}
    <path class="lim" d="M46 ${Y(184.9)}H${W-20}M46 ${Y(178.3)}H${W-20}"/><path class="cl" d="M46 ${Y(181.6)}H${W-20}"/><text x="${W-22}" y="${Y(184.9)-4}" text-anchor="end" fill="#e5484d">UCL 184.9</text><text x="${W-22}" y="${Y(181.6)-4}" text-anchor="end" fill="#30a46c">CL 181.6</text><text x="${W-22}" y="${Y(178.3)+12}" text-anchor="end" fill="#e5484d">LCL 178.3</text>
    <rect id="fBand" x="${X(18)-8}" y="10" width="${X(24)-X(18)+16}" height="${H-34}" rx="6" fill="rgba(229,72,77,.07)" stroke="#e5484d" stroke-dasharray="3 3" style="opacity:0;transition:opacity .4s"/>
    ${lineChart(W,H,pts,{id:'fLine',dots:1,bad:i=>i>=18})}</svg></div>
    <div style="width:250px;display:flex;flex-direction:column;gap:8px"><div class="ccard pad"><small style="color:#8a8a93">过程能力</small><div style="font-size:19px;font-weight:700">Cpk 1.42</div></div>
     <div class="ccard pad" id="fAl" style="opacity:.2;transition:opacity .4s;box-shadow:0 0 0 1.5px #e5484d"><h4 style="color:#e5484d">${ICON.alert.replace('<svg','<svg style="width:15px;height:15px;stroke:#e5484d;fill:none;stroke-width:1.8"')}判异预警</h4><p style="font-size:11.5px;line-height:1.6;color:#3f3f46;margin-top:4px">第 19–25 组连续 7 点上升，第 25 组超出上控制限。产品仍在规格内，过程出现趋势性变化。</p></div>
     <div class="ccard pad" id="fTask" style="opacity:.2;transition:opacity .4s"><h4>纠正措施<span class="s">CA2612-009</span></h4><div style="font-size:11.5px;line-height:1.8;color:#3f3f46;margin-top:4px"><div>设备员：检查 ATE-05 供电模块</div><div>工艺员：复核测试程序 TP-K25019</div><div>期限 12-26</div></div><span class="cbtn" id="fGo" style="margin-top:8px">派发</span></div></div></div>`);
  return `<section class="scene on" id="sc-f">${czShell({nav:'质量',crumb:['质量','质量分析'],user:['质','质量经理'],body:dash+spc,toast:'fToast'})}</section>`},
 steps:[
 {g:0,l:'合格率',who:['质量经理','办公电脑','MES 质量'],h:'检验记录自动汇总为一次合格率和缺陷分布',p:'每次检验提交即入库，按工序、产品、班组统计一次合格率。缺陷按类型排序，点胶溢出是本月首要问题。',was:'月底手工汇总检验记录，数据滞后一个月。',next:'SPC 控制图',dur:8000,
  async run(t){showP('fDash','fSpc');await t.wait(300);$$('#fDash .tr i').forEach(i=>i.style.width=i.dataset.w+'%');await t.wait(2200);await t.move('#fDash .bars .b:nth-child(1) .tr',900);await t.wait(1500)}},
 {g:1,l:'控制图',who:['质量经理','办公电脑','MES 质量'],h:'测试数据形成 X̄-R 控制图，自动判异',p:'060 测试的工作电流按批次分组画出控制图。系统按判异规则检测，发现连续 7 点上升，在超出规格之前发出预警。',was:'测试数据散落在测试台，无法做过程能力分析。',next:'预警处置',dur:10000,
  async run(t){showP('fSpc','fDash');await t.wait(300);$('#fLine').classList.add('on');$$('#fSpc circle.dot').forEach(c=>c.style.opacity=1);await t.wait(2600);$('#fBand').style.opacity=1;$('#fAl').style.opacity=1;await t.move('#fBand',900);await t.wait(1800)}},
 {g:1,l:'预警处置',who:['质量经理','办公电脑','MES 质量'],h:'预警转为纠正措施，派发到责任人',p:'预警生成纠正措施单，指定设备员和工艺员及完成期限。关闭前需上传验证数据，结果计入质量看板。',was:'异常靠经验发现，整改无跟踪。',next:'本段结束',dur:8000,
  async run(t){showP('fSpc','fDash');$('#fLine').classList.add('on');$$('#fSpc circle.dot').forEach(c=>c.style.opacity=1);$('#fBand').style.opacity=1;$('#fAl').style.opacity=1;$('#fTask').style.opacity=1;await t.wait(800);await t.click('#fGo');
   await t.toast('#fToast','纠正措施已派发','CA2612-009　设备员 S0301、工艺员 G0105　期限 12-26',3000)}}
 ]};

/* ---------- G 统计、成本与 AI 助手 ---------- */
CH.report={title:'统计与 AI 助手：工时按工序归集，管理者用对话掌握车间',groups:['工时与指标','AI 助手'],
 build(){
  const act=[31,83,20,41,30,63,52,19,46,21,94,20,300,31,20,29,10];
  const lab=pane('gLab',`<div class="czH"><h3>工时统计　${MO}</h3><span class="s">10 件　按报工事件归集</span><span class="r"><span class="cbtn" id="gSend">回传金蝶</span></span></div>
   <div style="display:flex;gap:10px;flex:1;min-height:0"><div class="ccard pad" style="flex:1;overflow:hidden"><div style="display:grid;grid-template-columns:76px 1fr 64px;font-size:10.5px;color:#8a8a93;margin-bottom:4px"><span>工序</span><span><i style="display:inline-block;width:10px;height:8px;background:#d9cffb;border-radius:2px"></i> 标准　<i style="display:inline-block;width:10px;height:8px;background:#5b35e0;border-radius:2px"></i> 实际</span><span style="text-align:right">实际/分</span></div>
    ${ROUTE.map((r,i)=>{const s=STD[i]*10,a=act[i];return `<div style="display:grid;grid-template-columns:76px 1fr 64px;align-items:center;height:22px;font-size:11px"><span>${no(i)} ${SHORT[i]}</span><div style="position:relative;height:10px"><i style="position:absolute;left:0;top:0;height:4px;border-radius:2px;background:#d9cffb;width:${s/300*100}%"></i><i class="ga" data-w="${a/300*100}" style="position:absolute;left:0;top:5px;height:4px;border-radius:2px;background:${a>s*1.08?'#f5a524':'#5b35e0'};width:0;transition:width .9s ${(i*.04).toFixed(2)}s"></i></div><span style="text-align:right;font-variant-numeric:tabular-nums">${a}</span></div>`}).join('')}</div>
   <div style="width:250px;display:flex;flex-direction:column;gap:8px">${[['标准工时','895 分钟'],['实际工时','910 分钟'],['返修工时','6 分钟　单列'],['偏差较大','装配 +4%　三防 +4%']].map(r=>`<div class="ccard pad"><small style="color:#8a8a93">${r[0]}</small><div style="font-size:18px;font-weight:700">${r[1]}</div></div>`).join('')}
    <div class="ccard pad" id="gErp" style="opacity:.25;transition:opacity .4s"><small style="color:#8a8a93">金蝶回执</small><div style="font-size:12px;margin-top:4px;line-height:1.6">完工汇报 RP2612-0219<br>工时 15.2 小时　合格 10 件</div></div></div></div>`,1);
  const kpi=pane('gKpi',`<div class="czH"><h3>运行指标</h3><span class="s">12 月 1 日至 23 日　验收口径</span></div>
   <div style="display:flex;gap:10px">${[['工单闭环率','98.6','%','到期 71 单，闭环 70 单','MO2612-0029 入库回执待金蝶过账'],['报工及时率','97.2','%','应报 1,206 次，及时 1,172 次','超时多在夜班交接'],['追溯准确率','100','%','盲抽 40 件，正反向全部正确','质量部门 12-20 抽查']].map((k,i)=>`<div class="ccard pad" style="flex:1"><small style="color:#8a8a93">${k[0]}</small><div style="font-size:34px;font-weight:700;color:#5b35e0;font-variant-numeric:tabular-nums"><span class="gk" data-v="${k[1]}">0</span><span style="font-size:16px">${k[2]}</span></div><div style="font-size:11.5px;color:#3f3f46">${k[3]}</div><div style="font-size:11px;color:#8a8a93;margin-top:4px">${k[4]}</div></div>`).join('')}</div>
   <div class="ccard pad"><h4>口径</h4><div style="font-size:11.5px;color:#3f3f46;line-height:1.8;margin-top:4px"><div>工单闭环率：报工完整、质检放行、入库与金蝶对账一致的到期工单 ÷ 应结工单</div><div>报工及时率：约定时限内提交的报工次数 ÷ 应报工次数</div><div>追溯准确率：正反向核对均正确的抽检样本 ÷ 抽检样本总数</div></div></div>`);
  const ai=pane('gAi',now('2026-12-23　16:20 更新','<b>3</b>件事值得关注',nrow('exec','',MO+'　110 装配作业中','已完成 10 道工序，007 返修复检合格','')+nrow('alert','wa','060 测试工作电流趋势上升','纠正措施 CA2612-009 期限 12-26','')+nrow('mat','','MO2612-0039 已齐套','12-24 08:30 首道开工',''))
   +`<div class="czH"><h3>在制订单</h3></div><div class="ccard">${ctable([['订单',104],['产品',200],['当前工序',110],['进度',150],['计划完工']],
   `<tr><td class="lnk">${MO}</td><td>${MODEL} ${PROD}</td><td>110 装配</td><td><div class="bars"><div class="b" style="grid-template-columns:1fr 36px"><div class="tr"><i style="width:59%"></i></div><em>10/17</em></div></div></td><td>12-30</td></tr>
   <tr><td class="lnk">MO2612-0034</td><td>${MODEL} ${PROD}</td><td>070 三防</td><td><div class="bars"><div class="b" style="grid-template-columns:1fr 36px"><div class="tr"><i style="width:35%"></i></div><em>6/17</em></div></div></td><td>12-24</td></tr>
   <tr><td class="lnk">MO2612-0039</td><td>${MODEL} ${PROD}</td><td>待开工</td><td><div class="bars"><div class="b" style="grid-template-columns:1fr 36px"><div class="tr"><i style="width:0"></i></div><em>0/17</em></div></div></td><td>01-05</td></tr>`)}</div>`,1);
  return `<section class="scene on" id="sc-g">${czShell({nav:'看板',crumb:['看板','工时与指标'],user:['车','车间负责人'],body:lab+kpi,toast:'gToast'})}</section>`+
   `<section class="scene" id="sc-g2">${czShell({nav:'工作台',crumb:['工作台'],user:['车','车间负责人'],body:ai,ai:'gA',toast:'gToast2'})}</section>`},
 steps:[
 {g:0,l:'工时归集',who:['计划员　财务','办公电脑','MES 看板'],h:'工时按工序归集，与标准工时对比',p:'每次报工记录起止时间，按工序汇总成实际工时，与标准工时并列。返修工时单列。完工后工时随完工汇报回传金蝶，财务按订单取数。',was:'工时靠估算，成本核算缺少依据。',next:'运行指标',dur:9000,
  async run(t){show('sc-g');showP('gLab','gKpi');await t.wait(300);$$('#gLab .ga').forEach(i=>i.style.width=i.dataset.w+'%');await t.wait(2400);await t.click('#gSend');$('#gErp').style.opacity=1;await t.toast('#gToast','已回传金蝶','完工汇报 RP2612-0219　工时 15.2 小时　合格 10 件',2600)}},
 {g:0,l:'运行指标',who:['生产经理　信息化','办公电脑','MES 看板'],h:'验收三项指标每天自动计算',p:'工单闭环率、报工及时率和追溯准确率按约定口径每日计算，可下钻到具体工单和报工记录。试运行期间按此口径验收。',was:'没有统一口径，指标靠抽查估计。',next:'AI 助手',dur:7000,
  async run(t){show('sc-g');showP('gKpi','gLab');for(const e of $$('.gk')){await t.num(e,parseFloat(e.dataset.v),700,1)}await t.wait(2200)}},
 {g:1,l:'问进度',who:['车间负责人','办公电脑','MES 工作台　AI 助手'],h:'用一句话问订单进度和风险',p:'AI 助手用提问人的权限查询生产任务、工位状态和检验记录，回答里列出依据。它只读数据，不替人做决定。',was:'逐个打电话问工位、翻看板，再自己估算。',next:'AI 起草操作，人确认',dur:14000,
  async run(t){show('sc-g2');await t.wait(800);await t.ask('gA',MO+' 现在到哪了？能按 12-30 完工吗？');await t.think('gA',['查询生产任务 '+PT,'读取 17 道工序实时状态','读取检验与不合格品记录','按标准工时计算剩余时间']);
   await t.say('gA',`当前在 <b>110 装配</b>（3F-01），已完成 10 道工序。007 号点胶溢出已返修，复检合格并归队。<br>剩余 7 道工序标准工时约 <b>6.3 小时</b>，加上 130 环境应力筛选 5 小时，预计 <b>12-28</b> 完工，可按期。<br>需注意：120 检验3 排在 12-26，当天检验员 Q0102 另有 2 批任务。<div class="src"><span>生产任务 ${PT}</span><span>工位 3F-01</span><span>NCR2612-0007</span><span>检验排班</span></div>`);await t.wait(2600)}},
 {g:1,l:'确认操作',who:['车间负责人','办公电脑','MES 工作台　AI 助手'],h:'AI 起草操作，执行前由人确认',p:'助手可以起草提醒、派工调整等操作，但每一项写操作都要提问人点“确认”才执行，并记入操作日志。',was:'口头交代，执行情况无记录。',next:'本段结束',dur:11000,
  async run(t){show('sc-g2');await t.ask('gA','帮我提醒 1F-QC，12-26 先检 0037');await t.think('gA',['核对你的派工权限','生成检验排序调整']);
   await t.say('gA',`我起草了一项操作，确认后执行：<div class="act"><b style="color:#18181b">调整检验排序</b><div style="color:#52525b;margin-top:2px">1F-QC　12-26　${MO} 120 检验3 排第 1 位，向检验员 Q0102 推送提醒</div><div class="r2"><span class="cbtn" id="gOk">确认</span><span class="cbtn g">取消</span></div></div>`);
   await t.click('#gOk');$('#gOk').parentNode.innerHTML='<span class="chip ok">已执行　16:24</span>';await t.toast('#gToast2','已推送提醒','1F-QC 检验员 Q0102　操作人：车间负责人（经 AI 助手起草）',3000)}}
 ]};
