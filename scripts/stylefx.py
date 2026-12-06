"""效果页共用的风格 CSS。"""

# ---------- 甲 · 玻璃拟态 ----------
# 原则：玻璃后面必须有东西（有色的光）；模糊 + 提饱和；1px 亮边 + 顶部高光模拟边缘反光；
# 浅底上用白色半透明，深底上用更淡的白；文字对比度不能因透明而下降。
GLASS = """
/* 内容页：珍珠白上铺三团很淡的品牌色光，让玻璃有东西可透 */
section:not(.grad):not(.sky):not(.gold){
  background:
    radial-gradient(900px 700px at 8% 92%, rgba(88,193,203,.30), transparent 70%),
    radial-gradient(1000px 800px at 92% 10%, rgba(114,50,223,.26), transparent 70%),
    radial-gradient(700px 600px at 60% 70%, rgba(74,137,209,.18), transparent 70%),
    var(--paper);
}
section:not(.grad):not(.sky):not(.gold)::after{ opacity:.05; }
.card, .window, .node, .logo{
  background:rgba(255,255,255,.42) !important;
  -webkit-backdrop-filter:blur(28px) saturate(170%); backdrop-filter:blur(28px) saturate(170%);
  border:1px solid rgba(255,255,255,.75) !important; border-radius:26px;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.95), inset 0 -1px 0 rgba(90,60,200,.06), 0 24px 60px rgba(60,40,140,.10) !important;
}
.card::before{ background:var(--strip); opacity:.85; }
.window .bar{ background:rgba(255,255,255,.35); color:var(--ink); border-bottom:1px solid rgba(255,255,255,.7); }
.window .bar i{ background:rgba(91,43,201,.35); }
.window .live{ color:var(--violet); }
.window .body{ background:transparent; }
/* 深色页：玻璃浮在光带之上，透出光带的颜色 */
.grad .card, .sky .card, .gold .card{
  background:rgba(255,255,255,.07) !important; border-color:rgba(255,255,255,.22) !important;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.35), 0 30px 80px rgba(0,0,0,.25) !important;
}
#cover .cover-text{
  align-self:flex-start; padding:56px 72px 60px; border-radius:36px;
  background:rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.20);
  -webkit-backdrop-filter:blur(36px) saturate(160%); backdrop-filter:blur(36px) saturate(160%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.35), 0 40px 100px rgba(0,0,0,.28);
}
section.grad::before, section.sky::before, section.gold::before{ top:48%; height:50%; opacity:.95; }
.end-row{ border-top:none; padding:26px 40px; border-radius:28px;
  background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.2);
  -webkit-backdrop-filter:blur(30px) saturate(160%); backdrop-filter:blur(30px) saturate(160%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.3); }
"""
