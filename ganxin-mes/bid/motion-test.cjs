const {chromium}=require('playwright'),assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch()
 try{
  let p=await browser.newPage({viewport:{width:1366,height:768},reducedMotion:'no-preference'}),errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  await p.goto('file://'+__dirname+'/../index.html')
  await p.waitForSelector('.storyJump')
  await p.locator('.storyJump').nth(1).click()
  assert.equal(await p.locator('.chapter').count(),17)
  await p.keyboard.press('Space')
  assert.equal(await p.evaluate(()=>running),false)
  await p.keyboard.press('ArrowRight')
  assert.equal(await p.evaluate(()=>beat),1)
  await p.getByText('上一步',{exact:true}).click()
  assert.equal(await p.evaluate(()=>beat),0)
  await p.locator('.chapter').nth(13).click()
  assert.equal(await p.locator('.current b').innerText(),'质量一致性检验')
  await p.locator('.storyToggle').click()
  assert.equal(await p.evaluate(()=>running),true)
  await p.locator('.storyTabs button').first().click()
  await p.waitForTimeout(600)
  const x=await p.locator('.onLine .parcel').boundingBox()
  await p.waitForTimeout(190)
  const y=await p.locator('.onLine .parcel').boundingBox()
  assert.ok(y.x>x.x)
  await p.evaluate(()=>{
   window.setTimeout=((old)=>(fn,t)=>old(fn,t/30))(setTimeout)
   window.framesSeen=new Set();let old=paintStep
   paintStep=()=>{
    old()
    const type=stories[page].name
    framesSeen.add(type+beat)
    const root=$('.story')
    if(root.getBoundingClientRect().bottom>$('footer').getBoundingClientRect().top)throw Error('Diagram clipped '+type+beat)
    if(!root.querySelector('.onLine')||!root.querySelector('.recipient'))throw Error('Missing active handoff')
   }
   go(1);play()
  })
  await p.waitForFunction(()=>page===24&&!auto,null,{timeout:18000})
  assert.deepEqual(await p.evaluate(()=>[framesSeen.size,d.received,d.photos.length,d.history.map(x=>x.issue)]),[36,2,2,['doc','']])
  assert.deepEqual(errors,[])
  console.log('PASS · 36 animated steps, movement, pause, seek, whole deck and receipt')
 }finally{await browser.close()}
})()
