"""网页演示打包工具：把若干 <section> 拼成一个可独立运行、可翻页的网页。build_deck.py 与 build_vi.py 共用。"""
import html
import re
import shutil

# 国内访问 Google Fonts 不稳定时，回退到系统自带的中文字体
fallback_css = ""  # 字体只用系统自带（见 deck.css 的 --zh / --en）
player_css = """
html,body{margin:0;height:100%;background:#120A33;overflow:hidden;font-family:"Microsoft YaHei","PingFang SC",Arial,sans-serif;}
body.idle{cursor:none;}
#stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:center center;box-shadow:0 30px 120px rgba(0,0,0,.45);}
#stage>section{position:absolute;inset:0;box-sizing:border-box;width:1920px;height:1080px;display:none;}
#stage>section.active{display:flex;}
#nav{position:fixed;inset:0;display:flex;z-index:5;}
#nav div{flex:1;cursor:pointer;}
#nav #prev{flex:0 0 30%;}
/* 进度条：品牌渐变 */
#prog{position:fixed;left:0;bottom:0;height:4px;width:0;background:linear-gradient(90deg,#58C1CB,#5B53D9 40%,#7232DF);z-index:9;transition:width .35s ease;}
/* 控制条：鼠标移动时出现 */
#bar{position:fixed;left:50%;bottom:22px;transform:translate(-50%,12px);display:flex;align-items:center;gap:4px;padding:6px;border-radius:14px;
  background:rgba(18,10,51,.78);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.12);
  color:#fff;z-index:10;opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;font-size:14px;}
body.ui #bar{opacity:1;transform:translate(-50%,0);pointer-events:auto;}
#bar button{all:unset;cursor:pointer;height:36px;min-width:36px;padding:0 10px;border-radius:9px;display:flex;align-items:center;justify-content:center;gap:6px;color:rgba(255,255,255,.88);box-sizing:border-box;}
#bar button:hover{background:rgba(255,255,255,.12);color:#fff;}
#bar .n{font-family:Arial,sans-serif;letter-spacing:.08em;min-width:78px;text-align:center;color:rgba(255,255,255,.7);}
#bar .sep{width:1px;height:20px;background:rgba(255,255,255,.15);margin:0 4px;}
#bar kbd{font:11px Arial;padding:1px 5px;border-radius:4px;border:1px solid rgba(255,255,255,.25);color:rgba(255,255,255,.6);}
/* 总览 */
#grid{position:fixed;inset:0;z-index:20;background:#120A33;overflow:auto;display:none;padding:56px 64px 80px;box-sizing:border-box;}
body.overview #grid{display:block;}
#grid>h2{margin:0 0 24px;color:#fff;font-size:20px;font-weight:700;letter-spacing:.04em;}
#grid>h2 span{color:rgba(255,255,255,.5);font-weight:400;font-size:14px;margin-left:12px;}
#grid .g{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;}
#grid .t{cursor:pointer;}
#grid .f{position:relative;aspect-ratio:16/9;border-radius:10px;overflow:hidden;outline:2px solid transparent;outline-offset:3px;transition:outline-color .2s,transform .2s;background:#F7F6FB;}
#grid .t:hover .f{transform:translateY(-3px);} #grid .t.cur .f{outline-color:#7B3FE6;}
#grid .f>div{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;pointer-events:none;}
#grid .f section{display:flex !important;position:absolute;inset:0;width:1920px;height:1080px;box-sizing:border-box;}
#grid .f section *{animation:none !important;}
#grid .c{margin-top:8px;color:rgba(255,255,255,.72);font-size:13px;display:flex;gap:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
#grid .c b{font-family:Arial;color:#fff;}
/* 讲稿 */
#notes{position:fixed;left:24px;top:24px;max-width:560px;z-index:12;padding:16px 20px;border-radius:12px;background:rgba(18,10,51,.88);color:#fff;
  font-size:16px;line-height:1.7;border:1px solid rgba(255,255,255,.12);display:none;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);}
#notes b{display:block;font-size:12px;letter-spacing:.2em;color:#C9C2E8;margin-bottom:6px;font-family:Arial;}
body.shownotes #notes{display:block;}
/* 首次提示 */
#tip{position:fixed;left:50%;top:28px;transform:translateX(-50%);z-index:11;padding:10px 18px;border-radius:999px;background:rgba(18,10,51,.8);
  color:rgba(255,255,255,.85);font-size:14px;border:1px solid rgba(255,255,255,.12);transition:opacity .6s;}
#tip.hide{opacity:0;pointer-events:none;}
@media (max-width:700px){#bar .hide-s{display:none;} #tip{display:none;}}
@media print{#bar,#prog,#nav,#tip,#notes,#grid{display:none !important;}}
"""

player_js = r"""
const S=[...document.querySelectorAll('#stage>section')],st=document.getElementById('stage'),B=document.body;
const N=S.map(s=>s.dataset.notes||''),T=S.map(s=>s.dataset.title||'');
let i=0,timer;
function fit(){const k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform=`translate(-50%,-50%) scale(${k})`;}
function go(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>s.classList.toggle('active',j===i));
  document.getElementById('cnt').textContent=`${String(i+1).padStart(2,'0')} / ${String(S.length).padStart(2,'0')}`;
  document.getElementById('prog').style.width=((i+1)/S.length*100)+'%';
  document.getElementById('nt').textContent=N[i]||'（本页没有讲稿）';
  document.querySelectorAll('#grid .t').forEach((t,j)=>t.classList.toggle('cur',j===i));
  history.replaceState(null,'','#'+(i+1));}
function ui(){B.classList.add('ui');B.classList.remove('idle');clearTimeout(timer);timer=setTimeout(()=>{if(!document.querySelector('#bar:hover')){B.classList.remove('ui');if(document.fullscreenElement)B.classList.add('idle');}},2200);}
function fs(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();}
function ov(on){B.classList.toggle('overview',on);if(on){buildGrid();const c=document.querySelector('#grid .t.cur');c&&c.scrollIntoView({block:'center'});}}
let built=false;
function buildGrid(){if(built){scaleGrid();return;}built=true;const g=document.querySelector('#grid .g');
  S.forEach((s,j)=>{const t=document.createElement('div');t.className='t';const f=document.createElement('div');f.className='f';const w=document.createElement('div');
    w.appendChild(s.cloneNode(true));f.appendChild(w);t.appendChild(f);const c=document.createElement('div');c.className='c';
    c.innerHTML=`<b>${String(j+1).padStart(2,'0')}</b><span></span>`;c.querySelector('span').textContent=T[j];t.appendChild(c);
    t.onclick=()=>{go(j);ov(false);};g.appendChild(t);});
  go(i);requestAnimationFrame(scaleGrid);}
function scaleGrid(){document.querySelectorAll('#grid .f').forEach(f=>{f.firstChild.style.transform=`scale(${f.clientWidth/1920})`;});}
addEventListener('resize',()=>{fit();if(built)scaleGrid();});
addEventListener('mousemove',ui);
addEventListener('keydown',e=>{const k=e.key;
  if(B.classList.contains('overview')){if(k==='Escape'||k==='g'||k==='G')ov(false);return;}
  if(['ArrowRight','ArrowDown','PageDown',' ','Enter'].includes(k)){e.preventDefault();go(i+1);}
  else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(k)){e.preventDefault();go(i-1);}
  else if(k==='Home')go(0);else if(k==='End')go(S.length-1);
  else if(k==='f'||k==='F')fs();else if(k==='g'||k==='G'||k==='Escape'&&!document.fullscreenElement)ov(true);
  else if(k==='n'||k==='N')B.classList.toggle('shownotes');
  else if(/^[0-9]$/.test(k)){/* 数字+回车跳页 */}});
let buf='',bt;addEventListener('keydown',e=>{if(/^[0-9]$/.test(e.key)){buf+=e.key;clearTimeout(bt);bt=setTimeout(()=>{go(parseInt(buf)-1);buf='';},700);}});
document.getElementById('prev').onclick=()=>go(i-1);document.getElementById('next').onclick=()=>go(i+1);
document.querySelectorAll('#bar [data-a]').forEach(b=>b.onclick=e=>{e.stopPropagation();({prev:()=>go(i-1),next:()=>go(i+1),grid:()=>ov(true),notes:()=>B.classList.toggle('shownotes'),fs})[b.dataset.a]();});
document.querySelector('#grid .x').onclick=()=>ov(false);
let tx=null;addEventListener('touchstart',e=>tx=e.touches[0].clientX,{passive:true});addEventListener('touchend',e=>{if(tx===null||B.classList.contains('overview'))return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>40)go(i+(d<0?1:-1));tx=null;});
fit();go((parseInt(location.hash.slice(1))||1)-1);
const tip=document.getElementById('tip');ui();setTimeout(()=>tip.classList.add('hide'),4500);
"""

def render(title, sections, css, faces, out, assets=()):
    """sections: [(html, 是否加页眉)]；assets: 要复制到 out 同级 assets/ 的目录。"""
    font_links = "\n".join(f'<link rel="stylesheet" href="{html.escape(f["href"])}">' for f in faces.values() if f.get("href"))
    total = len(sections)
    slides = []
    for n, text in enumerate(sections, 1):
        m = re.search(r"<aside>(.*?)</aside>", text, flags=re.S)
        notes = html.escape(re.sub(r"\s+", " ", m.group(1)).strip()) if m else ""
        text = re.sub(r"<aside>.*?</aside>", "", text.strip(), flags=re.S)
        h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", text, flags=re.S) or re.search(r'<p class="big[^"]*">(.*?)</p>', text, flags=re.S)
        ttl = html.escape(re.sub(r"<[^>]+>", "", h.group(1)).strip()) if h else ""
        head, rest = text.split(">", 1)
        head += f' data-notes="{notes}" data-title="{ttl}"'
        chrome = '<div class="dots"></div>'
        if "nochrome" not in head:
            dark = any(c in head for c in ('"grad', ' grad', '"sky', ' sky', '"gold', ' gold'))
            mark = "mark.svg" if dark else "mark-light.svg"  # 右上角：标志在上 + 一行「AI Native 先行一步」（雅黑 Bold，导出 PPT 时为可编辑文字）
            chrome += (f'<div class="brand {"dk" if dark else "lt"}"><img src="assets/{mark}" alt="czon"><span class="bt">AI Native 先行一步</span></div>'
                       f'<div class="pageno">{n:02d} / {total:02d}</div>')
        slides.append(head + ">" + chrome + rest)
    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
{font_links}
<style>{css}{fallback_css}{player_css}</style>
</head>
<body>
<div id="nav"><div id="prev"></div><div id="next"></div></div>
<div id="stage">
{chr(10).join(slides)}
</div>
<div id="prog"></div>
<div id="tip">← → 翻页 · G 总览 · N 讲稿 · F 全屏</div>
<div id="notes"><b>讲稿</b><span id="nt"></span></div>
<div id="grid"><h2>全部页面<span>点击跳转 · Esc 返回</span></h2><div class="g"></div><button class="x" style="all:unset;position:fixed;top:18px;right:28px;cursor:pointer;color:#fff;font-size:30px;">×</button></div>
<div id="bar">
<button data-a="prev" title="上一页（←）">‹</button><span class="n" id="cnt"></span><button data-a="next" title="下一页（→）">›</button>
<span class="sep"></span>
<button data-a="grid" title="总览（G）">▦ <span class="hide-s">总览</span></button>
<button data-a="notes" class="hide-s" title="讲稿（N）">✎ 讲稿</button>
<button data-a="fs" title="全屏（F）">⤢ <span class="hide-s">全屏</span></button>
</div>
<script>{player_js}</script>
</body>
</html>
"""

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    for a in assets:
        shutil.copytree(a, out.parent / "assets", dirs_exist_ok=True)
    return total
