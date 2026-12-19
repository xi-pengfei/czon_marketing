// 主线：一张生产订单从金蝶下达到工位完工，再回写金蝶。
const ERP0=()=>[['MO2612-0031','2611-03','2026-12-08','2026-12-18',tag('已审核','a'),tag('完工','a'),'10','0'],['MO2612-0034','2612-01','2026-12-14','2026-12-24',tag('已审核','a'),tag('开工','b'),'',''],[MO,LOT,'2026-12-21','2026-12-30',tag('创建','c'),tag('计划','c'),'','']];
let ERP_ROWS=ERP0();
function erpScene(){
 const rows=ERP_ROWS.map((r,i)=>`<tr id="er${i}"><td><span class="ck"></span></td><td class="lnk" ${i==2?'id="erNo"':''}>${r[0]}</td><td>汇报入库-普通生产</td><td>3.01.${MODEL}</td><td>${PROD}</td><td>${MODEL}</td><td>${r[1]}</td><td>10</td><td>${r[2]}</td><td>${r[3]}</td><td class="bs">${r[4]}</td><td class="ys">${r[5]}</td><td class="q1">${r[6]}</td><td class="q2">${r[7]}</td></tr>`).join('');
 return `<section class="scene" id="sc-erp"><div class="pc"><div class="scr"><div class="kd">
 ${kdTop('金蝶云星空','西安甘鑫科技股份有限公司','计划员','计')}
 <div class="kdTabs"><span>首页</span><span class="on" id="kt1">生产订单列表<em>×</em></span><span id="kt2" hidden>生产订单 - 修改<em>×</em></span></div>
 <div class="kdBody" id="kList">
  ${bar([['过滤'],['刷新'],'|',['新增',0,1],['删除'],'|',['提交',0,1],['审核',0,1],'|',['下推'],['执行',0,1],'|',['关联查询',0,1],['业务查询',0,1],'|',['选项',0,1],['退出']])}
  <div class="kdFilter"><span>方案：</span><span class="chip on">缺省方案</span><span class="chip">本月下达</span><span class="chip">未完工</span><span style="margin-left:14px">快捷过滤</span><span class="inp">单据编号</span><span class="inp">物料名称</span></div>
  <table class="kdGrid"><colgroup><col width="24"><col width="92"><col width="104"><col width="80"><col width="150"><col width="62"><col width="62"><col width="40"><col width="84"><col width="84"><col width="62"><col width="62"><col width="58"><col width="64"></colgroup>
  <tr><th></th><th>单据编号</th><th>单据类型</th><th>物料编码</th><th>物料名称</th><th>规格型号</th><th>批号</th><th>数量</th><th>计划开工时间</th><th>计划完工时间</th><th>单据状态</th><th>业务状态</th><th>合格数量</th><th>不合格数量</th></tr>${rows}</table>
 </div>
 <div class="kdBody" id="kBill" hidden>
  ${bar([['新增',0,1],['保存',0,1],['提交','kSub',1],['审核','kAud',1],'|',['下推'],['执行','kExe',1,'<div class="kdMenu" id="kMenu"><div id="kRel">下达</div><div>开工</div><div>完工</div><div>结案</div></div>'],'|',['关联查询',0,1],['业务查询',0,1],['选项',0,1],['退出']])}
  <div class="kdHead"><div class="f"><label class="req">单据类型</label><span>汇报入库-普通生产</span></div><div class="f"><label>单据编号</label><span>${MO}</span></div><div class="f"><label class="req">日期</label><span>2026-12-19</span></div><div class="f"><label class="req">生产组织</label><span>西安甘鑫科技股份有限公司</span></div><div class="f"><label>单据状态</label><span id="kBs">${tag('创建','c')}</span></div><div class="f"><label>制单人</label><span>计划员</span></div><div class="f"><label>审核人</label><span id="kAr"></span></div><div class="f"><label>备注</label><span></span></div><div class="stamp" id="kStamp">已审核</div></div>
  <div class="kdSub"><span class="on">明细信息</span><span>其他信息</span></div>
  <div class="kdEntryBar"><span>新增行</span><span>删除行</span><span>插入行</span><span>批量填充</span><span>业务查询</span></div>
  <div style="padding:0 10px"><table class="kdGrid"><colgroup><col width="40"><col width="88"><col width="176"><col width="66"><col width="40"><col width="48"><col width="70"><col width="92"><col width="92"><col width="72"><col width="70"><col width="84"></colgroup>
  <tr><th>序号</th><th>物料编码</th><th>物料名称</th><th>规格型号</th><th>单位</th><th>数量</th><th>批号</th><th>计划开工时间</th><th>计划完工时间</th><th>生产车间</th><th>业务状态</th><th>需求来源</th></tr>
  <tr class="sel"><td>1</td><td>3.01.${MODEL}</td><td>${PROD}</td><td>${MODEL}</td><td>件</td><td>10</td><td>${LOT}</td><td>2026-12-21</td><td>2026-12-30</td><td>生产部</td><td id="kYs">${tag('计划','c')}</td><td>销售订单</td></tr>
  ${('<tr>'+'<td></td>'.repeat(12)+'</tr>').repeat(3)}</table></div>
 </div>
 <div class="kdStatus"><span>西安甘鑫科技股份有限公司</span><span>生产制造　生产管理</span><span style="margin-left:auto">共 3 条</span></div>
 <div class="toast" id="kToast"><i></i><div><b></b><span></span></div></div>
 </div></div></div></section>`;
}

function opsRows(){
 return ROUTE.map((r,i)=>{const d=21+Math.floor(i*9/16);return `<tr id="op${i}" class="${i==8?'hi':''}"><td>${no(i)}</td><td>${r[0]}</td><td>${r[1]}</td><td>${i==8?'第 13 页　图 7':'工艺规程对应页'}</td><td class="num">${STD[i]}</td><td>${r[2]?'<span class="ic-cam"></span>':''}</td><td>${/检验/.test(r[0])?'专检':''}</td><td>12-${d}</td><td class="os">${chip('待下发')}</td></tr>`}).join('');
}
function mesScene(){
 const list=`<div id="mList" style="display:flex;flex-direction:column;gap:12px">
  ${now('2026-12-19　15:42 更新','<b>1</b>张生产订单待编制',nrow('file','',MO+'　'+PROD,'金蝶云星空 15:42 下达　10 件　批号 '+LOT+'　计划 12-21 至 12-30','<span class="cbtn" id="mPlan">编制任务</span>','mr0')+nrow('alert','wa','MO2612-0039　齐套检查未通过','矩形连接器缺 4 件，已通知仓库配送','<span class="cbtn g">查看</span>'))}
  <div class="czH"><h3>生产订单</h3><span class="s">来源金蝶云星空，按下达时间排序</span><span class="r">${chip('待编制 1','pu')}${chip('已编制 3')}</span></div>
  <div class="ccard">${ctable([['来源单号',104],['产品',220],['批号',70],['数量',50],['计划开工',86],['计划完工',86],['下达时间',120],['状态']],
   `<tr class="flash"><td class="lnk">${MO}</td><td>${MODEL} ${PROD}</td><td>${LOT}</td><td>10</td><td>2026-12-21</td><td>2026-12-30</td><td>12-19 15:42</td><td>${chip('待编制','pu')}</td></tr>
    <tr><td class="lnk">MO2612-0039</td><td>${MODEL} ${PROD}</td><td>2612-03</td><td>10</td><td>2026-12-24</td><td>2027-01-05</td><td>12-18 10:20</td><td>${chip('待齐套','wa')}</td></tr>
    <tr><td class="lnk">MO2612-0034</td><td>${MODEL} ${PROD}</td><td>2612-01</td><td>10</td><td>2026-12-14</td><td>2026-12-24</td><td>12-12 09:10</td><td>${chip('生产中','bl')}</td></tr>
    <tr><td class="lnk">MO2612-0031</td><td>${MODEL} ${PROD}</td><td>2611-03</td><td>10</td><td>2026-12-08</td><td>2026-12-18</td><td>12-05 14:02</td><td>${chip('已完工','ok')}</td></tr>`)}</div></div>`;
 const form=`<div id="mForm" hidden style="display:flex;flex-direction:column;gap:9px;height:100%">
  <div class="czH"><h3>生产任务　${PT}</h3><span id="mSt">${chip('编制中','wa')}</span><span class="r"><span class="cbtn g">保存</span><span class="cbtn g">打印随工单</span><span class="cbtn" id="mSend">下发工位</span></span></div>
  <div class="ccard pad"><div class="flds"><div class="fld"><label>来源订单</label><span class="ro">${MO}　金蝶</span></div><div class="fld"><label>产品</label><span class="ro">${MODEL} ${PROD}</span></div><div class="fld"><label>批号　数量</label><span class="ro">${LOT}　10 件</span></div><div class="fld"><label>产品序号</label><span class="ro">001–010</span></div>
   <div class="fld" style="grid-column:span 2"><label>工艺路线（受控工艺规程）</label><span class="pick" id="mRoute">请选择</span></div><div class="fld"><label>计划开工　完工</label><span class="ro">12-21　12-30</span></div><div class="fld"><label>随工单表号</label><span class="ro">QR CX15-03-A</span></div></div></div>
  <div class="cdrop" id="mDrop" style="left:16px;top:142px;width:420px"><div id="mOpt">${DOC} V1.0　17 道工序<small>受控　现行</small></div><div>${DOC} V0.9<small>已作废</small></div></div>
  <div class="ccard" style="flex:1;overflow:hidden">${ctable([['工序',44],['工序名称',100],['工位',58],['操作文档',120],['标准工时',62,1],['拍照',38],['检验',40],['计划',50],['状态']],'','sm','mOpsT')}</div>
 </div>`;
 return `<section class="scene" id="sc-mes">${czShell({nav:'计划',crumb:['计划','生产任务'],user:['车','车间负责人'],body:list+form,toast:'mToast',badge:{'工作台':2},extra:'<div class="ff" id="mFF"><b></b><span></span><div class="bar"><i></i></div></div>'})}</section>`;
}

function tsTop(t,sub,right){return `<div class="tsTop"><span class="lg">MES</span><span class="t">${t}<small>${sub}</small></span><span class="r">${right}</span></div>`}
function stationScene(){
 const pins=PINS.map((p,i)=>`<span class="pin" id="pin${i}" style="left:${p[0]}%;top:${p[1]}%">${i+1}</span>`).join('');
 const chk=PINS.map(p=>`<span class="chk" style="left:${30+p[0]*6.4}px;top:${22+p[1]*4.89}px"></span>`).join('');
 const thumbs=Array.from({length:10},(_,i)=>`<div id="th${i}"><span>${sn(i)}</span></div>`).join('');
 return `<section class="scene" id="sc-st"><div class="stn"><span class="led" id="led"></span><div class="ts">
 ${tsTop('2F-09　点胶加固','工位终端','<span><span class="dot"></span>在线</span><span>摄像头 CAM-09</span><span class="op">操作者 A0209</span><span>2026-12-23</span>')}
 <div class="tsBody">
  <div class="pane inbox on" id="pIn">
   <div class="list"><div class="lh"><span>待接收任务 <b>1</b>　等待上道 <b>1</b></span><span>按计划完成时间排序</span></div>
    <div class="card new" id="cNew"><div class="h">${MO}　点胶加固 <span class="tag">新任务</span></div><div class="m"><span>产品<b>${MODEL}</b></span><span>批号<b>${LOT}</b></span><span>数量<b>10 件</b></span><span>序号<b>001–010</b></span><span>上道<b>检验1 合格 10</b></span><span>计划完成<b>12-25</b></span></div></div>
    <div class="card"><div class="h">MO2612-0034　点胶加固 <span class="tag w">等待上道</span></div><div class="m"><span>产品<b>${MODEL}</b></span><span>批号<b>2612-01</b></span><span>数量<b>10 件</b></span><span>上道<b>三防 作业中</b></span></div></div>
   </div>
   <div class="det"><b style="font-size:17px">任务详情</b>
    <div class="kv"><span>生产任务</span><b>${PT}</b><span>工艺规程</span><b>${DOC} V1.0</b><span>本工序</span><b>090　点胶加固</b><span>操作文档</span><b>第 13 页　图 7</b><span>标准工时</span><b>4.5 分钟/件</b><span>拍照要求</span><b>逐件拍照，共 10 张</b></div>
    <div class="route" style="margin-top:18px"><span class="ok">080 检验1</span><em>→</em><span class="on">090 点胶加固</span><em>→</em><span>100 检验2</span></div>
    <div style="margin-top:auto;display:flex;gap:10px"><button class="btn" id="sRecv" style="flex:1">接收任务</button><button class="btn g">查看随工单</button></div>
   </div>
  </div>
  <div class="pane work" id="pWork">
   <div class="whead"><span>任务<b>${MO}</b></span><span>工序<b>090 点胶加固</b></span><span>批号<b>${LOT}</b></span><span>数量<b>10 件</b></span><span>上道<b>检验1 合格 10</b></span><span class="timer" id="tmr">00:00:00</span></div>
   <div class="wmain">
    <div class="docv">
     <div class="doch"><div><small>文件名称</small>${PROD}工艺规程</div><div><small>工艺文件编号</small>${DOC}</div><div><small>版本号</small>V1.0　受控</div><div><small>页码</small>第 13 页　共 22 页</div></div>
     <div class="docimg"><div class="zoomer" id="zm"><img src="${IMG.doc}" alt="">${pins}</div><div class="cap">图 7　序号 8　点胶加固</div></div>
     <div class="docf"><span>受控文件，工位只读</span><span>工艺换版后自动推送</span><span style="margin-left:auto">双指缩放查看细节</span></div>
     <div class="cam" id="cam"><img src="${IMG.shot}" alt="">${chk}<span class="frame"></span><span class="hud"><i></i>CAM-09　实时画面</span><span class="sn" id="camSn">序号 001</span></div>
    </div>
    <div class="side">
     <div class="tabs"><span id="tb0" class="on"><b>1</b>看图作业</span><span id="tb1"><b>2</b>物料辅料</span><span id="tb2"><b>3</b>拍照上传</span><span id="tb3"><b>4</b>完工提交</span></div>
     <div class="sbody">
      <div class="sp on" id="sp0"><h4>作业要求</h4><div class="wreq">按图 7 在标注位置点胶加固，共 4 处。完成一处，勾选一处。</div>
       <div class="pts">${PINS.map((p,i)=>`<div id="pt${i}"><i></i>${i+1}　${p[2]}</div>`).join('')}</div>
       <button class="btn" id="n0" style="margin-top:auto">完成，下一步</button></div>
      <div class="sp" id="sp1"><h4>本工序物料</h4><table class="mt"><tr><th>类别</th><th>名称</th><th>批号　序号</th><th>数量</th></tr><tr><td>在制品</td><td>${MODEL} 电路板组件</td><td>${LOT}　001–010</td><td>10 件</td></tr></table>
       <h4 style="margin-top:14px">辅料登记</h4><table class="mt"><tbody id="aux"><tr><th>类别</th><th>名称</th><th>批号</th><th>用量</th></tr></tbody></table>
       <div class="scan" id="scan"><span class="ic-cam" style="transform:scale(1.3)"></span>扫描辅料标签条码</div>
       <button class="btn" id="n1" style="margin-top:auto">下一步</button></div>
      <div class="sp" id="sp2"><h4 style="display:flex">逐件拍照<span style="margin-left:auto;font-weight:400;font-size:14px;color:#71717a">已拍 <b id="phN">0</b> / 10</span></h4>
       <div class="thumbs">${thumbs}</div>
       <div style="font-size:13px;color:#8a8a93;margin-top:10px">照片自动记录序号、工序、时间和操作者</div>
       <div class="prog"><i id="upP"></i></div><div id="upT" style="font-size:13px;color:#8a8a93;margin-top:6px">待上传</div>
       <div style="margin-top:auto;display:flex;gap:10px"><button class="btn" id="sShot" style="flex:1">拍　照</button><button class="btn g" id="sUp" style="flex:1">上　传</button></div></div>
      <div class="sp" id="sp3"><h4>完工登记</h4>
       <div class="row"><span>完成数量</span><span class="in" id="fQ"></span>件</div>
       <div class="row"><span>自检结果</span><span class="seg" id="fS"><b>合格</b><b>不合格</b></span></div>
       <div class="row"><span>操作者确认</span><button class="btn g" id="fSign" style="height:38px;font-size:14px;padding:0 14px">刷卡确认</button><span class="sign" id="sig">A0209　2026-12-23 10:58:41</span></div>
       <div class="row"><span>下道工序</span><b>100 检验2</b>　<span style="color:#8a8a93;font-size:14px">1F 检验终端</span></div>
       <button class="btn" id="sSub" style="margin-top:auto">提交并流转</button></div>
     </div>
    </div>
   </div>
  </div>
  <div class="fin" id="sDone"><span class="ok"></span><b>已流转至 100 检验2</b><p>本工序用时 00:46:12　照片 10 张　辅料 1 批　随工单 090 行已签</p></div>
 </div>
 </div><span class="flash" id="flash"></span></div></section>`;
}

function qcScene(){
 const th=Array.from({length:10},(_,i)=>`<div id="qt${i}"><img src="${IMG.shot}" alt=""><span>${sn(i)}</span></div>`).join('');
 const items=['点胶位置与图 7 一致，共 4 处','胶体无漏点，无溢出到相邻器件','照片清晰，序号与随工单一致'];
 return `<section class="scene" id="sc-qc"><div class="stn"><span class="led"></span><div class="ts">
 ${tsTop('1F-QC　检验2','检验终端','<span><span class="dot"></span>在线</span><span class="op">检验员 Q0102</span><span>2026-12-23</span>')}
 <div class="tsBody"><div class="pane qc on">
  <div class="ph"><div style="display:flex;font-size:15px"><b>上道 090 点胶加固</b><span style="margin-left:auto;color:#8a8a93">照片 10 张　A0209　10:58 提交</span></div>
   <div class="thumbs" style="margin-top:8px">${th}</div>
   <div class="big"><img src="${IMG.shot}" alt=""><span class="lb" id="qLb">序号 001</span><span class="mk" id="qMk" style="left:27%;top:50%"></span></div></div>
  <div class="rt"><b style="font-size:16px">检验项</b>
   <div class="pts" style="margin-top:6px">${items.map((t,i)=>`<div id="qi${i}" style="justify-content:space-between;padding:5px 8px"><span>${i+1}　${t}</span><span class="seg"><b>合格</b><b>不合格</b></span></div>`).join('')}</div>
   <b style="font-size:16px;margin-top:12px">逐件结果</b>
   <div class="pcs">${Array.from({length:10},(_,i)=>`<b id="pc${i}">${sn(i)}</b>`).join('')}</div>
   <div class="qty"><div>合格<b id="qA">0</b></div><div id="qRb">超差品<b id="qR">0</b></div><div>废品<b>0</b></div></div>
   <div class="row" style="font-size:14px"><span style="width:76px">异常说明</span><span class="in" id="qN" style="flex:1;font-weight:400"></span></div>
   <button class="btn" id="qSub" style="margin-top:auto">提交检验结果</button>
  </div></div>
  <div class="fin" id="qDone"><span class="ok"></span><b>合格 9 件已流转至 110 装配</b><p>007 号超差，已标红并生成不合格品评审单　检验记录与照片归入随工单 100 行</p></div>
 </div></div></div></section>`;
}

const BD={
 ord:[['MO2612-0031','K25019','2611-03',10,100,'已完工','d'],['MO2612-0033','K25022','2612-01',20,82,'12-23','n'],['MO2612-0034','K25019','2612-01',10,35,'12-24','w'],['MO2612-0035','K25031','2612-02',30,64,'12-27','n'],[MO,'K25019',LOT,10,59,'12-30','n'],['MO2612-0039','K25019','2612-03',10,0,'12-24 开工','s']],
 hr0:[6,8,9,7,5,8,3],plan:8,
 def:[['点胶溢出',3],['焊点虚焊',2],['三防漏涂',1],['标签错位',1],['外观划伤',1]],
 ev0:[['14:19:58','3F-01','110 装配',MO+' #003','完工'],['14:19:41','2F-06','070 三防','MO2612-0034 #006','完工'],['14:19:20','2F-11','040 回流焊','MO2612-0035 #021','完工'],['14:18:47','1F-QC','100 检验2',MO+' #010','合格'],['14:18:30','2F-05','060 测试','MO2612-0033 #017','合格'],['14:18:02','3F-03','150 标识','MO2612-0033 #012','完工'],['14:17:44','2F-14','030 贴片','MO2612-0035 #022','完工']],
 ev1:[['2F-05','060 测试','MO2612-0033 #018','合格'],['3F-01','110 装配',MO+' #004','完工'],['2F-06','070 三防','MO2612-0034 #007','完工'],['2F-11','040 回流焊','MO2612-0035 #022','完工'],['3F-04','160 包装','MO2612-0033 #009','完工'],['1F-QC','080 检验1','MO2612-0035 #015','合格'],['3F-01','110 装配',MO+' #005','完工'],['2F-14','030 贴片','MO2612-0035 #023','完工']]
};
let BDS=null;
function bdChart(hr){const W=470,H=150,x0=26,y0=128,sw=(W-x0-24)/12,hm=12,cm=100;let cum=0;const cp=[];
 let g=`<line class="gx" x1="${x0}" y1="${y0}" x2="${W-24}" y2="${y0}"/>`;
 [0,4,8,12].forEach(v=>{const y=y0-v/hm*110;g+=`<line class="gl" x1="${x0}" y1="${y}" x2="${W-24}" y2="${y}"/><text x="${x0-6}" y="${y+3}" text-anchor="end">${v}</text>`});
 [0,50,100].forEach(v=>{g+=`<text x="${W-20}" y="${y0-v/cm*110+3}">${v}</text>`});
 for(let i=0;i<12;i++){const cx=x0+sw*i+sw/2;g+=`<text x="${cx}" y="${y0+14}" text-anchor="middle">${String(8+i).padStart(2,'0')}</text>`;
  if(i<hr.length){const h=hr[i]/hm*110;g+=`<rect class="bb${i===hr.length-1?' now':''}" x="${cx-8}" y="${y0-h}" width="16" height="${h}" rx="2"/>`;cum+=hr[i];cp.push([cx,y0-cum/cm*110])}}
 const pl=Array.from({length:13},(_,i)=>`${x0+sw*i},${y0-BD.plan*i/cm*110}`).join(' ');
 g+=`<polyline class="pl" points="${pl}"/><polyline class="cl" points="${cp.map(p=>p.join(',')).join(' ')}"/>`+cp.map((p,i)=>`<circle class="cd${i===cp.length-1?' now':''}" cx="${p[0]}" cy="${p[1]}" r="${i===cp.length-1?4:2.6}"/>`).join('');
 return `<svg viewBox="0 0 ${W} ${H+6}" class="bdsv">${g}</svg>`}
function boardScene(){
 const S=(d,a)=>Array.from({length:17},(_,i)=>i<d?'d':i===d&&a?'a':'');const r37=S(10,1);r37[9]='r';
 const mx=[['MO2612-0031',S(17)],['MO2612-0034',S(6,1)],[MO,r37],['MO2612-0039',S(0)]];
 const ordRows=BD.ord.map((o,i)=>`<div class="or ${o[6]}"><span class="on">${o[0].slice(2)}<small>${o[1]}　${o[3]} 件</small></span><span class="ob"><i style="--w:${o[4]}%;transition-delay:${i*.12}s"></i></span><b>${o[4]}%</b><em>${o[5]}</em></div>`).join('');
 const st=['a','a','x','a','a','a','a','a','a','d','a','a','a','a','s','a','a','a','d','a','a','a'];
 const tiles=st.map((c,i)=>`<i class="${c}">${i<16?'2F-'+String(i+1).padStart(2,'0'):'3F-'+String(i-15).padStart(2,'0')}</i>`).join('');
 const evRow=e=>`<div class="ev"><span>${e[0]}</span><span>${e[1]}</span><span>${e[2]}</span><span>${e[3].replace('MO2612-','')}</span><b class="${e[4]==='超差'?'r':''}">${e[4]}</b></div>`;
 const dmax=BD.def[0][1];
 return `<section class="scene" id="sc-bd"><div class="tv"><div class="dash">
 <div class="bh2"><div class="l"><span>2026-12-23　星期三</span><span>白班 08:00–20:00</span></div><div class="t"><span class="lg">MES</span>甘鑫科技　生产执行实时看板</div><div class="r"><span>2F 电子装配</span><b id="bClk">14:20:05</b></div></div>
 <div class="k6">
  <div><small>今日过站（件次）</small><b><span id="bK0">46</span><em>/ 计划 96</em></b><i class="kb"><u id="bKb" style="width:48%"></u></i></div>
  <div><small>进度达成率</small><b><span id="bK1">90.7</span><em>%</em></b><p>按小时计划累计对比</p></div>
  <div><small>一次合格率</small><b>98.1<em>%</em></b><p>今日检验 53 件次</p></div>
  <div><small>在制订单</small><b>5<em>单</em></b><p>今日完工 1 单</p></div>
  <div><small>设备稼动率</small><b>83.6<em>%</em></b><p>运行 18　待机 3　故障 1</p></div>
  <div class="al"><small>待处理异常</small><b>1<em>项</em></b><p>超差待评审</p></div>
 </div>
 <div class="g3">
  <div class="col">
   <div class="pn" style="flex:1.05"><h6>订单进度</h6><div class="ors">${ordRows}</div></div>
   <div class="pn" style="flex:1"><h6>实时过站<span class="lv"><i></i>实时</span></h6><div class="evh"><span>时间</span><span>工位</span><span>工序</span><span>订单　序号</span><b>结果</b></div><div class="evs" id="bEv">${BD.ev0.slice(0,6).map(evRow).join('')}</div></div>
  </div>
  <div class="col">
   <div class="pn" style="flex:1.05"><h6>小时产出与累计进度<span class="lg2"><i class="b1"></i>小时产出　<i class="b2"></i>累计实际　<i class="b3"></i>累计计划</span></h6><div id="bCh">${bdChart(BD.hr0)}</div></div>
   <div class="pn" style="flex:1"><h6>K25019 订单工序状态<span class="lg2"><i class="c1"></i>完成　<i class="c2"></i>作业中　<i class="c3"></i>异常</span></h6>
    <div class="mx"><div class="mh"><span></span>${SHORT.map(x=>`<span>${x}</span>`).join('')}</div>${mx.map(r=>`<div class="mr"><span>${r[0].slice(2)}</span>${r[1].map((c,i)=>`<i class="${c}" ${r[0]===MO&&i===9?'id="bRed"':''}></i>`).join('')}</div>`).join('')}</div></div>
  </div>
  <div class="col">
   <div class="pn" style="flex:1.05"><h6>质量</h6><div class="qq"><div class="ring"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" class="rb"/><circle cx="50" cy="50" r="40" class="rf" id="bRing"/></svg><span><b>98.1</b>%<small>一次合格率</small></span></div>
    <div class="dfs"><small>缺陷 Top 5</small>${BD.def.map((d,i)=>`<div><span>${d[0]}</span><i><u style="--w:${d[1]/dmax*100}%;transition-delay:${.3+i*.1}s"></u></i><b>${d[1]}</b></div>`).join('')}</div></div></div>
   <div class="pn" style="flex:1"><h6>设备状态<span class="lg2"><i class="c1"></i>运行　<i class="c4"></i>待机　<i class="c3"></i>故障</span></h6><div class="eq">${tiles}</div><div class="eqn"><span>2F-03 阻抗测试仪　报警 E-217　维修中</span></div></div>
  </div>
 </div>
 <div class="mq"><b>异常</b><div><span>14:05　${MO}　100 检验2　007 号第 2 处点胶溢出，超差待评审</span><span>14:12　2F-03 阻抗测试仪报警 E-217，维修工单 WX2612-031 已派发</span><span>13:40　MO2612-0034 进度落后计划 1.5 小时，已提示车间负责人</span></div></div>
 <div class="pop" id="bPop"><div style="display:flex"><b style="color:#222">${MO}　100 检验2</b><span style="margin-left:auto;color:#888">检验员 Q0102　14:05</span></div><img src="${IMG.shot}" alt=""><div>007 号：<b>超差</b>　第 2 处点胶溢出至相邻器件</div><div style="color:#666;margin-top:4px">处置：不合格品评审　其余 9 件已流转装配</div></div>
 </div></div></section>`;
}
function bdReset(){BDS={k:46,hr:BD.hr0.slice(),ei:0,sec:5};$('#bEv').innerHTML=BD.ev0.slice(0,6).map(e=>`<div class="ev"><span>${e[0]}</span><span>${e[1]}</span><span>${e[2]}</span><span>${e[3].replace('MO2612-','')}</span><b>${e[4]}</b></div>`).join('');$('#bK0').textContent=46;$('#bK1').textContent='90.7';$('#bKb').style.width='48%';$('#bCh').innerHTML=bdChart(BDS.hr);$('#bClk').textContent='14:20:05';$('.dash').classList.remove('in')}
function bdTick(){BDS.sec++;const m=20+Math.floor(BDS.sec/60),ss=BDS.sec%60;$('#bClk').textContent=`14:${String(m).padStart(2,'0')}:${String(ss).padStart(2,'0')}`}
function bdEvent(){const e=BD.ev1[BDS.ei%BD.ev1.length];BDS.ei++;BDS.k++;BDS.hr[6]++;const tm=$('#bClk').textContent;
 const box=$('#bEv');box.insertAdjacentHTML('afterbegin',`<div class="ev new"><span>${tm}</span><span>${e[0]}</span><span>${e[1]}</span><span>${e[2].replace('MO2612-','')}</span><b>${e[3]}</b></div>`);while(box.children.length>6)box.lastChild.remove();
 $('#bK0').textContent=BDS.k;$('#bKb').style.width=(BDS.k/96*100).toFixed(1)+'%';$('#bK1').textContent=Math.min(100,BDS.k/((6+(1200+BDS.sec)/3600)*8)*100).toFixed(1);$('#bCh').innerHTML=bdChart(BDS.hr);
 const k=$('#bK0');k.classList.remove('bump');void k.offsetWidth;k.classList.add('bump')}
let BDI=null;
function bdLive(){clearInterval(BDI);let n=0;BDI=setInterval(()=>{const sc=document.getElementById('sc-bd');if(!sc||!sc.classList.contains('on')){clearInterval(BDI);return}if(paused&&!ended)return;bdTick();if(++n%4===0)bdEvent()},1000)}

const tab=(k)=>{for(let i=0;i<4;i++){$('#tb'+i).classList.toggle('on',i===k);$('#tb'+i).classList.toggle('ok',i<k);$('#sp'+i).classList.toggle('on',i===k)}};
CH.main={title:'主线：一张生产订单从金蝶下达到工位完工',wasLabel:'纸质随工单方式',groups:['金蝶云星空','MES 计划','工位终端','检验终端','看板与回写'],
 build(){ERP_ROWS=ERP0();return erpScene()+mesScene()+stationScene()+qcScene()+boardScene()},
 steps:[
 {g:0,l:'订单下达',who:['计划员','办公电脑','金蝶云星空'],h:'生产订单在金蝶审核下达',p:'计划员仍在金蝶云星空维护生产订单。审核并执行“下达”后，订单同步到 MES，车间不再转抄纸质计划。',was:'计划员手工排生产计划，再把表头信息抄到纸质随工单上。',next:'MES 接收订单',dur:16000,
  async run(t){show('sc-erp');$('#kList').hidden=false;$('#kBill').hidden=true;$('#kt1').classList.add('on');$('#kt2').hidden=true;
   await t.wait(600);await t.move('#er2',900);$('#er2').classList.add('sel');await t.click('#erNo');
   $('#kList').hidden=true;$('#kBill').hidden=false;$('#kt1').classList.remove('on');$('#kt2').hidden=false;$('#kt2').classList.add('on');await t.wait(900);
   await t.click('#kSub');$('#kBs').innerHTML=tag('审核中','w');await t.wait(700);
   await t.click('#kAud');$('#kBs').innerHTML=tag('已审核','a');$('#kAr').textContent='生产经理';$('#kStamp').style.opacity=1;await t.wait(900);
   await t.click('#kExe');if(t.anim){$('#kMenu').style.display='block';await t.wait(400);await t.move('#kRel',600);$('#kRel').classList.add('hot');await t.click('#kRel');}
   $('#kMenu').style.display='none';$('#kYs').innerHTML=tag('下达','b');
   ERP_ROWS[2][4]=tag('已审核','a');ERP_ROWS[2][5]=tag('下达','b');
   await t.toast('#kToast','已下达，同步至 MES',`${MO}　${PROD}　10 件　批号 ${LOT}`,3000)}},
 {g:1,l:'接收订单',who:['车间负责人','办公电脑','MES 工作台'],h:'车间在“此刻”看到待编制的订单',p:'MES 工作台把需要车间负责人处理的事放在最上面。产品、批号、数量和计划日期由金蝶带入，不重复录入。',was:'车间拿到纸质计划后，重新填写随工单表头。',next:'选工艺路线，生成工序计划',dur:7000,
  async run(t){show('sc-mes');$('#mList').hidden=false;$('#mForm').hidden=true;await t.wait(1200);await t.move('#mr0',900);$('#mr0').classList.add('hot');await t.wait(600);await t.click('#mPlan');
   $('#mList').hidden=true;$('#mForm').hidden=false;await t.wait(800)}},
 {g:1,l:'编制任务',who:['车间负责人','办公电脑','MES 计划'],h:'选择工艺路线，生成工序计划',p:'选择受控工艺规程 Q/GX.K25019.PC.01 V1.0，17 道工序连同工位、操作文档、标准工时和拍照要求一次带出，与纸质随工单的工序行逐行对应。',was:'随工单工序行由人工填写，图纸另行准备、随单流转。',next:'下发到各工位终端',dur:11000,
  async run(t){show('sc-mes');await t.click('#mRoute');$('#mRoute').classList.add('hot');if(t.anim){$('#mDrop').style.display='block';await t.wait(500);await t.move('#mOpt',700);$('#mOpt').classList.add('hot');await t.click('#mOpt')}
   $('#mDrop').style.display='none';$('#mRoute').classList.remove('hot');$('#mRoute').classList.add('set');$('#mRoute').textContent=DOC+' V1.0　17 道工序';
   const body=$('#mOpsT tbody');body.innerHTML='';const rows=opsRows();if(!t.anim){body.innerHTML=rows;return}
   const tmp=document.createElement('tbody');tmp.innerHTML=rows;for(const r of [...tmp.children]){r.classList.add('add');body.appendChild(r);await t.wait(110)}
   await t.move('#op8',900);await t.wait(1600)}},
 {g:1,l:'下发工位',who:['车间负责人','办公电脑','MES 计划'],h:'下发到各工位终端',p:'确认后任务下发。每个工位终端只显示轮到本工位的工序，上道未完成，下道工位不能开工。',was:'纸单随产品在工位间传递，进度要到现场询问。',next:'2F-09 工位终端接收任务',dur:9000,
  async run(t){show('sc-mes');const body=$('#mOpsT tbody');if(!body.children.length)body.innerHTML=opsRows();await t.click('#mSend');
   for(const c of $$('#mOpsT .os')){c.innerHTML=chip('已下发','pu');if(t.anim)await t.wait(60)}
   $('#mSt').innerHTML=chip('已下发','pu');await t.toast('#mToast','已下发 17 道工序','首道 010 准备推送至 2F-01；其余工位按上道完成依次放行',2400);
   await t.ff('#mFF','前 8 道工序已在各工位完成','010 准备至 080 检验1，下面看第 9 道：090 点胶加固',2600)}},
 {g:2,l:'接收任务',who:['操作者','2F-09 工位终端','MES 工位端'],h:'工位终端收到任务',p:'上道“检验1”放行后，点胶加固工位立即收到任务。操作者接收后，系统开始记录本工序工时。',was:'上道做完，纸单和产品一起送到下道。',next:'按操作文档作业',dur:7000,
  async run(t){show('sc-st');$('#pIn').classList.add('on');$('#pWork').classList.remove('on');await t.wait(1400);await t.move('#cNew',900);await t.wait(800);await t.click('#sRecv');
   $('#pIn').classList.remove('on');$('#pWork').classList.add('on');tab(0);await t.wait(700)}},
 {g:2,l:'看图作业',who:['操作者','2F-09 工位终端','MES 工位端'],h:'按受控操作文档作业',p:'屏幕自动调出工艺规程第 13 页图 7，即本工序的点胶位置。操作者放大核对，每完成一处勾选一处。',was:'操作者翻阅纸质工艺规程，找到对应页后作业。',next:'扫码登记物料与辅料',dur:15000,
  async run(t){show('sc-st');tab(0);const zm=$('#zm');
   if(t.anim){PINS.forEach((p,i)=>$('#pin'+i).classList.add('on'));await t.wait(900)}
   for(let i=0;i<4;i++){const p=PINS[i];$('#pin'+i).classList.add('on');
    if(t.anim){zm.style.transform=`scale(1.9) translate(${(50-p[0])*5.6*.9/1.9}px,${(50-p[1])*4.28*.9/1.9}px)`;await t.wait(1200);await t.count('#tmr',hms(240+i*230),500);zm.style.transform='';await t.wait(500);await t.click('#pt'+i,600)}
    $('#pt'+i).classList.add('ok');$('#pin'+i).classList.add('ok')}
   $('#tmr').textContent='00:18:40';await t.click('#n0',600)}},
 {g:2,l:'物料辅料',who:['操作者','2F-09 工位终端','MES 工位端'],h:'扫码登记物料与辅料',p:'上道带入的电路板组件自动列出。本工序用的胶粘剂扫码登记批号和用量，日后可按辅料批号反查用到了哪些产品。',was:'随工单上没有辅料批号栏，事后难以对应到产品。',next:'拍照留证',dur:9000,
  async run(t){show('sc-st');tab(1);await t.wait(700);await t.click('#scan');if(t.anim){$('#scan').classList.add('go');await t.wait(1500);$('#scan').classList.remove('go')}
   const a=$('#aux');a.querySelector('tr.add')?.remove();a.insertAdjacentHTML('beforeend',`<tr class="add"><td>辅料</td><td>胶粘剂 GD-414</td><td>FL2612-018</td><td><span class="in" id="auxQ" style="min-width:60px"></span></td></tr>`);
   await t.type('#auxQ','12 g');await t.count('#tmr','00:24:05',600);await t.click('#n1',600)}},
 {g:2,l:'拍照上传',who:['操作者','2F-09 工位终端','工位上方摄像头'],h:'逐件拍照，随工序上传',p:'用工位上方摄像头逐件拍照。照片自动带上序号、工序、时间和操作者，上传后归入随工单本工序行。',was:'没有过站照片，出现问题只能凭记录和记忆回溯。',next:'完工提交',dur:15000,
  async run(t){show('sc-st');tab(2);$('#cam').classList.add('on');await t.wait(800);
   for(let i=0;i<10;i++){
    $('#camSn').textContent='序号 '+sn(i);$('#cam').classList.remove('shot');
    if(t.anim){if(i<2){await t.click('#sShot',i?300:800)}else await t.wait(260);$('#led').classList.add('on');const f=$('#flash');f.classList.remove('on');void f.offsetWidth;f.classList.add('on');$('#cam').classList.add('shot');await t.wait(i<2?700:160);$('#led').classList.remove('on')}
    const th=$('#th'+i);if(!th.querySelector('img'))th.insertAdjacentHTML('afterbegin',`<img src="${IMG.shot}" alt="">`);$('#phN').textContent=i+1}
   $('#cam').classList.add('shot');await t.count('#tmr','00:41:30',500);await t.click('#sUp');$('#upP').style.width='100%';if(t.anim)await t.wait(1300);$('#upT').textContent='10 张已上传，归入 090 点胶加固';await t.wait(900)}},
 {g:2,l:'完工流转',who:['操作者','2F-09 工位终端','MES 工位端'],h:'填写完成数量，提交流转',p:'填写完成数量和自检结果，刷卡确认，等同纸质随工单上的签字。提交后任务流转到下道“检验2”。',was:'在随工单本工序行手写签字、日期和完成数量。',next:'检验员查看照片',dur:11000,
  async run(t){show('sc-st');$('#cam').classList.remove('on');tab(3);await t.wait(600);await t.type('#fQ','10',200);await t.click('#fS b');$('#fS b').classList.add('on');await t.click('#fSign');$('#sig').classList.add('on');await t.count('#tmr','00:46:12',500);await t.wait(500);
   await t.click('#sSub');$('#sDone').classList.add('on');await t.wait(2400)}},
 {g:3,l:'查看照片',who:['检验员','1F 检验终端','MES 检验端'],h:'检验员调阅上道照片',p:'检验员在检验终端直接调阅点胶加固工位上传的 10 张照片，逐件放大核对，不必回到工位翻找。',was:'检验员到工位现场逐件查看。',next:'逐件判定',dur:8000,
  async run(t){show('sc-qc');await t.wait(800);for(const i of [0,3,6]){await t.click('#qt'+i,600);$('#qLb').textContent='序号 '+sn(i);await t.wait(900)}
   $('#qLb').textContent='序号 007'}},
 {g:3,l:'判定上传',who:['检验员','1F 检验终端','MES 检验端'],h:'逐件判定，不合格标红',p:'按检验项逐件判定。007 号判为超差，标红并写明原因；合格 9 件流转到装配，超差件自动生成不合格品评审单。',was:'在随工单专检栏手写合格、超差品、废品数量并盖章。',next:'车间大屏',dur:15000,
  async run(t){show('sc-qc');$('#qLb').textContent='序号 007';$('#qMk').classList.add('on');await t.wait(900);
   for(let i=0;i<3;i++){const b=$$('#qi'+i+' .seg b');const bad=i===1;await t.click(b[bad?1:0],500);b[bad?1:0].classList.add(bad?'no':'on')}
   for(let i=0;i<10;i++){const e=$('#pc'+i);if(i===6){await t.click(e,500);e.classList.add('no');$('#qt6').classList.add('red')}else{e.classList.add('ok');if(t.anim)await t.wait(90)}$('#qA').textContent=i<6?i+1:i}
   $('#qA').textContent='9';$('#qR').textContent='1';$('#qRb').classList.add('r');
   await t.type('#qN','007 第 2 处点胶溢出至相邻器件',55);await t.click('#qSub');$('#qDone').classList.add('on');await t.wait(2600)}},
 {g:4,l:'车间大屏',who:['班组长　管理者','车间大屏','MES 看板'],h:'车间大屏实时显示生产进度',p:'大屏汇总订单进度、小时产出与累计进度、工序状态、质量和设备状态，过站与检验一提交就刷新。异常用红色标出，点开即可看到照片和检验记录。',was:'到各楼层翻看纸单，或电话询问进度。',next:'回写金蝶',dur:16000,
  async run(t){show('sc-bd');bdReset();$('#bPop').classList.remove('on');await t.wait(300);$('.dash').classList.add('in');
   for(let i=0;i<3;i++){await t.wait(1500);if(t.anim){bdTick();bdTick()}bdEvent()}
   if(t.anim)bdLive();await t.wait(1200);await t.click('#bRed',1000);
   const bd=$('.dash').getBoundingClientRect(),r=$('#bRed').getBoundingClientRect();const p=$('#bPop');p.style.left=Math.min((r.left-bd.left)/scale-150,690)+'px';p.style.top=Math.max(8,(r.top-bd.top)/scale-300)+'px';p.classList.add('on');await t.wait(5200)}},
 {g:4,l:'回写金蝶',who:['计划员','办公电脑','金蝶云星空'],h:'进度与结果回写金蝶',p:'MES 把开工、完工和合格数量回写金蝶生产订单。计划员不离开金蝶，也能看到车间的真实进度。',was:'等纸单回收后，在金蝶手工办理完工汇报。',next:'本段结束',dur:13000,
  async run(t){show('sc-erp');$('#kBill').hidden=true;$('#kList').hidden=false;$('#kt2').hidden=true;$('#kt1').classList.add('on');
   const r=$('#er2');r.querySelector('.bs').innerHTML=tag('已审核','a');r.querySelector('.ys').innerHTML=tag('开工','b');
   if(t.anim){r.classList.remove('flash');void r.offsetWidth;r.classList.add('flash')}
   await t.move(r.querySelector('.ys'),900);await t.toast('#kToast','MES 回写：已开工','2026-12-21 08:32　首道 010 准备开工',2600);clearToasts();
   if(t.anim){const f=document.createElement('div');f.className='ff on';f.innerHTML='<b>全部 17 道工序完成后</b><span>入库前最后一道工序提交，MES 回写完工</span>';$('#sc-erp .kd').appendChild(f);await t.wait(2400);f.remove()}
   r.querySelector('.ys').innerHTML=tag('完工','a');r.querySelector('.q1').textContent='10';r.querySelector('.q2').textContent='0';
   if(t.anim){r.classList.remove('flash');void r.offsetWidth;r.classList.add('flash')}
   await t.move(r.querySelector('.q1'),900);await t.toast('#kToast','MES 回写：已完工','合格 10 件（含 007 返修复检合格 1 件），工时 15.2 小时。生产入库按金蝶原流程办理',4200)}}
 ]};
