#!/usr/bin/env python3
"""生成演示 v2 中带图表、配图的页面（写入 deck-v2/slides/）。图表函数见 v2charts.py。"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v2charts import *  # noqa

OUT = pathlib.Path(__file__).resolve().parent.parent / "deck-v2" / "slides"


def page(sid, body, cls=""):
    c = ' class="%s"' % cls if cls else ""
    if "grad" not in cls:  # 内容页：图表中的小字整体放大约 15%
        body = re.sub(r'font-size="(\d+(?:\.\d+)?)"', lambda m: f'font-size="{float(m.group(1)) * 1.15:.1f}"' if float(m.group(1)) <= 17 else m.group(0), body)
    (OUT / f"{sid}.html").write_text(f'<section id="{sid}"{c} data-transition="fade">\n{body}\n</section>\n', encoding="utf-8")


def head(title, ans):
    return f'<h2 class="epi">{title}</h2>\n<p class="ans">{ans}</p>\n'


# ================= 封面 · 开篇 · 章节 =================
page("cover", f'''<img class="cover-mark" src="assets/mark-anim.svg" alt="czon 标志">
<div class="spacer"></div>
<div class="cover-text">
<p class="cover-kicker">AI Native · Data to Done</p>
<h1 class="mark-word">czon agent</h1>
<p class="cover-sub">企业级智能体</p>
<p class="cover-line">让数据开口，也让它去做事。</p>
</div>
<div class="cover-hero hero2">
<div class="hsys"><span>主流 ERP</span><span>MES</span><span>WMS</span><span>CRM</span><span>OA · 审批</span></div>
<div class="hwin">
<div class="htb"><i></i><i></i><i></i><b>czon agent</b><em>华东工厂 · 计划部</em></div>
<div class="hq">下周要开的 48 张工单，哪些缺料？没在途的直接催采购。</div>
<div class="ha"><div class="hcalls"><span>技能 · 齐套检查</span><span>ERP 工单 BOM</span><span>WMS 库存</span><span>采购在途</span></div>
<p><b>12 张工单缺料</b>，卡在 3 个物料上；其中 2 个没有在途。</p>
<div class="hbars"><div><span>铝材 6061</span><i style="--v:68%"></i><em>缺 1.2 t</em></div><div><span>M6 螺丝</span><i style="--v:52%"></i><em>缺 2 万颗</em></div><div><span>包装箱 B3</span><i style="--v:34%"></i><em>缺 600 个</em></div></div></div>
<div class="hacts"><div><b>✓ 催货待办</b><span>已派发给采购专员</span></div><div class="w"><b>请购单 × 2</b><span>等待确认后写入 ERP</span></div></div>
</div></div>
<div class="spacer"></div>
<p class="cover-meta"><b>知远驭盛</b><span>czon.cn</span></p>
<aside>封面。右侧：企业各系统的数据汇入智能体，再变成回答、单据和待办。</aside>''', "grad nochrome")

page("opening", f'''<div class="open2">
<p class="pre">企业的一切，最终都会沉淀为数据。<br>数据从不说谎，它只是一直沉默。</p>
<p class="main">让数据<em>开口</em>，<br>也让它去<em>做事</em>。</p>
</div>
<div class="open-art">{data_speak()}</div>
<aside>两句铺垫，一句主张。右图：成千上万条记录里，被点亮的几条汇聚起来，给出结论并安排动作。</aside>''', "grad")

CH = {"chap1": ("01", "时代之变", "每一次生产力革命，<br>最后都要兑现为经营的结果。", "AI 已经无处不在，企业的经营真的变好了吗？"),
      "chap2": ("02", "症结所在", "模型读过整个互联网，<br>却没读过你的一张单据。", "换一个更强的模型，问题就解决了吗？"),
      "chap3": ("03", "解决之道", "克制，<br>是企业级智能的最高形式。", "一个智能体，凭什么进入企业的生产系统？"),
      "chap4": ("04", "落地场景", "答案，<br>本来就在你的数据里。", "第一个场景，应该从哪里开始？"),
      "chap5": ("05", "携手合作", "代码越来越容易写，<br>业务越来越难落地。", "当代码唾手可得，企业的投入该放在哪里？")}
for i, (k, (n, name, line, q)) in enumerate(CH.items(), 1):
    page(k, f'<div class="ch"><b>{n}</b><span>{name}</span></div>\n<p class="big">{line}</p>\n<p class="qline">{q}</p>\n<div class="chap-art">{chap_art(i)}</div>\n<aside>{name}。</aside>', "grad chap")

# ================= 01 时代之变 =================
dots = dot_multiples([(80, "个人效率提升\n受访者自评", False), (44, "AI 在全企业\n规模化应用", False),
                      (37, "AI 带来任何\n息税前利润贡献", False), (6, "AI 贡献 5% 以上\n息税前利润", True)], w=1060, cell=16, gap=5)
dots = dots.replace(ORANGE, DEEP)
page("value", head("个人效率普遍提升，利润里的回报仍属少数",
                   "八成受访者说 AI 提高了自己的效率，看到任何利润贡献的企业只有 37%，从 AI 获得 5% 以上息税前利润的仅 6%。差距主要出现在把 AI 嵌入业务流程、推广到整个组织的阶段。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.62fr 1fr;">
<div class="fig"><h4>每 100 位受访者中</h4><p class="u">每个方阵代表 100 位受访者，着色部分为给出该回答的人数</p>{dots}
<div class="fnl"><div><b>80%</b><span>个人提效</span></div><i>嵌入业务流程</i><div><b>44%</b><span>全企业规模化</span></div><i>形成利润贡献</i><div><b>37%</b><span>看到利润贡献</span></div><i>贡献 5% 以上</i><div class="on"><b>6%</b><span>高绩效企业</span></div></div>
<p class="src"><b>来源</b>McKinsey《The state of AI in 2026: On the road to ROI》，全球 1,719 位受访者。</p></div>
<div class="fig dark"><h4>大企业的智能体，正在走出试点</h4><p class="u">规模化部署智能体的受访企业占比，%</p>
{curve_slope([("大型企业", 27, 40, "hot"), ("其他企业", 22, 22, "real"), ("科技与通信", 33, 48, "demo"), ("金融", 26, 36, "demo"), ("制造", 17, 31, "demo"), ("零售与消费", 20, 27, "demo"), ("能源与公用", 13, 19, "demo")])}
<p class="u" style="margin:4px 0 0;">大型企业指年营收 10 亿美元以上</p>
<p class="note-dk">规模化的门槛在流程、数据与治理。知远驭盛的驻场工程师从一条业务流程做起，把智能体嵌进去，再向相邻岗位延伸。</p>
<p class="src"><b>来源</b>大型企业与其他企业：同左；行业分组为示意。</p></div>
</div></div>
<aside>五个方阵从左到右读：个人体感到利润贡献，逐级收窄。右侧环形条：大型企业规模化部署智能体一年内从 27% 到 40%，其他企业持平。</aside>''')

page("trend", head("智能体正在改写企业软件，也会淘汰一批仓促上马的项目",
                   "Gartner 预计到 2030 年，约两成企业应用 SaaS 支出会受到智能体冲击；同时，四成以上的智能体项目将在 2027 年底前被取消。能够持续推进的项目，通常在立项时就对成本、价值和风险做了安排。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.25fr 1fr;">
<div class="fig"><h4>标配化与淘汰同时发生</h4><p class="u">Gartner 预测</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;">
{ring(33, "33%", "企业软件内置智能体能力", "2028 年", size=250)}
{ring(20, "≈20%", "企业应用 SaaS 支出受智能体冲击", "2030 年｜约 2,340 亿美元", color="url(#g-teal)", size=250)}
{ring(40, "40%+", "智能体项目被取消", "2027 年底前", color=DEEP, size=250, track="rgba(33,16,88,.1)")}
</div>
<div class="tline"><div><b>2024</b><span>内置智能体能力的企业软件不足 1%</span></div><div><b>2027</b><span>四成以上的智能体项目被取消</span></div><div><b>2028</b><span>33% 的企业软件内置智能体能力</span></div><div><b>2030</b><span>约 2,340 亿美元 SaaS 支出受冲击</span></div></div>
<p class="src"><b>来源</b>Gartner 新闻稿：《Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027》；《Gartner Says $234 Billion in Enterprise Application Software Spend Is at Risk from Agentic AI》。</p></div>
<div class="fig"><h4>留下来的项目，有三个共同点</h4><p class="u">Gartner 归纳的取消原因：成本攀升、价值不清、风险控制不足</p>
<div class="lessons">
<div class="ls"><i>1</i><div><b>第一天就算清成本</b><span>调用量按部门、按人核算，试点阶段就能算出一件事的单位成本。</span></div></div>
<div class="ls"><i>2</i><div><b>从一个能度量的环节起步</b><span>先约定节省多少工时、减少哪类差错，再动手。</span></div></div>
<div class="ls"><i>3</i><div><b>风险交给机制</b><span>权限随人走，对外和涉及资金的动作停下来等人确认，每一步留痕。</span></div></div>
</div>
<p class="note-lt">知远驭盛在每个项目启动前，会先与企业就这三点达成一致。</p></div>
</div></div>
<aside>左：三个圆环，两个讲标配化，一个讲淘汰。右：留下来的项目的共同点，产品设计隐含其中。</aside>''')

# ================= 02 症结所在 =================
page("context", head("回答准不准，取决于口径和语义",
                     "同一组企业数据库问题，让模型直接写查询，正确率 16%；补上业务语义后升到 54%。研究说明了业务语义对准确率的影响；czon agent 将口径和业务对象写进技能，沿用同一思路。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.2fr 1fr;">
<div class="fig"><h4>用大模型回答企业数据库中的业务问题</h4><p class="u">正确率，%；同一组问题、同一个模型；第三方研究数据</p>{delta_cols(16, 54, "直接写 SQL", "补上业务语义")}
<p class="src"><b>来源</b>Sequeda 等，《A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model's Accuracy for Question Answering on Enterprise SQL Databases》，data.world。</p></div>
<div class="fig"><h4>口径先定义，再去查数</h4><p class="u">指标卡由业务部门确认后发布</p>
<div class="mock" style="flex:none;margin-top:4px;">
<div class="top"><span class="ttl" style="margin:0;">指标 · 毛利率</span><span class="sp"></span><span class="pill">第 3 版</span><span class="st done">财务部已确认</span></div>
<div style="padding:14px 20px 16px;"><table class="tbl" style="font-size:16px;">
<tr><th style="width:90px;">公式</th><td>（收入 − 成本）÷ 收入</td></tr><tr><th>收入</th><td>不含税，扣除退货与折让</td></tr>
<tr><th>成本</th><td>实际成本：料 + 工 + 费</td></tr><tr><th>期间</th><td>按开票日期；未结账月份标注为预估</td></tr></table></div></div>
<p class="note-lt" style="margin-top:18px;">每个结果都能追溯到一条计算规则；定义缺失时，系统会直接提示，而不会给出一个看似合理的数。</p>
<div class="cmpq"><div><span>未定义口径时</span><b>21.3%</b><em>收入含税、未扣退货</em></div><div class="on"><span>按指标卡第 3 版</span><b>19.4%</b><em>不含税、扣除退货与折让</em></div></div><p class="cmpq-n">同一问题「上月毛利率」的两个答案（示意）</p></div>
</div></div>
<aside>差值引线：16% 到 54%，+38 个百分点。右侧为 czon agent 的指标卡。</aside>''')

ER = ["条款被切碎", "叫法对不上", "引了旧版本", "口径没有定"]
DC = ["制度文件", "作业指导书", "图纸与工艺", "合同条款", "经营报表", "系统主数据"]
HV = [[3, 2, 1, 3, 0, 0], [1, 3, 3, 1, 2, 3], [3, 3, 2, 2, 1, 1], [0, 1, 0, 1, 3, 3]]
page("fails", head("智能体在企业里答错，多半错在上下文",
                   "驻场中反复遇到四类错误：资料没取全、叫法对不上、版本用错、口径没定。它们集中在哪类资料里，就决定了知识先从哪里整理。") + f'''<div class="stage fill"><div class="figs" style="grid-template-columns:1.6fr 1fr;">
<div class="fig"><h4>四类错误在不同资料中的出现频度</h4><p class="u">知远驭盛驻场项目的现场记录归纳（示意）</p>{heatmap_m(ER, DC, HV)}
<div class="legend"><span><i style="background:rgba(91,83,217,.22)"></i>低</span><span><i style="background:rgba(91,83,217,.55)"></i>中</span><span><i style="background:#211058"></i>高</span><span class="r">合计：低 1、中 2、高 3 累加</span></div></div>
<div class="fig dark"><h4>据此确定知识整理的先后顺序</h4><p class="u">每一类错误，都有对应的整理方法</p>
<ol class="steps-dk">
<li><b>口径先定</b>经营报表、主数据：指标卡由业务部门确认后发布</li>
<li><b>建立术语表</b>作业指导书、图纸：现场叫法、俗称、编码对照</li>
<li><b>管住版本</b>制度、SOP：标明生效日期与负责人，过期自动下架</li>
<li><b>整节读取</b>合同、长篇制度：按章节读全文，引用只指向原文</li>
</ol></div>
</div></div>
<aside>热力图：颜色越深，该类错误在该类资料中越常见。右侧为对应的整理顺序。</aside>''')

LY = [("AI 应用", "对话 · 问答 · 执行 SOP", 4, 2, 1, "智能体入口与会话"),
      ("业务语义", "客户 · 订单 · 合同 · 审批", 2, 4, 2, "技能中的业务对象"),
      ("知识与口径", "制度 · SOP · 指标 · 异常", 2, 3, 3, "知识卡 · 指标卡"),
      ("数据治理", "主数据 · 质量 · 责任人", 1, 2, 4, "就绪度评估报告"),
      ("业务系统", "ERP · MES · WMS · CRM", 3, 3, 2, "系统连接技能")]
rows = ""
for i, (a, b, p, f, e, d) in enumerate(LY):
    rows += f'<div class="py-l" style="--w:{56 + i * 11}%;--o:{.25 + i * .17:.2f}"><b>{a}</b><span>{b}</span></div><div class="py-c">{harvey(p)}</div><div class="py-c">{harvey(f)}</div><div class="py-c">{harvey(e)}</div><div class="py-d">{d}</div>'
page("iceberg", head("可靠的智能体，建在五层地基上",
                     "应用层之下的四层，决定了智能体能不能用、敢不敢用。每一层都由产品、驻场团队和企业共同承担，分工在项目开始前就说清楚。") + f'''<div class="stage"><div class="fig" style="padding:26px 40px;">
<div class="pyr"><div class="py-h">企业 AI 的五层</div><div class="py-h c">czon agent 产品</div><div class="py-h c">驻场工程师</div><div class="py-h c">企业团队</div><div class="py-h">交付物</div>{rows}</div>
<p class="src" style="padding-top:16px;"><b>注</b>{harvey(4, 18)} 主要承担　{harvey(2, 18)} 部分承担　{harvey(1, 18)} 配合。越往下，越依赖企业自身的数据与管理基础。</p>
</div></div>
<aside>五层地基与三方分工（哈维球）。产品提供机制，驻场工程师把业务装进去，企业负责数据与确认。</aside>''')

page("action", head("回答只是起点，执行闭环才是价值",
                    "以物料齐套排查为例：同一件事，人工跨四个系统要半天；智能体几分钟完成核对和派发，人员只需处理需要判断的环节。") + f'''<div class="stage">
<div class="fig" style="padding:24px 34px 14px;"><h4>同一件事的耗时：下周 48 张工单的齐套排查</h4><p class="u">分钟；示例测算，非客户实测；实际效果在试点中按基线对比</p>{time_compare()}</div>
<div class="chev">
<div class="cv"><b>提出任务</b><span>一句话说清要什么</span></div><div class="cv"><b>读取数据</b><span>工单、BOM、库存、在途</span></div>
<div class="cv on"><b>按规则判断</b><span>齐套口径写在技能里</span></div><div class="cv on"><b>执行动作</b><span>派待办；请购单等确认</span></div><div class="cv on"><b>反馈留痕</b><span>结果与依据可追溯</span></div>
</div>
<div class="chev-n"><span>问答工具通常止步于此</span><span>企业级智能体继续完成的部分</span></div>
<div class="chev-o"><div><b>1</b><span>句话说清任务</span></div><div><b>196</b><span>条记录，来自 3 个系统</span></div><div><b>12</b><span>张缺料工单，按影响排序</span></div><div><b>3</b><span>个动作：1 条催货待办，2 张请购草稿</span></div><div><b>7</b><span>条执行记录，可逐条追溯</span></div></div>
<p class="chev-c">每一步的产出（示例）</p>
</div>
<aside>上：耗时对比；下：从答案到行动的五步，后三步是企业级智能体真正的价值。</aside>''')

# ================= 03 我们的回答 =================
page("os", head("把智能体当作一台操作系统来设计",
                "操作系统的内核很小，驱动、进程和应用都能替换和扩展。czon agent 用同样的结构组织智能体，能长期演进，也便于审计。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1fr 1.05fr;">
<div class="fig" style="align-items:center;padding:16px;">{os_rings()}</div>
<div class="tri">
<div class="tr"><b>经济</b><p>模型从网关接入，可以按任务选用大小模型或企业自有模型，算力花在需要的地方。</p><em>例：查询类任务用小模型，经营复盘用大模型</em></div>
<div class="tr"><b>安全</b><p>内核小而稳定，代码公开可审计；权限、额度和留痕都在内核统一校验，所有技能调用均须经过。</p><em>例：越权查询在内核被拦截，并写入审计日志</em></div>
<div class="tr"><b>演进</b><p>新业务只增加技能，内核跟随开源社区升级，企业的定制原样保留。</p><em>例：新增「报价测算」，只需增加一个技能文件</em></div>
</div>
</div></div>
<aside>同心环：内核在中心，向外依次是驱动、进程、应用与数据。右侧为这一结构带来的三点。</aside>''')

page("arch", head("一层管一件事，数据边界清楚可控",
                  "从入口、内核、技能到企业系统，全部部署在企业自己的环境里。模型网关是唯一的出口：只接企业自有模型时，数据不出内网；调用外部模型时，请求经网关发出，按约定限定字段并脱敏。") + '''<div class="stage fill"><div class="bp">
<div class="bp-rail"><b>身份与权限</b><span>用户 · 组织 · 角色</span></div>
<div class="bp-env"><div class="bp-tag">企业环境 · 私有部署</div>
<div class="bp-row"><div class="bp-k">入口</div><div class="bp-cells"><i>网页工作台</i><i>手机</i><i>钉钉 · 企业微信</i><i>语音设备</i><i>大屏</i></div><em class="bp-d">员工在熟悉的地方提出任务</em></div>
<div class="bp-row core"><div class="bp-k">czon 内核</div><div class="bp-cells"><i>会话</i><i>任务执行</i><i>技能调度</i><i>工具策略</i><i>用量额度</i><i class="gw">模型网关</i></div><em class="bp-d">调度、校验与留痕</em></div>
<div class="bp-row"><div class="bp-k">技能</div><div class="bp-cells"><i>交期答复</i><i>齐套检查</i><i>毛利复盘</i><i>凭证生成</i><i>报价</i><i class="dash">企业自建 …</i></div><em class="bp-d">SOP 写成可执行的规则</em></div>
<div class="bp-row"><div class="bp-k">知识与口径</div><div class="bp-cells"><i>指标卡</i><i>知识卡</i><i>术语表</i><i>历史异常</i></div><em class="bp-d">企业定义，一处维护</em></div>
<div class="bp-row sys"><div class="bp-k">企业系统</div><div class="bp-cells"><i>主流 ERP</i><i>MES</i><i>WMS</i><i>CRM</i><i>OA · 审批</i><i>数据库 · 文件</i></div><em class="bp-d">原系统不迁移、不推翻</em></div>
<div class="bp-model"><b>企业自有模型</b><span>GPU 本地推理</span></div>
</div>
<div class="bp-rail"><b>全程留痕</b><span>提问 · 取数 · 动作</span></div>
<div class="bp-out"><b>外部模型 API</b><span>可选；存在出网请求，<br>限定字段并脱敏</span></div>
</div></div>
<aside>架构蓝图：虚线框为企业边界。业务数据、技能、口径和日志都在框内；唯一的出口是模型网关。完全内网与调用外部模型是两种方案，数据边界不同，需分别审查。</aside>''')

page("harness", head("同一个模型，换一层外壳，效果和成本都不一样",
                     "斯坦福等机构的 Meta-Harness 研究固定底层模型，只优化模型之外的运行框架（harness，即检索、记忆和上下文组织）：准确率比此前最好的上下文工程方法高 7.7 分，所用上下文只有四分之一。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.15fr 1fr;">
<div class="fig"><h4>只改外壳，不改模型</h4><p class="u">在线文本分类任务，相对 ACE 方法；第三方研究数据</p>
<div class="hx">
<div class="hx-k"><div class="dv">+7.7<small>分</small></div><p>准确率提升</p></div>
<div class="hx-k"><div class="dv">1/4</div><p>所用上下文 token</p>
<div class="tk"><span>ACE</span><i></i><i></i><i></i><i></i></div><div class="tk on"><span>新外壳</span><i></i></div></div>
</div>
<p class="note-lt">在模型不变的前提下，上下文的组织方式同时影响准确率与调用成本。</p>
<p class="src"><b>来源</b>Lee 等，《Meta-Harness: End-to-End Optimization of Model Harnesses》，Stanford、MIT、KRAFTON，arXiv:2603.28052。</p></div>
<div class="fig"><h4>外壳在 czon agent 中的五个部分</h4><p class="u">模型之外的运行层，属于企业自己的资产</p>
<div class="pairs">
<div class="pr" style="padding:12px 0;"><div class="p"><b>提示与规则</b></div><div class="ar">→</div><div class="s"><b>技能卡</b>触发条件、规则、边界</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>上下文</b></div><div class="ar">→</div><div class="s"><b>知识卡 · 指标卡</b>有效版本、计算口径</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>工具</b></div><div class="ar">→</div><div class="s"><b>工具策略</b>能调什么、何时等人确认</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>记忆与经验</b></div><div class="ar">→</div><div class="s"><b>技能迭代</b>调用记录、人工改写率</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>任务分配</b></div><div class="ar">→</div><div class="s"><b>内核调度</b>多会话并行、可中断</div></div>
</div></div>
</div></div>
<aside>证据：外壳决定效果与成本。模型可以换，外壳是企业自己的资产。</aside>''')

G = [("经营管理", "主流 ERP（SAP、Oracle、用友、金蝶等）· 财务", "读写", "L"), ("生产制造", "MES · QMS · EAM 设备", "只读", "L"), ("供应链", "WMS · SRM · TMS", "读写", "L"),
     ("客户与销售", "CRM · 电商平台 · 报价", "需确认", "R"), ("协同办公", "钉钉 · 企业微信 · OA 审批", "读写", "R"), ("数据与文档", "数据库 · 数据仓库 · 共享文件", "只读", "R")]
def gcard(a, b, m):
    return f'<div class="gc"><b>{a}</b><span>{b}</span><em class="m-{ {"读写": "rw", "只读": "ro", "需确认": "ck"}[m] }">{m}</em></div>'
HH = 700
CY = HH // 2
hub = f'<svg viewBox="0 0 440 {HH}" font-family="Arial,PingFang SC,Microsoft YaHei"><defs><linearGradient id="hb" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#5B53D9"/><stop offset="1" stop-color="#7232DF"/></linearGradient></defs>'
for y in (HH / 6, HH / 2, HH * 5 / 6):
    hub += f'<path d="M0 {y:.0f} C 120 {y:.0f}, 120 {CY}, 170 {CY}" fill="none" stroke="#5B53D9" stroke-opacity=".45" stroke-width="2"/><path d="M440 {y:.0f} C 320 {y:.0f}, 320 {CY}, 270 {CY}" fill="none" stroke="#5B53D9" stroke-opacity=".45" stroke-width="2"/>'
    for x in (0, 440):
        hub += f'<circle cx="{x}" cy="{y:.0f}" r="5" fill="#5B53D9"/>'
for r, o in ((150, .06), (110, .1)):
    hub += f'<circle cx="220" cy="{CY}" r="{r}" fill="rgba(91,83,217,{o})" stroke="rgba(91,43,201,.25)" stroke-dasharray="4 6"/>'
hub += f'<text x="220" y="{CY - 168}" text-anchor="middle" font-size="16" fill="#5D5873">连接技能 · 按角色授权</text>'
hub += f'<circle cx="220" cy="{CY}" r="66" fill="url(#hb)"/><text x="220" y="{CY - 2}" text-anchor="middle" font-size="24" font-weight="bold" fill="#fff">czon</text><text x="220" y="{CY + 22}" text-anchor="middle" font-size="14" fill="#fff" fill-opacity=".85">一次对话</text>'
hub += f'<text x="220" y="{CY + 180}" text-anchor="middle" font-size="16" fill="#5D5873">查询 · 汇总 · 生成单据 · 跨系统同步</text></svg>'
page("connect", head("数据在哪里，智能体就在哪里",
                     "数据不迁移，系统不推翻。智能体通过连接技能，在原有系统里读、在原有系统里写，结果回到原来的流程。") + f'''<div class="stage"><div class="hubx">
<div class="gcol">{"".join(gcard(a, b, m) for a, b, m, s in G if s == "L")}</div>
<div class="hubsvg">{hub}</div>
<div class="gcol">{"".join(gcard(a, b, m) for a, b, m, s in G if s == "R")}</div>
</div>
<div class="hub-foot"><span><em class="m-ro">只读</em>只取数，不改动</span><span><em class="m-rw">读写</em>按权限写回原系统</span><span><em class="m-ck">需确认</em>对外动作先由人确认</span><span class="r">接入方式：开放接口 · 数据库只读账号 · 文件目录 · MCP 工具协议</span></div>
<p class="hub-note">品牌不代表全版本兼容；具体对象、字段与读写动作，在就绪度评估中逐项确认。</p></div>
<aside>六类系统围绕智能体；每类标注默认的访问方式。主流 ERP 只是其中一类。</aside>''')

# ---- 技能 ----
page("skills", head("经验一旦写下来，就成了组织的资产",
                    "驻场工程师和业务骨干一起，把老师傅脑子里的判断写成技能卡：什么时候用、读哪些数据、按什么规则、交付什么、边界在哪。人员变动，能力留下。") + f'''<div class="stage fill"><div class="figs" style="grid-template-columns:.8fr 1.2fr;align-items:stretch;">
<div class="fig" style="align-items:center;"><h4 style="align-self:flex-start;">一张技能卡的生命周期</h4><p class="u" style="align-self:flex-start;">以交期答复为例（示意）</p>{loop()}</div>
__SKILLMOCK__
</div></div>
<aside>左：技能从访谈到迭代的闭环，中间是人工改写率的变化。右：技能卡本身。</aside>''')

page("extend", head("每家企业都不一样，定制再多，内核也能持续升级",
                    "企业的技能、系统连接、口径和模型都挂在内核之外的扩展点上。客户越多，共享的内核越成熟，每家的定制都原样保留。") + f'''<div class="stage fill"><div class="figs" style="grid-template-columns:1fr 1fr;">
<div class="fig"><h4>两种定制方式，升级成本的走向</h4><p class="u">示意</p>{lines_cost()}
<div class="cmp2"><div class="h"><span></span><span>每家拉一个分支</span><span class="on">定制挂在扩展点上</span></div>
<div><span>内核升级</span><span>逐家合并代码</span><span class="on">直接升级，技能不改</span></div>
<div><span>回归范围</span><span>整套系统</span><span class="on">企业自己的技能</span></div>
<div><span>社区改进</span><span>难以合入</span><span class="on">随内核获得</span></div></div></div>
<div class="fig"><h4>czon agent 的五个扩展点</h4><p class="u">核心不动，定制都在核心之外</p>
<div class="xp"><div class="xp-core">czon 内核 · 跟随社区升级</div>
<div class="xp-slots"><div><b>业务技能</b><span>按部门授权</span></div><div><b>系统连接</b><span>ERP · MES …</span></div><div><b>口径与知识</b><span>企业自管</span></div><div><b>模型</b><span>可私有部署</span></div><div><b>入口</b><span>网页 · IM · 语音</span></div></div></div>
<ul class="chk"><li>内核升级附兼容说明，技能经回归测试</li><li>技能是文件：可读、可审、可迁移</li><li>一家企业的改进，可以回馈到共享内核</li></ul>
<div class="uplog"><h5>一次内核升级的过程<em>示例</em></h5><div><b>1</b><span>发布兼容说明</span><em>列出接口变化与弃用项</em></div><div><b>2</b><span>测试环境回归</span><em>企业技能逐一跑业务测试集</em></div><div><b>3</b><span>业务确认后切换</span><em>保留回退版本，一键还原</em></div></div></div>
</div></div>
<aside>左：分支式定制的升级成本随客户数增长；扩展点方式基本持平。右：五个扩展点。</aside>''')

page("metric", head("同一个问题，始终算出同一个数",
                    "模型临时编写查询时，同一个问题问两遍可能得出两个数。先在技能里定义口径，再按口径查询，结果才稳定、可追溯。") + f'''<div class="stage fill"><div class="figs" style="grid-template-columns:1.25fr 1fr;">
<div class="fig"><h4>同一问题（上月毛利率）连续提问 20 次</h4><p class="u">每个点代表一次回答（示意）</p>{strip()}
<div class="dsrc"><h5>差异从哪里来<em>示意</em></h5><div><span>按下单日期还是开票日期</span><i style="--v:92%"></i><b>±1.8 个百分点</b></div><div><span>收入是否含税</span><i style="--v:58%"></i><b>±1.1</b></div><div><span>是否扣除退货与折让</span><i style="--v:38%"></i><b>±0.7</b></div></div><p class="note-lt">这些约定原本只在财务人员的经验里；写进指标卡后，每次查询都按同一套规则。</p></div>
<div class="fig"><h4>写进技能的指标卡</h4><p class="u">财务部确认，第 3 版</p>
<div class="mock" style="flex:none;"><div style="padding:14px 20px 16px;"><table class="tbl" style="font-size:16px;">
<tr><th style="width:90px;">公式</th><td>（收入 − 成本）÷ 收入</td></tr><tr><th>收入</th><td>不含税，扣除退货与折让</td></tr>
<tr><th>成本</th><td>实际成本：料 + 工 + 费</td></tr><tr><th>期间</th><td>按开票日期；未结账月份标注为预估</td></tr></table></div></div>
<div class="big-n"><b>19.4%</b><span>重复查询结果一致，<br>可追溯到每一条计算规则</span></div><div class="vlog"><div><b>第 3 版</b><span>期间改为按开票日期</span><em>财务部 · 已发布</em></div><div><b>第 2 版</b><span>收入扣除退货与折让</span><em>财务部 · 已归档</em></div><div><b>第 1 版</b><span>首次定义毛利率公式</span><em>财务部 · 已归档</em></div></div></div>
</div></div>
<aside>点图：未定义口径时回答分散在 17%–23%；定义后 20 次都是 19.4%。</aside>''')

RO = ["总经理", "事业部经理", "计划主管", "采购专员", "财务"]
DO = ["经营与利润", "订单与交期", "库存与在途", "采购与供应商", "成本明细"]
PV = [[4, 4, 4, 4, 4], [2, 2, 2, 2, 2], [0, 4, 4, 2, 0], [0, 1, 4, 4, 0], [4, 1, 1, 2, 4]]
cells = "".join(f'<div class="pm-h">{d}</div>' for d in DO)
for r, row in zip(RO, PV):
    cells += f'<div class="pm-r">{r}</div>' + "".join(f'<div class="pm-c">{harvey(v, 28) if v else "<em>—</em>"}</div>' for v in row)
page("permission", head("能力可以共享，权限必须归人",
                        "同一个问题，不同角色问，得到的数据范围不同。权限在每次执行前由内核校验，随人员角色生效，所有技能调用都须经过这一校验。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.35fr 1fr;">
<div class="fig"><h4>角色 × 数据范围</h4><p class="u">某制造企业的授权矩阵（示意）</p>
<div class="pm"><div></div>{cells}</div>
<p class="src" style="padding-top:14px;">{harvey(4, 18)} 全部　{harvey(2, 18)} 本部门　{harvey(1, 18)} 仅汇总　— 无权限</p>
<div class="ask4"><h5>同一句“上月毛利率是多少”，四个人问<em>示例</em></h5>
<div class="a-all"><span>总经理</span><b>19.4%</b><i>全公司，含各事业部明细</i></div>
<div class="a-dep"><span>事业部经理</span><b>21.2%</b><i>仅二事业部</i></div>
<div class="a-sum"><span>财务</span><b>19.4%</b><i>全公司，含成本拆解</i></div>
<div class="a-no"><span>采购专员</span><b>已拦截</b><i>无经营数据权限，记入审计</i></div></div></div>
<div class="fig dark"><h4>四道约束，都在内核里</h4><p class="u">技能共享，边界各自独立</p>
<ol class="steps-dk">
<li><b>角色</b>按角色限定可用的技能、工具和模型<em class="ex">例：采购专员可用 6 个采购类技能</em></li>
<li><b>额度</b>按部门和个人设置月度用量上限，成本看得见<em class="ex qb"><span>计划部本月用量</span><s style="--v:38%"></s><span>38%</span></em></li>
<li><b>隔离</b>会话与生成的文件按人隔离<em class="ex">例：报价员的报价文件，同组同事也看不到</em></li>
<li><b>审计</b>账号、角色、模型的每次变更都有记录<em class="ex">例：本月角色变更 12 次，每次可追溯到审批人</em></li>
</ol></div>
</div></div>
<aside>授权矩阵：同一个“毛利”技能，总经理看全部，事业部经理只看本部门。</aside>''')

page("boundary", head("该执行的自动完成，该决策的交给人",
                      "动作按两条线分级：影响范围有多大、做了能不能撤回。越靠近客户和资金，越要停下来等人确认。分级写进技能和权限配置，可审计、可调整。") + f'''<div class="stage fill"><div class="figs" style="grid-template-columns:1.25fr 1fr;">
<div class="fig"><h4>智能体动作的风险分区</h4><p class="u">示例动作的位置为默认配置，企业可调整</p>{risk_matrix()}
<div class="dist"><h5>一个工作日 128 个动作的分布<em>示例</em></h5><div class="dbar"><i style="--v:62%">直接执行 79</i><i style="--v:20%">执行后通知 26</i><i style="--v:14%">待确认 19</i><i style="--v:4%">4</i></div><p>九成以上的动作无需打扰人；需要人的，都是真正该人来定的事。</p></div></div>
<div class="fig"><h4>四个分区，四种处理方式</h4><p class="u">由技能配置决定，执行时由内核把关</p>
<div class="lv4">
<div><i style="background:rgba(91,43,201,.08)"></i><b>直接执行</b><span>查库存、出报表、做分析；结论标明来源</span><em>无需确认 · 全程留痕</em></div>
<div><i style="background:rgba(91,43,201,.18)"></i><b>执行后通知</b><span>派待办、发内部通知，相关人员同步知晓</span><em>事后知会 · 可撤回</em></div>
<div><i style="background:rgba(91,43,201,.3)"></i><b>生成草稿，人工确认</b><span>写回 ERP、回复客户，确认后才执行</span><em>业务负责人确认</em></div>
<div><i style="background:rgba(91,43,201,.6)"></i><b>只提建议</b><span>付款、改账、调价，由人决策并执行</span><em>主管或财务决策</em></div>
</div>
<div class="cfm"><h5>一次“回复客户”的确认过程<em>示例</em></h5><div><b>10:21</b><span>智能体生成交期回复草稿</span></div><div><b>10:26</b><span>销售王经理修改一句后确认</span></div><div><b>10:26</b><span>发出，草稿与修改记录一并留存</span></div></div></div>
</div></div>
<aside>二维风险矩阵：横轴影响范围，纵轴不可撤回程度。</aside>''')

# 信任页：左侧改为数据收敛示意
res = '''<div class="fence"><div class="fence-tag">企业环境</div>
<div class="fz"><i>业务数据<small>ERP、MES 等按权限连接</small></i><i>技能与口径<small>技能文件、指标卡</small></i><i>知识库<small>制度、SOP、图纸</small></i><i>会话与文件<small>按人隔离保存</small></i><i>审计日志<small>每次调用与变更</small></i><i>模型密钥 · 加密<small>只存在网关</small></i></div>
<div class="fgw">模型网关<span>唯一出口 · 可完全内网</span></div></div>'''
page("trust", head("看得见，才信得过",
                   "企业敢把生产系统交给智能体，前提是数据留在自己手里、每一步都查得到。代码开源、私有部署、模型自选，三者共同构成信任的基础。") + f'''<div class="stage fill"><div class="figs" style="grid-template-columns:.9fr 1.3fr;">
<div class="fig"><h4>数据收敛在企业边界内</h4><p class="u">部署在 Ubuntu、Windows 或 macOS，均在企业自己的环境</p>{res}
<div class="tk3"><div><b>1</b><span>个出口：模型网关</span></div><div><b>3</b><span>种部署系统</span></div><div><b>100%</b><span>调用留痕</span></div></div>
<ul class="chk" style="margin-top:14px;"><li>代码公开，可自行审计</li><li>兼容 OpenAI 接口的模型都能接，也可只用企业自有模型</li></ul></div>
__LOG__
</div></div>
<aside>左：所有资产都在企业边界内，模型网关是唯一出口。右：运行记录。</aside>''')

# ================= 04 落地场景 =================
page("fde", head("开源产品，加一支懂业务的驻场团队",
                 "通用智能体擅长开箱即用的办公场景。进入生产系统的环节，需要有人在现场打通业务、数据和规则。知远驭盛的驻场工程师与 czon agent 一起交付，产品提供机制，团队把企业的经验写成技能。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.25fr 1fr;">
<div class="fig"><h4>一个驻场小组，三种能力</h4><p class="u">每个项目由同一组人从诊断跟到上线</p>
<div class="fde3">
<div class="fd"><b>业务顾问</b><span>访谈岗位、梳理流程、定口径</span><em>懂行业</em></div>
<div class="fd"><b>智能体工程师</b><span>编写技能、对接系统、设定边界</span><em>懂产品</em></div>
<div class="fd"><b>数据工程师</b><span>评估就绪度、清理主数据、建知识卡</span><em>懂数据</em></div>
</div>
<div class="fde-in"><h5>一个试点的典型投入<em>示例</em></h5><div><span>智能体工程师</span><i style="--v:100%"></i><b>1 人 · 全程驻场</b></div><div><span>业务顾问</span><i style="--v:50%"></i><b>0.5 人</b></div><div><span>数据工程师</span><i style="--v:50%"></i><b>0.5 人</b></div><div><span>企业业务骨干</span><i style="--v:12%"></i><b>每周约 4 小时</b></div></div>
<div class="fde-flow"><span>诊断</span><span>写技能</span><span>真实数据试点</span><span>效果验证</span><span>交接与培训</span></div>
<p class="note-lt">驻场期间写下的技能、口径和知识卡，全部归企业所有；团队离场后，企业自己就能维护和扩展。业务系统重建、全公司主数据治理等基础工程，另行约定范围。</p></div>
<div class="fig dark"><h4>产品 × 驻场，带来的三点不同</h4><p class="u">与自有智能体结合的结果</p>
<div class="adv">
<div><b>经济</b><p>开源内核没有席位费；模型按任务选择，可用企业自有算力；投入集中在一个可度量的场景上。</p></div>
<div><b>安全</b><p>私有部署，代码可审计；权限随人、关键动作人工确认；驻场团队按企业安全制度工作。</p></div>
<div><b>数据收敛</b><p>口径只在一处定义；经验沉淀为技能，按运行记录复盘迭代。</p></div>
</div></div>
</div></div>
<aside>FDE（驻场工程）能力与产品的结合。与商业智能体并不冲突，可以并存：通用办公交给通用工具，生产系统交给自有智能体。</aside>''')

pts = [("订单交期", 62, 90, 40, True), ("物料齐套", 80, 76, 46, True), ("经营分析", 90, 58, 36, True),
       ("仓储库存", 80, 34, 30, False), ("采购供应", 60, 55, 30, False), ("生产计划", 32, 84, 38, False),
       ("质量管理", 26, 64, 30, False), ("生产执行", 40, 46, 28, False), ("设备管理", 56, 30, 24, False)]
page("priority", head("第一个场景，选价值高、数据已经就绪的那一个",
                      "驻场诊断时用两把尺子给场景排序：业务价值看频次、耗时和影响，数据就绪度看数据在不在系统里、口径定没定。右上角的场景，最适合先做。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.55fr 1fr;">
<div class="fig" style="padding-bottom:14px;"><h4>制造企业九类岗位场景的优先级</h4><p class="u">气泡大小 = 发生频次；位置为一家典型离散制造企业的评估示意</p>{bubble_matrix(pts)}</div>
<div class="fig dark"><h4>制造与供应链，是智能体最先落地的领域之一</h4><p class="u">政策与市场都在指向同一个方向</p>
<div class="kp"><b>530<small>亿美元</small></b><span>2030 年具备智能体能力的供应链管理软件支出（Gartner 预测）</span></div>
<div class="kp"><b>100<small>项</small></b><span>国务院国资委发布的央企人工智能高价值场景</span></div>
<div class="kp"><b>33<small>%</small></b><span>2028 年内置智能体能力的企业软件占比（Gartner 预测）</span></div>
<p class="note-dk">清单有助于缩小范围，但起点最终取决于企业自身的数据与系统条件；同一类场景在不同企业的就绪度差异很大。</p>
<p class="src"><b>来源</b>Gartner 新闻稿《Gartner Forecasts Supply Chain Management Software with Agentic AI Will Grow to $53 Billion in Spend by 2030》；国务院国资委。</p></div>
</div></div>
<aside>场景优先级矩阵为驻场诊断方法，位置为示意。右侧为政策与市场背景。</aside>''')

# ================= 05 携手合作 =================
seats = '<svg viewBox="0 0 560 210" font-family="Arial,PingFang SC,Microsoft YaHei">'
for i in range(30):
    seats += f'<rect x="{6 + (i % 10) * 26}" y="{14 + (i // 10) * 30}" width="18" height="18" rx="9" fill="#9C97AE" fill-opacity=".5"/>'
seats += '<text x="130" y="150" text-anchor="middle" font-size="40" font-weight="bold" fill="#5D5873">30 个账号</text><text x="130" y="176" text-anchor="middle" font-size="15" fill="#9C97AE">30 名客服逐个登录系统</text>'
seats += '<path d="M282 60 H326" stroke="#5B2BC9" stroke-width="3"/><path d="M326 52 l12 8 l-12 8z" fill="#5B2BC9"/>'
for i in range(5):
    seats += f'<rect x="{360 + i * 30}" y="16" width="22" height="22" rx="6" fill="#5B53D9"/>'
seats += '<rect x="360" y="50" width="18" height="18" rx="9" fill="#5B2BC9"/><text x="386" y="64" font-size="14" fill="#5D5873">+1 名监督人员</text>'
seats += '<text x="440" y="150" text-anchor="middle" font-size="40" font-weight="bold" fill="#5B2BC9">6 个账号</text><text x="440" y="176" text-anchor="middle" font-size="15" fill="#9C97AE">智能体通过接口完成大部分工作</text></svg>'
CMP = [("上线速度", 4, 1, 3), ("通用办公能力", 4, 2, 3), ("深入生产系统", 1, 3, 4), ("数据留在企业", 1, 4, 4), ("长期成本可控", 2, 2, 4), ("所需内部团队", 4, 1, 3)]
cmp = '<div class="cmp"><div></div><div class="ch">通用 SaaS 智能体</div><div class="ch">企业完全自研</div><div class="ch hl">开源内核 + 驻场</div>'
for r, a, b, c in CMP:
    cmp += f'<div class="cr">{r}</div><div class="cc">{harvey(a, 28)}</div><div class="cc">{harvey(b, 28)}</div><div class="cc hl">{harvey(c, 28)}</div>'
cmp += '</div>'
page("economics", head("智能体时代，企业为软件付费的方式在变",
                       "Gartner 预计到 2030 年，约两成企业应用 SaaS 支出会受到智能体套利（agentic arbitrage）的冲击：智能体跨系统完成任务，人不必逐个打开软件界面。价值随之转向结果、知识和责任。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1fr 1.15fr;">
<div class="fig"><h4>当操作者变成智能体，所需账号数量随之改变</h4><p class="u">示意：一个客服团队部署智能体前后需要的系统账号</p>{seats}
<div class="kp lt"><b>2,340<small>亿美元</small></b><span>到 2030 年受智能体冲击的企业应用软件支出，约占企业应用 SaaS 支出的 20%</span></div>
<p class="src"><b>来源</b>Gartner 新闻稿《Gartner Says $234 Billion in Enterprise Application Software Spend Is at Risk from Agentic AI》。</p></div>
<div class="fig"><h4>三种路径，各有所长</h4><p class="u">按企业关心的六个维度比较（{harvey(4, 16)} 越满越有优势）</p>{cmp}
<p class="note-lt">通用智能体适合开箱即用的办公场景，可以和 czon agent 并存；深入生产系统、数据要留在企业的那部分，适合开源内核加驻场交付。</p></div>
</div></div>
<aside>左：席位逻辑的变化（示意）与 Gartner 数据。右：三种路径的哈维球比较，各有优势，不必二选一。</aside>''')

FR = [("上下文与知识", [("指标卡 · 语义口径", 2), ("长文档整节读取", 2), ("术语与同义词", 2), ("长期记忆", 0)]),
      ("技能与工具", [("技能卡 · 对话生成技能", 2), ("MCP 工具协议 · 语音设备", 2), ("工具策略与人工确认", 2), ("多智能体协作", 0)]),
      ("运行与治理", [("多会话并行 · 可中断", 2), ("角色权限 · 额度 · 审计", 2), ("技能调用的可观测性", 1)]),
      ("模型与成本", [("模型网关 · 兼容 OpenAI 接口", 2), ("按任务路由大小模型", 1), ("外壳自动优化", 1), ("端侧小模型", 0)]),
      ("评测", [("业务回归测试集", 1), ("人工改写率指标", 2), ("自动评测与红队", 0)])]
mx = '<div class="fm"><div></div><div class="fh">研究跟踪</div><div class="fh">驻场验证中</div><div class="fh on">已在开源内核中</div>'
for g, items in FR:
    mx += f'<div class="fg">{g}</div>'
    for st in range(3):
        mx += '<div class="fc%s">%s</div>' % (" on" if st == 2 else "", "".join(f"<i>{t}</i>" for t, s in items if s == st))
mx += '</div>'
page("github", head("对智能体的理解，写在开源代码里",
                    "团队持续跟踪模型与智能体工程的前沿：上下文工程、技能、工具协议、外壳优化与评测。每项研究先在驻场项目中验证，再沉淀进开源内核。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1.6fr .9fr;">
<div class="fig"><h4>智能体工程的探索地图</h4><p class="u">按成熟度排列，2026 年 12 月</p>{mx}</div>
<div class="fig dark"><h4>开源仓库</h4><p class="u">代码公开，欢迎审阅与共建</p>
<p class="repo-dk">xi-pengfei / <b>czon_agent</b></p>
<p class="url-dk">github.com/xi-pengfei/czon_agent</p>
<ul class="kv-dk"><li><b>技术栈</b>Python · FastAPI · React · TypeScript</li><li><b>部署</b>Ubuntu 服务；Windows / macOS 安装包</li><li><b>模型</b>兼容 OpenAI 接口；可接企业自有模型</li><li><b>接入</b>网页、钉钉、小智 MCP 语音设备</li></ul>
<div class="join"><h5>参与方式</h5><div><b>试用</b><span>按 README 在本地或内网部署，接入自有模型</span></div><div><b>共建技能</b><span>把行业通用的技能卡提交到社区</span></div><div><b>共建连接器</b><span>适配更多 ERP、MES、OA 系统</span></div><div><b>反馈问题</b><span>在仓库提交 Issue，版本说明公开</span></div></div>
<p class="note-dk">从研究到现场，再回到代码：驻场项目里验证过的做法，会进入下一个版本。</p></div>
</div></div>
<aside>探索地图：哪些已在产品中，哪些在驻场项目中验证，哪些在跟踪研究。右侧为仓库信息。</aside>''')

page("ready", head("先看清底子，再上智能",
                   "项目开始前，驻场工程师用一周左右做就绪度评估，五个维度逐项打分。基础不足的部分如实写进报告并建议先行补齐；属于信息化建设的工作，不纳入 AI 项目范围。") + f'''<div class="stage"><div class="figs" style="grid-template-columns:1fr 1.15fr;">
<div class="fig" style="align-items:center;"><h4 style="align-self:flex-start;">就绪度评估（示例）</h4><p class="u" style="align-self:flex-start;">某离散制造企业，5 分制</p>
{radar(["数据", "口径", "权限", "知识", "价值"], [([4, 4, 4, 3.5, 4], V1, False, "试点门槛"), ([3.5, 2, 2.5, 1.5, 4.5], V2, True, "现状")])}
<div class="legend"><span><i style="background:{V2}"></i>现状</span><span><i style="background:none;border:2px dashed {V1};"></i>试点门槛</span></div></div>
<div class="fig rd"><h4>评估看什么，交付什么</h4><p class="u">示例企业的主要发现</p>
<div class="pairs">
<div class="pr" style="padding:13px 0;"><div class="p"><b>数据　3.5</b>订单、库存在 ERP；工时在 Excel</div><div class="ar">→</div><div class="s"><b>接入清单</b>先接 ERP、WMS</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>口径　2.0</b>毛利有三种算法</div><div class="ar">→</div><div class="s"><b>指标卡</b>财务确认后发布</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>权限　2.5</b>系统权限与岗位不一致</div><div class="ar">→</div><div class="s"><b>角色映射表</b>按岗位授权技能</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>知识　1.5</b>SOP 多版本并存</div><div class="ar">→</div><div class="s"><b>知识卡模板</b>标版本与负责人</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>价值　4.5</b>齐套排查每周耗时 10 小时以上</div><div class="ar">→</div><div class="s"><b>首个试点</b>物料齐套</div></div>
</div></div>
</div></div>
<aside>就绪度评估：雷达图为示例企业，数据为示意。</aside>''')

page("start", head("先跑通一件事，再改变一群人",
                   "从评估到首个试点上线，大约三个月。驻场团队全程在现场，每个阶段都有明确的交付物；用真实数据验证后，再决定往哪些岗位扩展。") + f'''<div class="stage"><div class="fig" style="padding:30px 36px 20px;"><h4>典型落地节奏</h4><p class="u">周，以评估结果为准</p>
{gantt([("诊断", "系统、数据、权限摸底", 1, 2, "就绪度评估报告", "url(#g-teal)"),
        ("技能", "规则与口径写成技能", 2, 5, "首批技能 · 指标卡", "url(#g-main)"),
        ("试点", "真实业务全程跑通", 5, 10, "效果记录 · 工时与差错对比", "url(#g-main)"),
        ("推广", "按效果扩展岗位", 10, 12, "推广计划 · 交接培训", "rgba(91,43,201,.45)")]).replace(ORANGE, DEEP)}
<p class="src"><b>说明</b>◆ 为阶段验收点。驻场团队使用企业真实数据调试和验证。</p></div>
<div class="ph4">
<div><h5>诊断<em>第 1–2 周</em></h5><p><b>交付</b>就绪度评估报告、场景清单</p><p><b>企业投入</b>业务负责人访谈、系统只读账号</p></div>
<div><h5>技能<em>第 2–5 周</em></h5><p><b>交付</b>首批技能、指标卡、测试集</p><p><b>企业投入</b>业务骨干确认规则与口径</p></div>
<div><h5>试点<em>第 5–10 周</em></h5><p><b>交付</b>运行记录、工时与差错对比</p><p><b>企业投入</b>试点岗位日常使用与反馈</p></div>
<div><h5>推广<em>第 10–12 周</em></h5><p><b>交付</b>推广计划、维护手册、培训</p><p><b>企业投入</b>指定技能与口径负责人</p></div>
</div></div>
<aside>甘特图：四个阶段与交付物。周期为典型示意。</aside>''')

# ---- 回填技能卡和运行记录（界面片段在 deck-v2/snippets/）----
SN = OUT.parent / "snippets"
for sid, key, fn in (("skills", "__SKILLMOCK__", "skillmock.html"), ("trust", "__LOG__", "logmock.html")):
    f = OUT / f"{sid}.html"
    f.write_text(f.read_text(encoding="utf-8").replace(key, (SN / fn).read_text(encoding="utf-8")), encoding="utf-8")
print("ok")
