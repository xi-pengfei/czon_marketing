const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch()
 try{
 const p=await b.newPage({viewport:{width:1440,height:810},reducedMotion:'reduce'})
 p.on('pageerror',console.error)
 await p.goto('file://'+__dirname+'/index.html')
 await p.evaluate(()=>{window.pagesForPrint={};window.collect=()=>{
 const node=$('section').cloneNode(true)
 node.querySelectorAll('input:not([type=file])').forEach(x=>x.setAttribute('value',x.value))
 pagesForPrint[page]=node
 };for(let i=1;i<=4;i++){go(i);collect()}go(5)})
 for(let i=0;i<45;i++){
 const [n,s,c,round,overflow]=await p.evaluate(()=>[page,d.s,cam,d.round,$('article').scrollHeight-613])
 if(overflow)console.log('overflow',n,s,c,overflow)
 if(n===5||n===6||n===7||n===8&&s===4||n===9&&c===2||n===10&&await p.evaluate(()=>!!d.report)||n===11||n===12){
 await p.evaluate(()=>collect())
 await p.screenshot({path:'/tmp/live'+n+'-'+round+'.png'})
 }
 if(s===9)break
 await p.evaluate(()=>{auto=true;let old=setTimeout;window.setTimeout=(fn,t)=>{if(t===820)fn();else if(fn!==tick)return old(fn,10)};tick();window.setTimeout=old;halt()})
 await p.waitForTimeout(65)
 }
 await p.evaluate(async()=>{
 for(let n=13;n<=16;n++){go(n);collect()}
 for(let n=1;n<=16;n++){
 let node=pagesForPrint[n];if(!node)throw Error('Missing '+n)
 document.body.append(node)
 }
 await Promise.all([...document.images].map(x=>x.decode()));await document.fonts.ready})
 await p.pdf({path:__dirname+'/MES建设方案.pdf',preferCSSPageSize:true,printBackground:true})
 }finally{await b.close()}
})()
