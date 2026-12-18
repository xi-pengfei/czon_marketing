function tick(){
if(!auto)return
if(d.s===8){halt();render();return}
if(d.s===4&&!zoom){zoom=true;render();timer=setTimeout(tick,2000);return}
let target=$('article .primary')||$('article.station .commands .primary')
if(d.s===6&&view===13&&d.checks.includes(0))target=document.querySelectorAll('.choice')[d.checks.indexOf(0)].querySelector('button')
if(!target||target.disabled){timer=setTimeout(tick,300);return}
let r=target.getBoundingClientRect(),b=m.getBoundingClientRect(),scale=b.width/1440,x=(r.left-b.left+r.width*.72)/scale,y=(r.top-b.top+r.height*.55)/scale
let hand=document.createElement('div');hand.className='touch';hand.style.left=x+'px';hand.style.top=y+'px';hand.innerHTML='<svg width="54" height="62" viewBox="0 0 54 62"><path fill="white" stroke="#241644" stroke-width="2" d="M8 34V7Q12 -1 17 7V22Q21 17 25 22Q30 18 34 25Q44 22 44 33L40 51H16L1 36Q0 27 8 34Z"/></svg>';m.append(hand);hand.animate([{translate:'35px 45px',opacity:0},{translate:'0 0',opacity:1,offset:.55},{scale:.87,offset:.8},{scale:1}],{duration:850})
timer=setTimeout(()=>{if(!auto)return;hand.remove();target.onclick();timer=setTimeout(tick,1500)},850)
}
