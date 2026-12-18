const {chromium}=require('playwright');
const assert=require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch()
 try{
  const p=await browser.newPage({viewport:{width:1440,height:810},recordVideo:{dir:require('os').tmpdir()+'/gxRecord',size:{width:1440,height:810}},reducedMotion:'no-preference'})
  const errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  await p.goto('file://'+__dirname+'/index.html#flow')
  for(let [id,length] of [[4,7],[40,17],[14,6],[16,6]]){
   if(id!==4)await p.evaluate(n=>switchMap(n),id)
   await p.waitForFunction(()=>!running,null,{timeout:51000})
   assert.equal(await p.evaluate(()=>beat+1),length)
   console.log(id,length)
  }
  assert.deepEqual(errors,[])
  await p.waitForTimeout(900)
  const v=p.video()
  await p.close();await v.saveAs(process.argv[2]||__dirname+'/MES四张流转动画.webm')
 }finally{await browser.close()}
})()
