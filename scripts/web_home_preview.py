#!/usr/bin/env python3
"""首页新版预览（理念领先：AI Native 组织的管理体系）。

python3 scripts/web_home_preview.py [文件名]  → docs/web/<文件名>（默认 h1.html）
沿用现有官网的导航、页脚、site.css；本页新增样式与脚本内联，定稿后并入 build_web.py。
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "web" / (sys.argv[1] if len(sys.argv) > 1 else "h1.html")
cur = (ROOT / "docs" / "web" / "index.html").read_text()

# 现有页头、页脚，改导航与按钮文字
head_nav = re.search(r'<header class="nav">.*?</header>', cur, re.S).group(0)
head_nav = re.sub(r'<nav class="links".*?</nav>',
    '<nav class="links" aria-label="主导航"><a href="./" aria-current=page>首页</a>'
    '<a href="#system">AI Native 组织</a><a href="product/">czon agent</a>'
    '<a href="#pilot">落地与试点</a><a href="open-source/">开源与信创</a></nav>', head_nav, flags=re.S)
head_nav = head_nav.replace("<span>预约 FDE</span>", "<span>预约诊断</span>")
foot = re.search(r'<footer class="foot">.*?</footer>', cur, re.S).group(0)
foot = re.sub(r'<nav class="flinks".*?</nav>',
    '<nav class="flinks" aria-label="页脚导航"><a href="#system">AI Native 组织</a><a href="product/">czon agent</a>'
    '<a href="#pilot">落地与试点</a><a href="open-source/">开源与信创</a><a href="glossary/">术语</a><a href="book-fde/">预约诊断</a></nav>',
    foot, flags=re.S)
CAL = re.search(r'<svg class="ic".*?</svg>', cur, re.S).group(0)

# ---------- 数据 ----------
CAPS = [  # 名称, 问题, 自发使用, 全面限制 (1–4 格), 统一平台的实现, 试点验证
    ("数据主权", "数据、模型与密钥是否由企业掌控", 1, 2,
     "平台与模型可私有部署，任务在独立环境运行，读不到平台密钥", "断网服务器完成离线安装，关闭联网搜索后不再访问公网"),
    ("身份与权限", "AI 是否以本人身份、按本人权限办事", 1, 2,
     "以本人账号访问系统，离职即停用，调岗按当前权限执行", "两名员工分别查询可见与不可见样本；停用账号后任务停止"),
    ("系统连接", "引入 AI 是否需要重建现有系统", 2, 2,
     "钉钉、ERP、CRM 经官方连接器接入，数据库默认只读", "以本人账号连接 ERP，查到一条已知单据并核对原文"),
    ("决策支持", "变化与待办能否主动送达，并附依据", 1, 1,
     "首页分为此刻、需要我做、与我有关，每条依据可回溯原文", "同一单据只保留一条待办，逐条打开依据核对出处"),
    ("能力沉淀", "个人经验能否成为可复用的技能与应用", 1, 1,
     "技能与应用经自动检查、试用与审核后按范围发布", "提交一项技能走完审核发布；作者调岗后照常可用"),
    ("用量与成效", "AI 用量、采纳与合规能否衡量", 1, 1,
     "额度按人或部门分配，采纳率与业务审计统一可查", "设置部门额度后核对用量；从审计记录还原一次业务操作"),
]


def hb(n, d):  # 哈维球：n/4
    return f'<i class="hb" style="--f:{n / 4};--d:{d:.2f}s" role="img" aria-label="{["", "弱", "部分", "部分", "完整"][n]}"></i>'


rows = []
for i, (name, q, a, b, impl, _) in enumerate(CAPS):
    d = 0.25 + i * 0.22
    rows.append(f'<div class="mx-k rv" style="--d:{d:.2f}s"><em>{i + 1:02d}</em><b>{name}</b><small>{q}</small></div>'
                f'<div class="mx-c">{hb(a, d + .1)}</div><div class="mx-c">{hb(b, d + .15)}</div>'
                f'<div class="mx-c on">{hb(4, d + .2)}<span class="rv" style="--d:{d + .3:.2f}s">{impl}</span></div>')
MATRIX = "".join(rows)

# 186 位客户方块：张 6、陈 23（含张）
DOTS = "".join(f'<i class="{"z" if k < 6 else "c" if k < 23 else ""}"></i>' for k in range(186))

SYS4 = [("钉", "钉钉", "付款申请"), ("S", "SRM", "合同 HT-0921"), ("E", "ERP", "入库单"), ("E", "ERP", "资金日报")]
sys_old = "".join(f'<li class="rv" style="--d:{.2 + k * .15:.2f}s"><i>{a}</i><b>{b}</b><span>{c}</span><em>{k + 1}</em></li>' for k, (a, b, c) in enumerate(SYS4))
sys_old += '<li class="rv call" style="--d:.8s"><i>☎</i><b>电话</b><span>问采购</span><em>5</em></li>'
sys_new = "".join(f'<li class="rv" style="--d:{.2 + k * .15:.2f}s"><i>{a}</i><b>{b}</b><span>{c}</span></li>' for k, (a, b, c) in enumerate(SYS4))

EVID = ["合同 HT-0921 第 6 条：11 月 30 日前付清，逾期按日 0.05% 计违约金",
        "入库单 RK-1102 / 1109 / 1116：3 批全部质检合格",
        "资金日报：付款后余额 126 万，不影响月底工资与税款",
        "近 12 个月对该供应商平均晚付 9 天，供应关系已有压力"]
evid = "".join(f'<li class="rv{" risk" if k == 3 else ""}" style="--d:{1.6 + k * .45:.2f}s"><em>{"①②③④"[k]}</em>{t}</li>' for k, t in enumerate(EVID))

DAY = [("08:10", "关注变化", "供应商 B 交期推迟 5 天，影响下周 3 张工单", "钉钉 · ERP · CRM"),
       ("09:00", "完成 3 项决策", "华信精密付款 18.4 万，同意，已写回 ERP", "决策简报 · 依据 4 条"),
       ("10:30", "分派 1 项任务", "“客户 A 追加 3,000 件，月底前能交吗？”", "AI 查 ERP 排产与库存"),
       ("14:00", "跟踪进展", "能交：二车间加一个班，方案已发生产部", "交出去的事 · 已回来"),
       ("17:30", "周度复盘", "客户沟通连续三周下降，建议约两家老客户回访", "工作洞察")]
day = "".join(f'<li class="rv" style="--d:{1.4 + k * .3:.2f}s"><time>{t}</time><b>{h}</b><p>{p}</p><span>{s}</span></li>' for k, (t, h, p, s) in enumerate(DAY))

OLD = [("查找信息", 3.5, "g1"), ("追问进度", 2, "g2"), ("决策", 1.5, "v1"), ("分派与跟进", 1.5, "v2"), ("客户与团队", 1, "v3")]
NEW = [("查找 · 追问", .7, "g1"), ("决策", 2.8, "v1"), ("分派与跟进", 2.2, "v2"), ("客户与团队", 3.3, "v3"), ("复盘", 1, "v4")]


def bar(segs, d0):
    tot = sum(h for _, h, _ in segs)
    return "".join(f'<span class="{c}" style="--w:{h / tot * 100:.2f}%;--d:{d0 + k * .12:.2f}s"><b>{n}</b><em>{h:g} 小时</em></span>' for k, (n, h, c) in enumerate(segs))


STEPS = [("诊断", "第 1–2 周", "访谈岗位、看数据，对照六项基础能力评估就绪度，选定第一个场景。"),
         ("接入", "第 2–5 周", "私有部署平台，按本人账号连接钉钉、ERP、CRM，把骨干经验写成技能。"),
         ("试点", "第 5–10 周", "在一个场景用真实数据运行，六项能力逐条验收。"),
         ("推广", "第 10–12 周", "按范围发布到相邻部门，培训企业自己的维护人员。")]
steps = "".join(f'<li><i>{k + 1:02d}</i><b>{a}</b><em>{w}</em><p>{p}</p></li>' for k, (a, w, p) in enumerate(STEPS))
checks = "".join(f'<li class="rv" style="--d:{.2 + k * .2:.2f}s"><i class="ck"></i><b>{n}</b><span>{v}</span></li>' for k, (n, _, _, _, _, v) in enumerate(CAPS))

RING = [("获取纪要", "腾讯会议 · 钉钉 A1"), ("识别承诺", "纪要技能"), ("分派到人", "钉钉日程与待办"),
        ("跟踪进度", "钉钉待办"), ("到期核验", "邮件 · 共享目录"), ("反馈发起人", "钉钉工作通知")]
import math
ring = "".join(f'<li style="--k:{k};left:{50 + 40 * math.cos(math.radians(k * 60 - 90)):.1f}%;top:{50 + 40 * math.sin(math.radians(k * 60 - 90)):.1f}%"><em>{k + 1:02d}</em><b>{a}</b><span>{s}</span></li>' for k, (a, s) in enumerate(RING))

CSS = r"""
/* ===== 首页新版：理念领先 ===== */
.rv{ opacity:0; transform:translateY(10px); transition:opacity .6s var(--d,0s), transform .6s var(--d,0s); }
.in .rv{ opacity:1; transform:none; }
.eyebrow{ font-size:14px; font-weight:700; color:var(--violet); letter-spacing:.04em; }
.khead .eyebrow{ margin:0 0 10px; color:var(--violet); font-size:14px; }
.khead h2 em{ font-style:normal; color:var(--violet); }
.num{ font-family:Georgia,"Times New Roman",serif; font-variant-numeric:lining-nums tabular-nums; }

/* 首屏：深紫 + 老照片 */
.nhero{ background:var(--deep); color:#fff; position:relative; overflow:hidden; }
.nhero::before{ content:""; position:absolute; inset:0; background:radial-gradient(60% 80% at 20% 30%,rgba(114,50,223,.45),transparent 70%); }
.nhero .wrap{ position:relative; display:grid; grid-template-columns:1.05fr .95fr; gap:56px; align-items:stretch; padding:88px 0 0; }
.nh-text{ padding-bottom:88px; align-self:center; }
.nhero .kicker{ font-size:14px; color:var(--mist); letter-spacing:.08em; }
.nhero h1{ font-size:48px; line-height:1.2; margin:18px 0 0; font-weight:700; }
.nhero h1 span{ display:block; font-size:22px; font-weight:400; color:var(--mist); margin-bottom:14px; letter-spacing:.04em; }
.nhero h1 em{ display:block; font-style:normal; font-size:88px; line-height:1.05; letter-spacing:-.01em;
  background:linear-gradient(100deg,#fff 15%,#C9B3FF 60%,#8E6BF0); -webkit-background-clip:text; background-clip:text; color:transparent; font-family:Arial,var(--font); }
.nhero .lead{ font-size:18px; line-height:1.85; color:rgba(255,255,255,.82); margin-top:28px; max-width:30em; }
.nhero .q4{ display:grid; grid-template-columns:repeat(4,auto); justify-content:start; gap:0; margin-top:28px; border-top:1px solid rgba(255,255,255,.18); }
.nhero .q4 li{ list-style:none; padding:14px 22px 0 0; margin-right:22px; font-size:14px; color:var(--mist); border-right:1px solid rgba(255,255,255,.12); }
.nhero .q4 li:last-child{ border:0; }
.nhero .q4 b{ display:block; font-size:16px; color:#fff; }
.nhero .cta{ display:flex; gap:14px; flex-wrap:wrap; margin-top:36px; }
.nhero .btn.book{ background:#fff; color:var(--deep); }
.nhero .btn.ghost{ border:1px solid rgba(255,255,255,.35); color:#fff; }
.nh-pic{ position:relative; margin:0; min-height:520px; }
.nh-pic img{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:50% 30%; filter:grayscale(1) contrast(1.05); }
.nh-pic::after{ content:""; position:absolute; inset:0; background:linear-gradient(90deg,var(--deep) 0%,rgba(33,16,88,0) 30%),linear-gradient(0deg,rgba(20,10,60,.85) 0%,rgba(20,10,60,0) 45%); }
.nh-pic figcaption{ position:absolute; left:32px; right:28px; bottom:28px; z-index:1; }
.nh-pic figcaption b{ font-family:Georgia,serif; font-size:40px; font-weight:400; display:block; line-height:1; }
.nh-pic figcaption span{ display:block; font-size:14px; color:rgba(255,255,255,.75); margin-top:10px; }
.nh-pic figcaption strong{ display:block; font-size:18px; margin-top:12px; padding-top:12px; border-top:1px solid rgba(255,255,255,.3); }

/* 六项基础能力矩阵 */
.mx{ display:grid; grid-template-columns:minmax(220px,1.3fr) .55fr .55fr 2fr; background:#fff; border-top:3px solid var(--ink); }
.mx > div{ padding:14px 16px; border-bottom:1px solid var(--line); display:flex; align-items:center; }
.mx-h{ font-size:14px; font-weight:700; color:var(--grey); justify-content:center; }
.mx-h.on{ color:var(--violet); background:#F3EEFD; justify-content:flex-start; }
.mx-k{ flex-wrap:wrap; column-gap:10px; }
.mx-k em{ font-style:normal; font-family:Georgia,serif; font-size:18px; color:var(--violet); }
.mx-k b{ font-size:18px; }
.mx-k small{ flex-basis:100%; font-size:14px; color:var(--grey); padding-left:28px; }
.mx-c{ justify-content:center; }
.mx-c.on{ background:#F3EEFD; justify-content:flex-start; gap:14px; font-size:14px; line-height:1.6; }
@property --p{ syntax:'<number>'; inherits:false; initial-value:0; }
.hb{ display:inline-block; flex:none; width:26px; height:26px; border-radius:50%; border:1.6px solid #9D96B8; --p:0;
  background:conic-gradient(#9D96B8 calc(var(--p) * 1turn),transparent 0); transition:--p 1s var(--d,0s) ease-out; }
.mx-c.on .hb{ border-color:var(--violet); background:conic-gradient(var(--violet) calc(var(--p) * 1turn),transparent 0); }
.in .hb{ --p:var(--f); }
.mx-legend{ display:flex; gap:24px; justify-content:space-between; flex-wrap:wrap; margin-top:16px; font-size:14px; color:var(--grey); }
.mx-legend .hb{ width:14px; height:14px; vertical-align:-2px; margin:0 6px 0 12px; --p:var(--f); transition:none; }
.mx-legend strong{ color:var(--violet); }

/* 定义：同一项付款审批 */
.cmp{ display:grid; grid-template-columns:1fr 1.25fr; gap:20px; }
.cmp-p{ border-radius:16px; padding:24px; background:#fff; border:1px solid var(--line); position:relative; }
.cmp-p.ai{ background:linear-gradient(160deg,#2A1670,var(--deep)); color:#fff; border:0; }
.cmp-h{ display:flex; align-items:baseline; justify-content:space-between; gap:12px; padding-bottom:14px; border-bottom:1px solid var(--line); margin-bottom:18px; }
.cmp-p.ai .cmp-h{ border-color:rgba(255,255,255,.14); }
.cmp-h b{ font-size:18px; } .cmp-h small{ display:block; font-size:14px; color:var(--grey); font-weight:400; }
.cmp-p.ai .cmp-h small{ color:var(--mist); }
.cmp-h .num{ font-size:32px; color:var(--grey); white-space:nowrap; } .cmp-h .num small{ display:inline; font-size:14px; }
.cmp-p.ai .cmp-h .num{ color:#fff; }
.sys{ list-style:none; display:grid; gap:10px; }
.sys li{ display:grid; grid-template-columns:30px auto 1fr auto; gap:10px; align-items:center; padding:10px 12px; border-radius:10px; background:#F6F4FB; font-size:14px; }
.sys li i{ width:30px; height:30px; border-radius:8px; display:grid; place-items:center; font-style:normal; font-weight:700; color:#fff; background:#8D86A8; font-size:14px; }
.sys li span{ color:var(--grey); }
.sys li em{ font-style:normal; width:22px; height:22px; border-radius:50%; border:1.4px solid var(--ink); display:grid; place-items:center; font-size:12px; font-weight:700; }
.sys li.call i{ background:#B5AFCB; }
.old-foot{ margin-top:16px; font-size:14px; color:var(--grey); }
.old-foot b{ color:var(--ink); }
.ai-flow{ display:grid; grid-template-columns:.8fr 1.4fr; gap:16px; align-items:start; }
.cmp-p.ai .sys li{ background:rgba(255,255,255,.07); grid-template-columns:30px 1fr; }
.cmp-p.ai .sys li span{ grid-column:2; color:var(--mist); font-size:12px; margin-top:-8px; }
.cmp-p.ai .sys li i{ background:rgba(255,255,255,.16); }
.dbrief{ background:#fff; color:var(--ink); border-radius:12px; padding:16px; font-size:14px; box-shadow:0 20px 40px -20px rgba(0,0,0,.5); }
.dbrief small{ font-size:12px; color:var(--violet); font-weight:700; }
.dbrief h3{ font-size:16px; margin:4px 0 10px; }
.dbrief ul{ list-style:none; display:grid; gap:6px; }
.dbrief li{ display:flex; gap:6px; line-height:1.55; font-size:12px; color:#3B3554; padding:6px 8px; border-radius:6px; background:#F6F4FB; }
.dbrief li em{ font-style:normal; color:var(--violet); font-weight:700; } .dbrief li.risk{ background:#FBF3F5; } .dbrief li.risk em{ color:#B4365A; }
.dbrief .sug{ margin-top:10px; font-size:14px; font-weight:700; }
.dbrief .act{ display:flex; gap:8px; margin-top:10px; }
.dbrief .act span{ font-size:12px; padding:6px 12px; border-radius:8px; border:1px solid var(--line); }
.dbrief .act span.go{ background:var(--violet); color:#fff; border-color:var(--violet); animation:pulse 2.4s 4s infinite; }
@keyframes pulse{ 0%,100%{ box-shadow:0 0 0 0 rgba(114,50,223,.5); } 50%{ box-shadow:0 0 0 8px rgba(114,50,223,0); } }
.kpi3{ display:grid; grid-template-columns:repeat(3,1fr); gap:20px; margin-top:20px; }
.kpi{ border-top:3px solid var(--ink); padding:18px 4px 0; }
.kpi small{ display:block; font-size:14px; color:var(--grey); }
.kpi b{ display:flex; align-items:baseline; gap:12px; font-size:40px; font-weight:400; margin-top:6px; }
.kpi b s{ text-decoration:none; color:#B5AFCB; font-size:28px; } .kpi b i{ font-style:normal; font-size:18px; color:var(--grey); }
.kpi b strong{ color:var(--violet); font-weight:400; }
.kpi p{ font-size:14px; color:var(--grey); margin-top:4px; }

/* 四个问题：便当格 */
.bento{ display:grid; grid-template-columns:repeat(12,1fr); gap:20px; }
.bx{ border-radius:20px; background:#fff; border:1px solid var(--line); padding:28px; display:flex; flex-direction:column; overflow:hidden; }
.bx.s5{ grid-column:span 5; } .bx.s7{ grid-column:span 7; }
.bx-h em{ font-style:normal; font-size:14px; font-weight:700; color:var(--violet); }
.bx-h h3{ font-size:22px; line-height:1.4; margin:6px 0 6px; }
.bx-h p{ font-size:14px; color:var(--grey); }
.bx-v{ margin-top:22px; flex:1; display:flex; flex-direction:column; justify-content:center; }
.bx.dk{ background:linear-gradient(160deg,#2A1670,var(--deep)); color:#fff; border:0; }
.bx.dk .bx-h em{ color:#C9B3FF; } .bx.dk .bx-h p{ color:var(--mist); }
/* 发起：工作台 */
.wb{ border-radius:14px; background:#F6F4FB; padding:14px; font-size:14px; }
.wb-top{ display:flex; justify-content:space-between; font-weight:700; } .wb-top span{ font-weight:400; color:var(--grey); font-size:12px; }
.wb-stat{ display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin:12px 0; }
.wb-stat div{ background:#fff; border-radius:10px; padding:10px; font-size:12px; color:var(--grey); }
.wb-stat b{ display:block; font-family:Georgia,serif; font-size:28px; font-weight:400; color:var(--ink); line-height:1.1; }
.wb-stat div.hl{ background:var(--violet); color:#E8DEFF; } .wb-stat div.hl b{ color:#fff; }
.wb-it{ background:#fff; border-radius:10px; padding:10px 12px; margin-top:8px; display:flex; gap:10px; align-items:center; justify-content:space-between; }
.wb-it.now{ border-left:3px solid var(--violet); }
.wb-it.now::before{ content:""; flex:none; width:8px; height:8px; border-radius:50%; background:var(--violet); animation:blink 1.6s infinite; }
@keyframes blink{ 50%{ opacity:.25; } }
.wb-it p{ flex:1; line-height:1.5; } .wb-it span{ flex:none; font-size:12px; color:var(--violet); background:#F0EBFD; padding:2px 8px; border-radius:99px; }
/* 执行：一线创建、三道关口 */
.gate{ display:grid; grid-template-columns:1fr auto 1.25fr auto 1fr; gap:10px; align-items:center; }
.gate ul{ list-style:none; display:grid; gap:8px; }
.gate .src li{ font-size:14px; padding:10px 12px; border-radius:10px; background:#F6F4FB; }
.gate .src li small{ display:block; font-size:12px; color:var(--grey); }
.gate .arr{ color:var(--violet); font-size:18px; }
.gate .gs li{ font-size:14px; padding:10px 12px; border-radius:10px; border:1.5px solid var(--violet); position:relative; display:flex; justify-content:space-between; gap:8px; }
.gate .gs li b{ font-weight:700; } .gate .gs li em{ font-style:normal; font-size:12px; color:var(--violet); }
.gate .gs li.bk{ border-color:#B4365A; background:#FBF3F5; animation:bk 6s infinite; }
.gate .gs li.bk em{ color:#B4365A; }
@keyframes bk{ 0%,40%{ background:#FBF3F5; border-color:#B4365A; } 50%,100%{ background:#fff; border-color:var(--violet); } }
.gate .gs li.bk em::after{ content:"拦下明文密码等 3 处"; animation:bkt 6s infinite; }
@keyframes bkt{ 0%,45%{ content:"拦下明文密码等 3 处"; } 50%,100%{ content:"复查通过"; } }
.gate .out{ text-align:center; padding:16px 10px; border-radius:14px; background:linear-gradient(160deg,#5B53D9,#7232DF); color:#fff; }
.gate .out b{ display:block; font-family:Georgia,serif; font-size:40px; font-weight:400; line-height:1; }
.gate .out span{ font-size:12px; opacity:.85; }
.bx-note{ margin-top:16px; font-size:14px; color:var(--grey); border-top:1px solid var(--line); padding-top:12px; }
.bx-note b{ color:var(--ink); }
/* 负责：闭环 */
.ring{ position:relative; width:min(100%,340px); aspect-ratio:1; margin:8px auto 36px; }
.ring svg{ position:absolute; inset:0; width:100%; height:100%; }
.ring ol{ list-style:none; }
.ring li{ position:absolute; width:118px; text-align:center; font-size:12px; line-height:1.4;
transform:translate(-50%,-13px); }
.ring li b, .ring li span{ text-shadow:0 0 4px #23115C,0 0 8px #23115C,0 0 12px #23115C; }
.ring li em{ font-style:normal; display:inline-grid; place-items:center; width:26px; height:26px; border-radius:50%; background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.4); font-size:12px; font-family:Georgia,serif; animation:ringOn 6s calc(var(--k) * 1s) infinite; }
.ring li b{ display:block; font-size:14px; margin-top:2px; } .ring li span{ color:var(--mist); }
@keyframes ringOn{ 0%,14%{ background:#fff; color:var(--deep); border-color:#fff; } 18%,100%{ background:rgba(255,255,255,.1); color:#fff; } }
.ring .core{ position:absolute; inset:34%; border-radius:50%; display:grid; place-items:center; text-align:center; background:rgba(255,255,255,.06); border:1px solid rgba(201,179,255,.4); }
.ring .core b{ display:block; font-family:Georgia,serif; font-size:32px; font-weight:400; line-height:1; }
.ring .core span{ font-size:12px; color:var(--mist); }
.ring-for{ display:flex; flex-wrap:wrap; gap:8px; margin-top:18px; font-size:12px; }
.ring-for span{ padding:4px 10px; border-radius:99px; border:1px solid rgba(255,255,255,.25); color:var(--mist); }
/* 管理：事项流向 */
.flow svg{ width:100%; height:auto; display:block; }
.flow .band{ fill:none; stroke-linecap:butt; }
.flow .dash{ fill:none; stroke:var(--violet); stroke-width:1.6; stroke-dasharray:5 5; animation:dash 1.2s linear infinite; }
@keyframes dash{ to{ stroke-dashoffset:-20; } }
.flow text{ font-family:Arial,var(--font); }
.gov{ display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:16px; }
.gov div{ border-top:2px solid var(--ink); padding-top:8px; font-size:12px; color:var(--grey); }
.gov b{ display:block; font-size:14px; color:var(--ink); }

/* 安全：同一问题不同答案 */
.perm{ display:grid; grid-template-columns:1.1fr 1fr; gap:48px; align-items:center; }
.roles{ display:flex; gap:8px; margin-bottom:16px; }
.roles button{ font:inherit; font-size:14px; padding:8px 16px; border-radius:99px; border:1px solid var(--line); background:#fff; cursor:pointer; color:var(--grey); }
.roles button[aria-pressed=true]{ background:var(--violet); color:#fff; border-color:var(--violet); }
.dots{ display:grid; grid-template-columns:repeat(31,1fr); gap:4px; }
.dots i{ aspect-ratio:1; border-radius:2px; background:#E4E0F0; transition:background .5s; }
.perm[data-r="0"] .dots i.z, .perm[data-r="1"] .dots i.z, .perm[data-r="1"] .dots i.c, .perm[data-r="2"] .dots i{ background:var(--violet); }
.perm[data-r="1"] .dots i.c{ background:#8E6BF0; } .perm[data-r="2"] .dots i:not(.z):not(.c){ background:#B9A3F5; }
.dots-cap{ display:flex; justify-content:space-between; font-size:12px; color:var(--grey); margin-top:10px; }
.ans{ border-radius:16px; background:#fff; border:1px solid var(--line); padding:20px; box-shadow:0 24px 50px -36px rgba(33,16,88,.5); }
.ans-q{ font-size:14px; color:var(--grey); } .ans-q b{ color:var(--ink); }
.ans-who{ display:flex; align-items:center; gap:10px; margin:14px 0 8px; font-size:14px; }
.ans-who i{ font-style:normal; width:30px; height:30px; border-radius:50%; background:var(--violet); color:#fff; display:grid; place-items:center; font-weight:700; }
.ans-who small{ color:var(--grey); }
.ans-t{ font-size:16px; line-height:1.75; min-height:5.3em; }
.ans-v{ display:flex; justify-content:space-between; align-items:baseline; border-top:1px solid var(--line); margin-top:14px; padding-top:12px; font-size:14px; color:var(--grey); }
.ans-v b{ font-family:Georgia,serif; font-weight:400; font-size:28px; color:var(--violet); }
.rules{ list-style:none; display:grid; grid-template-columns:repeat(4,1fr); gap:20px; margin-top:48px; }
.rules li{ border-top:3px solid var(--ink); padding-top:14px; }
.rules b{ display:block; font-size:16px; } .rules span{ font-size:14px; color:var(--grey); }

/* 管理者的一天 */
.tm{ display:grid; gap:14px; }
.tm-r{ display:grid; grid-template-columns:72px 1fr; gap:14px; align-items:center; }
.tm-r > small{ font-size:14px; color:var(--grey); font-weight:700; }
.tm-b{ display:flex; height:56px; border-radius:6px; overflow:hidden; background:#EEEBF5; }
.tm-b span{ width:0; transition:width 1s var(--d) cubic-bezier(.2,.7,.2,1); padding:8px 10px; overflow:hidden; white-space:nowrap; color:#fff; font-size:12px; line-height:1.4; border-right:2px solid #fff; }
.in .tm-b span{ width:var(--w); }
.tm-b span b{ display:block; font-size:14px; } .tm-b span em{ font-style:normal; opacity:.8; }
.g1{ background:#9D96B8; } .g2{ background:#B9B3CF; } .v1{ background:var(--deep); } .v2{ background:var(--violet); } .v3{ background:#8E6BF0; } .v4{ background:var(--teal); }
.tm-b span.g1, .tm-b span.g2{ color:#fff; }
.tm-lg{ display:none; list-style:none; }
.tm-k{ display:grid; grid-template-columns:repeat(3,1fr); gap:20px; margin-top:28px; }
.tm-k div{ border-top:3px solid var(--ink); padding-top:12px; font-size:14px; color:var(--grey); }
.tm-k b{ display:block; font-family:Georgia,serif; font-size:48px; font-weight:400; color:var(--violet); line-height:1.1; }
.tl{ list-style:none; display:grid; grid-template-columns:repeat(5,1fr); gap:0; margin-top:40px; position:relative; }
.tl::before{ content:""; position:absolute; left:0; right:0; top:9px; height:2px; background:linear-gradient(90deg,var(--violet),var(--teal)); }
.tl li{ position:relative; padding:28px 16px 0 0; }
.tl li::before{ content:""; position:absolute; top:3px; left:0; width:14px; height:14px; border-radius:50%; background:#fff; border:3px solid var(--violet); }
.tl time{ font-family:Georgia,serif; font-size:22px; } .tl b{ display:block; font-size:16px; margin:4px 0; }
.tl p{ font-size:14px; line-height:1.65; } .tl span{ display:inline-block; margin-top:8px; font-size:12px; color:var(--violet); background:#F0EBFD; padding:2px 8px; border-radius:99px; }

/* 落地与试点 */
.pilot{ display:grid; grid-template-columns:1fr 1fr; gap:48px; }
.psteps{ list-style:none; display:grid; gap:12px; }
.psteps li{ display:grid; grid-template-columns:44px 1fr auto; column-gap:12px; padding:16px 20px; border-radius:12px; background:#fff; border:1px solid var(--line); }
.psteps i{ grid-row:span 2; font-style:normal; font-family:Georgia,serif; font-size:28px; color:var(--violet); line-height:1; }
.psteps b{ font-size:18px; } .psteps em{ font-style:normal; font-size:14px; color:var(--violet); justify-self:end; }
.psteps p{ grid-column:2 / 4; font-size:14px; color:var(--grey); }
.pchk{ background:#fff; border-radius:16px; border:1px solid var(--line); padding:24px 24px 12px; }
.pchk h3{ font-size:18px; } .pchk > p{ font-size:14px; color:var(--grey); margin:4px 0 12px; }
.pchk ul{ list-style:none; }
.pchk li{ display:grid; grid-template-columns:22px 92px 1fr; gap:12px; align-items:start; padding:12px 0; border-top:1px solid var(--line); font-size:14px; }
.pchk li span{ color:var(--grey); }
.ck{ width:20px; height:20px; border-radius:5px; border:1.6px solid var(--violet); position:relative; margin-top:1px; }
.ck::after{ content:""; position:absolute; left:5px; top:1px; width:6px; height:11px; border:solid var(--violet); border-width:0 2.4px 2.4px 0; transform:rotate(45deg) scale(0); transition:transform .3s calc(var(--d,0s) + .3s); }
.in .ck::after{ transform:rotate(45deg) scale(1); }
.plinks{ display:flex; gap:24px; justify-content:center; margin-top:40px; }
.plinks a{ font-size:16px; font-weight:700; color:var(--violet); }

/* 收尾 */
.close h2 em{ color:#C9B3FF; }
.close .tri{ display:grid; grid-template-columns:repeat(3,1fr); gap:24px; max-width:840px; margin:40px auto 0; text-align:left; }
.close .tri div{ border-top:1px solid rgba(255,255,255,.3); padding-top:12px; font-size:14px; color:var(--mist); }
.close .tri b{ display:block; color:#fff; font-size:18px; }
.close .btn.book{ background:#fff; color:var(--deep); box-shadow:none; }

@media (max-width:960px){
  .nhero .wrap{ grid-template-columns:1fr; gap:0; padding-top:56px; }
  .nh-text{ padding-bottom:40px; } .nh-pic{ min-height:360px; margin:0 -24px; }
  .nh-pic::after{ background:linear-gradient(180deg,var(--deep) 0%,rgba(33,16,88,0) 30%),linear-gradient(0deg,rgba(20,10,60,.85) 0%,rgba(20,10,60,0) 50%); }
  .cmp, .perm, .pilot{ grid-template-columns:1fr; }
  .bx.s5, .bx.s7{ grid-column:span 12; }
  .rules{ grid-template-columns:1fr 1fr; }
  .tl{ grid-template-columns:1fr; } .tl::before{ left:6px; right:auto; top:0; bottom:0; width:2px; height:auto; }
  .tl li{ padding:0 0 20px 32px; } .tl li::before{ top:6px; }
}
@media (max-width:600px){
  .nhero h1 em{ font-size:56px; } .nhero h1{ font-size:40px; }
  .nhero .q4{ grid-template-columns:1fr 1fr; } .nhero .q4 li{ border:0; padding-right:8px; margin-right:0; }
  .mx{ grid-template-columns:1fr 44px 44px; }
  .mx > div.mx-c.on{ grid-column:1 / -1; background:#F3EEFD; border-bottom:2px solid #fff; }
  .mx-h.on{ display:none; } .mx-h{ font-size:12px; padding:10px 4px; text-align:center; }
  .mx > div{ padding:12px 10px; } .mx-k small{ padding-left:0; }
  .ai-flow{ grid-template-columns:1fr; }
  .kpi3, .tm-k{ grid-template-columns:1fr; gap:12px; } .kpi b{ font-size:32px; }
  .gate{ grid-template-columns:1fr; } .gate .arr{ transform:rotate(90deg); justify-self:center; }
  .bx{ padding:20px; }
  .ring li{ width:96px; } .ring li span{ display:none; }
  .dots{ gap:3px; }
  .rules{ grid-template-columns:1fr; gap:14px; margin-top:32px; }
  .tm-r{ grid-template-columns:40px 1fr; } .tm-b{ height:32px; } .tm-b span{ padding:0; }  .tm-b span b, .tm-b span em{ display:none; }
  .tm-lg{ display:grid; grid-template-columns:1fr 1fr; gap:8px 16px; margin-top:16px; font-size:14px; }
  .tm-lg li{ display:flex; align-items:center; gap:6px; } .tm-lg i{ width:10px; height:10px; border-radius:2px; flex:none; }
  .tm-lg b{ margin-left:auto; font-family:Georgia,serif; font-weight:400; } .tm-lg li.u{ color:var(--grey); font-size:12px; }
  .pchk li{ grid-template-columns:22px 1fr; } .pchk li span{ grid-column:2; }
  .close .tri{ grid-template-columns:1fr; }
  .plinks{ flex-direction:column; align-items:center; gap:12px; }
}
@media (prefers-reduced-motion:reduce){ .rv, .hb, .tm-b span{ transition:none; } }
"""

JS = r"""
(function(){
  var io = new IntersectionObserver(function(es){ es.forEach(function(e){
    if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); }
  }); }, {threshold:.2});
  document.querySelectorAll('.anim').forEach(function(el){ io.observe(el); });
  // 同一问题，三个角色轮换；点击切换并暂停轮播
  var p = document.querySelector('.perm'); if (!p) return;
  var R = [
    ['张','销售　张','ERP 角色：销售员','你负责的 6 位客户，本季度回款 82%。客户 D 逾期 12 天，金额 18.6 万，建议本周跟进。','6 / 186'],
    ['陈','销售主管　陈','ERP 角色：华东销售主管','华东部 23 位客户回款 76%，逾期 4 家，最长 31 天，集中在 2 名销售名下。','23 / 186'],
    ['周','财务总监　周','ERP 角色：财务总监','全公司 186 位客户回款 71%，逾期 412 万，其中华南占 46%。建议优先清理华南 90 天以上账龄。','186 / 186']];
  var bs = p.querySelectorAll('.roles button'), i = 0, t;
  function show(k){ i = k; p.dataset.r = k; var r = R[k];
    bs.forEach(function(b,j){ b.setAttribute('aria-pressed', j===k); });
    p.querySelector('.ans-who').innerHTML = '<i>'+r[0]+'</i><div>'+r[1]+'<br><small>'+r[2]+'</small></div>';
    p.querySelector('.ans-t').textContent = r[3]; p.querySelector('.ans-v b').textContent = r[4]; }
  bs.forEach(function(b,j){ b.addEventListener('click', function(){ clearInterval(t); show(j); }); });
  show(0); t = setInterval(function(){ show((i+1)%3); }, 4200);
})();
"""

FLOW_SVG = """<svg viewBox="0 0 426 304" role="img" aria-label="本月 1,284 件事项：972 件 AI 直接完成，312 件由人判断，其中 86% 采纳 AI 建议，44 次改判回流为规则">
<g transform="scale(0.8333,1)"><rect x="0" y="40" width="12" height="150" rx="2" fill="#211058"/>
<path class="band" d="M12 97 C 130 97, 140 77, 250 77" stroke="#C9B3FF" stroke-width="114" opacity=".6"/>
<path class="band" d="M12 172 C 130 172, 140 188, 250 188" stroke="#7232DF" stroke-width="36" opacity=".85"/>
<rect x="250" y="20" width="6" height="114" fill="#8E6BF0"/><rect x="250" y="170" width="6" height="36" fill="#5B2BC9"/>
<path class="band" d="M256 185.5 C 330 185.5, 330 166, 396 166" stroke="#5B2BC9" stroke-width="31" opacity=".75"/>
<path class="band" d="M256 203.5 C 330 203.5, 340 214, 396 214" stroke="#B4365A" stroke-width="5"/>
<path class="dash" d="M392 222 C 392 300, 60 300, 8 196"/></g>
<g font-size="17" fill="#1B1630">
<text x="17" y="18" fill="#5D5873" font-size="15">本月 AI 先处理</text><text x="17" y="34" font-weight="700">1,284 件</text>
<text x="222" y="68" font-weight="700">972 件</text><text x="222" y="88" fill="#5D5873" font-size="15">AI 直接完成</text>
<text x="218" y="236" font-weight="700">312 件</text><text x="218" y="253" fill="#5D5873" font-size="15">由人判断</text>
<text x="337" y="163" font-weight="700">86%</text><text x="337" y="181" fill="#5D5873" font-size="15">采纳 AI 建议</text>
<text x="337" y="219" font-weight="700" fill="#B4365A">44 次</text><text x="337" y="236" fill="#B4365A" font-size="15">改判</text>
<text x="175" y="300" fill="#5B2BC9" font-size="15" text-anchor="middle">改判原因回溯，补进规则</text></g>
</svg>"""

RING_SVG = """<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="40" fill="none" stroke="rgba(201,179,255,.35)" stroke-width=".6"/>
<circle cx="50" cy="50" r="40" fill="none" stroke="#C9B3FF" stroke-width="1.2" stroke-dasharray="42 210" stroke-linecap="round" transform="rotate(-90 50 50)">
<animateTransform attributeName="transform" type="rotate" from="-120 50 50" to="240 50 50" dur="6s" repeatCount="indefinite"/></circle></svg>"""

PAGE = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Native 组织的管理体系 · 知远驭盛 czon agent</title>
<meta name="description" content="AI 进入企业以后，工作如何发起、由谁执行、谁来负责、如何管理。czon agent 作为 AI 中台串起钉钉、ERP、CRM 等现有系统：AI 做事，人判断。">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">跳到正文</a>
{head_nav}
<main id="main">

<header class="nhero"><div class="wrap">
  <div class="nh-text">
    <p class="kicker">AI Native 先行一步</p>
    <h1><span>从科学管理到 AI Native</span>下一个路口<em>AI Native</em></h1>
    <p class="lead">AI 进入企业以后，组织的管理体系需要重新设计。现有系统照常运行，AI 中台把它们连成一体：AI 做事，人判断。</p>
    <ul class="q4"><li><b>发起</b>工作如何发起</li><li><b>执行</b>由谁执行</li><li><b>负责</b>谁来负责</li><li><b>管理</b>如何管理</li></ul>
    <div class="cta"><a class="btn book" href="book-fde/">{CAL}<span>预约现场诊断</span><i class="go">→</i></a><a class="btn ghost" href="#day">看管理者的一天</a></div>
  </div>
  <figure class="nh-pic"><img src="assets/photo-switch.jpg" alt="20 世纪上半叶的电话交换台，接线员逐一人工接通线路" width="1300" height="1754" fetchpriority="high">
    <figcaption><b>交换台</b><span>20 世纪上半叶，耶路撒冷的电话交换台。每一次连接，都由接线员人工完成。</span><strong>今天，系统之间由 AI 连接，人专注判断。</strong></figcaption></figure>
</div></header>

<section class="ksec anim" id="start"><div class="wrap">
  <div class="khead"><p class="eyebrow">起点</p><h2>个体使用 AI 已成常态，<br>组织能力取决于六项基础</h2><p>自发使用与全面限制，都难以让六项同时成立；把 AI 纳入统一的企业平台，六项可以同时具备。</p></div>
  <div class="mx" role="table" aria-label="六项基础能力：三种路径对比">
    <div class="mx-h" style="justify-content:flex-start">基础能力</div><div class="mx-h">自发使用</div><div class="mx-h">全面限制</div><div class="mx-h on">统一平台</div>
    {MATRIX}
  </div>
  <div class="mx-legend"><span>能力完整度<i class="hb" style="--f:.25"></i>弱<i class="hb" style="--f:.5"></i>部分<i class="hb" style="--f:1"></i>完整</span><strong>保留现有系统，统一平台承载六项能力，每项都可在试点中逐条验证</strong></div>
</div></section>

<section class="ksec alt anim" id="define"><div class="wrap">
  <div class="khead"><p class="eyebrow">定义</p><h2>同一项付款审批：<br>AI 预读材料，<em>管理者专注判断</em></h2><p>付华信精密 18.4 万元，是否按时付？钉钉、SRM、ERP 都还是原来的，AI 中台替人去读。</p></div>
  <div class="cmp">
    <div class="cmp-p">
      <div class="cmp-h"><b>传统模式<small>跨 4 个系统核查，另需 1 次沟通</small></b><span class="num">约 40<small> 分钟</small></span></div>
      <ul class="sys">{sys_old}</ul>
      <p class="old-foot rv" style="--d:1s">管理者往返 <b>5</b> 次，最后决策</p>
    </div>
    <div class="cmp-p ai">
      <div class="cmp-h"><b>AI Native 模式<small>AI 中台完成预读，输出决策简报</small></b><span class="num">约 2<small> 分钟</small></span></div>
      <div class="ai-flow">
        <ul class="sys">{sys_new}</ul>
        <div class="dbrief rv" style="--d:1.1s"><small>决策简报 · FK-1203 · AI 中台生成</small><h3>付华信精密 18.4 万，是否按时付？</h3><ul>{evid}</ul>
          <p class="sug rv" style="--d:3.6s">建议：按时付款，避免违约金并稳定供应。</p>
          <div class="act rv" style="--d:3.9s"><span class="go">同意付款</span><span>退回</span><span>追问</span></div></div>
      </div>
    </div>
  </div>
  <div class="kpi3">
    <div class="kpi"><small>管理者亲自执行的环节</small><b class="num"><s>6</s><i>→</i><strong>1</strong><i>步</i></b><p>仅保留最终决策</p></div>
    <div class="kpi"><small>需要登录的系统</small><b class="num"><s>4</s><i>→</i><strong>0</strong><i>个</i></b><p>钉钉、SRM、ERP 由 AI 中台读取</p></div>
    <div class="kpi"><small>结论附带的依据</small><b class="num"><strong>100</strong><i>%</i></b><p>每条依据都能回溯原文</p></div>
  </div>
</div></section>

<section class="ksec anim" id="system"><div class="wrap">
  <div class="khead"><p class="eyebrow">AI Native 组织的管理体系</p><h2>工作如何发起、由谁执行、<br>谁来负责、如何管理</h2><p>四个问题，各有一套系统机制回答；每一项都以本人身份、在企业平台内运行。</p></div>
  <div class="bento">
    <article class="bx s5"><div class="bx-h"><em>01 发起</em><h3>以例外管理聚焦变化：<br>常规事项自动闭环</h3><p>工作台只呈现关键变化、待决事项与任务进展，每项结论附来源。</p></div>
      <div class="bx-v"><div class="wb"><div class="wb-top">首页 · 此刻<span>今晨 07:30</span></div>
        <div class="wb-stat"><div><b>27</b>件 AI 夜间处理</div><div><b>22</b>件自动办完</div><div class="hl"><b>5</b>件需要本人</div></div>
        <div class="wb-it now"><p>供应商 B 交期推迟 5 天，影响下周 3 张工单</p><span>钉钉 · ERP · CRM</span></div>
        <div class="wb-it"><p>CG-0412 采购：报价高于近 3 次 8%</p><span>建议比价</span></div></div></div></article>
    <article class="bx s7"><div class="bx-h"><em>02 执行</em><h3>创建在一线，治理在平台</h3><p>一句话、一个链接或一个技能包，即可生成技能、网页应用与自动任务；三道关口由平台统一把关。</p></div>
      <div class="bx-v"><div class="gate">
        <ul class="src"><li>一句话描述<small>引用 ERP 应收、钉钉</small></li><li>粘贴技能链接<small>AI 下载并改造</small></li><li>拖入技能包<small>逐个载入审查</small></li></ul>
        <span class="arr">→</span>
        <ul class="gs"><li><b>引用连接</b><em>密钥由平台保管</em></li><li class="bk"><b>AI 审查</b><em></em></li><li><b>审批发布</b><em>负责人审核</em></li></ul>
        <span class="arr">→</span>
        <div class="out"><b>42</b><span>人各用本人账号<br>使用「应收逾期分析」</span></div></div>
        <p class="bx-note"><b>作者调岗后照常运行</b>，每次调用计入用量；同一项技能可设定为每周一 08:30 为每个人运行。</p></div></article>
    <article class="bx s7 dk"><div class="bx-h"><em>03 负责</em><h3>业务场景闭环：承诺自动分派，<br>到期核验，结果回到发起人</h3><p>一次项目周会识别出 3 项承诺；责任人未定的事项交由发起人判断，AI 不代为决定。</p></div>
      <div class="bx-v"><div class="ring">{RING_SVG}<ol>{ring}</ol><div class="core"><div><b>3/3</b><span>到期核验完成</span></div></div></div>
        <div class="ring-for"><span>同一闭环适用于</span><span>审批事项</span><span>回款承诺</span><span>客诉处理</span><span>项目里程碑</span></div></div></article>
    <article class="bx s5"><div class="bx-h"><em>04 管理</em><h3>看总量，看例外，<br>无需逐一监督个体</h3><p>每次改判的原因都能回溯并补进规则，下个月 AI 先处理得更准。</p></div>
      <div class="bx-v"><div class="flow">{FLOW_SVG}</div>
        <div class="gov"><div><b>额度</b>按人、按部门分配</div><div><b>审批</b>发布与扩权走工作流</div><div><b>审计</b>按真实请求还原</div></div></div></article>
  </div>
</div></section>

<section class="ksec alt anim" id="security"><div class="wrap">
  <div class="khead"><p class="eyebrow">身份与权限</p><h2>同一问题，不同角色获得不同答案</h2><p>AI 中台不另建数据副本，以提问者本人身份查询原系统：其在 ERP、钉钉中的可见范围，即为 AI 的回答边界。</p></div>
  <div class="perm" data-r="0">
    <div><div class="roles" role="group" aria-label="切换角色"><button type="button">销售　张</button><button type="button">销售主管　陈</button><button type="button">财务总监　周</button></div>
      <div class="dots" aria-hidden="true">{DOTS}</div>
      <div class="dots-cap"><span>每个方块代表一位客户，共 186 位</span><span>可见范围相差 <b>31</b> 倍</span></div></div>
    <div class="ans" aria-live="polite"><p class="ans-q">同一句提问：<b>这个季度，各客户回款怎么样？</b></p><div class="ans-who"></div><p class="ans-t"></p>
      <div class="ans-v"><span>可见范围</span><b></b></div></div>
  </div>
  <ul class="rules">
    <li><b>权限不扩大</b><span>AI 的权限始终不超过提问者本人</span></li>
    <li><b>数据不另存</b><span>回答来自原系统，不建第二套数据</span></li>
    <li><b>凭证不外露</b><span>系统凭证留在平台，应用与外部模型拿不到</span></li>
    <li><b>越权有记录</b><span>冒用身份的请求按真实权限作答，并记入审计</span></li>
  </ul>
</div></section>

<section class="ksec anim" id="day"><div class="wrap">
  <div class="khead"><p class="eyebrow">管理者的一天</p><h2>时间从信息收集，<br>转向<em>决策与跟进</em></h2><p>信息主动送达，查找与追问从 5.5 小时降到 0.7 小时。</p></div>
  <div class="tm">
    <div class="tm-r"><small>以往</small><div class="tm-b">{bar(OLD, .2)}</div></div>
    <div class="tm-r"><small>现在</small><div class="tm-b">{bar(NEW, .9)}</div></div>
  </div>
  <ul class="tm-lg"><li><i class="g1"></i>查找与追问<b>5.5 → 0.7</b></li><li><i class="v1"></i>决策<b>1.5 → 2.8</b></li><li><i class="v2"></i>分派与跟进<b>1.5 → 2.2</b></li><li><i class="v3"></i>客户与团队<b>1.0 → 3.3</b></li><li><i class="v4"></i>复盘<b>→ 1.0</b></li><li class="u">单位：小时</li></ul>
  <div class="tm-k"><div><b>3</b>项决策：付款、采购、合同</div><div><b>1</b>句话交代：客户 A 追加订单的交付评估</div><div><b>0</b>次为找信息打开 ERP 或钉钉</div></div>
  <ol class="tl">{day}</ol>
</div></section>

<section class="ksec alt anim" id="pilot"><div class="wrap">
  <div class="khead"><p class="eyebrow">落地与试点</p><h2>从一个场景开始，<br>六项能力逐条验收</h2><p>驻场工程师（FDE）带着平台进驻现场，用企业自己的数据验证；成果与技能归企业所有。</p></div>
  <div class="pilot">
    <ol class="psteps">{steps}</ol>
    <div class="pchk"><h3>试点验收清单</h3><p>每一项都在企业的真实环境中逐条核对。</p><ul>{checks}</ul></div>
  </div>
  <div class="plinks"><a href="fde/">了解驻场交付 →</a><a href="scenarios/">查看落地场景 →</a></div>
</div></section>

<section class="close"><div class="wrap">
  <h2>AI 做事，<em>人判断。</em></h2>
  <p>现有系统不必推倒，AI 中台把它们连成一体。</p>
  <div class="tri"><div><b>注意力</b>仅将值得关注的事项呈现于前</div><div><b>责任</b>每项决策权责明确、过程留痕</div><div><b>秩序</b>身份、边界与审计，保障组织可控</div></div>
  <div class="cta"><a class="btn book" href="book-fde/">{CAL}<span>预约现场诊断</span><i class="go">→</i></a><a class="btn ghost" href="tel:4000293718">致电 400 029 3718</a></div>
</div></section>
</main>
{foot}
<script src="assets/site.js" defer></script>
<script>{JS}</script>
</body>
</html>
"""
OUT.write_text(PAGE)
print(OUT, len(PAGE))
