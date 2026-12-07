"""官网图示组件：参照演示里各页的内容与设计，重新写成自适应网页（宽屏多列，窄屏单列），不嵌入演示原页。
由 build_web.py 调用：bind() 注入多语言与路径函数，vis(cur, name) 返回组件 HTML。数据均为示例或注明来源。"""
import re

x = asset = None
DECK = ""


def bind(x_, asset_, deck):
    global x, asset, DECK
    x, asset, DECK = x_, asset_, deck


# ---------------------------------------------------------------- 基础件
def card(body, title="", sub="", cls=""):
    h = f'<div class="vh"><b>{title}</b>{f"<span>{sub}</span>" if sub else ""}</div>' if title else ""
    return f'<div class="v {cls}">{h}{body}</div>'


def src(t):
    return f'<p class="vsrc"><b>{x("来源", "Source")}</b>{t}</p>'


def kpis(items, cls=""):
    """items: (数值, 单位, 说明)；数值为纯数字时进入视野会滚动计数。"""
    out = ""
    for v, u, l in items:
        num = re.fullmatch(r"[\d,.]+", v)
        vv = f'<span class="cnt" data-to="{v}">{v}</span>' if num else v
        out += f'<div><b>{vv}<small>{u}</small></b><span>{l}</span></div>'
    return f'<div class="vkpi {cls}">{out}</div>'


def chev(items):
    """流程箭头：(标题, 说明, 是否强调)"""
    return '<ol class="vchev">' + "".join(f'<li class="{"hi" if h else ""}" style="--i:{i}"><b>{a}</b><span>{b}</span></li>' for i, (a, b, h) in enumerate(items)) + "</ol>"


def table(head, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="vtbl {cls}"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ball(p):
    """满度圆（0–4）。"""
    return f'<i class="ball" style="--p:{p * 25}%"></i>'


def avatar(cur):
    return f'<img class="av" src="{asset(cur, "avatar.png")}" alt="" width="30" height="30">'


def chat(cur, who, q, calls, answer, extra=""):
    c = "".join(f'<span class="{"sk" if i == 0 else ""}">{t}</span>' for i, t in enumerate(calls))
    return (f'<div class="vchat"><div class="msg u"><span class="who">{who}</span>{q}</div>'
            f'<div class="msg a">{avatar(cur)}<div><div class="calls">{c}</div><p>{answer}</p>{extra}</div></div></div>')


def act(t, s, st, ok=True):
    return f'<div class="card-act"><div class="t"><b>{t}</b><span>{s}</span></div><span class="st {"ok" if ok else "wait"}">{st}</span></div>'


# ---------------------------------------------------------------- 产品
def v_product(cur):
    side = "".join(f'<li class="{c}">{t}</li>' for t, c in [(x("下周工单缺料排查", "Next week’s shortages"), "on"), (x("G7 壳体交期答复", "G7 housing delivery"), ""),
                                                               (x("10 月低毛利订单复盘", "October low-margin review"), ""), (x("华东区回款周报", "East region receipts"), ""), (x("每日 07:30 齐套检查", "Daily 07:30 kitting check"), "")])
    bars = "".join(f'<div class="kb"><span>{n}</span><i><em style="--w:{a}%"></em><em class="t" style="--w:{b}%"></em></i><b>{g}</b></div>' for n, a, b, g in
                   [(x("铝材 6061", "Aluminium 6061"), 55, 18, x("缺 1.2 t", "−1.2 t")), (x("M6 螺丝", "M6 screws"), 62, 0, x("缺 2 万颗", "−20k")), (x("包装箱 B3", "Box B3"), 70, 0, x("缺 600 个", "−600"))])
    run = "".join(f'<li><i class="{c}"></i>{t}<span>{s}</span></li>' for t, s, c in [(x("理解任务", "Understand task"), "0.8s", "ok"), (x("读取 48 张工单 BOM", "Read 48 BOMs"), "2.1s", "ok"),
                                                                                    (x("比对库存与在途", "Compare stock & transit"), "1.4s", "ok"), (x("派发钉钉待办", "Send DingTalk task"), "0.6s", "ok"), (x("请购单等待确认", "Requisitions await approval"), "—", "wait")])
    app = f"""<div class="vapp">
  <div class="vapp-top"><span class="dots"><i></i><i></i><i></i></span><b>{x('华东工厂 · 计划部', 'East plant · Planning')}</b><span class="sp"></span><span class="pill">{x('企业私有部署', 'Private deployment')}</span><span class="pill">{x('会话 2 / 3 并行', '2 of 3 sessions')}</span></div>
  <div class="vapp-body">
    <aside class="vapp-side"><span class="new">＋ {x('新任务', 'New task')}</span><ul>{side}</ul></aside>
    <div class="vapp-main">
      <div class="msg u in"><span class="who">{x('计划部 · 李主管', 'Planning · Supervisor Li')}</span>{x('下周要开的 48 张工单，哪些缺料？没在途的直接催采购。', 'Which of next week’s 48 work orders are short? Chase purchasing for anything not in transit.')}</div>
      <div class="msg a in">{avatar(cur)}<div><div class="calls"><span class="sk">{x('技能 · 齐套检查 v2.1', 'Skill · kitting check v2.1')}</span><span>ERP BOM</span><span>{x('WMS 库存', 'WMS stock')}</span><span>{x('采购在途', 'In transit')}</span></div>
        <p>{x('48 张工单中 <b>12 张缺料</b>，卡在 3 个物料上；其中 2 个没有在途，已安排催货。', '<b>12 of 48</b> work orders are short, blocked by 3 materials; 2 have nothing in transit, so expediting is arranged.')}</p>
        <div class="kbars">{bars}<p class="lg"><i class="s"></i>{x('库存', 'Stock')}<i class="t"></i>{x('在途', 'In transit')}<i class="g"></i>{x('缺口', 'Gap')} · {x('来源：ERP 工单 48 张 · WMS 12-02 07:30 快照', 'Source: 48 ERP orders · WMS snapshot 12-02 07:30')}</p></div>
        {act(x('钉钉待办 · 采购专员 刘洋', 'DingTalk task · buyer Liu Yang'), x('M6 螺丝 2 万颗、包装箱 B3 600 个，12/5 前到货', '20k M6 screws and 600 B3 boxes, due Dec 5'), x('已派发', 'Sent'))}
        {act(x('请购单草稿 × 2', 'Two draft requisitions'), x('采购确认后写入 ERP', 'Written to ERP after approval'), x('等确认', 'Awaiting'), False)}
      </div></div>
    </div>
    <aside class="vapp-run"><b>{x('本次运行', 'This run')}</b><ul>{run}</ul>
      <b>{x('数据源', 'Sources')}</b><ul class="src"><li><i class="ok"></i>{x('金蝶 ERP', 'Kingdee ERP')}<span>{x('只读', 'read')}</span></li><li><i class="ok"></i>{x('WMS 库存', 'WMS')}<span>{x('只读', 'read')}</span></li><li><i class="wait"></i>{x('钉钉', 'DingTalk')}<span>{x('待办', 'tasks')}</span></li></ul>
      <b>{x('权限与额度', 'Permissions & quota')}</b><div class="quota"><span>{x('计划主管 · 写入需确认', 'Planning lead · writes need approval')}</span><i><em style="--w:38%"></em></i><span>{x('本月额度 38%', 'Monthly quota 38%')}</span></div>
    </aside>
  </div></div>"""
    notes = [(x("技能在工作", "Skills at work"), x("每次调用了哪个技能、读了哪些系统，清晰可查。", "Which skill ran and which systems it read are always visible.")),
             (x("结论带来源", "Answers with sources"), x("每个数字都能追到 ERP、WMS 的具体单据。", "Every number traces back to ERP and WMS documents.")),
             (x("动作有分寸", "Measured actions"), x("内部待办直接派发；写入 ERP 的单据，等采购确认。", "Internal tasks go straight out; ERP documents wait for approval.")),
             (x("运行可审计", "Auditable runs"), x("执行步骤、数据源状态、角色权限与用量额度，都记录在侧栏。", "Steps, data sources, role permissions and quota are logged in the side panel."))]
    n = "".join(f'<div><i>{i}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(notes, 1))
    return f'<div class="vprod">{app}<div class="vnotes">{n}</div></div>'


# ---------------------------------------------------------------- 时代之变
def waffle(n, dark=False):
    return '<div class="waf">' + "".join(f'<i class="{"on" if k < n else ""}{" dk" if dark and k < n else ""}" style="--k:{k}"></i>' for k in range(100)) + "</div>"


def v_value(cur):
    w = [(80, x("个人效率提升", "Personal productivity up"), x("受访者自评", "self-reported")), (44, x("AI 在全企业", "AI across the company"), x("规模化应用", "scaled")),
         (37, x("AI 带来任何", "Any EBIT"), x("息税前利润贡献", "contribution from AI")), (6, x("AI 贡献 5% 以上", "AI adds 5%+"), x("息税前利润", "of EBIT"))]
    ws = "".join(f'<div class="wcell"><b><span class="cnt" data-to="{v}">{v}</span><small>%</small></b>{waffle(v, v == 6)}<strong>{a}</strong><span>{b}</span></div>' for v, a, b in w)
    left = card(f'<div class="wgrid">{ws}</div>' + src(x("McKinsey《The state of AI in 2026: On the road to ROI》，全球 1,719 位受访者。", "McKinsey, The state of AI in 2026: On the road to ROI (1,719 respondents).")),
                x("每 100 位受访者中", "Out of every 100 respondents"), x("每个方阵代表 100 位受访者，着色部分为给出该回答的人数", "Each square is 100 respondents; coloured cells gave that answer"))
    lines = [(33, 48, x("科技与通信", "Tech & telecom"), 0), (27, 40, x("大型企业 +13", "Large companies +13"), 2), (26, 36, x("金融", "Finance"), 0), (20, 31, x("制造", "Manufacturing"), 0),
             (17, 27, x("零售与消费", "Retail"), 0), (22, 22, x("其他企业", "Other companies"), 1), (13, 19, x("能源与公用", "Energy & utilities"), 0)]
    y = lambda v: 250 - (v - 10) * 5.4
    svg = ""
    for a, b, l, k in lines:
        cls = ["ln", "ln w", "ln g"][k]
        svg += f'<path class="{cls}" d="M60 {y(a):.0f} C 160 {y(a):.0f}, 200 {y(b):.0f}, 300 {y(b):.0f}"/><circle class="{cls}" cx="60" cy="{y(a):.0f}" r="{4 if k else 2.5}"/><circle class="{cls}" cx="300" cy="{y(b):.0f}" r="{4 if k else 2.5}"/>'
        svg += f'<text class="{cls}" x="310" y="{y(b) + 4:.0f}">{b}% {l}</text>'
        if k:
            svg += f'<text class="{cls} l" x="50" y="{y(a) + 4:.0f}" text-anchor="end">{a}%</text>'
    chart = f'<svg class="vline" viewBox="0 0 470 270" role="img" aria-label="{x("规模化部署智能体的受访企业占比", "Share of companies scaling agents")}"><text class="ax" x="60" y="18" text-anchor="middle">2025</text><text class="ax" x="300" y="18" text-anchor="middle">2026</text><line class="ax" x1="60" y1="26" x2="60" y2="256"/><line class="ax" x1="300" y1="26" x2="300" y2="256"/>{svg}</svg>'
    right = card(chart + f'<p class="vnote">{x("大型企业指年营收 10 亿美元以上；行业分组为示意。规模化的门槛在流程、数据与治理，驻场工程师从一条业务流程做起，再向相邻岗位延伸。", "Large = revenue above $1B; industry groups are illustrative. The barrier to scale is process, data and governance; on-site engineers start with one workflow and extend to neighbouring roles.")}</p>',
                 x("大企业的智能体，正在走出试点", "Large companies’ agents are leaving the pilot stage"), x("规模化部署智能体的受访企业占比，%", "Share of respondents scaling agents, %"), "dark")
    return f'<div class="vg two">{left}{right}</div>'


def ring(p, c="#7232DF"):
    return f'<svg class="ring" viewBox="0 0 120 120"><circle cx="60" cy="60" r="50"/><circle class="arc" cx="60" cy="60" r="50" style="--p:{p};stroke:{c}"/></svg>'


def v_trend(cur):
    rs = [("33", "%", 33, x("2028 年", "by 2028"), x("企业软件内置智能体能力", "of enterprise software embeds agents"), "#7232DF"),
          ("≈20", "%", 20, x("2030 年 · 约 2,340 亿美元", "by 2030 · about $234B"), x("企业应用 SaaS 支出受智能体冲击", "of enterprise SaaS spend disrupted"), "#5B53D9"),
          ("40", "%+", 40, x("2027 年底前", "by end of 2027"), x("智能体项目被取消", "of agent projects cancelled"), "#211058")]
    rr = "".join(f'<div class="rcell"><div class="rw">{ring(p, c)}<b>{v}<small>{u}</small></b></div><span class="yr">{y}</span><strong>{l}</strong></div>' for v, u, p, y, l, c in rs)
    tl = [("2024", x("内置智能体能力的企业软件不足 1%", "Under 1% of enterprise software embeds agents")), ("2027", x("四成以上的智能体项目被取消", "40%+ of agent projects cancelled")),
          ("2028", x("33% 的企业软件内置智能体能力", "33% of enterprise software embeds agents")), ("2030", x("约 2,340 亿美元 SaaS 支出受冲击", "About $234B of SaaS spend disrupted"))]
    tt = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in tl)
    left = card(f'<div class="rings">{rr}</div><ol class="vtl">{tt}</ol>' + src(x("Gartner 新闻稿（2025）。", "Gartner press releases (2025).")), x("标配化与淘汰同时发生", "Agents become standard as many projects fail"), x("Gartner 预测", "Gartner forecasts"))
    pts = [(x("第一天就算清成本", "Know the cost from day one"), x("调用量按部门、按人核算，试点阶段就能算出一件事的单位成本。", "Usage is tracked by department and person, so the pilot shows the unit cost of a task.")),
           (x("从一个能度量的环节起步", "Start with something measurable"), x("先约定节省多少工时、减少哪类差错，再动手。", "Agree which hours or errors to save before building.")),
           (x("风险交给机制", "Let mechanisms carry risk"), x("权限随人走，对外和涉及资金的动作停下来等人确认，每一步留痕。", "Permissions follow people; external and money actions wait for approval; every step is logged."))]
    pp = "".join(f'<li><i>{i}</i><div><b>{a}</b><span>{b}</span></div></li>' for i, (a, b) in enumerate(pts, 1))
    right = card(f'<ol class="vpts">{pp}</ol><p class="vnote">{x("知远驭盛在每个项目启动前，会先与企业就这三点达成一致。", "Zhiyuan Yusheng agrees these three points with every customer before a project starts.")}</p>',
                 x("留下来的项目，有三个共同点", "Projects that last share three traits"), x("Gartner 归纳的取消原因：成本攀升、价值不清、风险控制不足", "Gartner’s reasons for cancellation: rising cost, unclear value, weak risk control"))
    return f'<div class="vg two">{left}{right}</div>'


def v_action(cur):
    segs = [(x("导出工单", "Export orders"), 40), (x("逐张展开 BOM", "Expand each BOM"), 60), (x("查库存与在途", "Check stock & transit"), 80), (x("汇总缺口", "Sum gaps"), 50), (x("通知采购", "Notify buyers"), 30)]
    hs = "".join(f'<i style="--w:{m / 270 * 100:.2f}%;--i:{k}"><span>{n} {m}′</span></i>' for k, (n, m) in enumerate(segs))
    tbar = f"""<div class="tcmp">
  <div class="tr"><div class="tl"><b>{x('人工处理', 'By hand')}</b><span>{x('跨 4 个系统 · 约 4.3 小时', '4 systems · about 4.3 hours')}</span></div><div class="tt">{hs}</div></div>
  <div class="tr ag"><div class="tl"><b>czon agent</b><span>{x('读取、核对、派发 · 约 13 分钟', 'Read, check, dispatch · about 13 minutes')}</span></div><div class="tt"><i style="--w:{3 / 270 * 100:.2f}%" class="a"></i><i style="--w:{10 / 270 * 100:.2f}%" class="b"></i><em>{x('自动读取核对 3′ ＋ 人工确认请购 10′ · 核对时间减少约 95%', 'Auto check 3′ + human approval 10′ · checking time down ~95%')}</em></div></div>
</div>"""
    steps = chev([(x("提出任务", "Brief"), x("一句话说清要什么", "One sentence"), 0), (x("读取数据", "Read data"), x("工单、BOM、库存、在途", "Orders, BOM, stock, transit"), 0),
                  (x("按规则判断", "Apply rules"), x("齐套口径写在技能里", "Kitting rules live in the skill"), 1), (x("执行动作", "Act"), x("派待办；请购单等确认", "Send tasks; requisitions await approval"), 1),
                  (x("反馈留痕", "Log & report"), x("结果与依据可追溯", "Results and evidence are traceable"), 1)])
    k = kpis([("1", "", x("句话说清任务", "sentence to brief")), ("196", "", x("条记录，来自 3 个系统", "records from 3 systems")), ("12", "", x("张缺料工单，按影响排序", "short orders, ranked by impact")),
              ("3", "", x("个动作：1 条催货待办，2 张请购草稿", "actions: 1 chase task, 2 draft requisitions")), ("7", "", x("条执行记录，可逐条追溯", "log entries, each traceable"))])
    return card(tbar + f'<p class="vsub">{x("问答工具通常止步于第二步；企业级智能体继续完成后面三步。", "Q&A tools usually stop after step two; an enterprise agent carries on through the last three.")}</p>' + steps + k,
                x("同一件事的耗时：下周 48 张工单的齐套排查", "Time for one task: kitting check for next week’s 48 orders"), x("分钟；示例测算，非客户实测；实际效果在试点中按基线对比", "Minutes; illustrative estimate, verified against a baseline during the pilot"))


WALL_EN = {"交期答复": "Delivery reply", "供应商评分": "Supplier rating", "催货跟进": "Expedite follow-up", "凭证生成": "Voucher drafting", "合同审查": "Contract review",
           "呆滞物料": "Slow stock", "备件预警": "Spare-part alert", "对账核销": "Reconciliation", "工时统计": "Labour hours", "库位盘点": "Bin count", "异常判退": "Return check",
           "报价测算": "Quote estimate", "排产调整": "Schedule change", "来料检验": "Incoming QC", "毛利复盘": "Margin review", "点检提醒": "Inspection reminder",
           "物料齐套": "Kitting", "订单录入": "Order entry", "费用报销": "Expense claims",
           "仓储部": "Warehouse", "法务部": "Legal", "生产部": "Production", "计划部": "Planning", "设备部": "Maintenance", "财务部": "Finance", "质量部": "Quality", "采购部": "Purchasing", "销售部": "Sales",
           "卡点": "Blockers", "排查工单": "Orders checked", "最早交期": "Earliest date", "短缺物料": "Short items", "缺料工单": "Short orders", "追加数量": "Added qty",
           "已完成": "Done", "已派发催货": "Chaser sent", "待确认": "Awaiting", "运行中": "Running", "条": ""}
WALL_VERB = {"核对": "Check", "比对": "Compare", "汇总": "Sum", "读取": "Read"}
WALL_OBJ = {"凭证": "vouchers", "单据": "documents", "工单": "orders", "库存": "stock", "批次": "batches", "订单": "sales orders"}


def wen(s):
    """任务墙文字的英文版。"""
    if s in WALL_EN:
        return WALL_EN[s]
    m = re.fullmatch(r"(核对|比对|汇总|读取)(凭证|单据|工单|库存|批次|订单)", s)
    if m:
        return WALL_VERB[m.group(1)] + " " + WALL_OBJ[m.group(2)]
    return s.replace(" 条", "")


def v_wall(cur):
    """任务墙：任务名与数据取自演示的任务墙，网页里用网格排布、进度条与状态依次变化。"""
    a = DECK.index('<section id="wall"'); b = DECK.index("</section>", a)
    cards = re.findall(r'<div class="wn">(.*?)</div></div></div>', DECK[a:b], re.S)[:32]
    out = ""
    for i, c in enumerate(cards):
        t = re.search(r"<b>(.*?)</b><em>(.*?)</em>", c)
        rows = re.findall(r'<div class="wr"><span>(.*?)</span><b>(.*?)</b>', c)[:2]
        st = re.search(r'class="ws (\w+)">(.*?)<', c)
        v = re.search(r"--v:(\d+)%", c)
        rr = "".join(f"<li>{x(s, wen(s))}<b>{x(n, wen(n))}</b></li>" for s, n in rows)
        out += (f'<div class="wt s-{st.group(1) if st else ""}" style="--i:{i};--v:{v.group(1) if v else 100}%"><div class="wh"><b>{x(t.group(1), wen(t.group(1)))}</b><em>{x(t.group(2), wen(t.group(2)))}</em></div>'
                f'<ul>{rr}</ul><i class="wp"><em></em></i><span class="ws">{x(st.group(2), wen(st.group(2))) if st else ""}</span></div>')
    head = f'<div class="wall-cap"><b><span class="cnt" data-to="108">108</span></b><span>{x("个技能任务在各岗位并行 —— 一家制造企业的一个工作日（示意）", "skill tasks running across roles: one working day at a manufacturer (illustration)")}</span></div>'
    return f'<div class="v vwall">{head}<div class="wgrid2">{out}</div></div>'


def v_fde(cur):
    roles = [(x("业务顾问", "Business consultant"), x("访谈岗位、梳理流程、定口径", "Interviews roles, maps processes, fixes definitions"), x("懂行业", "Industry")),
             (x("智能体工程师", "Agent engineer"), x("编写技能、对接系统、设定边界", "Writes skills, connects systems, sets boundaries"), x("懂产品", "Product")),
             (x("数据工程师", "Data engineer"), x("评估就绪度、清理主数据、建知识卡", "Assesses readiness, cleans master data, builds knowledge cards"), x("懂数据", "Data"))]
    rr = "".join(f'<div class="fr"><em>{t}</em><b>{a}</b><span>{b}</span></div>' for a, b, t in roles)
    inv = [(x("智能体工程师", "Agent engineer"), 100, x("1 人 · 全程驻场", "1 · on site throughout")), (x("业务顾问", "Consultant"), 50, x("0.5 人", "0.5")),
           (x("数据工程师", "Data engineer"), 50, x("0.5 人", "0.5")), (x("企业业务骨干", "Customer key users"), 12, x("每周约 4 小时", "~4 h a week"))]
    ii = "".join(f'<div class="hb"><span>{a}</span><i><em style="--w:{w}%"></em></i><b>{t}</b></div>' for a, w, t in inv)
    ph = "".join(f"<span>{p}</span>" for p in [x("诊断", "Diagnose"), x("写技能", "Write skills"), x("真实数据试点", "Pilot on real data"), x("效果验证", "Verify"), x("交接与培训", "Hand over")])
    left = card(f'<div class="froles">{rr}</div><div class="vh sm"><b>{x("一个试点的典型投入", "Typical pilot commitment")}</b><span>{x("示例", "illustrative")}</span></div><div class="hbars">{ii}</div><div class="phases">{ph}</div>',
                x("一个驻场小组，三种能力", "One on-site team, three capabilities"), x("每个项目由同一组人从诊断跟到上线", "The same people from diagnosis to go-live"))
    d = [(x("经济", "Economics"), x("开源内核没有席位费；模型按任务选择，可用企业自有算力；投入集中在一个可度量的场景上。", "No seat fees on the open core; models chosen per task, on your own compute; investment focused on one measurable scenario.")),
         (x("安全", "Security"), x("私有部署，代码可审计；权限随人、关键动作人工确认；驻场团队按企业安全制度工作。", "Private deployment, auditable code; permissions follow people, key actions need approval; the team follows your security rules.")),
         (x("数据收敛", "Data convergence"), x("口径只在一处定义；经验沉淀为技能，按运行记录复盘迭代。", "Definitions live in one place; know-how becomes skills, improved from run logs."))]
    dd = "".join(f'<div class="fd"><b>{a}</b><span>{b}</span></div>' for a, b in d)
    right = card(dd, x("产品 × 驻场，带来的三点不同", "Product × on-site: three differences"), x("与自有智能体结合的结果", "What it means for your own agent"), "dark")
    return f'<div class="vg two r">{left}{right}</div>'


def v_open(cur):
    p = [("01", x("数据自主", "Data ownership"), x("私有部署，数据保留在企业环境中，不依赖单一供应商。", "Private deployment keeps data in your environment, with no single-vendor dependence.")),
         ("02", x("规则透明", "Transparent rules"), x("口径、权限和边界以技能形式保存，可查阅、修改和审计，人员变动后依然有效。", "Definitions, permissions and limits are stored as skills you can read, change and audit, surviving staff changes.")),
         ("03", x("实施负责", "Accountable delivery"), x("驻场团队完成业务梳理、技能开发和效果验证，并提供后续支持。", "The on-site team maps the business, builds skills, verifies results and supports you afterwards."))]
    pp = "".join(f'<div class="pil" style="--i:{k}"><i>{n}</i><b>{a}</b><span>{b}</span></div>' for k, (n, a, b) in enumerate(p))
    return f"""<div class="vhouse">
  <div class="roof"><b>{x('企业自己的智能体', 'The company’s own agent')}</b><span>{x('越用越懂业务，能力沉淀在企业内部', 'Learns the business with use; capability stays in-house')}</span></div>
  <div class="pils">{pp}</div>
  <div class="base"><b>{x('开源内核', 'Open core')}</b><span>{x('代码公开 · 可审计 · 可迁移', 'Public · auditable · portable')}</span><a href="https://github.com/xi-pengfei/czon_agent" rel="noopener">github.com/xi-pengfei/czon_agent</a></div>
</div>"""


# ---------------------------------------------------------------- 产品页
def v_os(cur):
    layers = [(x("企业数据与工作区", "Company data & workspace"), x("文件系统", "File system")), (x("业务技能", "Business skills"), x("应用", "Apps")),
              (x("会话 · 任务", "Sessions · tasks"), x("进程", "Processes")), (x("模型网关 · 系统连接", "Model gateway · connections"), x("驱动", "Drivers"))]
    ll = "".join(f'<li style="--i:{i}"><b>{a}</b><em>≈ {b}</em></li>' for i, (a, b) in enumerate(layers))
    stack = f'<div class="osk"><ol>{ll}</ol><div class="core"><b>{x("内核", "Kernel")}</b><span>{x("权限 · 审计", "Permissions · audit")}</span></div></div>'
    pts = [(x("经济", "Economics"), x("模型从网关接入，可以按任务选用大小模型或企业自有模型，算力花在需要的地方。", "Models plug in through the gateway; pick large, small or in-house models per task."), x("例：查询类任务用小模型，经营复盘用大模型", "e.g. small models for lookups, large ones for business reviews")),
           (x("安全", "Security"), x("内核小而稳定，代码公开可审计；权限、额度和留痕都在内核统一校验，所有技能调用均须经过。", "A small, stable, public kernel checks permissions, quotas and logging for every skill call."), x("例：越权查询在内核被拦截，并写入审计日志", "e.g. an out-of-scope query is blocked and logged")),
           (x("演进", "Evolution"), x("新业务只增加技能，内核跟随开源社区升级，企业的定制原样保留。", "New business means new skills; the kernel upgrades with the community and your customisation stays."), x("例：新增「报价测算」，只需增加一个技能文件", "e.g. adding quoting is one new skill file"))]
    pp = "".join(f'<div class="fd"><b>{a}</b><span>{b}</span><em>{c}</em></div>' for a, b, c in pts)
    return f'<div class="vg two">{card(stack, x("操作系统的结构", "An operating-system structure"), x("内核小而稳定，其余都可替换和扩展", "A small kernel; everything else can be swapped or extended"))}{card(pp, cls="plain")}</div>'


def chips(items, cls=""):
    return f'<div class="vchips {cls}">' + "".join(f"<span>{i}</span>" for i in items) + "</div>"


def v_arch(cur):
    rows = [(x("入口", "Entry points"), [x("网页工作台", "Web workspace"), x("手机", "Mobile"), x("钉钉 · 企业微信", "DingTalk · WeCom"), x("语音设备", "Voice devices"), x("大屏", "Wall displays")], x("员工在熟悉的地方提出任务", "Staff brief the agent where they already work"), ""),
            (x("czon 内核", "czon core"), [x("会话", "Sessions"), x("任务执行", "Task execution"), x("技能调度", "Skill scheduling"), x("工具策略", "Tool policy"), x("用量额度", "Quotas"), x("模型网关", "Model gateway")], x("调度、校验与留痕", "Scheduling, checks and logging"), "core"),
            (x("技能", "Skills"), [x("交期答复", "Delivery"), x("齐套检查", "Kitting"), x("毛利复盘", "Margin"), x("凭证生成", "Vouchers"), x("报价", "Quoting"), x("企业自建 …", "Your own …")], x("SOP 写成可执行的规则", "SOPs written as executable rules"), ""),
            (x("知识与口径", "Knowledge & definitions"), [x("指标卡", "Metric cards"), x("知识卡", "Knowledge cards"), x("术语表", "Glossary"), x("历史异常", "Past exceptions")], x("企业定义，一处维护", "Defined by you, kept in one place"), ""),
            (x("企业系统", "Company systems"), [x("主流 ERP", "ERP"), "MES", "WMS", "CRM", x("OA · 审批", "OA · approvals"), x("数据库 · 文件", "Databases · files")], x("原系统不迁移、不推翻", "No migration, nothing replaced"), "")]
    rr = "".join(f'<div class="al {c}" style="--i:{i}"><b>{a}</b>{chips(cs)}<span>{d}</span></div>' for i, (a, cs, d, c) in enumerate(rows))
    side = f"""<div class="aside"><div class="am"><b>{x('企业自有模型', 'In-house models')}</b><span>{x('GPU 本地推理 · 数据不出内网', 'Local GPU inference · data stays inside')}</span></div>
      <div class="am ext"><b>{x('外部模型 API', 'External model APIs')}</b><span>{x('可选；经网关出网，限定字段并脱敏', 'Optional; leaves only via the gateway, fields limited and masked')}</span></div>
      <div class="am id"><b>{x('身份与权限', 'Identity & permissions')}</b><span>{x('用户 · 组织 · 角色', 'Users · org · roles')}</span></div></div>"""
    return f'<div class="v varch"><div class="envtag">{x("企业环境 · 私有部署 · 全程留痕", "Company environment · private deployment · fully logged")}</div><div class="agrid"><div class="alayers">{rr}</div>{side}</div></div>'


def v_connect(cur):
    d = [(x("经营管理", "Management"), x("主流 ERP（SAP、Oracle、用友、金蝶等）· 财务", "ERP (SAP, Oracle, Yonyou, Kingdee…) · finance"), "rw"), (x("生产制造", "Production"), "MES · QMS · EAM", "ro"),
         (x("供应链", "Supply chain"), "WMS · SRM · TMS", "rw"), (x("客户与销售", "Customers & sales"), x("CRM · 电商平台 · 报价", "CRM · e-commerce · quoting"), "ck"),
         (x("协同办公", "Collaboration"), x("钉钉 · 企业微信 · OA 审批", "DingTalk · WeCom · OA approvals"), "rw"), (x("数据与文档", "Data & documents"), x("数据库 · 数据仓库 · 共享文件", "Databases · warehouse · shared files"), "ro")]
    tag = {"rw": x("读写", "Read/write"), "ro": x("只读", "Read only"), "ck": x("需确认", "Needs approval")}
    cc = "".join(f'<div class="cn" style="--i:{i}"><b>{a}</b><span>{b}</span><em class="t-{t}">{tag[t]}</em></div>' for i, (a, b, t) in enumerate(d))
    hub = f'<div class="hub"><span class="pulse"></span><b>czon</b><span>{x("一次对话", "One conversation")}</span><em>{x("查询 · 汇总 · 生成单据 · 跨系统同步", "Query · summarise · create documents · sync")}</em></div>'
    leg = f'<div class="leg"><span><em class="t-ro">{tag["ro"]}</em>{x("只取数，不改动", "reads, never changes")}</span><span><em class="t-rw">{tag["rw"]}</em>{x("按权限写回原系统", "writes back by permission")}</span><span><em class="t-ck">{tag["ck"]}</em>{x("对外动作先由人确认", "external actions need a person")}</span></div>'
    note = f'<p class="vnote">{x("接入方式：开放接口 · 数据库只读账号 · 文件目录 · MCP 工具协议。品牌不代表全版本兼容；具体对象、字段与读写动作，在就绪度评估中逐项确认。", "Access via open APIs, read-only database accounts, file folders and MCP. Brands don’t imply every version is supported; objects, fields and actions are confirmed during the readiness assessment.")}</p>'
    return f'<div class="v vconn"><div class="cgrid">{hub}{cc}</div>{leg}{note}</div>'


def v_skills(cur):
    rows = [(x("什么时候用", "When to use"), x("客户询问某型号 N 件、某日前能否交付", "A customer asks whether N units can ship by a date")),
            (x("读哪些数据", "Data read"), x("ERP 销售订单 · BOM · 工艺路线；MES 排产；WMS 库存与在途", "ERP orders · BOM · routing; MES schedule; WMS stock and transit")),
            (x("按什么规则", "Rules"), x("对齐产能、物料、工艺三组数据；取三者中最晚的日期；外协按近 3 次平均周期", "Align capacity, materials and routing; take the latest date; outsourcing uses the last 3 average")),
            (x("交付什么", "Output"), x("最早交期 + 卡点清单 + 给客户的回复草稿", "Earliest date + blockers + draft customer reply")),
            (x("边界", "Limits"), x("回复客户前<b>必须由销售确认</b>；插单优先级不自动改", "Sales <b>must approve</b> before replying; rush priorities never change automatically")),
            (x("缺数据时", "Missing data"), x("标注待补充，说明缺少的数据", "Flag it and say what is missing"))]
    rr = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
    ver = [("v1.3", x("外协周期改为近 3 次平均", "Outsourcing time uses last-3 average"), x("2026-11-28 · 计划部确认", "2026-11-28 · planning")),
           ("v1.2", x("增加缺数据时的处理方式", "Added missing-data handling"), x("2026-11-10 · 销售部确认", "2026-11-10 · sales")),
           ("v1.1", x("首次上线，授权销售部", "First release, granted to sales"), x("2026-10-22 · 管理员审核", "2026-10-22 · admin review"))]
    vv = "".join(f'<li><b>{a}</b><span>{b}</span><em>{c}</em></li>' for a, b, c in ver)
    sk = f"""<div class="skc"><div class="skh"><b>{x('技能 · 交期答复', 'Skill · delivery promise')}</b><em>v1.3</em><span class="st ok">{x('已上线', 'Live')}</span></div>
  <p class="skm">{x('销售部 · 王经理 通过对话创建 · 管理员 2026-11-28 审核 · 授权：销售部、计划部', 'Created by Sales manager Wang in chat · reviewed 2026-11-28 · granted to Sales and Planning')}</p>
  <dl>{rr}</dl>
  <div class="skf"><span>{x('近 30 天调用 214 次', '214 calls in 30 days')}</span><span>{x('人工改写率 6%', 'Rewrite rate 6%')}</span><span>{x('业务测试集 12 / 12 通过', 'Test set 12 / 12 passed')}</span></div></div>"""
    life = chev([(x("驻场访谈", "Interview"), x("把老师傅的判断问清楚", "Capture veterans’ judgement"), 0), (x("对话生成", "Draft in chat"), x("业务人员描述", "Described by the business"), 0),
                 (x("审核上线", "Review & release"), x("验证后按部门授权", "Granted by department"), 1), (x("调用留痕", "Logged use"), x("每次调用有记录", "Every call recorded"), 1), (x("迭代改进", "Improve"), x("按改写率完善", "Driven by rewrite rate"), 1)])
    rate = [18, 14, 11, 8, 6]
    mm = [x("首月", "M1"), x("2 月", "M2"), x("3 月", "M3"), x("4 月", "M4"), x("5 月", "M5")]
    rb = "".join(f'<div style="--h:{r / 18 * 100:.0f}%;--i:{i}"><b>{r}%</b><i></i><span>{m}</span></div>' for i, (r, m) in enumerate(zip(rate, mm)))
    right = card(f'<ol class="vtl2">{vv}</ol><div class="vh sm"><b>{x("人工改写率", "Human rewrite rate")}</b><span>{x("示例", "illustrative")}</span></div><div class="cols">{rb}</div>', x("版本记录", "Version history"), x("每次修改都有确认人", "Every change has an approver"))
    return f'{life}<div class="vg two r" style="margin-top:18px">{card(sk, cls="plain")}{right}</div>'


def v_harness(cur):
    left = card(kpis([("+7.7", x("分", " pts"), x("准确率提升", "accuracy gain")), ("1/4", "", x("所用上下文 token", "of the context tokens"))], "big") +
                f'<div class="hbars"><div class="hb"><span>ACE</span><i><em style="--w:100%" class="g"></em></i><b>100%</b></div><div class="hb"><span>{x("新外壳", "New harness")}</span><i><em style="--w:25%"></em></i><b>25%</b></div></div>'
                f'<p class="vnote">{x("在模型不变的前提下，上下文的组织方式同时影响准确率与调用成本。", "With the model unchanged, how context is organised moves both accuracy and cost.")}</p>' +
                src(x("Lee 等，《Meta-Harness: End-to-End Optimization of Model Harnesses》，arXiv:2603.28052。", "Lee et al., Meta-Harness, arXiv:2603.28052.")),
                x("只改外壳，不改模型", "Change the harness, not the model"), x("在线文本分类任务，相对 ACE 方法；第三方研究数据", "Online text classification vs ACE; third-party research"))
    m = [(x("提示与规则", "Prompts & rules"), x("技能卡", "Skill cards"), x("触发条件、规则、边界", "Triggers, rules, limits")), (x("上下文", "Context"), x("知识卡 · 指标卡", "Knowledge & metric cards"), x("有效版本、计算口径", "Valid versions, definitions")),
         (x("工具", "Tools"), x("工具策略", "Tool policy"), x("能调什么、何时等人确认", "What may be called, when to wait")), (x("记忆与经验", "Memory"), x("技能迭代", "Skill iteration"), x("调用记录、人工改写率", "Call logs, rewrite rate")),
         (x("任务分配", "Task allocation"), x("内核调度", "Core scheduling"), x("多会话并行、可中断", "Parallel, interruptible sessions"))]
    mm = "".join(f'<li><span>{a}</span><i>→</i><b>{b}</b><em>{c}</em></li>' for a, b, c in m)
    right = card(f'<ol class="map">{mm}</ol>', x("外壳在 czon agent 中的五个部分", "The five parts of the harness in czon agent"), x("模型之外的运行层，属于企业自己的资产", "The layer around the model belongs to you"))
    return f'<div class="vg two">{left}{right}</div>'


def v_extend(cur):
    t = table(["", x("每家拉一个分支", "A fork per customer"), x("定制挂在扩展点上", "Customisation on extension points")],
              [[x("内核升级", "Core upgrade"), x("逐家合并代码", "Merge each fork"), f'<b>{x("直接升级，技能不改", "Upgrade directly; skills unchanged")}</b>'],
               [x("回归范围", "Regression scope"), x("整套系统", "The whole system"), f'<b>{x("企业自己的技能", "Only your skills")}</b>'],
               [x("社区改进", "Community fixes"), x("难以合入", "Hard to merge"), f'<b>{x("随内核获得", "Arrive with the core")}</b>']])
    pts = [(x("业务技能", "Skills"), x("按部门授权", "Granted by department")), (x("系统连接", "Connections"), "ERP · MES …"), (x("口径与知识", "Definitions"), x("企业自管", "Managed by you")),
           (x("模型", "Models"), x("可私有部署", "Can be private")), (x("入口", "Entry points"), x("网页 · IM · 语音", "Web · IM · voice"))]
    pp = "".join(f'<div style="--i:{i}"><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(pts))
    ext = f'<div class="ext"><div class="ecore"><b>{x("czon 内核", "czon core")}</b><span>{x("跟随社区升级", "Upgrades with the community")}</span></div><div class="epts">{pp}</div></div>'
    up = chev([(x("发布兼容说明", "Publish notes"), x("列出接口变化与弃用项", "API changes and deprecations"), 0), (x("测试环境回归", "Regression test"), x("企业技能逐一跑业务测试集", "Each skill runs its test set"), 0), (x("业务确认后切换", "Switch after sign-off"), x("保留回退版本，一键还原", "Rollback kept, one click"), 1)])
    return f'<div class="vg two">{card(t, x("两种定制方式，升级成本的走向", "Two ways to customise, two upgrade-cost curves"), x("示意", "illustrative"))}{card(ext + up, x("czon agent 的五个扩展点", "czon agent’s five extension points"), x("核心不动，定制都在核心之外", "The core stays put; customisation lives outside it"))}</div>'


def v_entry(cur):
    ch = [(x("网页工作台", "Web workspace"), "WEB", f'<div class="msg u in">{x("把 10 月低毛利订单整理成经营会材料", "Turn October’s low-margin orders into a meeting pack")}</div><p class="e">{x("已生成 9 单明细和 3 页结论摘要。", "9 order details and a 3-page summary are ready.")}</p><span class="file">{x("10 月低毛利订单复盘.xlsx", "Oct-low-margin-review.xlsx")}</span>'),
          (x("手机", "Mobile"), "MOBILE", f'<p class="e"><b>{x("交期答复 · 进行中", "Delivery reply · running")}</b>{x("已核对产能与物料，正在查工艺路线……", "Capacity and materials checked, reading routing…")}</p><p class="e"><b>3</b>{x("待我确认：请购单草稿 × 2", "awaiting me: 2 draft requisitions")}</p>'),
          (x("钉钉 · 企业微信", "DingTalk · WeCom"), "IM", f'<p class="e"><b>@czon</b>{x("华东区本周回款多少？", "How much did East region collect this week?")}</p><p class="e">{x("本周回款 1,286 万元，较上周 +8%，明细已发送。", "12.86M yuan this week, +8% week on week; details sent.")}</p>'),
          (x("语音设备", "Voice devices"), "VOICE", f'<p class="e"><b>{x("问", "Q")}</b>{x("ERP 里现在有多少个商品？", "How many items are in ERP now?")}</p><p class="e"><b>{x("答", "A")}</b>{x("库存 326 个品项，其中 12 个低于安全库存。", "326 items in stock; 12 below safety level.")}</p>'),
          (x("大屏", "Wall display"), "DISPLAY", f'<p class="e big">{x("昨日交付 126 单，准时率 96%，2 单卡在外协环节。", "126 orders shipped yesterday, 96% on time; 2 stuck at an outsourcer.")}</p>')]
    cc = "".join(f'<div class="ch" style="--i:{i}"><div class="chh"><b>{a}</b><em>{b}</em></div>{c}</div>' for i, (a, b, c) in enumerate(ch))
    return f'<div class="vent">{cc}</div><p class="vnote c">{x("各渠道共用一套账号和权限，会话和结果同步。", "All channels share one set of accounts and permissions; sessions and results stay in sync.")}</p>'


# ---------------------------------------------------------------- 可信与治理
def mcard(cur):
    rows = [(x("公式", "Formula"), x("（收入 − 成本）÷ 收入", "(revenue − cost) ÷ revenue")), (x("收入", "Revenue"), x("不含税，扣除退货与折让", "Excluding tax, net of returns and allowances")),
            (x("成本", "Cost"), x("实际成本：料 + 工 + 费", "Actual cost: material + labour + overhead")), (x("期间", "Period"), x("按开票日期；未结账月份标注为预估", "By invoice date; open months marked as estimates"))]
    rr = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
    return f'<div class="skc"><div class="skh"><b>{x("指标 · 毛利率", "Metric · gross margin")}</b><em>{x("第 3 版", "v3")}</em><span class="st ok">{x("财务部已确认", "Finance approved")}</span></div><dl>{rr}</dl></div>'


def v_context(cur):
    left = card(f'<div class="vbars"><div style="--h:16%"><b>16%</b><i></i><span>{x("直接写 SQL", "Raw SQL")}</span></div><div class="hi" style="--h:54%"><b>54%</b><i></i><span>{x("补上业务语义", "With business semantics")}</span></div></div>'
                f'<p class="vbig">{x("+38 个百分点，约 3.4 倍", "+38 points, about 3.4×")}</p>' + src(x("Sequeda 等，企业 SQL 数据库问答的知识图谱基准，data.world。", "Sequeda et al., knowledge-graph benchmark for enterprise SQL QA, data.world.")),
                x("用大模型回答企业数据库中的业务问题", "LLMs answering business questions on enterprise databases"), x("正确率，%；同一组问题、同一个模型；第三方研究数据", "Accuracy %; same questions, same model; third-party research"))
    two = f'<div class="ans2"><div class="bad"><b>21.3%</b><span>{x("未定义口径时：收入含税、未扣退货", "Without a definition: tax included, returns not deducted")}</span></div><div class="good"><b>19.4%</b><span>{x("按指标卡第 3 版：不含税、扣除退货与折让", "By metric card v3: excl. tax, net of returns")}</span></div></div>'
    right = card(mcard(cur) + f'<p class="vnote">{x("同一问题「上月毛利率」的两个答案（示意）：", "Two answers to “last month’s gross margin” (illustrative):")}</p>' + two,
                 x("口径先定义，再去查数", "Define the metric, then query"), x("指标卡由业务部门确认后发布", "Metric cards are published after the business signs off"))
    return f'<div class="vg two">{left}{right}</div>'


def v_metric(cur):
    import random
    rnd = random.Random(7)
    pts = [17.4, 23.2] + [round(rnd.uniform(17.6, 23.0), 1) for _ in range(18)]
    pos = lambda v: (v - 16) / 8 * 100
    d1 = "".join(f'<i style="--x:{pos(v):.1f}%;--y:{rnd.uniform(15, 85):.0f}%;--i:{k}"></i>' for k, v in enumerate(pts))
    d2 = "".join(f'<i style="--x:{pos(19.4):.1f}%;--y:{rnd.uniform(25, 75):.0f}%;--i:{k}"></i>' for k in range(20))
    ax = "".join(f'<span style="--x:{pos(v):.1f}%">{v}%</span>' for v in range(16, 25))
    strip = f"""<div class="dots2">
  <div class="drow"><div class="dlab"><b>{x('未定义口径', 'No definition')}</b><span>{x('模型临时写查询', 'Ad-hoc queries')}</span></div><div class="dtrack bad">{d1}<em style="--a:{pos(17.4):.1f}%;--b:{pos(23.2):.1f}%">{x('相差 5.8 个百分点', '5.8-point spread')}</em></div></div>
  <div class="drow"><div class="dlab"><b>{x('已定义口径', 'Defined')}</b><span>{x('技能中的指标卡', 'Metric card in the skill')}</span></div><div class="dtrack good">{d2}<em style="--a:{pos(19.4):.1f}%;--b:{pos(19.4):.1f}%">{x('19.4%，20 次一致', '19.4%, 20 of 20')}</em></div></div>
  <div class="daxis">{ax}</div></div>"""
    left = card(strip, x("同一问题（上月毛利率）连续提问 20 次", "Asking “last month’s gross margin” 20 times"), x("每个点代表一次回答（示意）", "Each dot is one answer (illustrative)"))
    diff = "".join(f'<div class="hb"><span>{a}</span><i><em style="--w:{w}%"></em></i><b>{b}</b></div>' for a, w, b in
                   [(x("按下单日期还是开票日期", "Order date vs invoice date"), 100, x("±1.8 个百分点", "±1.8 pts")), (x("收入是否含税", "Tax in revenue?"), 61, "±1.1"), (x("是否扣除退货与折让", "Net of returns?"), 39, "±0.7")])
    right = card(f'<div class="hbars">{diff}</div><p class="vnote">{x("这些约定原本只在财务人员的经验里；写进指标卡后，每次查询都按同一套规则。", "These conventions used to live in finance staff’s heads; in a metric card, every query follows the same rules.")}</p>',
                 x("差异从哪里来", "Where the spread comes from"), x("示意", "illustrative"))
    return f'<div class="vg two">{left}{right}</div>'


def v_permission(cur):
    S = {4: ball(4), 2: ball(2), 1: ball(1), 0: "—"}
    roles = [(x("总经理", "General manager"), [4, 4, 4, 4, 4]), (x("事业部经理", "Division manager"), [2, 2, 2, 2, 2]), (x("计划主管", "Planning lead"), [0, 4, 4, 1, 0]),
             (x("采购专员", "Buyer"), [0, 1, 4, 4, 0]), (x("财务", "Finance"), [4, 1, 1, 1, 4])]
    head = ["", x("经营与利润", "Profit"), x("订单与交期", "Orders"), x("库存与在途", "Stock"), x("采购与供应商", "Purchasing"), x("成本明细", "Cost detail")]
    t = table(head, [[f"<b>{r}</b>"] + [S[v] for v in vs] for r, vs in roles], "mx")
    leg = f'<p class="vnote">{ball(4)} {x("全部", "All")}　{ball(2)} {x("本部门", "Own division")}　{ball(1)} {x("仅汇总", "Summary only")}　— {x("无权限", "None")}</p>'
    left = card(t + leg, x("角色 × 数据范围", "Role × data scope"), x("某制造企业的授权矩阵（示意）", "A manufacturer’s permission matrix (illustrative)"))
    q = [(x("总经理", "GM"), "19.4%", x("全公司，含各事业部明细", "Whole company, with divisions"), ""), (x("事业部经理", "Division manager"), "21.2%", x("仅二事业部", "Division 2 only"), ""),
         (x("财务", "Finance"), "19.4%", x("全公司，含成本拆解", "Whole company, with cost breakdown"), ""), (x("采购专员", "Buyer"), x("已拦截", "Blocked"), x("无经营数据权限，记入审计", "No access to profit data; logged"), "blk")]
    qq = "".join(f'<div class="qa {c}"><span>{a}</span><b>{b}</b><em>{d}</em></div>' for a, b, d, c in q)
    right = card(f'<div class="qas">{qq}</div>', x("同一句“上月毛利率是多少”，四个人问", "Four people ask “what was last month’s margin?”"), x("示例", "illustrative"))
    c4 = [(x("角色", "Roles"), x("按角色限定可用的技能、工具和模型", "Roles limit skills, tools and models")), (x("额度", "Quotas"), x("按部门和个人设置月度用量上限，成本看得见", "Monthly caps per department and person")),
          (x("隔离", "Isolation"), x("会话与生成的文件按人隔离", "Sessions and files are isolated per person")), (x("审计", "Audit"), x("账号、角色、模型的每次变更都有记录", "Every account, role and model change is logged"))]
    cc = "".join(f'<div><i>0{i}</i><b>{a}</b><span>{b}</span></div>' for i, (a, b) in enumerate(c4, 1))
    return f'<div class="vg two">{left}{right}</div><div class="cols4 tight">{cc}</div>'


def v_boundary(cur):
    q = [("q1", x("直接执行", "Execute"), x("无需确认 · 全程留痕", "No approval · fully logged"), [x("查库存", "Check stock"), x("出日报", "Daily report"), x("做分析", "Analysis")]),
         ("q2", x("执行后通知", "Execute, then notify"), x("事后知会 · 可撤回", "Notified · reversible"), [x("派待办", "Send tasks"), x("内部通知", "Internal notices")]),
         ("q3", x("生成草稿 · 人工确认", "Draft · human approves"), x("业务负责人确认", "Owner approves"), [x("写回 ERP 单据", "ERP documents"), x("回复客户", "Customer replies"), x("催货函", "Chasers")]),
         ("q4", x("只提建议 · 由人决策", "Suggest only · people decide"), x("主管或财务决策", "Manager or finance decides"), [x("付款", "Payments"), x("改账", "Ledger changes"), x("调价", "Price changes")])]
    qq = "".join(f'<div class="{k}"><b>{a}</b><em>{b}</em>{chips(c)}</div>' for k, a, b, c in q)
    mx = f'<div class="bmx"><span class="ay">{x("不可撤回程度 →", "Irreversibility →")}</span><div class="bq">{qq}</div><span class="axx">{x("影响范围 → 企业内部 …… 客户与资金", "Impact → internal … customers and money")}</span></div>'
    left = card(mx, x("智能体动作的风险分区", "Risk zones for agent actions"), x("示例动作的位置为默认配置，企业可调整", "Default placement; adjustable by the company"))
    dist = [(79, x("直接执行", "Execute")), (26, x("执行后通知", "Notify")), (19, x("待确认", "Approve")), (4, x("建议", "Suggest"))]
    dd = "".join(f'<i class="s{k}" style="--w:{n / 128 * 100:.1f}%"><b>{n}</b><span>{l}</span></i>' for k, (n, l) in enumerate(dist))
    tl = [("10:21", x("智能体生成交期回复草稿", "Agent drafts a delivery reply")), ("10:26", x("销售王经理修改一句后确认", "Sales manager Wang edits a line and approves")), ("10:26", x("发出，草稿与修改记录一并留存", "Sent; draft and edits kept on record"))]
    tt = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in tl)
    right = card(f'<div class="stack">{dd}</div><p class="vnote">{x("九成以上的动作无需打扰人；需要人的，都是真正该人来定的事。", "Over 90% of actions need no one; the rest are decisions people should make.")}</p><div class="vh sm"><b>{x("一次“回复客户”的确认过程", "Approving one customer reply")}</b></div><ol class="vtl v">{tt}</ol>',
                 x("一个工作日 128 个动作的分布", "128 actions in one working day"), x("示例", "illustrative"))
    return f'<div class="vg two">{left}{right}</div>'


def v_trust(cur):
    env = [(x("业务数据", "Business data"), x("ERP、MES 等按权限连接", "ERP, MES by permission")), (x("技能与口径", "Skills & definitions"), x("技能文件、指标卡", "Skill files, metric cards")),
           (x("知识库", "Knowledge"), x("制度、SOP、图纸", "Policies, SOPs, drawings")), (x("会话与文件", "Sessions & files"), x("按人隔离保存", "Isolated per person")),
           (x("审计日志", "Audit log"), x("每次调用与变更", "Every call and change")), (x("模型密钥 · 加密", "Model keys · encrypted"), x("只存在网关", "Only in the gateway"))]
    ee = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in env)
    box = f'<div class="envbox"><span class="envtag">{x("企业环境", "Company environment")}</span><div class="egrid">{ee}</div><div class="gw"><b>{x("模型网关", "Model gateway")}</b><span>{x("唯一出口 · 可完全内网", "Single exit · can be fully internal")}</span></div></div>'
    left = card(box + kpis([("1", "", x("个出口：模型网关", "exit: the gateway")), ("3", "", x("种部署系统", "deployment OSes")), ("100", "%", x("调用留痕", "calls logged"))]),
                x("数据收敛在企业边界内", "Data stays inside the company boundary"), x("部署在 Ubuntu、Windows 或 macOS，均在企业自己的环境", "Ubuntu, Windows or macOS, always in your environment"))
    log = [("07:30", x("定时任务", "Scheduler"), x("齐套检查", "Kitting check"), x("48 张工单 · WMS 库存", "48 orders · WMS"), x("完成", "Done"), "ok"),
           ("09:12", x("李主管", "Li"), x("提问", "Ask"), x("下周工单缺料", "Next week’s shortages"), x("完成", "Done"), "ok"),
           ("09:14", "czon", x("派待办", "Task"), x("钉钉 · 采购专员 刘洋", "DingTalk · buyer Liu"), x("已派发", "Sent"), "ok"),
           ("09:14", "czon", x("请购单草稿 ×2", "2 draft requisitions"), x("写入 ERP 前", "Before ERP write"), x("等采购确认", "Awaiting"), "wait"),
           ("10:02", x("刘洋", "Liu"), x("确认", "Approve"), x("请购单 PR-1202-07、08", "PR-1202-07, 08"), x("已写入", "Written"), "ok"),
           ("10:24", x("赵会计", "Zhao (acct.)"), x("越权查询", "Out-of-scope query"), x("事业部二 · 成本明细", "Division 2 · cost detail"), x("已拦截", "Blocked"), "blk"),
           ("10:30", x("管理员", "Admin"), x("改角色", "Role change"), x("计划部 · 增加毛利复盘技能", "Planning · add margin skill"), x("已记录", "Logged"), "ok")]
    lt = table([x("时间", "Time"), x("账号", "Account"), x("动作", "Action"), x("依据 / 对象", "Evidence / object"), x("状态", "Status")],
               [[a, b, c, d, f'<span class="st {s}">{e}</span>'] for a, b, c, d, e, s in log], "log")
    right = card(lt, x("运行记录", "Run log"), x("今天 · 计划部 · 已脱敏 · 示例数据", "Today · Planning · masked · sample data"))
    return f'<div class="vg two">{left}{right}</div>'


# ---------------------------------------------------------------- FDE
def v_fails(cur):
    src_ = [x("制度文件", "Policies"), x("作业指导书", "Work instructions"), x("图纸与工艺", "Drawings & routing"), x("合同条款", "Contracts"), x("经营报表", "Reports"), x("系统主数据", "Master data")]
    L = {3: x("高", "High"), 2: x("中", "Med"), 1: x("低", "Low"), 0: ""}
    errs = [(x("条款被切碎", "Clauses chopped up"), [3, 2, 0, 3, 1, 0]), (x("叫法对不上", "Names don’t match"), [1, 3, 3, 1, 2, 3]),
            (x("引了旧版本", "Outdated versions"), [3, 3, 2, 2, 1, 1]), (x("口径没有定", "Undefined metrics"), [0, 0, 1, 1, 3, 3])]
    rows = [[f"<b>{e}</b>"] + [f'<span class="heat h{v}">{L[v]}</span>' if v else "" for v in vs] + [f"<b>{sum(vs)}</b>"] for e, vs in errs]
    tot = [sum(e[1][i] for e in errs) for i in range(6)]
    rows.append([f'<span class="dim">{x("合计", "Total")}</span>'] + [f'<span class="dim">{t}</span>' for t in tot] + [""])
    left = card(table([""] + src_ + [x("合计", "Total")], rows, "heatt") + f'<p class="vnote">{x("合计：低 1、中 2、高 3 累加，据此确定知识整理的先后顺序。", "Totals add low 1, medium 2, high 3, which sets the order for organising knowledge.")}</p>',
                x("四类错误在不同资料中的出现频度", "Four kinds of error across source types"), x("知远驭盛驻场项目的现场记录归纳（示意）", "Summarised from Zhiyuan Yusheng’s on-site notes (illustrative)"))
    fx = [(x("口径先定", "Define metrics first"), x("经营报表、主数据：指标卡由业务部门确认后发布", "Reports and master data: metric cards published after sign-off")),
          (x("建立术语表", "Build a glossary"), x("作业指导书、图纸：现场叫法、俗称、编码对照", "Instructions and drawings: map shop-floor names, nicknames and codes")),
          (x("管住版本", "Control versions"), x("制度、SOP：标明生效日期与负责人，过期自动下架", "Policies and SOPs: effective date and owner; expired versions retire")),
          (x("整节读取", "Read whole sections"), x("合同、长篇制度：按章节读全文，引用只指向原文", "Contracts and long policies: read by section; cite the original"))]
    ff = "".join(f'<li><i>{i}</i><div><b>{a}</b><span>{b}</span></div></li>' for i, (a, b) in enumerate(fx, 1))
    right = card(f'<ol class="vpts">{ff}</ol>', x("每一类错误，都有对应的整理方法", "Each error has a remedy"))
    return f'<div class="vg two r">{left}{right}</div>'


def v_iceberg(cur):
    rows = [(x("AI 应用", "AI applications"), x("对话 · 问答 · 执行 SOP", "Chat · Q&A · run SOPs"), [4, 2, 1], x("智能体入口与会话", "Entry points and sessions")),
            (x("业务语义", "Business semantics"), x("客户 · 订单 · 合同 · 审批", "Customers · orders · contracts · approvals"), [2, 4, 2], x("技能中的业务对象", "Business objects in skills")),
            (x("知识与口径", "Knowledge & definitions"), x("制度 · SOP · 指标 · 异常", "Policies · SOPs · metrics · exceptions"), [1, 4, 2], x("知识卡 · 指标卡", "Knowledge and metric cards")),
            (x("数据治理", "Data governance"), x("主数据 · 质量 · 责任人", "Master data · quality · owners"), [1, 2, 4], x("就绪度评估报告", "Readiness report")),
            (x("业务系统", "Business systems"), "ERP · MES · WMS · CRM", [1, 2, 4], x("系统连接技能", "Connection skills"))]
    rr = "".join(f'<div class="ib" style="--i:{i}"><div class="il"><b>{a}</b><span>{b}</span></div><div class="ic">{"".join(ball(v) for v in vs)}</div><em>{d}</em></div>' for i, (a, b, vs, d) in enumerate(rows))
    head = f'<div class="ib hd"><div class="il"></div><div class="ic"><span>{x("czon 产品", "Product")}</span><span>{x("驻场工程师", "On-site")}</span><span>{x("企业团队", "Your team")}</span></div><em>{x("交付物", "Deliverable")}</em></div>'
    leg = f'<p class="vnote">{ball(4)} {x("主要承担", "Leads")}　{ball(2)} {x("部分承担", "Shares")}　{ball(1)} {x("配合", "Supports")}。{x("越往下，越依赖企业自身的数据与管理基础。", "The lower the layer, the more it depends on your own data and management.")}</p>'
    return card(f'<div class="ice">{head}{rr}</div>{leg}', x("企业 AI 的五层", "Five layers of enterprise AI"), x("每一层由谁承担", "Who carries each layer"))


def v_ready(cur):
    d = [(x("数据", "Data"), 3.5, x("订单、库存在 ERP；工时在 Excel", "Orders and stock in ERP; hours in Excel"), x("接入清单", "Connection list"), x("先接 ERP、WMS", "ERP and WMS first")),
         (x("口径", "Definitions"), 2.0, x("毛利有三种算法", "Three ways to compute margin"), x("指标卡", "Metric cards"), x("财务确认后发布", "Published after finance signs off")),
         (x("权限", "Permissions"), 2.5, x("系统权限与岗位不一致", "System rights don’t match roles"), x("角色映射表", "Role map"), x("按岗位授权技能", "Grant skills by role")),
         (x("知识", "Knowledge"), 1.5, x("SOP 多版本并存", "Several SOP versions in use"), x("知识卡模板", "Knowledge-card template"), x("标版本与负责人", "Version and owner on each")),
         (x("价值", "Value"), 4.5, x("齐套排查每周耗时 10 小时以上", "Kitting checks take 10+ hours a week"), x("首个试点", "First pilot"), x("物料齐套", "Material kitting"))]
    bars = "".join(f'<div class="rb" style="--i:{i}"><span>{a}</span><i><em style="--w:{v / 5 * 100}%"></em><u></u></i><b>{v}</b></div>' for i, (a, v, *_ ) in enumerate(d))
    left = card(f'<div class="rbars">{bars}</div><p class="vnote"><u class="thr"></u>{x("试点门槛 3.0", "Pilot threshold 3.0")}</p>', x("就绪度评估（示例）", "Readiness assessment (sample)"), x("某离散制造企业，5 分制", "A discrete manufacturer, 5-point scale"))
    t = table([x("维度", "Dimension"), x("发现", "Finding"), x("交付", "Deliverable")], [[f"<b>{a}</b>", c, f"<b>{e}</b><br><span class='dim'>{f}</span>"] for a, v, c, e, f in d])
    right = card(t, x("评估看什么，交付什么", "What we assess and deliver"), x("示例企业的主要发现", "Main findings at the sample company"))
    return f'<div class="vg two">{left}{right}</div>'


def v_start(cur):
    ph = [(x("诊断", "Diagnose"), 1, 2, x("系统、数据、权限摸底", "Systems, data, permissions"), x("就绪度评估报告、场景清单", "Readiness report, scenario list"), x("业务负责人访谈、系统只读账号", "Owner interviews, read-only accounts")),
          (x("技能", "Skills"), 2, 5, x("规则与口径写成技能", "Rules and definitions as skills"), x("首批技能、指标卡、测试集", "First skills, metric cards, test sets"), x("业务骨干确认规则与口径", "Key users confirm rules")),
          (x("试点", "Pilot"), 5, 10, x("真实业务全程跑通", "Real work end to end"), x("运行记录、工时与差错对比", "Run logs, time and error comparison"), x("试点岗位日常使用与反馈", "Daily use and feedback")),
          (x("推广", "Roll-out"), 10, 12, x("按效果扩展岗位", "Extend by results"), x("推广计划、维护手册、培训", "Roll-out plan, runbook, training"), x("指定技能与口径负责人", "Name skill and metric owners"))]
    wk = "".join(f"<span>W{i}</span>" for i in range(1, 13))
    bars = "".join(f'<div class="gr" style="--i:{i}"><b>{a}</b><div class="gt"><i style="--s:{s};--e:{e}"><span>{c}</span></i></div></div>' for i, (a, s, e, c, *_ ) in enumerate(ph))
    g = f'<div class="gantt"><div class="gr hd"><b></b><div class="gt wk">{wk}</div></div>{bars}</div>'
    cc = "".join(f'<div><i>{x("第", "Weeks ")}{s}–{e}{x(" 周", "")}</i><b>{a}</b><span><em>{x("交付", "Delivers")}</em>{d}</span><span><em>{x("企业投入", "You provide")}</em>{f}</span></div>' for a, s, e, c, d, f in ph)
    return card(g + f'<div class="cols4 tight">{cc}</div>', x("典型落地节奏", "Typical timeline"), x("周，以评估结果为准", "Weeks; set by the assessment"))


# ---------------------------------------------------------------- 场景
def v_flow(cur):
    st = [("①", x("接单", "Order in"), x("电商平台", "Marketplace"), "PledgeBox", x("新订单 1,286 单 · 每天 08:00 拉取", "1,286 new orders · pulled 08:00 daily"), ""),
          ("②", x("校验", "Check"), x("czon 智能体", "czon agent"), x("编排与校验", "Orchestrate & check"), x("校验地址 · SKU，拆单 · 合并", "Check address and SKU, split and merge"), "me"),
          ("③", x("发货", "Ship"), x("店小秘", "Dianxiaomi"), x("订单 · 发货", "Orders · shipping"), x("推送发货单 · 1,263 单自动", "Push 1,263 shipments automatically"), ""),
          ("④", x("异常", "Exceptions"), x("钉钉", "DingTalk"), x("审批", "Approval"), x("异常单审批 · 23 单地址存疑", "23 address exceptions to approve"), "warn"),
          ("⑤", x("出库", "Dispatch"), x("金蝶云星空", "Kingdee Cloud"), x("出库 · 凭证", "Dispatch · vouchers"), x("销售出库单按发货自动生成", "Sales dispatch notes generated from shipments"), ""),
          ("⑥", x("记账", "Book"), x("czon 智能体", "czon agent"), x("凭证 · 日报回执", "Vouchers · daily receipt"), x("记账凭证待会计确认", "Vouchers await the accountant"), "me")]
    ss = "".join(f'<li class="{c}" style="--i:{i}"><span class="n">{n}</span><b>{a}</b><div class="sys"><strong>{s}</strong><em>{r}</em></div><p>{d}</p></li>' for i, (n, a, s, r, d, c) in enumerate(st))
    k = kpis([("1,286", x(" 单/天", "/day"), x("自动流转，无需人工录入", "flow through with no re-keying")), ("23", x(" 单", ""), x("地址存疑，转人工审批", "address issues sent for approval")),
              ("0", x(" 次", ""), x("未经人工确认写入的财务凭证", "vouchers written without approval"))])
    return card(f'<ol class="vflow">{ss}</ol>{k}', x("一张订单走完五个系统", "One order through five systems"), x("跨境电商示例数据", "Cross-border e-commerce, sample data"))


def scene_chat(cur, k):
    if k == "kitting":
        t = table([x("物料", "Material"), x("缺口", "Gap"), x("在途", "In transit"), x("影响工单", "Orders hit")],
                  [[x("铝材 6061", "Aluminium 6061"), "1.2 t", x("11/30 到 0.8 t", "0.8 t on 11/30"), "7"], [x("M6 螺丝", "M6 screws"), x("2 万颗", "20k"), x("无", "None"), "3"], [x("包装箱 B3", "Box B3"), x("600 个", "600"), x("无", "None"), "2"]], "sm")
        body = chat(cur, x("计划部 · 李主管", "Planning · Supervisor Li"), x("下周要开的工单，哪些缺料？", "Which of next week’s work orders are short?"),
                    [x("技能 · 齐套检查", "Skill · kitting"), "ERP BOM", x("WMS 库存", "WMS"), x("采购在途", "In transit")], x("48 张工单里 <b>12 张缺料</b>，卡在 3 个料上：", "<b>12 of 48</b> orders are short, blocked by 3 materials:"), t)
        body += f'<div class="vchat"><div class="msg u"><span class="who">{x("李主管", "Li")}</span>{x("没在途的两个，催一下采购。", "Chase purchasing on the two with nothing in transit.")}</div><div class="msg a">{avatar(cur)}<div>' + act(x("钉钉待办 · 采购专员 刘洋", "DingTalk task · buyer Liu Yang"), x("M6 螺丝 2 万颗、包装箱 B3 600 个，12/5 前到", "20k M6 screws, 600 B3 boxes, due Dec 5"), x("已派发", "Sent")) + act(x("请购单草稿 × 2", "Two draft requisitions"), x("采购确认后才写入 ERP", "Written to ERP after approval"), x("等确认", "Awaiting"), False) + "</div></div></div>"
        kk = ""
        return card(body + kk, x("下周工单缺料排查", "Next week’s shortage check"), x("每天 07:30 自动运行 · 示例数据", "Runs daily at 07:30 · sample data"), "chatcard")
    if k == "delivery":
        t = table([x("数据", "Data"), x("结论", "Finding"), x("依据", "Source")],
                  [[x("产能", "Capacity"), x("2 号线 12/9–12/14 有空档", "Line 2 free Dec 9–14"), x("MES 排产", "MES schedule")], [x("物料", "Material"), x("铝材 6061 缺 1.2 t，到货需 5 天", "Aluminium short 1.2 t, 5 days to arrive"), x("WMS · 近 3 次到货", "WMS · last 3 receipts")], [x("工艺", "Routing"), x("阳极氧化外协 2 天", "Anodising outsourced, 2 days"), x("ERP 工艺路线", "ERP routing")]], "sm")
        body = chat(cur, x("销售部 · 王经理", "Sales · Manager Wang"), x("客户追加 G7 壳体 3,000 件，12 月 20 日前能交吗？", "The customer adds 3,000 G7 housings. Can we ship by Dec 20?"),
                    [x("技能 · 交期答复", "Skill · delivery"), x("ERP 订单 · BOM", "ERP orders · BOM"), x("MES 排产", "MES"), x("WMS 库存", "WMS")], x("<b>能交，最早 12 月 18 日。</b>卡点是铝材 6061 还差 1.2 吨。", "<b>Yes, by Dec 18 at the earliest.</b> The blocker is 1.2 t of aluminium 6061."),
                    t + act(x("给客户的回复草稿", "Draft reply to the customer"), x("12 月 18 日交货，附卡点说明", "Ship Dec 18, blocker explained"), x("等销售确认", "Awaiting sales"), False) + act(x("钉钉待办 · 采购", "DingTalk task · purchasing"), x("补铝材 6061 1.2 t，12/12 前到", "1.2 t aluminium by Dec 12"), x("已派发", "Sent")))
        kk = ""
        return card(body + kk, x("G7 壳体交期答复", "G7 housing delivery promise"), x("销售部 · 示例数据", "Sales · sample data"), "chatcard")
    if k == "margin":
        vals = [("A2", 14.3), ("K5", 13.1), ("H3", 11.7), ("M2", 11.0), ("B7", 9.6), ("T4", 9.0), ("R1", 7.7), ("P9", 7.4), ("G7", 6.8)]
        cols = "".join(f'<div class="{"lo" if v < 7 else ""}" style="--h:{v / 16 * 100:.0f}%;--i:{i}"><b>{v}</b><i></i><span>{n}</span></div>' for i, (n, v) in enumerate(vals))
        ch = f'<div class="mcol"><span class="tgt">{x("目标线 15%", "Target 15%")}</span>{cols}</div><p class="vnote">{x("口径：毛利率 =（不含税收入 − 实际成本）÷ 不含税收入 · 财务部第 3 版", "Definition: margin = (revenue excl. tax − actual cost) ÷ revenue excl. tax · finance v3")}</p>'
        body = chat(cur, x("总经理", "General manager"), x("上个月哪些订单毛利低于 15%？原因是什么？", "Which orders fell below 15% margin last month, and why?"),
                    [x("技能 · 毛利复盘", "Skill · margin review"), x("ERP 结账数据", "ERP closing data"), x("MES 工时", "MES hours"), x("采购价格", "Purchase prices")],
                    x("共 <b>9 单</b>。主因：铝材单价涨 7%，返工工时偏高；<b>G7 壳体最低，6.8%</b>。", "<b>9 orders.</b> Mainly a 7% rise in aluminium and high rework hours; <b>G7 housing is lowest at 6.8%</b>."),
                    ch + act(x("10 月低毛利订单复盘.xlsx", "Oct-low-margin-review.xlsx"), x("9 单明细 · 成本拆解 · 经营会摘要", "9 orders · cost breakdown · meeting summary"), x("已生成", "Ready")))
        kk = ""
        return card(body + kk, x("10 月低毛利订单复盘", "October low-margin review"), x("总经办 · 示例数据", "GM office · sample data"), "chatcard")


PART_EN = {"支架板": "Bracket plate", "阶梯轴": "Stepped shaft", "三通接头": "Tee fitting", "角码": "Angle bracket", "法兰盘": "Flange", "弧形压板": "Arc clamp", "拱形盖板": "Arched cover", "散热孔板": "Vent plate", "滑块": "Slider"}


def v_cad(cur):
    a = DECK.index('<section id="cad"'); b = DECK.index("</section>", a)
    parts = re.findall(r'<b>([^<]{2,8})</b><em>([A-Z]{2}-\d{4})</em>', DECK[a:b])
    if len(parts) < 12:
        parts = re.findall(r'\|?([一-龥]{2,6})\|([A-Z]{2}-\d{4})', re.sub(r"<[^>]+>", "|", DECK[a:b]))
    seen, uniq = set(), []
    for n, c in parts:
        if c not in seen:
            seen.add(c); uniq.append((n, c))
    shape = {"支架板": "plate", "阶梯轴": "shaft", "三通接头": "tee", "角码": "angle", "法兰盘": "flange", "弧形压板": "arc", "拱形盖板": "arc", "滑块": "shaft"}
    feats = {"plate": [x("草图 · 底板轮廓", "Sketch · base outline"), x("拉伸 · 厚 8", "Extrude · 8 thick"), x("孔 · 4×Φ6.6", "Holes · 4×Φ6.6")],
             "shaft": [x("草图 · 轴截面", "Sketch · section"), x("旋转", "Revolve"), x("键槽 · 8×40", "Keyway · 8×40")],
             "tee": [x("草图 · 主管", "Sketch · main pipe"), x("旋转", "Revolve"), x("草图 · 支管", "Sketch · branch")],
             "angle": [x("草图 · L 形截面", "Sketch · L section"), x("拉伸 · 宽 60", "Extrude · 60 wide"), x("孔 · 4×Φ9", "Holes · 4×Φ9")],
             "flange": [x("草图 · 外圆 Φ210", "Sketch · Φ210"), x("旋转", "Revolve"), x("阵列 · 6×Φ20", "Pattern · 6×Φ20")],
             "arc": [x("草图 · 圆弧带", "Sketch · arc band"), x("拉伸 · 厚 10", "Extrude · 10 thick"), x("孔 · 2×Φ16", "Holes · 2×Φ16")]}
    svg = {"plate": '<rect x="10" y="22" width="60" height="30" rx="3"/><circle cx="20" cy="30" r="3"/><circle cx="60" cy="30" r="3"/><circle cx="20" cy="44" r="3"/><circle cx="60" cy="44" r="3"/><rect x="30" y="34" width="20" height="6" rx="3"/>',
           "shaft": '<rect x="6" y="32" width="18" height="12"/><rect x="24" y="27" width="30" height="22"/><rect x="54" y="31" width="20" height="14"/><rect x="32" y="35" width="14" height="5" rx="2"/>',
           "tee": '<rect x="8" y="30" width="64" height="16" rx="3"/><rect x="32" y="10" width="16" height="22" rx="3"/>',
           "angle": '<path d="M14 14h12v36h40v12H14z"/><circle cx="20" cy="24" r="2.5"/><circle cx="56" cy="56" r="2.5"/>',
           "flange": '<circle cx="40" cy="38" r="26"/><circle cx="40" cy="38" r="10"/>' + "".join(f'<circle cx="{40 + 18 * __import__("math").cos(k * 1.047):.1f}" cy="{38 + 18 * __import__("math").sin(k * 1.047):.1f}" r="3"/>' for k in range(6)),
           "arc": '<path d="M10 52 A34 34 0 0 1 70 52 L60 52 A24 24 0 0 0 20 52 Z"/><circle cx="18" cy="48" r="2.5"/><circle cx="62" cy="48" r="2.5"/>'}
    stt = [(x("已入 PLM", "In PLM"), "ok"), (x("建模中", "Modelling"), "run"), (x("校核：缺 1 处公差", "Check: 1 tolerance missing"), "wait")]
    cc = ""
    for i, (n, c) in enumerate(uniq[:15]):
        s = shape.get(n, "plate")
        t, cl = stt[[0, 1, 0, 2, 1, 0, 0, 1, 0, 0, 1, 0, 2, 0, 1][i % 15]]
        ff = "".join(f"<li>{f}</li>" for f in feats[s])
        cc += (f'<div class="pc {cl}" style="--i:{i}"><div class="ph"><b>{x(n, PART_EN.get(n, n))}</b><em>{c}</em></div><svg viewBox="0 0 80 76" aria-hidden="true">{svg[s]}</svg>'
               f'<ul>{ff}</ul><span class="st {cl}">{t}</span></div>')
    left = f'<div class="v cadw"><div class="cadg">{cc}</div><div class="wall-cap sm"><b><span class="cnt" data-to="63">63</span></b><span>{x("张历史图纸同时建模 · 批量处理示意", "legacy drawings modelled at once · illustration")}</span></div></div>'
    steps = [(x("读图", "Read"), x("识别视图、尺寸、公差、材料和技术要求；PDF、扫描件都可以", "Views, dimensions, tolerances, materials and notes; PDF or scans")),
             (x("建模", "Model"), x("生成工程师能继续修改的特征树，不只是一个外形", "An editable feature tree, not just a shape")),
             (x("校核", "Check"), x("与标准件库、工艺能力比对，标出缺尺寸、加工不了的地方", "Against standard parts and process capability; flags gaps")),
             (x("入系统", "Load"), x("物料、BOM 和工艺路线经工艺员确认，写入 PLM 与 ERP", "Materials, BOM and routing go to PLM and ERP after approval"))]
    ss = "".join(f'<li><i>{i}</i><div><b>{a}</b><span>{b}</span></div></li>' for i, (a, b) in enumerate(steps, 1))
    right = card(f'<ol class="vpts">{ss}</ol>',
                 x("图纸 AI 化处理", "Drawing AI pipeline"), x("示例数据", "sample data"), "dark")
    return f'<div class="vg two r cadwrap">{left}{right}</div>'


# ---------------------------------------------------------------- 开源
def v_economics(cur):
    d30 = "".join(f'<i style="--i:{k}"></i>' for k in range(30))
    d6 = "".join(f'<i class="on" style="--i:{k}"></i>' for k in range(6))
    left = card(f'<div class="acc"><div><div class="dd">{d30}</div><b>{x("30 个账号", "30 seats")}</b><span>{x("30 名客服逐个登录系统", "30 agents each log in")}</span></div><i class="arr">→</i><div><div class="dd on">{d6}</div><b class="v">{x("6 个账号", "6 seats")}</b><span>{x("智能体通过接口完成大部分工作 · +1 名监督人员", "The agent works through APIs · plus 1 supervisor")}</span></div></div>'
                + kpis([("2,340", x(" 亿美元", "00M USD"), x("到 2030 年受智能体冲击的企业应用软件支出，约占企业应用 SaaS 支出的 20%", "enterprise app spend at risk from agents by 2030, about 20% of SaaS spend"))]) +
                src(x("Gartner 新闻稿《Gartner Says $234 Billion in Enterprise Application Software Spend Is at Risk from Agentic AI》。", "Gartner, $234B in enterprise application spend at risk from agentic AI.")),
                x("当操作者变成智能体，所需账号数量随之改变", "When the operator is an agent, seat counts change"), x("示意：一个客服团队部署智能体前后需要的系统账号", "Illustration: one service team’s seats before and after"))
    dims = [(x("上线速度", "Speed to launch"), [4, 1, 3]), (x("通用办公能力", "General office work"), [4, 2, 3]), (x("深入生产系统", "Depth in production systems"), [1, 3, 4]),
            (x("数据留在企业", "Data stays in-house"), [1, 4, 4]), (x("长期成本可控", "Long-term cost control"), [2, 2, 4]), (x("所需内部团队", "Internal team needed"), [4, 1, 3])]
    t = table(["", x("通用 SaaS 智能体", "Generic SaaS agent"), x("企业完全自研", "Build in-house"), x("开源内核 + 驻场", "Open core + FDE")], [[f"<b>{a}</b>"] + [ball(v) for v in vs] for a, vs in dims], "mx hl3")
    right = card(t + f'<p class="vnote">{x("通用智能体适合开箱即用的办公场景，可以和 czon agent 并存；深入生产系统、数据要留在企业的那部分，适合开源内核加驻场交付。", "Generic agents suit out-of-the-box office work and can coexist with czon agent; deep production work with data kept in-house suits the open core plus on-site delivery.")}</p>',
                 x("三种路径，各有所长", "Three paths, each with strengths"), x("按企业关心的六个维度比较（越满越有优势）", "Six dimensions companies care about (fuller is better)"))
    return f'<div class="vg two">{left}{right}</div>'


def v_github(cur):
    rows = [(x("上下文与知识", "Context & knowledge"), [x("长期记忆", "Long-term memory")], [], [x("指标卡 · 语义口径", "Metric cards · semantics"), x("长文档整节读取", "Whole-section reading"), x("术语与同义词", "Terms & synonyms")]),
            (x("技能与工具", "Skills & tools"), [x("多智能体协作", "Multi-agent collaboration")], [], [x("技能卡 · 对话生成技能", "Skill cards · skills from chat"), x("MCP 工具协议 · 语音设备", "MCP tools · voice devices"), x("工具策略与人工确认", "Tool policy & approvals")]),
            (x("运行与治理", "Runtime & governance"), [], [x("技能调用的可观测性", "Skill-call observability")], [x("多会话并行 · 可中断", "Parallel, interruptible sessions"), x("角色权限 · 额度 · 审计", "Roles · quotas · audit")]),
            (x("模型与成本", "Models & cost"), [x("端侧小模型", "On-device small models")], [x("按任务路由大小模型", "Route models by task"), x("外壳自动优化", "Automatic harness tuning")], [x("模型网关 · 兼容 OpenAI 接口", "Model gateway · OpenAI-compatible")]),
            (x("评测", "Evaluation"), [x("自动评测与红队", "Auto eval & red-teaming")], [x("业务回归测试集", "Business regression sets")], [x("人工改写率指标", "Human rewrite rate")])]
    cell = lambda xs, c: f'<div class="gm {c}">' + "".join(f"<span>{t}</span>" for t in xs) + "</div>"
    body = "".join(f'<div class="gmr" style="--i:{i}"><b>{a}</b>{cell(r, "r")}{cell(v, "v")}{cell(o, "o")}</div>' for i, (a, r, v, o) in enumerate(rows))
    head = f'<div class="gmr hd"><b></b><span>{x("研究跟踪", "Researching")}</span><span>{x("驻场验证中", "Proving on site")}</span><span>{x("已在开源内核中", "In the open core")}</span></div>'
    return card(f'<div class="gmap">{head}{body}</div><p class="vnote">{x("从研究到现场，再回到代码：驻场项目里验证过的做法，会进入下一个版本。", "From research to the field and back to code: what works on site goes into the next release.")}</p>',
                x("智能体工程的探索地图", "Agent-engineering map"), x("按成熟度排列，2026 年 12 月", "By maturity, December 2026"))


VIS = {"product-ui": v_product, "value": v_value, "trend": v_trend, "action": v_action, "wall": v_wall, "fde": v_fde, "open": v_open,
       "os": v_os, "arch": v_arch, "connect": v_connect, "skills": v_skills, "harness": v_harness, "extend": v_extend, "entry": v_entry,
       "context": v_context, "metric": v_metric, "permission": v_permission, "boundary": v_boundary, "trust": v_trust,
       "fails": v_fails, "iceberg": v_iceberg, "ready": v_ready, "start": v_start, "flow": v_flow, "cad": v_cad,
       "kitting": lambda c: scene_chat(c, "kitting"), "delivery": lambda c: scene_chat(c, "delivery"), "margin": lambda c: scene_chat(c, "margin"),
       "economics": v_economics, "github": v_github}


def vis(cur, name):
    return VIS[name](cur)
