// 支线 A–D：工艺与基础数据、齐套与排产、不合格品处置、追溯。
const pane=(id,html,on)=>`<div id="${id}" ${on?'':'hidden'} style="display:flex;flex-direction:column;gap:10px;height:100%;min-height:0">${html}</div>`;
const fld=(l,v,cls='ro',id='')=>`<div class="fld"><label>${l}</label><span class="${cls}" ${id?`id="${id}"`:''}>${v}</span></div>`;
const docMini=(pins,extra='')=>`<div style="position:relative;width:100%;aspect-ratio:1200/917;border-radius:8px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.08)"><img src="${IMG.doc}" style="width:100%;height:100%;display:block">${pins.map((p,i)=>`<span class="pin on ${p[3]||''}" style="left:${p[0]}%;top:${p[1]}%;width:20px;height:20px;margin:-10px 0 0 -10px;font-size:10px">${i+1}</span>`).join('')}${extra}</div>`;
const showP=(...ids)=>ids.forEach((id,i)=>{const e=$('#'+id);if(e)e.hidden=i>0});

/* ---------- A 工艺与基础数据 ---------- */
CH.craft={title:'工艺与基础数据：工艺规程受控，换版后自动推送到工位',groups:['工艺规程','工序与标准','换版控制'],
 build(){
  const list=pane('aList',`<div class="czH"><h3>工艺规程</h3><span class="s">与 PLM 同步，工位只读引用</span><span class="r"><span class="cbtn g">从 PLM 同步</span><span class="cbtn">新建</span></span></div>
   <div class="ccard">${ctable([['规程编号',170],['产品',210],['版本',52],['工序',48],['页数',48],['来源',60],['生效日期',90],['状态']],
   `<tr id="a0"><td class="lnk">${DOC}</td><td>${MODEL} ${PROD}</td><td>V1.0</td><td>17</td><td>22</td><td>PLM</td><td>2026-09-20</td><td>${chip('现行','ok')}</td></tr>
   <tr><td class="lnk">Q/GX.K24107.PC.02</td><td>K24107 电源转换组件</td><td>V2.1</td><td>14</td><td>18</td><td>PLM</td><td>2026-07-02</td><td>${chip('现行','ok')}</td></tr>
   <tr><td class="lnk">Q/GX.K25003.PC.01</td><td>K25003 信号调理板</td><td>V1.3</td><td>12</td><td>15</td><td>PLM</td><td>2026-10-11</td><td>${chip('现行','ok')}</td></tr>
   <tr><td class="lnk">Q/GX.K25011.PC.01</td><td>K25011 接口转接组件</td><td>V1.0</td><td>11</td><td>13</td><td>PLM</td><td>2026-11-28</td><td>${chip('会签中','wa')}</td></tr>
   <tr><td class="lnk">Q/GX.K23088.PC.04</td><td>K23088 采集控制单元</td><td>V3.0</td><td>19</td><td>26</td><td>PLM</td><td>2025-12-15</td><td>${chip('已作废')}</td></tr>`)}</div>
   <div class="ccard pad" style="display:flex;gap:28px"><div><small style="color:#8a8a93">现行规程</small><div style="font-size:22px;font-weight:700">38</div></div><div><small style="color:#8a8a93">工序标准工时</small><div style="font-size:22px;font-weight:700">512 条</div></div><div><small style="color:#8a8a93">检验标准</small><div style="font-size:22px;font-weight:700">146 项</div></div><div><small style="color:#8a8a93">本月换版</small><div style="font-size:22px;font-weight:700">3 次</div></div></div>`,1);
  const det=pane('aDet',`<div class="czH"><h3>${DOC}　V1.0</h3>${chip('现行','ok')}<span class="s">${MODEL} ${PROD}　共 22 页</span><span class="r"><span class="chip pu" id="aT0">工序与标准工时</span><span class="chip" id="aT1">检验标准</span><span class="chip">版本记录</span></span></div>
   <div style="display:flex;gap:10px;flex:1;min-height:0"><div class="ccard" style="flex:1;overflow:hidden" id="aOps">${ctable([['工序',44],['工序名称',100],['工位',56],['文档页',52],['标准工时',64,1],['拍照',38],['检验']],ROUTE.map((r,i)=>`<tr id="ao${i}"><td>${no(i)}</td><td>${r[0]}</td><td>${r[1]}</td><td>${[1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20][i]}</td><td class="num">${STD[i]} 分</td><td>${r[2]?'<span class="ic-cam"></span>':''}</td><td>${/检验/.test(r[0])?'专检':'自检'}</td></tr>`).join(''),'sm')}</div>
   <div class="ccard" style="flex:1;overflow:hidden;display:none" id="aStd">${ctable([['检验工序',80],['检验项',190],['类型',50],['判定',90],['抽样']],
    `<tr><td>030 入厂检验</td><td>外观、型号与焊点</td><td>实物</td><td>合格/超差</td><td>全检</td></tr><tr><td>080 检验1</td><td>三防涂覆均匀，无漏涂</td><td>实物</td><td>合格/超差</td><td>全检</td></tr><tr id="as0" class="hi"><td>100 检验2</td><td>点胶位置与图 7 一致，共 4 处</td><td>实物</td><td>合格/超差</td><td>全检</td></tr><tr class="hi"><td>100 检验2</td><td>胶体无漏点，无溢出到相邻器件</td><td>实物</td><td>合格/超差</td><td>全检</td></tr><tr class="hi"><td>100 检验2</td><td>照片清晰，序号与随工单一致</td><td>记录</td><td>合格/补正</td><td>全检</td></tr><tr><td>120 检验3</td><td>装配完整，紧固件到位</td><td>实物</td><td>合格/超差</td><td>全检</td></tr><tr><td>140 一致性检验</td><td>功能与性能按检验规程</td><td>实物</td><td>合格/超差</td><td>抽检</td></tr>`,'sm')}
    <div style="padding:8px 10px;font-size:11.5px;color:#52525b;border-top:1px solid rgba(0,0,0,.06)">“实物”项不合格计超差，转不合格品评审；“记录”项不合格只做资料补正，不计超差。</div></div>
   <div class="ccard pad" style="width:330px;flex:none;display:flex;flex-direction:column;gap:8px" id="aPrev"><h4>090　点胶加固<span class="s">2F-09</span></h4>${docMini(PINS)}
    <div class="flds" style="grid-template-columns:1fr 1fr">${fld('操作文档','第 13 页　图 7')}${fld('标准工时','4.5 分钟/件')}${fld('拍照要求','逐件，10 张/批')}${fld('辅料','胶粘剂 GD-414')}</div></div></div>`);
  const ver=`<div id="aVer" hidden style="position:absolute;inset:10px;background:#fff;border-radius:12px;box-shadow:0 0 0 1px rgba(0,0,0,.06),0 24px 48px -16px rgba(0,0,0,.3);padding:14px 16px;display:flex;flex-direction:column;gap:10px;z-index:5">
   <div class="czH"><h3>换版评审　${DOC}　V1.0 → V1.1</h3>${chip('PLM 推送','bl')}<span class="s">变更单 ECN-2612-014</span></div>
   <div style="display:flex;gap:14px"><div style="flex:1"><div style="font-size:11.5px;color:#8a8a93;margin-bottom:4px">V1.0　第 13 页图 7　点胶 4 处</div>${docMini(PINS)}</div><div style="flex:1"><div style="font-size:11.5px;color:#8a8a93;margin-bottom:4px">V1.1　第 13 页图 7　点胶 5 处</div>${docMini([...PINS,[63,64,'',' nw']])}</div>
    <div style="width:250px;display:flex;flex-direction:column;gap:10px"><div class="ccard pad" style="box-shadow:0 0 0 1px rgba(0,0,0,.08)"><h4>变更内容</h4><p style="font-size:11.5px;color:#52525b;line-height:1.6;margin-top:4px">图 7 新增第 5 处点胶，位于中部电容组；点胶工序标准工时 4.5 → 5.0 分钟/件；检验2 检验项同步改为 5 处。</p></div>
    <div class="ccard pad" style="box-shadow:0 0 0 1px rgba(0,0,0,.08)"><h4>会签</h4><div class="flow" id="aFlow" style="margin-top:8px;flex-direction:column;align-items:flex-start;gap:6px"><span id="af0"><i></i>工艺　编制</span><span id="af1"><i></i>质量　会签</span><span id="af2"><i></i>生产　批准</span></div></div>
    <span class="cbtn dis" id="aGo" style="justify-content:center;height:32px">生效</span></div></div>
   <div class="ccard pad" id="aRule" style="box-shadow:0 0 0 1px rgba(0,0,0,.08);opacity:.25;transition:opacity .4s"><h4>生效规则</h4><div style="display:flex;gap:10px;margin-top:6px;font-size:11.5px">${[['MO2612-0037','已开工，沿用 V1.0 至完工','pu'],['MO2612-0039 起','新任务按 V1.1 编制','ok'],['2F-09、1F-QC','工位终端推送换版提醒','bl']].map(r=>`<div style="flex:1;background:#fafafa;border-radius:8px;padding:8px 10px"><b>${r[0]}</b><div style="color:#52525b;margin-top:2px">${r[1]}</div></div>`).join('')}</div></div></div>`;
  return `<section class="scene on" id="sc-a">${czShell({nav:'工艺',crumb:['工艺','工艺规程'],user:['工','工艺员'],body:list+det+ver,toast:'aToast'})}</section>`},
 steps:[
 {g:0,l:'规程台账',who:['工艺员','办公电脑','MES 工艺'],h:'工艺规程从 PLM 同步，集中受控',p:'工艺规程在 PLM 编制和批准，MES 同步现行版本，工位只读引用。作废版本保留，不能再被新任务选用。',was:'纸质工艺规程按份发放到班组，旧版回收靠人工核对。',next:'查看工序与标准工时',dur:6500,
  async run(t){showP('aList','aDet');await t.wait(1200);await t.move('#a0',900);$('#a0').classList.add('sel');await t.click('#a0 .lnk');showP('aDet','aList');await t.wait(500)}},
 {g:1,l:'工序工时',who:['工艺员','办公电脑','MES 工艺'],h:'每道工序带操作文档页、标准工时和拍照要求',p:'17 道工序逐行维护工位、文档页、单件标准工时和拍照要求。编制生产任务时一次带出，报工工时与标准工时自动对比。',was:'随工单“工时定额”一栏多为空白，工时无法按工序核算。',next:'检验标准',dur:9000,
  async run(t){showP('aDet','aList');$('#aOps').style.display='';$('#aStd').style.display='none';await t.wait(800);await t.move('#ao8',900);$('#ao8').classList.add('sel');await t.wait(2600);await t.move('#aPrev',900);await t.wait(1600)}},
 {g:1,l:'检验标准',who:['质量工程师','办公电脑','MES 工艺'],h:'检验项区分“实物”和“记录”',p:'检验标准与工序绑定。实物项不合格计超差并评审；记录项不合格只做资料补正，避免把照片不清误判为产品超差。',was:'检验依据分散在检验规程中，专检栏只记数量。',next:'PLM 换版',dur:8000,
  async run(t){showP('aDet','aList');$('#ao8').classList.add('sel');await t.click('#aT1');$('#aT1').className='chip pu';$('#aT0').className='chip';$('#aOps').style.display='none';$('#aStd').style.display='';await t.wait(800);await t.move('#as0',900);await t.wait(3200)}},
 {g:2,l:'换版生效',who:['工艺、质量、生产','办公电脑','MES 工艺'],h:'PLM 换版，在制按旧版完工，新任务用新版',p:'PLM 推送 V1.1 后，MES 列出差异，三方会签生效。已开工的订单沿用旧版至完工，新订单自动用新版，相关工位收到换版提醒。',was:'换版靠发文通知，现场可能同时存在新旧两版图纸。',next:'本段结束',dur:15000,
  async run(t){showP('aDet','aList');await t.toast('#aToast','PLM 推送新版本','Q/GX.K25019.PC.01 V1.1　变更单 ECN-2612-014',2200);clearToasts();$('#aVer').hidden=false;await t.wait(1600);
   for(let i=0;i<3;i++){await t.wait(700);$('#af'+i).classList.add('ok')}$('#aGo').className='cbtn';await t.click('#aGo');$('#aRule').style.opacity=1;await t.wait(600);
   await t.toast('#aToast','V1.1 已生效','在制 MO2612-0037 沿用 V1.0；2F-09、1F-QC 终端已收到换版提醒',3400)}}
 ]};

/* ---------- B 齐套与排产 ---------- */
const BOM=[['印制板组件','K25019-PCB',10,10,30,0],['主控芯片','GX-MCU-32',10,10,40,0],['存储芯片','FM25V20',10,10,24,0],['纽扣电池','CR2032',10,12,60,0],['矩形连接器','J30J-15ZKP',10,6,20,4],['外壳组件','K25019-KT',10,10,18,0],['胶粘剂','GD-414',1,2,6,0],['三防漆','1B31',1,1,4,0]];
CH.kit={title:'齐套与排产：缺料在下达前拦住，配送到线边后再开工',groups:['计划工作台','齐套与配送','排产'],
 build(){
  const home=pane('bHome',now('2026-12-19　16:10 更新','<b>2</b>件事需要你处理',nrow('alert','wa','MO2612-0039　齐套检查未通过','矩形连接器 J30J-15ZKP 缺 4 件，计划 12-24 开工','<span class="cbtn" id="bOpen">处理</span>','bR0')+nrow('qual','da','NCR2612-0007　待评审',MO+'　007 号点胶溢出，检验2 判超差','<span class="cbtn g">查看</span>'))
   +`<div class="czH"><h3>本周计划</h3><span class="s">12-21 至 12-27　按计划开工排序</span></div><div class="ccard">${ctable([['订单',104],['产品',210],['数量',48],['计划开工',86],['齐套',80],['状态']],
   `<tr><td class="lnk">${MO}</td><td>${MODEL} ${PROD}</td><td>10</td><td>12-21</td><td>${chip('齐套','ok')}</td><td>${chip('生产中','bl')}</td></tr><tr><td class="lnk">MO2612-0039</td><td>${MODEL} ${PROD}</td><td>10</td><td>12-24</td><td id="bK0">${chip('缺 1 项','wa')}</td><td>${chip('待下达')}</td></tr><tr><td class="lnk">MO2612-0041</td><td>K24107 电源转换组件</td><td>20</td><td>12-26</td><td>${chip('齐套','ok')}</td><td>${chip('待下达')}</td></tr>`)}</div>`,1);
  const kit=pane('bKit',`<div class="czH"><h3>齐套检查　MO2612-0039</h3><span id="bSt">${chip('缺料','wa')}</span><span class="s">BOM 来自金蝶，库存来自 WMS 实时查询</span><span class="r"><span class="cbtn" id="bPick">生成领料单</span><span class="cbtn dis" id="bRel">下达</span></span></div>
   <div class="ccard">${ctable([['物料',110],['编码',110],['需求',52,1],['线边库',60,1],['仓库',52,1],['缺口',52,1],['状态']],BOM.map((b,i)=>`<tr id="bb${i}" class="${b[5]?'bad':''}"><td>${b[0]}</td><td>${b[1]}</td><td class="num">${b[2]}</td><td class="num" id="bl${i}">${b[3]}</td><td class="num">${b[4]}</td><td class="num" id="bg${i}">${b[5]||''}</td><td id="bs${i}">${b[5]?chip('缺 '+b[5],'da'):chip('齐套','ok')}</td></tr>`).join(''))}</div>
   <div class="ccard pad" id="bWms" style="opacity:.3;transition:opacity .4s"><h4>线边配送<span class="s">领料单 LL2612-0112　WMS 配送单 PS2612-0211</span></h4><div class="flow" style="margin-top:12px">${['领料单提交','WMS 拣货','出库配送','2F 线边签收'].map((s,i)=>`<span id="bf${i}"><i></i>${s}</span>${i<3?`<em id="be${i}"></em>`:''}`).join('')}</div></div>`);
  const days=['12-24','12-25','12-26','12-27','12-28','12-29','12-30','12-31'];
  const st=['2F-01 准备','2F-02 回流焊','2F-03 阻抗','2F-04 灌装','2F-05 测试','2F-06 三防','2F-09 点胶','3F-01 装配'];
  const busy=[[[0,1,'0041']],[[0,2,'0041']],[[1,1,'0041']],[],[[2,2,'0041']],[[3,1,'0041']],[[0,1,'0034'],[1,1,'0037']],[[0,2,'0037']]];
  const plan=[[0,.5],[.5,1],[1.5,.5],[2,.5],[2.5,1],[3.5,1],[4.5,1],[5.5,1.5]];
  const sch=pane('bSch',`<div class="czH"><h3>工位排产　MO2612-0039</h3><span class="s">按工艺路线和标准工时自动排入，冲突时顺延</span><span class="r"><span class="cbtn" id="bGo">确认下达</span></span></div>
   <div class="ccard pad" style="flex:1"><div style="display:grid;grid-template-columns:110px repeat(8,1fr);font-size:11px;color:#8a8a93;border-bottom:1px solid rgba(0,0,0,.08);padding-bottom:6px"><span></span>${days.map(d=>`<span>${d}</span>`).join('')}</div>
   ${st.map((s,r)=>`<div style="display:grid;grid-template-columns:110px 1fr;align-items:center;height:42px;border-bottom:1px solid rgba(0,0,0,.05)"><span style="font-size:11.5px">${s}</span><div style="position:relative;height:24px">${busy[r].map(b=>`<i style="position:absolute;left:${b[0]/8*100}%;width:${b[1]/8*100}%;top:0;bottom:0;border-radius:6px;background:#f1f1f3;font-style:normal;font-size:10.5px;color:#71717a;display:flex;align-items:center;padding-left:6px">${b[2]}</i>`).join('')}<i class="nb" id="bn${r}" style="position:absolute;left:${plan[r][0]/8*100}%;width:${plan[r][1]/8*100}%;top:0;bottom:0;border-radius:6px;background:#5b35e0;color:#fff;font-style:normal;font-size:10.5px;display:flex;align-items:center;padding-left:6px;opacity:0;transform:translateY(-6px);transition:all .4s">0039</i></div></div>`).join('')}
   <div style="font-size:11.5px;color:#52525b;margin-top:8px">后续 9 道工序按上道完成依次放行，预计 2027-01-04 完工，早于计划 01-05。</div></div>`);
  return `<section class="scene on" id="sc-b">${czShell({nav:'计划',crumb:['计划','齐套与排产'],user:['车','车间负责人'],body:home+kit+sch,toast:'bToast',badge:{'工作台':2}})}</section>`},
 steps:[
 {g:0,l:'缺料提醒',who:['车间负责人','办公电脑','MES 工作台'],h:'齐套检查在下达前自动运行',p:'金蝶下达订单后，MES 按 BOM 对照线边库和 WMS 库存。未齐套的订单出现在“此刻”，不能下达到工位。',was:'开工后才发现缺料，工位停等，纸单搁置。',next:'查看缺料明细',dur:6500,
  async run(t){showP('bHome','bKit','bSch');await t.wait(1200);await t.move('#bR0',900);$('#bR0').classList.add('hot');await t.click('#bOpen');showP('bKit','bHome','bSch');await t.wait(400)}},
 {g:1,l:'缺料明细',who:['车间负责人','办公电脑','MES 计划'],h:'逐项列出需求、线边、仓库和缺口',p:'8 项物料中 7 项齐套，矩形连接器线边只有 6 件，仓库有 20 件。缺口明确到物料和数量，“下达”按钮保持锁定。',was:'计划员打电话问仓库，再到线边清点。',next:'配送到线边',dur:7000,
  async run(t){showP('bKit','bHome','bSch');await t.wait(900);await t.move('#bb4',900);await t.wait(1500);await t.move('#bRel',800);await t.wait(1400)}},
 {g:1,l:'配送签收',who:['仓管员　物料员','WMS　线边终端','MES 计划'],h:'生成领料单，WMS 配送到线边',p:'一键生成领料单推送 WMS。拣货、出库、线边签收状态实时回传，签收后缺口清零，订单变为齐套。',was:'手写领料单，配送是否到位要现场确认。',next:'排产下达',dur:10000,
  async run(t){showP('bKit','bHome','bSch');await t.click('#bPick');$('#bWms').style.opacity=1;
   for(let i=0;i<4;i++){await t.wait(800);$('#bf'+i).classList.add('ok');if(i<3)$('#be'+i).classList.add('ok')}
   $('#bl4').textContent='10';$('#bg4').textContent='';$('#bs4').innerHTML=chip('齐套','ok');$('#bb4').classList.remove('bad');$('#bSt').innerHTML=chip('齐套','ok');$('#bRel').className='cbtn';
   await t.toast('#bToast','线边已签收','J30J-15ZKP 4 件　WMS 配送单 PS2612-0211　签收人 物料员 W0203',2600)}},
 {g:2,l:'排产下达',who:['车间负责人','办公电脑','MES 计划'],h:'按标准工时排入工位，确认下达',p:'系统按工艺路线和标准工时把 17 道工序排入工位，避开已占用时段。车间负责人确认后下达，首道工位收到任务。',was:'白板排产，各工位负荷靠经验估计。',next:'本段结束',dur:10000,
  async run(t){showP('bKit','bHome','bSch');await t.click('#bRel');showP('bSch','bHome','bKit');await t.wait(600);
   for(let i=0;i<8;i++){const e=$('#bn'+i);e.style.opacity=1;e.style.transform='none';await t.wait(260)}
   await t.wait(800);await t.click('#bGo');await t.toast('#bToast','MO2612-0039 已下达','首道 010 准备 12-24 08:30 推送 2F-01；金蝶订单状态同步为“开工”',3200)}}
 ]};

/* ---------- C 不合格品处置 ---------- */
CH.ncr={title:'不合格品处置：超差件评审、返修、复检，全程留痕',groups:['质量评审','工位返修','复检与留痕'],
 build(){
  const form=pane('cForm',`<div class="czH"><h3>不合格品评审单　NCR2612-0007</h3><span id="cSt">${chip('待评审','da')}</span><span class="s">检验2 判超差后自动生成</span><span class="r"><span class="cbtn" id="cSub">提交会签</span></span></div>
   <div style="display:flex;gap:10px;flex:1;min-height:0"><div class="ccard pad" style="width:330px;flex:none;display:flex;flex-direction:column;gap:8px"><h4>检验照片<span class="s">序号 007　Q0102　12-23 14:05</span></h4><div style="position:relative;border-radius:8px;overflow:hidden;height:230px"><img src="${IMG.shot}" style="width:100%;height:100%;object-fit:cover"><span style="position:absolute;left:27%;top:50%;width:40px;height:40px;margin:-20px;border:3px solid #e5484d;border-radius:50%"></span></div>
    <div class="flds" style="grid-template-columns:1fr 1fr">${fld('订单',MO)}${fld('产品序号','007')}${fld('发现工序','100 检验2')}${fld('责任工序','090 点胶加固')}</div></div>
   <div class="ccard pad" style="flex:1;display:flex;flex-direction:column;gap:10px"><div class="flds" style="grid-template-columns:1fr 1fr">${fld('缺陷','第 2 处点胶溢出至相邻器件')}${fld('检验项','胶体无漏点，无溢出到相邻器件（实物）')}</div>
    <div class="fld"><label>原因分析</label><span id="cWhy" style="height:44px;align-items:flex-start;padding-top:6px;white-space:normal"></span></div>
    <div class="fld"><label>处置方式</label><div class="seg" id="cWay" style="width:max-content"><b>返修</b><b>让步接收</b><b>报废</b></div></div>
    <div class="fld"><label>纠正措施</label><span id="cAct"></span></div>
    <div><label style="font-size:10.5px;color:#8a8a93">会签</label><div class="flow" style="margin-top:8px">${['质量','工艺','生产'].map((s,i)=>`<span id="cf${i}"><i></i>${s}</span>${i<2?`<em id="ce${i}"></em>`:''}`).join('')}</div></div></div></div>`,1);
  const trav=pane('cTrav',`<div class="czH"><h3>电子随工单　${PT}</h3><span class="s">序号 007 的全部记录</span><span class="r">${chip('NCR2612-0007 已关闭','ok')}</span></div>
   <div class="ccard">${ctable([['工序',46],['工序名称',90],['工位',58],['操作者',62],['时间',110],['结果',90],['照片',50],['工时',56,1],['说明']],
    `<tr><td>080</td><td>检验1</td><td>1F-QC</td><td>Q0102</td><td>12-22 16:40</td><td>${chip('合格','ok')}</td><td></td><td class="num">2 分</td><td></td></tr>
    <tr><td>090</td><td>点胶加固</td><td>2F-09</td><td>A0209</td><td>12-23 10:58</td><td>${chip('自检合格','ok')}</td><td>1 张</td><td class="num">4.6 分</td><td>胶粘剂 FL2612-018</td></tr>
    <tr class="bad"><td>100</td><td>检验2</td><td>1F-QC</td><td>Q0102</td><td>12-23 14:05</td><td>${chip('超差','da')}</td><td>1 张</td><td class="num">2 分</td><td>第 2 处点胶溢出</td></tr>
    <tr class="add" id="ct0"><td>090R</td><td>返修</td><td>2F-09</td><td>A0209</td><td>12-23 15:10</td><td>${chip('完成','ok')}</td><td>2 张</td><td class="num">6 分</td><td>清除溢胶，重新点胶</td></tr>
    <tr class="add" id="ct1"><td>100R</td><td>复检</td><td>1F-QC</td><td>Q0102</td><td>12-23 15:32</td><td>${chip('合格','ok')}</td><td>2 张</td><td class="num">2 分</td><td>NCR2612-0007 关闭</td></tr>
    <tr class="add" id="ct2"><td>110</td><td>装配</td><td>3F-01</td><td>A0311</td><td>12-23 15:40</td><td>${chip('作业中','pu')}</td><td></td><td></td><td>随本批 9 件归队</td></tr>`)}</div>
   <div class="ccard pad" style="display:flex;gap:26px;font-size:12px"><div><small style="color:#8a8a93">返修工时</small><div style="font-size:20px;font-weight:700">6 分钟</div><small style="color:#8a8a93">单列，不计入点胶标准工时</small></div><div><small style="color:#8a8a93">本批结果</small><div style="font-size:20px;font-weight:700">合格 10　超差 0</div><small style="color:#8a8a93">完工时回写金蝶</small></div><div><small style="color:#8a8a93">纠正措施</small><div style="font-size:13px;font-weight:600;margin-top:4px">点胶量 12 g 调整为 10 g/批</div><small style="color:#8a8a93">工艺员 12-24 前确认</small></div></div>`);
  const st=`<section class="scene" id="sc-c2"><div class="stn"><span class="led" id="cLed"></span><div class="ts">${tsTop('2F-09　点胶加固','工位终端','<span><span class="dot"></span>在线</span><span class="op">操作者 A0209</span><span>2026-12-23</span>')}
   <div class="tsBody"><div class="pane inbox on" id="cIn"><div class="list"><div class="lh"><span>待接收任务 <b>1</b></span></div><div class="card new" id="cCard"><div class="h">${MO}　序号 007 <span class="tag r">返修</span></div><div class="m"><span>来源<b>NCR2612-0007</b></span><span>缺陷<b>第 2 处溢胶</b></span><span>数量<b>1 件</b></span></div></div></div>
    <div class="det"><b style="font-size:17px">返修要求</b><div class="wreq" style="margin-top:10px">清除第 2 处溢出胶体，按图 7 重新点胶。返修前后各拍 1 张照片。</div><div class="big2" style="margin-top:12px"><div><img src="${IMG.shot}"><span>返修前</span></div><div id="cAfter" style="opacity:.25"><img src="${IMG.shot}"><span>返修后</span></div></div>
     <div style="margin-top:12px;display:flex;gap:10px"><button class="btn g" id="cShot" style="flex:1">拍　照</button><button class="btn" id="cDone" style="flex:1">返修完成，送复检</button></div></div></div>
    <div class="fin" id="cFin"><span class="ok"></span><b>已送 100 复检</b><p>返修工时 6 分钟单列　照片 2 张归入随工单</p></div></div></div><span class="flash" id="cFl"></span></div></section>`;
  const qc=`<section class="scene" id="sc-c3"><div class="stn"><div class="ts">${tsTop('1F-QC　复检','检验终端','<span><span class="dot"></span>在线</span><span class="op">检验员 Q0102</span><span>2026-12-23</span>')}
   <div class="tsBody"><div class="pane qc on"><div class="ph"><b style="font-size:15px">序号 007　返修前后对比</b><div class="big2" style="margin-top:8px"><div><img src="${IMG.shot}"><span>返修前　14:05</span></div><div><img src="${IMG.shot}"><span>返修后　15:10</span></div></div></div>
    <div class="rt"><b style="font-size:16px">复检项</b><div class="pts" style="margin-top:6px">${['点胶位置与图 7 一致','胶体无漏点，无溢出到相邻器件','照片清晰，序号一致'].map((s,i)=>`<div id="cq${i}" style="justify-content:space-between;padding:6px 8px"><span>${i+1}　${s}</span><span class="seg"><b>合格</b><b>不合格</b></span></div>`).join('')}</div>
     <div class="qty"><div>合格<b id="cA">0</b></div><div>超差品<b>0</b></div><div>废品<b>0</b></div></div><button class="btn" id="cQ" style="margin-top:auto">复检合格，放行</button></div></div>
    <div class="fin" id="cQF"><span class="ok"></span><b>007 已归队流转至 110 装配</b><p>NCR2612-0007 关闭　本批合格 10 件</p></div></div></div></div></section>`;
  return `<section class="scene on" id="sc-c">${czShell({nav:'质量',crumb:['质量','不合格品评审'],user:['质','质量工程师'],body:form+trav,toast:'cToast'})}</section>`+st+qc},
 steps:[
 {g:0,l:'评审单',who:['质量工程师','办公电脑','MES 质量'],h:'超差自动生成评审单，照片随单带出',p:'检验2 判超差后，MES 生成不合格品评审单，带出检验照片、序号、发现工序和责任工序。质量工程师不必再找人、找件。',was:'检验员手写不合格品报告，照片和实物分开传递。',next:'原因分析与处置',dur:6500,
  async run(t){show('sc-c');showP('cForm','cTrav');await t.wait(1500);await t.move('#cWhy',900);await t.wait(1200)}},
 {g:0,l:'评审处置',who:['质量、工艺、生产','办公电脑','MES 质量'],h:'写明原因，选择处置，三方会签',p:'处置方式有返修、让步接收和报废三种。本件判为返修，质量、工艺、生产依次会签后，返修任务自动下发到责任工位。',was:'评审会签在纸面上传阅，处置结果再口头通知工位。',next:'工位返修',dur:12000,
  async run(t){show('sc-c');showP('cForm','cTrav');await t.type('#cWhy','点胶量偏多，第 2 处距相邻器件过近，胶体流淌',45);const b=$$('#cWay b');await t.click(b[0],600);b[0].classList.add('pu');await t.type('#cAct','点胶量由 12 g 调整为 10 g/批，工艺员确认',45);
   await t.click('#cSub');$('#cSt').innerHTML=chip('会签中','wa');for(let i=0;i<3;i++){await t.wait(600);$('#cf'+i).classList.add('ok');if(i<2)$('#ce'+i).classList.add('ok')}$('#cSt').innerHTML=chip('返修','pu');
   await t.toast('#cToast','返修任务已下发','2F-09 点胶加固　序号 007　来源 NCR2612-0007',2400)}},
 {g:1,l:'工位返修',who:['操作者','2F-09 工位终端','MES 工位端'],h:'返修任务回到责任工位',p:'返修任务带红色标记出现在 2F-09。操作者按要求返修，返修前后各拍一张，返修工时单独记录。',was:'返修凭口头通知，返修过程没有记录。',next:'复检放行',dur:9000,
  async run(t){show('sc-c2');$('#cFin').classList.remove('on');await t.wait(1000);await t.move('#cCard',800);await t.wait(1200);await t.click('#cShot');if(t.anim){$('#cLed').classList.add('on');const f=$('#cFl');f.classList.add('on');await t.wait(500);$('#cLed').classList.remove('on')}$('#cAfter').style.opacity=1;await t.wait(800);await t.click('#cDone');$('#cFin').classList.add('on');await t.wait(1800)}},
 {g:2,l:'复检放行',who:['检验员','1F 检验终端','MES 检验端'],h:'对照返修前后照片复检',p:'检验员在同一屏对比返修前后照片，逐项复检。合格后 007 号归队，跟随本批流转到装配。',was:'复检结果写在不合格品报告背面，随工单上没有对应记录。',next:'随工单留痕',dur:9000,
  async run(t){show('sc-c3');$('#cQF').classList.remove('on');await t.wait(1200);for(let i=0;i<3;i++){const b=$$('#cq'+i+' .seg b')[0];await t.click(b,500);b.classList.add('on')}$('#cA').textContent='1';await t.click('#cQ');$('#cQF').classList.add('on');await t.wait(2000)}},
 {g:2,l:'随工单留痕',who:['质量工程师','办公电脑','MES 追溯'],h:'返修与复检记入电子随工单',p:'电子随工单按序号保留每一次过站、返修和复检，原判定不被覆盖。返修工时单列，纠正措施交工艺员跟进。',was:'返修记录与随工单分离，事后难以还原。',next:'本段结束',dur:9000,
  async run(t){show('sc-c');showP('cTrav','cForm');for(const i of [0,1,2]){const r=$('#ct'+i);if(t.anim){r.style.visibility='hidden'}}for(const i of [0,1,2]){await t.wait(700);$('#ct'+i).style.visibility=''}await t.move('#ct0',800);await t.wait(2400)}}
 ]};

/* ---------- D 追溯 ---------- */
const TR=[['人','操作者 A0209　检验员 Q0102　共 9 人'],['机','2F-02 回流焊炉　2F-05 测试台 ATE-05　共 6 台'],['料','印制板 PCB2612-07　胶粘剂 FL2612-018　共 8 批'],['法',`${DOC} V1.0　检验标准 3 项`],['环','2F 车间 22.4 ℃　湿度 41%　三防时段'],['测','测试 060：工作电流 182.6 mA　合格']];
CH.trace={title:'追溯：一件成品反查人机料法环测，一个批次正查影响范围',groups:['反向追溯','正向追溯'],
 build(){
  const back=pane('dBack',`<div class="czH"><h3>追溯查询</h3><span class="r"><span class="chip pu" id="dTb">反向：按产品序号</span><span class="chip" id="dTf">正向：按物料批号</span></span></div>
   <div class="ccard pad" style="display:flex;align-items:center;gap:10px"><span style="font-size:11.5px;color:#8a8a93">产品序号</span><span class="fld" style="flex:1"><span id="dQ" style="height:30px"></span></span><span class="cbtn" id="dGo">追溯</span></div>
   <div id="dRes" style="display:flex;flex-direction:column;gap:10px;opacity:0;transition:opacity .4s;flex:1;min-height:0">
    <div class="ccard pad"><div style="display:flex;gap:6px;align-items:center;flex-wrap:nowrap">${ROUTE.map((r,i)=>`<span id="dn${i}" style="flex:1;height:30px;border-radius:7px;font-size:10.5px;display:flex;align-items:center;justify-content:center;background:${i<10?'#efeafd':i===10?'#5b35e0':'#f4f4f5'};color:${i<10?'#5b35e0':i===10?'#fff':'#a1a1aa'};${i===8?'box-shadow:0 0 0 2px #5b35e0':''}">${SHORT[i]}</span>`).join('')}</div><div style="font-size:11px;color:#8a8a93;margin-top:6px">${MODEL} ${PROD}　批号 ${LOT}　订单 ${MO}　当前 110 装配</div></div>
    <div style="display:flex;gap:10px;flex:1;min-height:0"><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;flex:1">${TR.map((r,i)=>`<div class="ccard pad" id="dc${i}" style="opacity:0;transform:translateY(6px);transition:all .4s"><div style="display:flex;align-items:center;gap:8px"><b style="width:26px;height:26px;border-radius:8px;background:#efeafd;color:#5b35e0;display:flex;align-items:center;justify-content:center">${r[0]}</b><span style="font-size:11.5px;color:#3f3f46;line-height:1.5">${r[1]}</span></div></div>`).join('')}</div>
    <div class="ccard pad" id="dDet" style="width:300px;flex:none;opacity:0;transition:opacity .4s"><h4>090　点胶加固<span class="s">2F-09</span></h4><div style="height:120px;border-radius:8px;overflow:hidden;margin:8px 0"><img src="${IMG.shot}" style="width:100%;height:100%;object-fit:cover"></div>
     <div style="font-size:11.5px;line-height:1.9;color:#3f3f46"><div>操作者 A0209　12-23 10:12 至 10:58</div><div>胶粘剂 GD-414　批号 FL2612-018　12 g/批</div><div>工艺 ${DOC} V1.0　第 13 页图 7</div><div style="color:#e5484d">检验2 超差　NCR2612-0007</div><div style="color:#1f9d5c">返修 15:10　复检合格 15:32</div></div></div></div></div>`,1);
  const fwd=pane('dFwd',`<div class="czH"><h3>追溯查询</h3><span class="r"><span class="chip">反向：按产品序号</span><span class="chip pu">正向：按物料批号</span></span></div>
   <div class="ccard pad" style="display:flex;align-items:center;gap:10px"><span style="font-size:11.5px;color:#8a8a93">物料批号</span><span class="fld" style="flex:1"><span id="dQ2" style="height:30px"></span></span><span class="cbtn" id="dGo2">追溯</span></div>
   <div id="dRes2" style="display:flex;gap:10px;opacity:0;transition:opacity .4s;flex:1;min-height:0">
    <div class="ccard pad" style="width:360px;flex:none"><h4>影响范围<span class="s">胶粘剂 GD-414　FL2612-018</span></h4>
     <svg viewBox="0 0 330 230" style="width:100%;margin-top:6px"><g font-size="11" fill="#3f3f46"><rect x="4" y="95" width="96" height="40" rx="8" fill="#efeafd"/><text x="52" y="113" text-anchor="middle" fill="#5b35e0" font-weight="600">FL2612-018</text><text x="52" y="127" text-anchor="middle" fill="#5b35e0">胶粘剂 GD-414</text>
     <path d="M100 115C140 115 140 55 180 55M100 115C140 115 140 175 180 175" fill="none" stroke="#c4b5fd" stroke-width="1.5"/>
     <rect x="180" y="33" width="146" height="44" rx="8" fill="#fff" stroke="#e4e4e7"/><text x="190" y="51">MO2612-0034　10 件</text><text x="190" y="67" fill="#8a8a93">已入库　成品库 A-03</text>
     <rect x="180" y="153" width="146" height="44" rx="8" fill="#fff" stroke="#e4e4e7"/><text x="190" y="171">${MO}　10 件</text><text x="190" y="187" fill="#8a8a93">在制　110 装配</text></g></svg>
     <div style="font-size:11.5px;color:#52525b">涉及 2 张订单、20 件产品，0 件已发货。</div></div>
    <div class="ccard" style="flex:1;overflow:hidden">${ctable([['产品序号',96],['订单',104],['位置',100],['状态']],[...Array(6)].map((_,i)=>`<tr><td>2612-01-${sn(i)}</td><td>MO2612-0034</td><td>成品库 A-03</td><td class="fz">${chip('已入库','ok')}</td></tr>`).join('')+[...Array(5)].map((_,i)=>`<tr><td>${LOT}-${sn(i)}</td><td>${MO}</td><td>3F-01 装配</td><td class="fz">${chip('在制','bl')}</td></tr>`).join(''),'sm')}
     <div style="display:flex;gap:8px;padding:8px 10px;border-top:1px solid rgba(0,0,0,.06)"><span style="font-size:11.5px;color:#8a8a93;align-self:center">共 20 件，显示 11 件</span><span class="cbtn" id="dLock" style="margin-left:auto">冻结并通知 WMS 锁库</span></div></div></div>`);
  return `<section class="scene on" id="sc-d">${czShell({nav:'追溯',crumb:['追溯','追溯查询'],user:['质','质量工程师'],body:back+fwd,toast:'dToast'})}</section>`},
 steps:[
 {g:0,l:'反查一件',who:['质量工程师','办公电脑','MES 追溯'],h:'输入产品序号，还原 17 道工序',p:'扫描或输入产品序号，MES 按工序列出这件产品经过的人、设备、物料批次、工艺版本、环境和测试数据。',was:'翻查多份纸质随工单和检验记录，耗时且不完整。',next:'展开单道工序',dur:10000,
  async run(t){showP('dBack','dFwd');await t.type('#dQ',LOT+'-007',90);await t.click('#dGo');$('#dRes').style.opacity=1;for(let i=0;i<6;i++){await t.wait(280);const e=$('#dc'+i);e.style.opacity=1;e.style.transform='none'}if(!t.anim)for(let i=0;i<6;i++){$('#dc'+i).style.opacity=1;$('#dc'+i).style.transform='none'}await t.wait(1600)}},
 {g:0,l:'工序明细',who:['质量工程师','办公电脑','MES 追溯'],h:'点开工序，看到照片、辅料和处置记录',p:'点开 090 点胶加固，可见操作者、起止时间、辅料批号、工艺页码、过站照片，以及超差、返修和复检的完整经过。',was:'照片不存在，辅料批号无从查起。',next:'正向追溯',dur:8000,
  async run(t){showP('dBack','dFwd');$('#dRes').style.opacity=1;for(let i=0;i<6;i++){$('#dc'+i).style.opacity=1;$('#dc'+i).style.transform='none'}await t.click('#dn8');$('#dDet').style.opacity=1;await t.wait(3800)}},
 {g:1,l:'正查批次',who:['质量工程师','办公电脑','MES 追溯'],h:'输入物料批号，找出全部受影响产品',p:'若某批胶粘剂被供应商通报异常，输入批号即可查到用到它的订单和产品，以及它们现在在制、在库还是已发货。',was:'按领料单逐张倒查，往往只能扩大范围整批隔离。',next:'冻结与锁库',dur:9000,
  async run(t){showP('dFwd','dBack');await t.type('#dQ2','FL2612-018',90);await t.click('#dGo2');$('#dRes2').style.opacity=1;await t.wait(3000)}},
 {g:1,l:'冻结锁库',who:['质量工程师','办公电脑','MES 追溯　WMS'],h:'在制冻结，在库锁定',p:'一键冻结：在制的 10 件在工位终端被锁定，不能继续报工；在库的 10 件通知 WMS 锁库。解除冻结需质量部门放行。',was:'口头通知各工位和仓库，执行情况难以确认。',next:'本段结束',dur:8000,
  async run(t){showP('dFwd','dBack');$('#dRes2').style.opacity=1;await t.click('#dLock');for(const c of $$('#dRes2 .fz')){c.innerHTML=c.textContent.includes('入库')?chip('WMS 已锁库','da'):chip('已冻结','da');if(t.anim)await t.wait(90)}
   await t.toast('#dToast','已冻结 20 件','在制 10 件已锁定工位报工；WMS 回执：成品库 A-03 锁库 10 件',3400)}}
 ]};
