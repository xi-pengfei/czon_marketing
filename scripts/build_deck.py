#!/usr/bin/env python3
"""把 deck/ 下的演示源文件打包成一个可独立运行的网页：docs/deck/index.html。

用法：python3 scripts/build_deck.py
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "deck"
OUT = ROOT / "docs" / "deck" / "index.html"

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")

slides = []
for sid in deck["order"]:
    text = (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8").strip()
    # 演讲备注不在页面上显示
    text = re.sub(r"<aside>.*?</aside>", "", text, flags=re.S)
    slides.append(text)

font_links = "\n".join(
    f'<link rel="stylesheet" href="{html.escape(f["href"])}">'
    for f in deck.get("faces", {}).values()
    if f.get("href")
)

# 国内访问 Google Fonts 不稳定时，回退到系统自带的中文字体
fallback_css = """
section{font-family:'Noto Sans SC','PingFang SC','Microsoft YaHei',Arial,sans-serif;}
.epi,.big,.cell h3,.kw h3,.close{font-family:'Noto Serif SC','Songti SC','STSong','SimSun',Georgia,serif;}
"""

player_css = """
html,body{margin:0;height:100%;background:#0d0e11;overflow:hidden;}
#stage{pointer-events:none;position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:center center;}
#stage>section{position:absolute;inset:0;box-sizing:border-box;width:1920px;height:1080px;display:none;}
#stage>section.active{display:flex;}
#hud{position:fixed;right:20px;bottom:14px;font:13px/1 'Space Grotesk',Arial,sans-serif;color:#8a8579;letter-spacing:.1em;user-select:none;}
#nav{position:fixed;inset:0;display:flex;}
#nav div{flex:1;cursor:pointer;}
"""

player_js = """
const S=[...document.querySelectorAll('#stage>section')],hud=document.getElementById('hud'),st=document.getElementById('stage');
let i=0;
function fit(){const k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform=`translate(-50%,-50%) scale(${k})`;}
function go(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>s.classList.toggle('active',j===i));hud.textContent=`${i+1} / ${S.length}`;history.replaceState(null,'','#'+(i+1));}
addEventListener('resize',fit);
addEventListener('keydown',e=>{if(['ArrowRight','ArrowDown','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();go(i+1);}else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(e.key)){e.preventDefault();go(i-1);}else if(e.key==='Home')go(0);else if(e.key==='End')go(S.length-1);else if(e.key==='f'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();}});
document.getElementById('prev').onclick=()=>go(i-1);document.getElementById('next').onclick=()=>go(i+1);
let tx=null;addEventListener('touchstart',e=>tx=e.touches[0].clientX);addEventListener('touchend',e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>40)go(i+(d<0?1:-1));tx=null;});
fit();go((parseInt(location.hash.slice(1))||1)-1);
"""

page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(deck['title'])}</title>
{font_links}
<style>{css}{fallback_css}{player_css}</style>
</head>
<body>
<div id="nav"><div id="prev"></div><div id="next"></div></div>
<div id="stage">
{chr(10).join(slides)}
</div>
<div id="hud"></div>
<script>{player_js}</script>
</body>
</html>
"""

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, encoding="utf-8")
print(f"已生成 {OUT.relative_to(ROOT)}，共 {len(slides)} 页")
