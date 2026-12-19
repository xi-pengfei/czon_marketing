// 通用：选择器、图标、金蝶与 MES 外壳、AI 助手面板、演示引擎。
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const MO='MO2612-0037',PT='PT2612-0037',LOT='2612-02',PROD='通用发控单元数据记录组件',MODEL='K25019',DOC='Q/GX.K25019.PC.01';
const ROUTE=[['准备','2F-01'],['回流焊','2F-02',1],['入厂检验','1F-QC'],['阻抗测试','2F-03'],['软件灌装','2F-04'],['测试','2F-05'],['三防','2F-06',1],['检验1','1F-QC'],['点胶加固','2F-09',1],['检验2','1F-QC'],['装配','3F-01',1],['检验3','1F-QC'],['环境应力筛选','3F-02'],['质量一致性检验','1F-QC'],['产品标识','3F-03',1],['包装','3F-04'],['入库','成品库']];
const STD=[3,8,2,4,3,6,5,2,4.5,2,9,2,30,3,2,3,1];// 单件标准工时（分钟）
const SHORT=['准备','回流焊','入检','阻抗','灌装','测试','三防','检1','点胶','检2','装配','检3','筛选','一致性','标识','包装','入库'];
const no=i=>String((i+1)*10).padStart(3,'0');
const sn=i=>String(i+1).padStart(3,'0');
const PINS=[[35.2,13.6,'顶部器件'],[89.4,30.9,'纽扣电池'],[27.2,49.5,'矩形连接器'],[49.9,84.4,'底部芯片']];
const P=(d)=>`<svg viewBox="0 0 24 24">${d}</svg>`;
const ICON={
 home:P('<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>'),
 plan:P('<rect x="3" y="4.5" width="18" height="16.5" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4M7.5 14h3M13.5 14h3M7.5 17.5h3"/>'),
 exec:P('<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8 21h8M12 17v4M10 8.5l4 2-4 2z"/>'),
 qual:P('<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.2 2.2 4.4-4.4"/>'),
 trace:P('<circle cx="6" cy="5.5" r="2.5"/><circle cx="18" cy="18.5" r="2.5"/><path d="M6 8v3.5a3 3 0 0 0 3 3h6a3 3 0 0 1 3 3"/><circle cx="18" cy="5.5" r="2.5"/><path d="M18 8v8"/>'),
 equip:P('<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9.5 9.5h5v5h-5zM9 2.5v3.5M15 2.5v3.5M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>'),
 mat:P('<path d="m3.5 7.5 8.5-4.5 8.5 4.5v9L12 21l-8.5-4.5z"/><path d="m3.5 7.5 8.5 4.5 8.5-4.5M12 12v9"/>'),
 craft:P('<path d="M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.5V8h5.5M8.5 13h7M8.5 17h5"/>'),
 board:P('<path d="M3 3v18h18"/><path d="M7.5 16v-5M12 16V7M16.5 16v-8"/>'),
 set:P('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-2.7 1.1V21a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-2.7-1.1l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0-1.1-2.7H3a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.1-2.7l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 2.7-1.1V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 2.7 1.1l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0 1.1 2.7H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1.3z"/>'),
 pulse:P('<path d="M3 12h4l3-7 4 14 3-7h4"/>'),
 alert:P('<path d="M12 3 2 20h20z"/><path d="M12 9.5v5M12 17.5v.5"/>'),
 box:P('<path d="M21 8v12H3V8M1.5 3.5h21V8h-21zM10 12h4"/>'),
 file:P('<path d="M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.5V8h5.5"/>'),
 chat:P('<path d="M21 12a8 8 0 0 1-11.6 7.1L3.5 20.5l1.4-5.4A8 8 0 1 1 21 12z"/>')
};
const NAV=[['工作台','home'],['计划','plan'],['执行','exec'],['质量','qual'],['追溯','trace'],['设备','equip'],['物料','mat'],['工艺','craft'],['看板','board']];
function czShell(o){
 const nav=NAV.map(([t,ic])=>`<div class="it ${o.nav===t?'on':''}">${ICON[ic]}<span>${t}</span>${o.badge&&o.badge[t]?`<span class="bd2">${o.badge[t]}</span>`:''}</div>`).join('');
 return `<div class="pc"><div class="scr"><div class="cz">
  <div class="czNav"><div class="lg">MES</div>${nav}<div class="it" style="margin-top:auto;margin-bottom:8px">${ICON.set}<span>管理</span></div></div>
  <div class="czMain"><div class="czTop"><span class="cr">${o.crumb.map((c,i)=>i===o.crumb.length-1?`<b>${c}</b>`:c+'　/　').join('')}</span><span class="sys">甘鑫科技　制造执行系统 MES</span>${o.ai?'':'<span class="aib"><b>AI</b>助手</span>'}<span class="me"><i>${o.user[0]}</i>${o.user[1]}</span></div>
  <div class="czBody"><div class="czPage" ${o.pid?`id="${o.pid}"`:''}>${o.body}</div>${o.ai?aiPanel(o.ai):''}</div></div>
  <div class="ctoast" id="${o.toast||'cToast'}"><i></i><div><b></b><span></span></div></div>
  ${o.extra||''}
 </div></div></div>`;
}
function aiPanel(id){return `<div class="ai"><div class="ah"><b>AI</b>助手<small>按你的权限查询，写操作需你确认</small></div><div class="msgs" id="${id}M"><div class="m a">说你要了解什么，我会在你有权限的数据里查，回答里写明依据。拿不准的会先问你。</div></div><div class="cmp"><div class="tx" id="${id}T"></div><small>Enter 发送</small><span class="send" id="${id}S"></span></div></div>`}
// 金蝶云星空外壳
const kdTop=(logo,org,user,ch)=>`<div class="kdTop"><span class="menu">${'<i></i>'.repeat(9)}</span><b class="logo">${logo}</b><span class="org">${org}</span><span class="search">搜索功能、单据</span><span class="user"><i>${ch}</i>${user}</span></div>`;
const bar=items=>`<div class="kdBar">${items.map(x=>x==='|'?'<span class="sep"></span>':`<span class="b${x[2]?' dd':''}" ${x[1]?`id="${x[1]}"`:''}><i></i>${x[0]}${x[3]||''}</span>`).join('')}</div>`;
const tag=(t,c)=>`<span class="st-tag st-${c}">${t}</span>`;
const chip=(t,c='')=>`<span class="chip ${c}">${t}</span>`;
const now=(k,t,rows,id)=>`<div class="ccard now" ${id?`id="${id}"`:''}><div class="k">${ICON.pulse}此刻<small>${k}</small></div><div class="t">${t}</div>${rows}</div>`;
const nrow=(ic,cls,b,s,go,id)=>`<div class="nrow" ${id?`id="${id}"`:''}><span class="ic ${cls}">${ICON[ic]}</span><div class="tx"><b>${b}</b><span>${s}</span></div><span class="go">${go||''}</span></div>`;
const ctable=(cols,rows,cls='',id='')=>`<table class="ct ${cls}" ${id?`id="${id}"`:''}><colgroup>${cols.map(c=>`<col ${c[1]?`width="${c[1]}"`:''}>`).join('')}</colgroup><thead><tr>${cols.map(c=>`<th${c[2]?' style="text-align:right"':''}>${c[0]}</th>`).join('')}</tr></thead><tbody>${rows}</tbody></table>`;

/* ---------- 演示引擎 ---------- */
let scale=1,idx=0,token=0,paused=false,elapsed=0,CUR=null,SPEED=1;
class Abort extends Error{}
function pos(el){const r=el.getBoundingClientRect(),s=$('#stage').getBoundingClientRect();return[(r.left-s.left+r.width/2)/scale,(r.top-s.top+r.height/2)/scale]}
const sec=t=>{const[a,b,c]=t.split(':').map(Number);return a*3600+b*60+c};
const hms=s=>{s=Math.round(s);return[s/3600|0,(s%3600)/60|0,s%60].map(x=>String(x).padStart(2,'0')).join(':')};
function mk(my,anim,dur){
 const chk=()=>{if(my!==token)throw new Abort()};
 const wait=async ms=>{if(!anim)return;let t=0;while(t<ms){chk();await new Promise(r=>setTimeout(r,40));if(!paused){t+=40*SPEED;elapsed+=40*SPEED;setP(elapsed/dur)}}chk()};
 const el=s=>typeof s==='string'?$(s):s;
 const T={anim,wait,
  async move(sel,ms=800){if(!anim)return;const[x,y]=pos(el(sel));const c=$('#cur');c.style.opacity=1;c.style.left=x+'px';c.style.top=y+'px';await wait(ms)},
  async click(sel,ms){if(!anim)return;await T.move(sel,ms);const c=$('#cur');c.classList.remove('clk');void c.offsetWidth;c.classList.add('clk');await wait(300)},
  async type(sel,txt,ms=70){const e=el(sel);if(!anim){e.textContent=txt;return}await T.move(e,600);e.textContent='';for(const ch of txt){e.textContent+=ch;await wait(ms)}},
  async toast(id,b,s,ms=2600){const t=el(id);t.querySelector('b').textContent=b;t.querySelector('span').textContent=s;if(!anim)return;t.classList.add('on');await wait(ms)},
  async ff(id,b,s,ms=2400){if(!anim)return;const f=el(id);f.querySelector('b').textContent=b;f.querySelector('span').textContent=s;const i=f.querySelector('i');i.style.transition='none';i.style.width='0';f.classList.add('on');await wait(60);i.style.transition='';i.style.width='100%';await wait(ms);f.classList.remove('on');await wait(300)},
  async count(sel,to,ms=1200){const e=el(sel);const from=sec(e.textContent),T2=sec(to);if(!anim){e.textContent=to;return}const n=Math.ceil(ms/40);for(let k=1;k<=n;k++){e.textContent=hms(from+(T2-from)*k/n);await wait(40)}},
  async num(sel,to,ms=900,dec=0){const e=el(sel);const from=parseFloat(e.textContent)||0;if(!anim){e.textContent=to.toFixed(dec);return}const n=Math.ceil(ms/40);for(let k=1;k<=n;k++){e.textContent=(from+(to-from)*k/n).toFixed(dec);await wait(40)}},
  // AI 助手：用户提问、检索过程、回答
  sc(id){const m=$('#'+id+'M');if(m)m.scrollTo({top:m.scrollHeight,behavior:anim?'smooth':'auto'})},
  async ask(id,q){const tx=$('#'+id+'T');await T.type(tx,q,anim?55:0);await T.click('#'+id+'S',500);tx.textContent='';$('#'+id+'M').insertAdjacentHTML('beforeend',`<div class="m u">${q}</div>`);T.sc(id);await wait(400)},
  async think(id,items){const box=document.createElement('div');box.className='m sys';$('#'+id+'M').appendChild(box);for(const it of items){box.insertAdjacentHTML('beforeend',`<div><i></i>${it}</div>`);T.sc(id);await wait(650);box.lastChild.classList.add('ok')}await wait(300)},
  async say(id,html){$('#'+id+'M').insertAdjacentHTML('beforeend',`<div class="m a">${html}</div>`);T.sc(id);await wait(600)}
 };
 return T;
}
const show=id=>{$$('.scene').forEach(s=>s.classList.toggle('on',s.id===id))};
const clearToasts=()=>$$('.toast,.ctoast').forEach(t=>t.classList.remove('on'));
function setP(p){const on=$('.rail .st.on');if(on)on.style.setProperty('--p',Math.min(100,p*100)+'%')}
function rail(){const C=CUR,n=$('#rail');n.innerHTML=C.groups.map((g,gi)=>`<div class="grp"><span class="gname">${g}</span><div class="gsteps">${C.steps.map((s,i)=>s.g===gi?`<button class="st" data-i="${i}"><b>${i+1}</b>${s.l}</button>`:'').join('')}</div></div>`).join('');n.onclick=e=>{const b=e.target.closest('.st');if(b){paused=false;syncPlay();play(+b.dataset.i)}}}
function mark(k){const C=CUR;$$('.rail .st').forEach((b,i)=>{b.classList.toggle('on',i===k);b.classList.toggle('done',i<k);b.style.setProperty('--p','0%')});
 const s=C.steps[k];$('#note').innerHTML=`<div class="who"><div><span>角色</span><b>${s.who[0]}</b></div><div><span>设备</span><b>${s.who[1]}</b></div><div><span>界面</span><b>${s.who[2]}</b></div></div><div class="fade"><div class="num">${String(k+1).padStart(2,'0')}<small>/ ${C.steps.length}</small></div><h3>${s.h}</h3><p>${s.p}</p></div>${s.was?`<div class="was fade"><span>${C.wasLabel||'原来的做法'}</span>${s.was}</div>`:''}<div class="next"><span>下一步</span>${s.next||'本段结束'}</div>`}
function syncPlay(){const b=$('#bPlay');if(b)b.textContent=paused?'播放':'暂停'}
let ended=false;
async function play(k){
 const C=CUR;if(!C)return;k=Math.max(0,Math.min(C.steps.length-1,k));const my=++token;idx=k;ended=false;$('#view').innerHTML=C.build();$('#cur').style.opacity=0;
 try{for(let i=0;i<k;i++){await C.steps[i].run(mk(my,false,1));clearToasts()}
  for(let i=k;i<C.steps.length;i++){idx=i;elapsed=0;mark(i);clearToasts();await C.steps[i].run(mk(my,true,C.steps[i].dur));setP(1);await mk(my,true,1e9).wait(900)}
  ended=true;paused=true;syncPlay()}catch(e){if(!(e instanceof Abort))console.error(e)}
}
function stopDemo(){token++;CUR=null;$('#cur').style.opacity=0}
const CH={};
