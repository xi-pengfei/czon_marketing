const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const MO='MO2612-0037',PT='PT2612-0037',LOT='2612-02',PROD='通用发控单元数据记录组件',MODEL='K25019',DOC='Q/GX.K25019.PC.01';
const ROUTE=[['准备','2F-01'],['回流焊','2F-02',1],['入厂检验','1F-QC'],['阻抗测试','2F-03'],['软件灌装','2F-04'],['测试','2F-05'],['三防','2F-06',1],['检验1','1F-QC'],['点胶加固','2F-09',1],['检验2','1F-QC'],['装配','3F-01',1],['检验3','1F-QC'],['环境应力筛选','3F-02'],['质量一致性检验','1F-QC'],['产品标识','3F-03',1],['包装','3F-04'],['入库','成品库']];
const SHORT=['准备','回流焊','入检','阻抗','灌装','测试','三防','检1','点胶','检2','装配','检3','筛选','一致性','标识','包装','入库'];
const no=i=>String((i+1)*10).padStart(3,'0');
const PINS=[[35.2,13.6,'顶部器件'],[89.4,30.9,'纽扣电池'],[27.2,49.5,'矩形连接器'],[49.9,84.4,'底部芯片']];

/* ---------- scenes ---------- */
const kdTop=(logo,org,user,ch)=>`<div class="kdTop"><span class="menu">${'<i></i>'.repeat(9)}</span><b class="logo">${logo}</b><span class="org">${org}</span><span class="search">搜索功能、单据</span><span class="user"><i>${ch}</i>${user}</span></div>`;
const bar=items=>`<div class="kdBar">${items.map(x=>x==='|'?'<span class="sep"></span>':`<span class="b${x[2]?' dd':''}" ${x[1]?`id="${x[1]}"`:''}><i></i>${x[0]}${x[3]||''}</span>`).join('')}</div>`;
const tag=(t,c)=>`<span class="st-tag st-${c}">${t}</span>`;
const ERP_ROWS=[['MO2612-0031','2611-03','2026-12-08','2026-12-18',tag('已审核','a'),tag('完工','a'),'10','0'],['MO2612-0034','2612-01','2026-12-14','2026-12-24',tag('已审核','a'),tag('开工','b'),'',''],[MO,LOT,'2026-12-21','2026-12-30',tag('创建','c'),tag('计划','c'),'','']];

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
   ${'<tr>'+'<td></td>'.repeat(12)+'</tr>'}${'<tr>'+'<td></td>'.repeat(12)+'</tr>'}${'<tr>'+'<td></td>'.repeat(12)+'</tr>'}</table></div>
  </div>
  <div class="kdStatus"><span>西安甘鑫科技股份有限公司</span><span>生产制造　生产管理</span><span style="margin-left:auto">共 3 条</span></div>
  <div class="toast" id="kToast"><i></i><div><b></b><span></span></div></div>
 </div></div></div></section>`;
}

function mesScene(){
  const nav=[['计划管理'],['待编制订单','on'],['生产任务'],['工艺管理'],['工艺路线'],['操作文档'],['车间执行'],['工位任务'],['异常处理'],['质量管理'],['检验记录'],['不合格品评审'],['看板与报表'],['车间看板']];
  const navH=nav.map((n,i)=>[0,3,6,9,12].includes(i)?`<div class="g">${n[0]}</div>`:`<div class="i ${n[1]||''}">${n[0]}</div>`).join('');
  return `<section class="scene" id="sc-mes"><div class="pc"><div class="scr"><div class="kd ms">
  ${kdTop('MES 制造执行','西安甘鑫科技　生产部','车间负责人','车')}
  <div class="msWrap"><div class="msNav">${navH}</div><div class="msMain">
   <div class="kdTabs"><span class="on" id="mt1">待编制订单<em>×</em></span><span id="mt2" hidden>生产任务 - 新增<em>×</em></span></div>
   <div class="kdBody" id="mList">
    ${bar([['编制任务','mPlan'],['刷新'],'|',['查看来源单'],['退回金蝶']])}
    <div class="kdFilter"><span>来源：</span><span class="chip on">金蝶云星空</span><span class="chip">全部</span><span style="margin-left:14px">状态：</span><span class="chip on">待编制</span><span class="chip">已编制</span></div>
    <table class="kdGrid"><colgroup><col width="26"><col width="100"><col width="90"><col width="200"><col width="70"><col width="46"><col width="90"><col width="90"><col width="130"><col width="70"></colgroup>
    <tr><th></th><th>来源单号</th><th>来源系统</th><th>产品</th><th>批号</th><th>数量</th><th>计划开工</th><th>计划完工</th><th>下达时间</th><th>状态</th></tr>
    <tr id="mr0" class="flash"><td><span class="ck"></span></td><td class="lnk">${MO}</td><td>金蝶云星空</td><td>${MODEL} ${PROD}</td><td>${LOT}</td><td>10</td><td>2026-12-21</td><td>2026-12-30</td><td>2026-12-19 15:42</td><td>${tag('待编制','w')}</td></tr>
    <tr><td><span class="ck"></span></td><td class="lnk">MO2612-0034</td><td>金蝶云星空</td><td>${MODEL} ${PROD}</td><td>2612-01</td><td>10</td><td>2026-12-14</td><td>2026-12-24</td><td>2026-12-12 09:10</td><td>${tag('已编制','a')}</td></tr>
    </table>
   </div>
   <div class="kdBody" id="mForm" hidden>
    ${bar([['保存'],['选择工艺路线'],['下发工位','mSend'],'|',['打印随工单'],['退出']])}
    <div class="kdHead" style="grid-template-columns:repeat(4,1fr);gap:7px 16px;padding:9px 12px 6px"><div class="f"><label>任务编号</label><span>${PT}</span></div><div class="f"><label>来源订单</label><span class="lnk" style="color:#2a6ff0">${MO}</span></div><div class="f"><label>产品</label><span>${MODEL} ${PROD}</span></div><div class="f"><label>批号</label><span>${LOT}</span></div><div class="f"><label>数量</label><span>10 件</span></div><div class="f"><label>产品序号</label><span>001–010</span></div><div class="f"><label>计划开工</label><span>2026-12-21</span></div><div class="f"><label>计划完工</label><span>2026-12-30</span></div><div class="f" style="grid-column:span 2"><label class="req">工艺路线</label><span style="border:0;padding:0"><b class="sel" id="mRoute">请选择受控工艺规程</b></span></div><div class="f"><label>随工单表号</label><span>QR CX15-03-A</span></div><div class="f"><label>任务状态</label><span id="mSt">${tag('编制中','w')}</span></div></div>
    <div class="drop" id="mDrop" style="left:236px;top:150px;width:340px"><div id="mOpt">${DOC} V1.0　17 道工序<small>受控　现行</small></div><div>${DOC} V0.9<small>已作废</small></div></div>
    <div class="kdSub" style="padding-top:4px"><span class="on">工序计划</span><span>物料清单</span><span>操作文档</span></div>
    <div style="padding:4px 10px 0"><table class="kdGrid ops"><colgroup><col width="54"><col width="120"><col width="70"><col width="160"><col width="44"><col width="44"><col width="92"><col width="80"></colgroup>
    <thead><tr><th>工序号</th><th>工序名称</th><th>工位</th><th>操作文档</th><th>拍照</th><th>检验</th><th>计划完成</th><th>状态</th></tr></thead><tbody id="mOps"></tbody></table></div>
   </div>
  </div></div>
  <div class="toast" id="mToast"><i></i><div><b></b><span></span></div></div>
  <div class="ff" id="mFF"><b></b><span></span><div class="bar"><i></i></div></div>
 </div></div></div></section>`;
}
function opsRows(){
  return ROUTE.map((r,i)=>{const d=21+Math.floor(i*9/16);return `<tr id="op${i}" class="${i==8?'hi':''}"><td>${no(i)}</td><td>${r[0]}</td><td>${r[1]}</td><td>${i==8?'第 13 页　图 7':'工艺规程　对应页'}</td><td>${r[2]?'<span class="ic-cam"></span>':''}</td><td>${/检验/.test(r[0])?'专检':''}</td><td>2026-12-${d}</td><td class="os">${tag('待下发','c')}</td></tr>`}).join('');
}

function stationScene(){
  const pins=PINS.map((p,i)=>`<span class="pin" id="pin${i}" style="left:${p[0]}%;top:${p[1]}%">${i+1}</span>`).join('');
  const chk=PINS.map(p=>`<span class="chk" style="left:${30+p[0]*6.4}px;top:${22+p[1]*4.89}px"></span>`).join('');
  const thumbs=Array.from({length:10},(_,i)=>`<div id="th${i}"><span>${String(i+1).padStart(3,'0')}</span></div>`).join('');
  return `<section class="scene" id="sc-st"><div class="stn"><span class="led" id="led"></span><div class="ts">
  <div class="tsTop"><span class="t">2F-09　点胶加固<small>工位终端</small></span><span class="r"><span><span class="dot"></span>在线</span><span>摄像头 CAM-09</span><span class="op">操作者 A0209</span><span>2026-12-23</span></span></div>
  <div class="tsBody">
   <div class="pane inbox on" id="pIn">
    <div class="list"><div class="lh"><span>待接收任务 <b>1</b>　等待上道 <b>1</b></span><span>按计划完成时间排序</span></div>
     <div class="card new" id="cNew"><div class="h">${MO}　点胶加固 <span class="tag">新任务</span></div><div class="m"><span>产品<b>${MODEL}</b></span><span>批号<b>${LOT}</b></span><span>数量<b>10 件</b></span><span>序号<b>001–010</b></span><span>上道<b>检验1 合格 10</b></span><span>计划完成<b>12-25</b></span></div></div>
     <div class="card"><div class="h">MO2612-0034　点胶加固 <span class="tag w">等待上道</span></div><div class="m"><span>产品<b>${MODEL}</b></span><span>批号<b>2612-01</b></span><span>数量<b>10 件</b></span><span>上道<b>三防 作业中</b></span></div></div>
    </div>
    <div class="det"><b style="font-size:17px">任务详情</b>
     <div class="kv"><span>生产任务</span><b>${PT}</b><span>工艺规程</span><b>${DOC} V1.0</b><span>本工序</span><b>090　点胶加固</b><span>操作文档</span><b>第 13 页　图 7</b><span>拍照要求</span><b>逐件拍照，共 10 张</b></div>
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
      <div class="docf"><span>受控文件，工位只读</span><span>工艺更新后自动推送新版</span><span style="margin-left:auto">双指缩放查看细节</span></div>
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
       <div class="sp" id="sp2"><h4 style="display:flex">逐件拍照<span style="margin-left:auto;font-weight:400;font-size:14px;color:#666">已拍 <b id="phN">0</b> / 10</span></h4>
        <div class="thumbs">${thumbs}</div>
        <div style="font-size:13px;color:#777;margin-top:10px">照片自动记录序号、工序、时间和操作者</div>
        <div class="prog"><i id="upP"></i></div><div id="upT" style="font-size:13px;color:#777;margin-top:6px">待上传</div>
        <div style="margin-top:auto;display:flex;gap:10px"><button class="btn" id="sShot" style="flex:1">拍　照</button><button class="btn g" id="sUp" style="flex:1">上　传</button></div></div>
       <div class="sp" id="sp3"><h4>完工登记</h4>
        <div class="row"><span>完成数量</span><span class="in" id="fQ"></span>件</div>
        <div class="row"><span>自检结果</span><span class="seg" id="fS"><b>合格</b><b>不合格</b></span></div>
        <div class="row"><span>操作者确认</span><button class="btn g" id="fSign" style="height:36px;font-size:14px;padding:0 14px">刷卡确认</button><span class="sign" id="sig">A0209　2026-12-23 10:58:41</span></div>
        <div class="row"><span>下道工序</span><b>100 检验2</b>　<span style="color:#777;font-size:14px">1F 检验终端</span></div>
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
  const th=Array.from({length:10},(_,i)=>`<div id="qt${i}"><img src="${IMG.shot}" alt=""><span>${String(i+1).padStart(3,'0')}</span></div>`).join('');
  const items=['点胶位置与图 7 一致，共 4 处','胶体无漏点，无溢出到相邻器件','照片清晰，序号与随工单一致'];
  return `<section class="scene" id="sc-qc"><div class="stn"><span class="led"></span><div class="ts">
  <div class="tsTop"><span class="t">1F-QC　检验2<small>检验终端</small></span><span class="r"><span><span class="dot"></span>在线</span><span class="op">检验员 Q0102</span><span>2026-12-23</span></span></div>
  <div class="tsBody"><div class="pane qc on">
   <div class="ph"><div style="display:flex;font-size:15px"><b>上道 090 点胶加固</b><span style="margin-left:auto;color:#777">照片 10 张　A0209　10:58 提交</span></div>
    <div class="thumbs" style="margin-top:8px">${th}</div>
    <div class="big"><img src="${IMG.shot}" alt=""><span class="lb" id="qLb">序号 001</span><span class="mk" id="qMk" style="left:27%;top:50%"></span></div></div>
   <div class="rt"><b style="font-size:16px">检验项</b>
    <div class="pts" style="margin-top:6px">${items.map((t,i)=>`<div id="qi${i}" style="justify-content:space-between;padding:5px 8px"><span>${i+1}　${t}</span><span class="seg"><b>合格</b><b>不合格</b></span></div>`).join('')}</div>
    <b style="font-size:16px;margin-top:12px">逐件结果</b>
    <div class="pcs">${Array.from({length:10},(_,i)=>`<b id="pc${i}">${String(i+1).padStart(3,'0')}</b>`).join('')}</div>
    <div class="qty"><div>合格<b id="qA">0</b></div><div id="qRb">超差品<b id="qR">0</b></div><div>废品<b>0</b></div></div>
    <div class="row" style="font-size:14px"><span style="width:76px">异常说明</span><span class="in" id="qN" style="flex:1;font-weight:400"></span></div>
    <button class="btn" id="qSub" style="margin-top:auto">提交检验结果</button>
   </div></div>
   <div class="fin" id="qDone"><span class="ok"></span><b>合格 9 件已流转至 110 装配</b><p>007 号超差，已标红并转不合格品评审　检验记录与照片归入随工单 100 行</p></div>
  </div></div></div></section>`;
}

function boardScene(){
  const row=(mo,lot,st)=>`<tr><td style="width:128px"><b style="color:#fff">${mo}</b><br><span style="color:#8aa0c4">批号 ${lot}</span></td>${st.map((s,i)=>`<td class="c"><span class="cell ${s}" ${mo===MO&&i===9?'id="bRed"':''}>${s==='a'?'作业中<small>0/10</small>':s==='d'?'完成<small>10/10</small>':s==='r'?'完成<small>9/10</small>':'<small>未到</small>'}</span></td>`).join('')}</tr>`;
  const S=(d,a)=>Array.from({length:17},(_,i)=>i<d?'d':i===d&&a?'a':'');
  const r37=S(10,1);r37[9]='r';
  const ws=Array.from({length:16},(_,i)=>{const n=String(i+1).padStart(2,'0');const c={'06':'a','09':'d','02':'d','05':'a'}[n]||'';return `<i class="${c}">2F-${n}</i>`}).join('');
  return `<section class="scene" id="sc-bd"><div class="tv"><div class="bd">
   <div class="bh"><b>生产车间　在制看板</b><span>按生产订单显示 17 道工序状态，过站与检验提交后实时更新</span><span class="clk">2026-12-23 14:20</span></div>
   <div class="kpi"><div>在制订单<b>4</b></div><div>今日过站<b>46 件次</b></div><div>待检验<b>1</b></div><div class="r">异常待处理<b>1</b></div></div>
   <table class="bgrid"><tr><th>订单　批号</th>${SHORT.map(s=>`<th style="text-align:center">${s}</th>`).join('')}</tr>
   ${row('MO2612-0031','2611-03',S(17))}${row('MO2612-0034','2612-01',S(6,1))}${row(MO,LOT,r37)}${row('MO2612-0039','2612-03',S(0))}</table>
   <div class="blow"><div class="ab"><h5>异常待处理</h5><div><b>超差</b><span>${MO}　100 检验2　007 号点胶溢出</span><span style="margin-left:auto;color:#8aa0c4">待评审　14:05</span></div><div style="color:#8aa0c4"><span>无其他异常</span></div></div>
    <div class="ws"><h5>2F 工位状态　蓝色作业中　绿色本班已完成</h5><div class="wsg">${ws}</div></div></div>
   <div class="pop" id="bPop"><div style="display:flex"><b style="color:#222">${MO}　100 检验2</b><span style="margin-left:auto;color:#888">检验员 Q0102　14:05</span></div><img src="${IMG.shot}" alt=""><div>007 号：<b>超差</b>　第 2 处点胶溢出至相邻器件</div><div style="color:#666;margin-top:4px">处置：转不合格品评审　其余 9 件已流转装配</div></div>
  </div></div></section>`;
}

/* ---------- engine ---------- */
let scale=1,idx=0,token=0,paused=false,elapsed=0;
class Abort extends Error{}
function fit(){scale=Math.min(innerWidth/1440,innerHeight/810);$('#stage').style.transform=`translate(${(innerWidth-1440*scale)/2}px,${(innerHeight-810*scale)/2}px) scale(${scale})`}
function pos(el){const r=el.getBoundingClientRect(),s=$('#stage').getBoundingClientRect();return[(r.left-s.left+r.width/2)/scale,(r.top-s.top+r.height/2)/scale]}
function mk(my,anim,dur){
  const chk=()=>{if(my!==token)throw new Abort()};
  const wait=async ms=>{if(!anim)return;let t=0;while(t<ms){chk();await new Promise(r=>setTimeout(r,40));if(!paused){t+=40;elapsed+=40;setP(elapsed/dur)}}chk()};
  const T={anim,wait,
    async move(sel,ms=800){if(!anim)return;const el=typeof sel==='string'?$(sel):sel;const[x,y]=pos(el);const c=$('#cur');c.style.left=x+'px';c.style.top=y+'px';await wait(ms)},
    async click(sel,ms){if(!anim)return;await T.move(sel,ms);const c=$('#cur');c.classList.remove('clk');void c.offsetWidth;c.classList.add('clk');await wait(300)},
    async type(sel,txt,ms=70){const el=$(sel);if(!anim){el.textContent=txt;return}await T.move(sel,600);el.textContent='';for(const ch of txt){el.textContent+=ch;await wait(ms)}},
    async toast(id,b,s,ms=2600){const t=$(id);t.querySelector('b').textContent=b;t.querySelector('span').textContent=s;if(!anim)return;t.classList.add('on');await wait(ms)},
    async ff(id,b,s,ms=2400){if(!anim)return;const f=$(id);f.querySelector('b').textContent=b;f.querySelector('span').textContent=s;const i=f.querySelector('i');i.style.transition='none';i.style.width='0';f.classList.add('on');await wait(60);i.style.transition='';i.style.width='100%';await wait(ms);f.classList.remove('on');await wait(300)},
    async count(sel,to,ms=1200){const el=$(sel);const from=sec(el.textContent),T2=sec(to);if(!anim){el.textContent=to;return}const n=Math.ceil(ms/40);for(let k=1;k<=n;k++){el.textContent=hms(from+(T2-from)*k/n);await wait(40)}}
  };
  return T;
}
const sec=t=>{const[a,b,c]=t.split(':').map(Number);return a*3600+b*60+c};
const hms=s=>{s=Math.round(s);return[s/3600|0,(s%3600)/60|0,s%60].map(x=>String(x).padStart(2,'0')).join(':')};
const show=id=>{$$('.scene').forEach(s=>s.classList.toggle('on',s.id===id))};
const clearToasts=()=>$$('.toast').forEach(t=>t.classList.remove('on'));
const tab=(k)=>{for(let i=0;i<4;i++){$('#tb'+i).classList.toggle('on',i===k);$('#tb'+i).classList.toggle('ok',i<k);$('#sp'+i).classList.toggle('on',i===k)}};
function setP(p){const on=$('.rail .st.on');if(on)on.style.setProperty('--p',Math.min(100,p*100)+'%')}

/* ---------- steps ---------- */
const G=['金蝶云星空','MES 计划','工位终端','检验终端','管理与回写'];
const STEPS=[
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
 {g:1,l:'接收订单',who:['车间负责人','办公电脑','MES 计划工作台'],h:'车间收到待编制的订单',p:'产品、批号、数量和计划日期由金蝶带入。车间负责人只核对来源，不重复录入。',was:'车间拿到纸质计划后，重新填写随工单表头。',next:'选工艺路线，生成工序计划',dur:7000,
  async run(t){show('sc-mes');$('#mList').hidden=false;$('#mForm').hidden=true;await t.wait(1200);await t.move('#mr0',900);$('#mr0').classList.add('sel');await t.wait(600);await t.click('#mPlan');
   $('#mList').hidden=true;$('#mForm').hidden=false;$('#mt1').classList.remove('on');$('#mt2').hidden=false;$('#mt2').classList.add('on');await t.wait(800)}},
 {g:1,l:'编制任务',who:['车间负责人','办公电脑','MES 计划工作台'],h:'选择工艺路线，生成工序计划',p:'选择受控工艺规程 Q/GX.K25019.PC.01 V1.0，17 道工序连同工位、操作文档和拍照要求一次带出，与纸质随工单的工序行逐行对应。',was:'随工单工序行由人工填写，图纸另行准备、随单流转。',next:'下发到各工位终端',dur:11000,
  async run(t){show('sc-mes');await t.click('#mRoute');$('#mRoute').classList.add('hot');if(t.anim){$('#mDrop').style.display='block';await t.wait(500);await t.move('#mOpt',700);$('#mOpt').classList.add('hot');await t.click('#mOpt')}
   $('#mDrop').style.display='none';$('#mRoute').classList.remove('hot');$('#mRoute').textContent=DOC+' V1.0　17 道工序';
   const body=$('#mOps');body.innerHTML='';const rows=opsRows();if(!t.anim){body.innerHTML=rows;return}
   const tmp=document.createElement('tbody');tmp.innerHTML=rows;for(const r of [...tmp.children]){r.classList.add('add');body.appendChild(r);await t.wait(110)}
   await t.move('#op8',900);await t.wait(1600)}},
 {g:1,l:'下发工位',who:['车间负责人','办公电脑','MES 计划工作台'],h:'下发到各工位终端',p:'确认后任务下发。每个工位终端只显示轮到本工位的工序，上道未完成时，下道工位不能开工。',was:'纸单随产品在工位间传递，进度要到现场询问。',next:'2F-09 工位终端接收任务',dur:9000,
  async run(t){show('sc-mes');if(!$('#mOps').children.length)$('#mOps').innerHTML=opsRows();await t.click('#mSend');
   const cells=$$('#mOps .os');for(const c of cells){c.innerHTML=tag('已下发','b');if(t.anim)await t.wait(60)}
   $('#mSt').innerHTML=tag('已下发','b');await t.toast('#mToast','已下发 17 道工序',`首道 010 准备 推送至 2F-01；其余工位按上道完成依次放行`,2400);
   await t.ff('#mFF','前 8 道工序已在各工位完成','010 准备 至 080 检验1，下面看第 9 道：090 点胶加固',2600)}},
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
   const a=$('#aux');a.querySelector('tr.add')?.remove();a.insertAdjacentHTML('beforeend',`<tr class="add"><td>辅料</td><td>胶粘剂（型号按工艺规程）</td><td>FL2612-018</td><td><span class="in" id="auxQ" style="min-width:60px"></span></td></tr>`);
   await t.type('#auxQ','按实际 12 g');await t.count('#tmr','00:24:05',600);await t.click('#n1',600)}},
 {g:2,l:'拍照上传',who:['操作者','2F-09 工位终端','工位上方摄像头'],h:'逐件拍照，随工序上传',p:'用工位上方摄像头逐件拍照。照片自动带上序号、工序、时间和操作者，上传后归入随工单本工序行。',was:'没有过站照片，出现问题只能凭记录和记忆回溯。',next:'完工提交',dur:15000,
  async run(t){show('sc-st');tab(2);$('#cam').classList.add('on');await t.wait(800);
   for(let i=0;i<10;i++){
    $('#camSn').textContent='序号 '+String(i+1).padStart(3,'0');$('#cam').classList.remove('shot');
    if(t.anim){if(i<2){await t.click('#sShot',i?300:800)}else await t.wait(260);$('#led').classList.add('on');const f=$('#flash');f.classList.remove('on');void f.offsetWidth;f.classList.add('on');$('#cam').classList.add('shot');await t.wait(i<2?700:160);$('#led').classList.remove('on')}
    const th=$('#th'+i);if(!th.querySelector('img'))th.insertAdjacentHTML('afterbegin',`<img src="${IMG.shot}" alt="">`);$('#phN').textContent=i+1}
   $('#cam').classList.add('shot');await t.count('#tmr','00:41:30',500);await t.click('#sUp');$('#upP').style.width='100%';if(t.anim)await t.wait(1300);$('#upT').textContent='10 张已上传，归入 090 点胶加固';await t.wait(900)}},
 {g:2,l:'完工流转',who:['操作者','2F-09 工位终端','MES 工位端'],h:'填写完成数量，提交流转',p:'填写完成数量和自检结果，刷卡确认，等同纸质随工单上的签字。提交后任务流转到下道“检验2”。',was:'在随工单本工序行手写签字、日期和完成数量。',next:'检验员查看照片',dur:11000,
  async run(t){show('sc-st');$('#cam').classList.remove('on');tab(3);await t.wait(600);await t.type('#fQ','10',200);await t.click('#fS b');$('#fS b').classList.add('on');await t.click('#fSign');$('#sig').classList.add('on');await t.count('#tmr','00:46:12',500);await t.wait(500);
   await t.click('#sSub');$('#sDone').classList.add('on');await t.wait(2400)}},
 {g:3,l:'查看照片',who:['检验员','1F 检验终端','MES 检验端'],h:'检验员调阅上道照片',p:'检验员在检验终端直接调阅点胶加固工位上传的 10 张照片，逐件放大核对，不必回到工位翻找。',was:'检验员到工位现场逐件查看。',next:'逐件判定',dur:8000,
  async run(t){show('sc-qc');await t.wait(800);for(const i of [0,3,6]){await t.click('#qt'+i,600);$('#qLb').textContent='序号 '+String(i+1).padStart(3,'0');$$('.qc .thumbs div').forEach((d,k)=>d.classList.toggle('red',false));await t.wait(900)}
   $('#qLb').textContent='序号 007'}},
 {g:3,l:'判定上传',who:['检验员','1F 检验终端','MES 检验端'],h:'逐件判定，不合格标红',p:'按检验项逐件判定。007 号判为超差，标红并写明原因；合格 9 件流转到装配，超差件转不合格品评审。',was:'在随工单专检栏手写合格、超差品、废品数量并盖章。',next:'车间看板',dur:15000,
  async run(t){show('sc-qc');$('#qLb').textContent='序号 007';$('#qMk').classList.add('on');await t.wait(900);
   for(let i=0;i<3;i++){const b=$$('#qi'+i+' .seg b');const bad=i===1;await t.click(b[bad?1:0],500);b[bad?1:0].classList.add(bad?'no':'on')}
   for(let i=0;i<10;i++){const e=$('#pc'+i);if(i===6){await t.click(e,500);e.classList.add('no');$('#qt6').classList.add('red')}else{e.classList.add('ok');if(t.anim)await t.wait(90)}$('#qA').textContent=i<6?i+1:i}
   $('#qA').textContent='9';$('#qR').textContent='1';$('#qRb').classList.add('r');
   await t.type('#qN','007 第 2 处点胶溢出至相邻器件',55);await t.click('#qSub');$('#qDone').classList.add('on');await t.wait(2600)}},
 {g:4,l:'车间看板',who:['班组长　管理者','车间大屏','MES 看板'],h:'车间看板实时汇总',p:'看板按订单显示每道工序的状态，异常用红色标出。点开即可看到照片和检验记录，不用到现场询问。',was:'到各楼层翻看纸单，或电话询问进度。',next:'回写金蝶',dur:10000,
  async run(t){show('sc-bd');$('#bPop').classList.remove('on');await t.wait(1800);await t.click('#bRed',1000);
   const bd=$('.bd').getBoundingClientRect(),r=$('#bRed').getBoundingClientRect();const p=$('#bPop');p.style.left=Math.min((r.left-bd.left)/scale-140,690)+'px';p.style.top=((r.bottom-bd.top)/scale+8)+'px';p.classList.add('on');await t.wait(4200)}},
 {g:4,l:'回写金蝶',who:['计划员','办公电脑','金蝶云星空'],h:'进度与结果回写金蝶',p:'MES 把开工、完工和合格数量回写金蝶生产订单。计划员不离开金蝶，也能看到车间的真实进度。',was:'等纸单回收后，在金蝶手工办理完工汇报。',next:'演示结束',dur:13000,
  async run(t){show('sc-erp');$('#kBill').hidden=true;$('#kList').hidden=false;$('#kt2').hidden=true;$('#kt1').classList.add('on');
   const r=$('#er2');r.querySelector('.bs').innerHTML=tag('已审核','a');r.querySelector('.ys').innerHTML=tag('开工','b');
   if(t.anim){r.classList.remove('flash');void r.offsetWidth;r.classList.add('flash')}
   await t.move(r.querySelector('.ys'),900);await t.toast('#kToast','MES 回写：已开工','2026-12-21 08:32　首道 010 准备 开工',2600);clearToasts();
      if(t.anim){const f=document.createElement('div');f.className='ff on';f.innerHTML='<b>全部 17 道工序完成后</b><span>入库前最后一道工序提交，MES 回写完工</span>';$('#sc-erp .kd').appendChild(f);await t.wait(2400);f.remove()}
   r.querySelector('.ys').innerHTML=tag('完工','a');r.querySelector('.q1').textContent='9';r.querySelector('.q2').innerHTML='<span style="color:#d93636">1</span>';
   if(t.anim){r.classList.remove('flash');void r.offsetWidth;r.classList.add('flash')}
   await t.move(r.querySelector('.q2'),900);await t.toast('#kToast','MES 回写：已完工','合格 9 件，不合格 1 件（不合格品评审中）。生产入库按金蝶原流程办理',4200)}}
];

function rail(){const n=$('#rail');n.innerHTML=G.map((g,gi)=>`<div class="grp"><span class="gname">${g}</span><div class="gsteps">${STEPS.map((s,i)=>s.g===gi?`<button class="st" data-i="${i}"><b>${i+1}</b>${s.l}</button>`:'').join('')}</div></div>`).join('');n.onclick=e=>{const b=e.target.closest('.st');if(b)play(+b.dataset.i)}}
function mark(k){$$('.rail .st').forEach((b,i)=>{b.classList.toggle('on',i===k);b.classList.toggle('done',i<k);b.style.setProperty('--p','0%')});
  const s=STEPS[k];$('#note').innerHTML=`<div class="who"><div><span>角色</span><b>${s.who[0]}</b></div><div><span>设备</span><b>${s.who[1]}</b></div><div><span>界面</span><b>${s.who[2]}</b></div></div><div class="fade"><div class="num">${String(k+1).padStart(2,'0')}<small>/ ${STEPS.length}</small></div><h2>${s.h}</h2><p>${s.p}</p></div><div class="was fade"><span>纸质随工单方式</span>${s.was}</div><div class="next"><span>下一步</span>${s.next}</div>`}
function build(){ERP_ROWS[2][4]=tag('创建','c');ERP_ROWS[2][5]=tag('计划','c');$('#view').innerHTML=erpScene()+mesScene()+stationScene()+qcScene()+boardScene()}
async function play(k){
  k=Math.max(0,Math.min(STEPS.length-1,k));const my=++token;idx=k;build();
  try{for(let i=0;i<k;i++){await STEPS[i].run(mk(my,false,1));clearToasts()}
    for(let i=k;i<STEPS.length;i++){idx=i;elapsed=0;mark(i);clearToasts();await STEPS[i].run(mk(my,true,STEPS[i].dur));setP(1);await mk(my,true,1e9).wait(900)}
    paused=true;$('#bPlay').textContent='播放'}catch(e){if(!(e instanceof Abort))console.error(e)}
}
$('#bPlay').onclick=()=>{if(paused&&idx===STEPS.length-1&&$('#bPlay').textContent==='播放'&&$('.rail .st.on')?.style.getPropertyValue('--p')==='100%'){paused=false;$('#bPlay').textContent='暂停';play(0);return}paused=!paused;$('#bPlay').textContent=paused?'播放':'暂停'};
$('#bPrev').onclick=()=>play(idx-1);$('#bNext').onclick=()=>play(idx+1);$('#bAgain').onclick=()=>{paused=false;$('#bPlay').textContent='暂停';play(0)};
addEventListener('keydown',e=>{if(e.key===' '){e.preventDefault();$('#bPlay').click()}if(e.key==='ArrowRight')play(idx+1);if(e.key==='ArrowLeft')play(idx-1)});
addEventListener('resize',fit);fit();rail();
const q=+new URLSearchParams(location.search).get('s')||+location.hash.slice(1)||1;play(q-1);
