// 图表页标题（结论句）与入库回执。版式与图表见 deck.js。
const topics={
 15:'工时按报工事件归集，异常工时单列，财务可逐笔复核',
 17:'先建六库、盘清在制，再把新工单切换到 MES',
 18:'六个月完成六个阶段，试运行与上线驻场各留足一个月',
 19:'双方对等设岗，每个阶段都有执行人、签认人和替补',
 20:'分层培训、实操考核，一线人员考核通过后授权上岗',
 21:'上线驻场不少于一个月，一般问题 2 小时响应、24 小时解决',
 22:'验收前锁定三个指标的口径、分母与取证方式',
 23:'软件、实施、测试、培训、维护纳入全包范围',
 24:'验收当天，由甘鑫自己抽单、自己扫码、自己查账'
}
for(let [n,t] of Object.entries(topics))titles[n-1]=t
function stock(){
 let shortage=!d.ready
 return row('<h3>金蝶云星空　MO-2601　　'+tag('工单报文')+'</h3>',tag(shortage?'缺料 1 件':'齐套',shortage?'red':'ok'))+tbl('物料|BOM 需求|线边可用|配送状态',[['线路板 A',d.qty,d.qty,'已签收'],['连接件 B',d.qty,d.qty-Number(shortage),shortage?'待配送 1 件':'已补齐，WMS-01 签收']],'compact stockT')
}
function receive(){
 let n=d.received||0
 return card(row('<h3>完工入库　SG-01</h3>',tag(['待入库','已入库，待过账','金蝶已过账'][n],n===2?'ok':''))+fields([['合格数量',good()],['WMS 入库',n?good():0],['金蝶完工入库',n===2?good():0],['回传工时',n===2?minutes()+' 分钟':'—']])+row(link('查看工序与影像','traveler()'),n===2?link('查看金蝶回执','receipt()'):act(n?'回传金蝶并对账':'确认 WMS 入库','postReceipt()')))
}
function postReceipt(){d.received=(d.received||0)+1;log(d.received===1?'WMS 入库 RK-01，'+good()+' 件':'金蝶完工入库已过账，数量与工时无差异');render()}
function receipt(){modal('金蝶云星空　完工入库回执',tbl('生产订单|事件号|入库|废品|在制|回传工时',[['MO-2601','RK-01-1',good(),d.scrap,0,minutes()+' 分钟']])+'<br>'+tbl('工序|工位|类型|分钟',d.labor.map(x=>[x.step,x.station,x.kind,x.min]),'compact')+caption('同一事件号重复回传只记一次；回执超时先查单，再决定是否补发。'))}
