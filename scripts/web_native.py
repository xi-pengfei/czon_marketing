"""czon agent 页「AI Native 的工作方式」：用原生网页图示讲平台怎么守规矩（预览，确认后并入 czon agent 页）。
叙事来自 czon_agent2 的设计共识：说结果、AI 去办、人来拍板；技能是信息的唯一来源；AI 用你的身份办事。
由 build_web.py 调用：bind() 注入多语言函数。示例数据均标「示意」。"""

x = None


def bind(x_):
    global x
    x = x_


def fig(body, cap):
    return f'<figure class="vfig nfig">{body}<figcaption>{cap}</figcaption></figure>'


def head(h2, sub, eb=""):
    e = f'<span class="eyebrow">{eb}</span>' if eb else ""
    return f'<div class="khead">{e}<h2>{h2}</h2><p>{sub}</p></div>'


ICON = {
    "clock": '<path d="M12 7v5l3 2"/><circle cx="12" cy="12" r="8"/>',
    "key": '<circle cx="8" cy="12" r="3.5"/><path d="M11.5 12H20M17 12v3M20 12v2"/>',
    "box": '<path d="M4 8l8-4 8 4v8l-8 4-8-4z"/><path d="M4 8l8 4 8-4M12 12v8"/>',
    "card": '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 10h8M8 14h5"/>',
    "hand": '<path d="M8 12V6.5a1.5 1.5 0 013 0V11M11 10V5.5a1.5 1.5 0 013 0V11M14 10.5V7a1.5 1.5 0 013 0v6c0 4-2.5 6.5-6 6.5-2.5 0-4-1.2-5.2-3L4 13.5a1.5 1.5 0 012.4-1.8L8 13.5"/>',
    "log": '<path d="M6 4h9l3 3v13H6z"/><path d="M9 11h6M9 15h6"/>',
    "user": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c1-4 4-5.5 7-5.5s6 1.5 7 5.5"/>',
    "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
    "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
}


def ic(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg>'


# ---------------------------------------------------------------- 0. 手搓时代：AI 写业务，底座要现成
def vibe():
    apps = [x("采购比价工具", "Price comparison tool"), x("应收报表助手", "Receivables report helper"), x("请假审批小程序", "Leave approval mini-app")]
    hand = [  # 每个手搓工具底下各自写的一套，问题各不相同
        [(x("登录", "Login"), x("自己写", "Hand-rolled"), ""), (x("权限", "Permissions"), x("写死在代码里", "Hard-coded"), "warn"), (x("密钥", "Keys"), x("明文放在代码里", "Plain text in code"), "bad"), (x("审计", "Audit"), x("没有", "None"), "none")],
        [(x("登录", "Login"), x("共用一个账号", "One shared account"), "bad"), (x("权限", "Permissions"), x("看得到全公司", "Sees everything"), "bad"), (x("密钥", "Keys"), x("写在配置文件里", "In a config file"), "warn"), (x("审计", "Audit"), x("没有", "None"), "none")],
        [(x("登录", "Login"), x("自己写", "Hand-rolled"), ""), (x("审批", "Approval"), x("自己写了一套", "Its own logic"), "warn"), (x("通知", "Notify"), x("群机器人", "Chat bot"), ""), (x("人离职", "Leavers"), x("脚本照样跑", "Script keeps running"), "bad")]]
    def col(a, rows):
        rr = "".join(f'<li class="h-{c}"><b>{k}</b><span>{v}</span></li>' for k, v, c in rows)
        return f'<div class="vb-col"><div class="vb-app">{a}</div><ul>{rr}</ul></div>'
    left = "".join(col(a, h) for a, h in zip(apps, hand))
    right = "".join(f'<div class="vb-app ai">{a}</div>' for a in apps)
    base = [x("登录与组织", "Login & org"), x("权限", "Permissions"), x("凭据保管", "Credential vault"), x("连接器", "Connectors"), x("审批", "Approvals"), x("定时", "Scheduling"),
            x("通知", "Notifications"), x("知识库", "Knowledge base"), x("隔离运行", "Isolated runs"), x("审计", "Audit"), x("离线安装与升级", "Offline install & upgrade")]
    bb = "".join(f"<span>{b}</span>" for b in base)
    return f'''<div class="nvibe">
  <div class="vb-side vb-hand"><div class="vb-h"><b>{x("各自手搓", "Everyone hand-rolls")}</b><span>{x("每个工具底下各写一套", "Each tool builds its own foundation")}</span></div>
    <div class="vb-cols">{left}</div>
    <p class="vb-note">{x("工具越多，漏洞越多，没人说得清谁能看到什么。", "More tools, more holes, and nobody can say who sees what.")}</p></div>
  <div class="vb-vs">VS</div>
  <div class="vb-side vb-czon"><div class="vb-h"><b>{x("在 czon 上写", "Built on czon")}</b><span>{x("底座只有一套，已经做好、测好", "One foundation, already built and tested")}</span></div>
    <div class="vb-layer"><em>{x("AI 写", "AI writes")}</em><div class="vb-apps">{right}</div><i>{x("审查只看这一层", "Review covers only this layer")}</i></div>
    <div class="vb-base"><em>{x("czon 平台", "czon platform")}</em><div>{bb}</div><i>{x("持续维护和升级，AI 不重写", "Maintained and upgraded; AI never rewrites it")}</i></div></div>
</div>'''


# ---------------------------------------------------------------- 0b. AI 写之前先读规矩，交上来先过检查
def forge():
    who = [("user", x("业务骨干", "Key users"), x("说一句话，平台的创造智能体来写", "Say it in a sentence; the platform’s builder agent writes it")),
           ("spark", x("驻场工程师", "On-site engineers"), x("和业务一起写技能卡", "Write skill cards with the business")),
           ("box", x("外部编码智能体", "External coding agents"), x("Claude Code、Codex 等按规范写，命令行提交", "Claude Code, Codex and others follow the spec and submit by CLI"))]
    ww = "".join(f'<div>{ic(i)}<b>{a}</b><span>{b}</span></div>' for i, a, b in who)
    rules = [x("登录和身份：调平台的，不自己写", "Identity: call the platform’s"), x("读金蝶：走连接器，用使用者的权限", "Reading Kingdee: via connectors, with the user’s rights"),
             x("发通知、发起审批：调平台接口", "Notify, request approval: platform APIs"), x("密钥：一个都不许放进包里", "Keys: none allowed in the package")]
    rr = "".join(f"<li>{t}</li>" for t in rules)
    steps = [(x("自动检查", "Auto checks"), x("格式、危险内容、包里有没有密钥；用示例问题测它能不能被正确选中", "Format, dangerous content, leaked keys; sample questions test it gets picked correctly")),
             (x("自己先试", "Try it yourself"), x("通过检查后只对提交人生效", "After checks, only the submitter can use it")),
             (x("审核", "Review"), x("一屏看清要用哪些连接器、读写哪些数据、发布给谁", "One screen: which connectors, what data, who gets it")),
             (x("发布", "Publish"), x("按部门或个人定谁能用", "Choose departments or people")),
             (x("改版与回退", "Versions"), x("新版本重走检查，旧版保留，一键回退或下架", "New versions re-run checks; old ones kept for rollback"))]
    ss = "".join(f'<li style="--i:{i}"><i>{i + 1}</i><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(steps))
    return f'''<div class="nforge">
  <div class="nfg-who"><em>{x("谁来写", "Who writes")}</em>{ww}</div>
  <div class="nfg-book"><em>{x("写之前先读", "Read first")}</em><b>{x("平台开发技能", "Platform dev skills")}</b><p>{x("每个平台能力都附一份给 AI 看的用法说明，换人、换模型写出来都是同一种结构。", "Each platform capability ships usage notes for AI, so any person or model produces the same structure.")}</p><ul>{rr}</ul></div>
  <ol class="nfg-steps">{ss}</ol>
</div>'''


# ---------------------------------------------------------------- 0c. 开放标准
def standards():
    L = [("spark", x("模型", "Models"), x("OpenAI 兼容接口", "OpenAI-compatible API"), x("私有部署模型、国产大模型、云端模型，按任务选用", "Private, domestic or cloud models, chosen per task"), ""),
         ("card", x("技能", "Skills"), x("Agent Skills 开放格式", "Agent Skills open format"), x("一个文件夹一个 SKILL.md，Claude Code、Codex 写的技能直接能用", "One folder, one SKILL.md; skills written with Claude Code or Codex just work"), ""),
         ("key", x("连接", "Connections"), x("MCP 协议", "MCP"), x("另有 HTTP 接口和数据库连接器，金蝶等业务系统有现成模板", "Plus HTTP and database connectors, with templates for Kingdee and others"), x("开发中", "In development"))]
    R = [("user", x("登录", "Identity"), x("企业统一身份", "Enterprise identity"), x("钉钉、本地账号已支持；OIDC、LDAP 等按需接入", "DingTalk and local accounts today; OIDC, LDAP and more as needed"), ""),
         ("box", x("部署", "Deployment"), x("私有化部署", "Private deployment"), x("单机部署、离线安装包、备份与恢复，纯内网可用", "Single-server install, offline packages, backup and restore, fully offline"), ""),
         ("lock", x("信创", "Domestic stack"), x("国产数据库", "Domestic databases"), x("连接器支持达梦、人大金仓等", "Connectors for Dameng, Kingbase and others"), x("开发中", "In development"))]
    def side(items, cls):
        return f'<div class="nst-side {cls}">' + "".join(f'<div>{ic(i)}<em>{k}</em><b>{t}</b><span>{d}</span>{f"<small>{st}</small>" if st else ""}</div>' for i, k, t, d, st in items) + '</div>'
    return f'''<div class="nstd">{side(L, "l")}
  <div class="nst-core"><span class="nlogo"></span><b>czon agent</b><span>{x("协议开放，运行器可以替换", "Open protocols, replaceable runner")}</span></div>
  {side(R, "r")}</div>'''


# ---------------------------------------------------------------- 1. 一件事怎么走完
def flow():
    steps = [("clock", "skill", x("技能", "Skill"), x("按时醒来", "Wakes on schedule"), x("每天 08:00 查一遍金蝶里待你审批的付款单", "Checks Kingdee for payments awaiting you at 08:00")),
             ("key", "ai", "AI", x("用你的身份去读", "Reads as you"), x("带着你的凭据，你看得到的，它才看得到", "With your credentials; it sees only what you can")),
             ("box", "ai", "AI", x("在隔离容器里算", "Works in isolation"), x("一个任务一个容器，默认不通外网", "One container per task, no internet by default")),
             ("card", "ai", "AI", x("把事放到你面前", "Brings it to you"), x("写清要你定什么、它怎么看、依据在哪", "What to decide, its view, and the evidence")),
             ("hand", "me", x("你", "You"), x("拍板", "Decide"), x("同意、退回或改一改，决定权在人", "Approve, return or adjust: people decide")),
             ("log", "sys", x("系统", "System"), x("写回并留痕", "Writes back, logs it"), x("确认后才写回金蝶，每一步可回放", "Writes to Kingdee only after you confirm; every step replayable"))]
    li = "".join(f'<li class="n-{k}" style="--i:{i}"><i>{ic(icon)}</i><em>{who}</em><b>{t}</b><span>{d}</span></li>' for i, (icon, k, who, t, d) in enumerate(steps))
    return f'<div class="nflow"><div class="nf-line"><s></s></div><ol>{li}</ol></div>'


# ---------------------------------------------------------------- 2. 工作台：事情找上门
def desk():
    nav = "".join(f'<li class="{c}">{t}{f"<sup>{n}</sup>" if n else ""}</li>' for t, n, c in
                  [(x("首页", "Home"), "", "on"), (x("判断", "Decide"), "3", ""), (x("交办", "Delegated"), "", ""), (x("技能", "Skills"), "", ""), (x("应用", "Apps"), "", ""), (x("成果", "Results"), "", "")])
    now = [(x("本周到期应付 38.6 万，其中 2 笔供应商已来电催款。", "¥386k payable this week; 2 suppliers have already called."), x("应付到期", "Payables due"), True),
           (x("华东区回款完成 52%，离月底还有 23 天。", "East region collections at 52%, 23 days to month-end."), x("回款进度", "Collections"), False),
           (x("下周 14 张工单里有 3 张缺料，采购已在跟。", "3 of next week’s 14 orders short of material; purchasing is on it."), x("物料齐套", "Material check"), False)]
    nw = "".join(f'<p class="{"new" if n else ""}">{t}<span class="nsrc">{s}</span></p>' for t, s, n in now)
    track = [(x("客户 A 追加 3,000 件交期评估", "Delivery check for +3,000 units"), x("AI 在执行", "AI working"), "run"),
             (x("供应商 B 对账差异", "Supplier B reconciliation gap"), x("在等别人 · 采购", "Waiting on purchasing"), "wait"),
             (x("十月毛利复盘报告", "October margin review"), x("已完成，等你验收", "Done, awaiting your check"), "done")]
    tr = "".join(f'<li class="t-{c}"><b>{a}</b><span>{s}</span></li>' for a, s, c in track)
    return f'''<div class="ndesk">
  <aside><span class="nlogo"></span><ul>{nav}</ul></aside>
  <div class="nd-main">
    <section class="nd-now"><h4>{x("此刻", "Right now")}<small>{x("离月底还有 23 天，回款才过半，催款函可以先热热身了。", "23 days to month-end and collections are only half in: time to warm up the reminder letters.")}</small><time>{x("08:15 应付到期 刚更新", "08:15 Payables due updated")}</time></h4>{nw}
      <p class="nd-sum">{x("下面有 <b>3</b> 件事需要你判断，与你有关的 <b>5</b> 个流程在进行，其中 <b>1</b> 个卡住了。", "<b>3</b> things need your decision; <b>5</b> processes involve you, <b>1</b> is stuck.")}</p></section>
    <section class="nd-cols">
      <div class="nd-judge"><h5>{x("需要你判断", "Needs your decision")}<sup>3</sup></h5>{judge(True)}</div>
      <div class="nd-track"><h5>{x("交办中", "Delegated")}</h5><ul>{tr}</ul></div>
    </section>
  </div>
</div>'''


def judge(mini=False):
    ev = [(x("合同约定 11 月 30 日前付款，逾期按日计息 0.05%", "Contract: pay by 30 Nov; 0.05% daily late interest"), x("采购合同 HT-0921 第 6 条", "Contract HT-0921 §6"), False),
          (x("入库 3 批全部质检合格", "All 3 receipts passed inspection"), x("金蝶 · 入库单", "Kingdee · receipts"), False),
          (x("本账户本周余额够付，付后余额 126 万", "Balance covers it; ¥1.26M left after paying"), x("金蝶 · 资金日报", "Kingdee · cash report"), False),
          (x("过去一年对这家平均晚付 9 天", "We paid this supplier 9 days late on average last year"), x("金蝶 · 付款记录", "Kingdee · payment history"), True)]
    if mini:
        ev = ev[:2]
    e = "".join(f'<li class="{"risk" if r else ""}">{t}<span>{s}</span></li>' for t, s, r in ev)
    return f'''<div class="njudge{" mini" if mini else ""}">
  <div class="nj-top"><span class="nj-tag">{x("金蝶待我审批", "Kingdee approvals")}</span><span>FK-1203</span></div>
  <div class="nj-row"><em>{x("要你定什么", "Decide")}</em><b>{x("付款单 FK-1203：付华信精密 18.4 万，是否按时付？", "Payment FK-1203: pay Huaxin ¥184k on time?")}</b></div>
  <div class="nj-row"><em>{x("AI 看法", "AI view")}</em><p>{x("建议按时付。逾期有利息，余额够，货已验收。", "Pay on time: late interest applies, cash is sufficient, goods accepted.")}</p></div>
  <div class="nj-row"><em>{x("依据", "Evidence")}</em><ul>{e}</ul></div>
  <div class="nj-act"><button type="button" class="on">{x("同意付款", "Approve")}</button><button type="button">{x("退回", "Return")}</button><button type="button">{x("问一句", "Ask")}</button></div>
</div>'''


# ---------------------------------------------------------------- 3. 用谁的身份，就只看得到谁的数据
def scope():
    rows = [("A", 1), ("B", 1), ("C", 2), ("D", 2), ("E", 1), ("F", 2), ("G", 2), ("H", 2)]
    cells = "".join(f'<i class="d{g}"></i>' for _, g in rows for _ in range(3))
    return f'''<div class="nscope">
  <div class="ns-who">
    <div class="p1">{ic("user")}<b>{x("采购 · 张工", "Buyer · Zhang")}</b><span>{x("华东采购部", "East purchasing")}</span></div>
    <div class="p2">{ic("user")}<b>{x("财务 · 李经理", "Finance · Li")}</b><span>{x("财务部，全公司应付", "Finance, all payables")}</span></div>
  </div>
  <div class="ns-mid"><svg viewBox="0 0 120 200" preserveAspectRatio="none" aria-hidden="true"><path class="l1" d="M0 50 C60 50 60 100 120 100"/><path class="l2" d="M0 150 C60 150 60 100 120 100"/></svg></div>
  <div class="ns-skill">{ic("spark")}<b>{x("同一个技能", "One skill")}</b><span>{x("应付查询", "Payables lookup")}</span></div>
  <div class="ns-mid"><svg viewBox="0 0 120 200" preserveAspectRatio="none" aria-hidden="true"><path class="l1" d="M0 100 C60 100 60 50 120 50"/><path class="l2" d="M0 100 C60 100 60 150 120 150"/></svg></div>
  <div class="ns-sys">
    <div class="ns-erp"><b>{x("金蝶 · 应付单", "Kingdee · payables")}</b><div class="grid">{cells}</div></div>
    <div class="ns-res"><span class="r1">{x("张工看到 <b>12</b> 张：本部门的", "Zhang sees <b>12</b>: his department’s")}</span><span class="r2">{x("李经理看到 <b>86</b> 张：全公司的", "Li sees <b>86</b>: company-wide")}</span></div>
  </div>
</div>'''


# ---------------------------------------------------------------- 4. 边界：一间间隔离的屋子
def fence():
    tasks = "".join(f'<div class="nbox t{i}"><b>{a}</b><span>{b}</span><em></em></div>' for i, (a, b) in enumerate(
        [(x("物料齐套", "Material check"), x("张工的任务", "Zhang’s task")), (x("毛利复盘", "Margin review"), x("李经理的任务", "Li’s task")), (x("应付审批", "Payables"), x("定时任务", "Scheduled task"))]))
    return f'''<div class="nfence">
  <div class="nf-lan"><span class="lbl">{x("企业内网", "Company network")}</span>
    <div class="nf-plat"><span class="lbl">{x("czon 平台", "czon platform")}</span>
      <div class="nf-tasks">{tasks}</div>
      <div class="nf-core">
        <div>{ic("lock")}<b>{x("凭据保管", "Credential vault")}</b><span>{x("加密保存，只按引用使用，不进容器", "Encrypted, used by reference, never enters containers")}</span></div>
        <div>{ic("log")}<b>{x("审计记录", "Audit log")}</b><span>{x("谁、何时、用什么权限、调了什么", "Who, when, with what permission, did what")}</span></div>
        <div>{ic("hand")}<b>{x("写操作确认", "Write confirmation")}</b><span>{x("写回业务系统之前先问人", "Ask a person before writing to business systems")}</span></div>
      </div>
    </div>
    <div class="nf-out">
      <div class="ok">{x("金蝶 · 钉钉 · 数据库", "Kingdee · DingTalk · databases")}<small>{x("经连接器，按你的权限", "Via connectors, with your permissions")}</small></div>
      <div class="ok">{x("私有部署的大模型", "Privately deployed model")}<small>{x("模型也可以在内网", "Models can stay inside too")}</small></div>
    </div>
  </div>
  <div class="nf-net"><s>{x("互联网", "Internet")}</s><small>{x("容器默认不通", "Containers blocked by default")}</small></div>
</div>'''


# ---------------------------------------------------------------- 5. 回放
def replay():
    ev = [("08:00:02", x("技能", "Skill"), x("「金蝶待我审批」按时运行", "“Kingdee approvals” ran on schedule"), "", "sk"),
          ("08:00:05", "AI", x("以 李经理 的身份读取付款单 FK-1203", "Read FK-1203 as Li"), x("只读", "Read"), "ai"),
          ("08:00:09", "AI", x("对照合同、入库单、资金日报，生成判断卡", "Checked contract, receipts, cash; raised a decision card"), "", "ai"),
          ("09:12:40", x("李经理", "Li"), x("选择「同意付款」", "Chose “Approve”"), x("人确认", "Confirmed"), "me"),
          ("09:12:41", x("系统", "System"), x("在金蝶提交付款单审批", "Submitted approval in Kingdee"), x("写入", "Write"), "sys"),
          ("09:12:43", x("金蝶", "Kingdee"), x("返回成功，单据状态：已审核", "Success; status: approved"), "", "ok")]
    li = "".join(f'<li class="r-{c}" style="--i:{i}"><time>{t}</time><em>{w}</em><b>{d}</b>{f"<span>{g}</span>" if g else ""}</li>' for i, (t, w, d, g, c) in enumerate(ev))
    return f'<div class="nreplay"><div class="nr-head"><b>FK-1203</b><span>{x("一件事的完整记录", "Full record of one item")}</span></div><ol>{li}</ol></div>'


# ---------------------------------------------------------------- 6. 驻场团队只写技能
def stack():
    sk = [x("物料齐套", "Material check"), x("毛利复盘", "Margin review"), x("应付审批", "Payables approval"), x("商机雷达", "Opportunity radar"), x("交期评估", "Delivery check"), x("图纸 AI 化", "Drawing to model")]
    sks = "".join(f'<span>{s}</span>' for s in sk)
    rules = [("user", x("代表谁", "On whose behalf"), x("用人的身份，权限不比人大", "Acts as a person, never with more rights")),
             ("box", x("在哪里算", "Where it runs"), x("一任务一容器，默认不通外网", "One container per task, offline by default")),
             ("hand", x("谁来拍板", "Who decides"), x("写回之前，先问人", "Asks before it writes back")),
             ("log", x("留下什么", "What remains"), x("每一步都能回放", "Every step can be replayed")),
             ("card", x("话从哪来", "Where claims come from"), x("每句话都标出处", "Every statement is sourced")),
             ("clock", x("人走了怎么办", "When someone leaves"), x("账号停用，任务立即停", "Account disabled, tasks stop at once"))]
    rs = "".join(f'<div>{ic(i)}<b>{a}</b><span>{b}</span></div>' for i, a, b in rules)
    return f'''<div class="nstack">
  <div class="ns-top"><em>{x("驻场工程师和业务骨干写", "Written by on-site engineers and key users")}</em><h4>{x("技能：企业自己的经验", "Skills: the company’s own know-how")}</h4><div class="sk">{sks}<span class="more">{x("按企业需要增加", "Add as needed")}</span></div></div>
  <div class="ns-arrow"><span>{x("技能只调用平台，不自己写登录、权限和凭据", "Skills call the platform; they never re-implement login, permissions or credentials")}</span></div>
  <div class="ns-base"><em>{x("czon 平台守", "Kept by the czon platform")}</em><h4>{x("规矩：AI 在企业里办事的六条底线", "Rules: six baselines for AI at work")}</h4><div class="rules">{rs}</div></div>
</div>'''


def page(cur, phead, close_band):
    return phead(cur, x("czon agent：说出结果，AI 去办，你来拍板", "czon agent: state the result, AI does the work, you decide"),
                 x("员工不用再一个个打开系统找事做。技能按时把要你定的事、与你有关的进展带到面前，AI 用你的身份去查、去算、去起草，写回业务系统之前先问你，每一步都留下记录。",
                   "Staff no longer open system after system looking for work. Skills bring decisions and progress to you on schedule; AI looks up, calculates and drafts as you, asks before writing back, and records every step.")) + f'''
<section class="sec"><div class="wrap">{head(x("人人都能用 AI 写代码了，底座还得有人负责", "Anyone can write code with AI now; someone still has to own the foundation"), x("AI 写得出一个报表工具、一张填报单，写不稳登录、权限、审批和密钥保管，这些一出错就是安全事故。czon 把它们做好、测好、持续升级，AI 只写业务这一层，测试和审查也集中在这一层。", "AI can write a report tool or a form; it can’t reliably write login, permissions, approvals or key storage, where one slip is a security incident. czon builds, tests and keeps upgrading them, so AI writes only the business layer, and testing and review focus there."), x("Vibe Coding 时代的企业级底座", "Enterprise foundation for the vibe-coding era"))}
{fig(vibe(), x("示意。", "Illustrative."))}
</div></section>
<section class="sec"><div class="wrap">{head(x("AI 写之前先读规矩，交上来先过检查", "AI reads the rules before it writes; every submission is checked"), x("业务骨干说一句话、驻场工程师动手、外部编码智能体提交，写出的技能和小应用都走同一条路。", "Whether a key user describes it, an on-site engineer builds it or an external coding agent submits it, every skill and mini-app takes the same path."), x("技能与应用的上架审核", "Skill and app publishing review"))}
{fig(forge(), x("示意。创造与发布流程在 czon agent 2.0 中开发。", "Illustrative. The build-and-publish flow is in development in czon agent 2.0."))}
</div></section>
<section class="sec"><div class="wrap">{head(x("跟着行业通行的标准走，不被锁定", "Built on industry standards, no lock-in"), x("模型、技能、连接、登录都用通行的接口和格式，换模型、接新系统都不用推倒重来。", "Models, skills, connections and identity all use common interfaces and formats. Switch models, add systems or write skills with other tools without starting over."), x("开放标准", "Open standards"))}
{fig(standards(), x("标「开发中」的在 czon agent 2.0 中开发。", "Items marked “In development” are being built in czon agent 2.0."))}
</div></section>
<section class="sec"><div class="wrap">{head(x("一件事，在 czon 里这样走完", "How one item runs through czon"), x("以金蝶付款审批为例：AI 做查、算、写的活，决定留给人。", "A Kingdee payment approval: AI does the looking up, calculating and drafting; people make the call."), x("智能体工作流", "Agentic workflow"))}
{fig(flow(), x("示意。色带标出 AI 在工作的环节，深色是人拍板的环节。", "Illustrative. The colour band marks AI at work; dark marks the human decision."))}
</div></section>
<section class="sec"><div class="wrap">{head(x("事情找上门，打开就知道今天该定什么", "Work comes to you: open it and see what to decide today"), x("首页上的每一条，都来自某个技能的输出，并标明来自哪个技能。", "Every line on the home screen comes from a skill and says which one."), x("AI 原生工作台", "AI-native workspace"))}
{fig(desk(), x("czon agent 2.0 工作台，示意数据。", "czon agent 2.0 workspace, illustrative data."))}
</div></section>
<section class="sec"><div class="wrap split nsplit">
  <div><span class="eyebrow">{x("人在回路 · 判断卡", "Human-in-the-loop · decision card")}</span><h2>{x("AI 把话说清楚，人只做决定", "AI lays it out; people only decide")}</h2>
    <p class="sub">{x("每张卡片四栏：要你定什么、AI 看法、依据、选项。依据逐条标出处，有风险的单独标出；AI 拿不准时直接写「无法判断」和原因。", "Every card has four parts: what to decide, the AI’s view, evidence and options. Each piece of evidence is sourced and risks are flagged; when unsure, the AI says “can’t tell” and why.")}</p>
    <p class="sub">{x("审批、写入确认、数据冲突、AI 问你、审阅草稿，都用这一张卡。", "Approvals, write confirmations, data conflicts, AI questions and draft reviews all use this one card.")}</p></div>
  {fig(judge(), x("示意数据。", "Illustrative data."))}
</div></section>
<section class="sec"><div class="wrap">{head(x("AI 用你的身份办事，权限不会比你大", "AI works as you, never with more rights than you"), x("同一个技能，谁在用，就带着谁的凭据去读。系统里你看得到什么，AI 就只看得到什么。", "The same skill reads with the credentials of whoever is using it. AI sees exactly what you can see in the system."), x("最小权限", "Least privilege"))}
{fig(scope(), x("示意。人员离职、账号停用时，他名下运行中的任务立即停止。", "Illustrative. When someone leaves and the account is disabled, their running tasks stop at once."))}
</div></section>
<section class="sec"><div class="wrap">{head(x("每个任务一间隔离的屋子", "Every task gets its own sealed room"), x("AI 写的代码在容器里跑，容器默认不通外网、读不到密钥、看不到别人的任务。", "Code the AI writes runs in a container with no internet by default, no access to keys and no view of other tasks."), x("沙箱隔离", "Sandboxed execution"))}
{fig(fence(), x("示意。模型可以私有部署，数据不出内网。", "Illustrative. Models can be deployed privately so data stays inside."))}
</div></section>
<section class="sec"><div class="wrap split nsplit">
  <div><span class="eyebrow">{x("全链路审计", "End-to-end audit")}</span><h2>{x("AI 做过的每一步，都能一秒一秒回放", "Every step the AI took can be replayed second by second")}</h2>
    <p class="sub">{x("谁在什么时候、用谁的权限、读了什么、写了什么、人怎么定的，全部记下。出了问题，顺着记录就能查到哪一步。", "Who, when, with whose permission, what was read and written, how people decided: all recorded. When something goes wrong, the record shows which step.")}</p></div>
  {fig(replay(), x("示意数据。", "Illustrative data."))}
</div></section>
{close_band(cur)}'''
