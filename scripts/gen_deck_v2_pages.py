#!/usr/bin/env python3
"""生成演示 v2 中带图表的页面（写入 deck-v2/slides/）。图表见 v2charts.py。"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v2charts import uniq, dot_multiples, ring, waterfall, bubble_matrix, radar, gantt, V1, V2, TEAL, ORANGE

OUT = pathlib.Path(__file__).resolve().parent.parent / "deck-v2" / "slides"
def page(sid, body, cls=""):
    c = ' class="%s"' % cls if cls else ""
    (OUT / f"{sid}.html").write_text(f'<section id="{sid}"{c} data-transition="fade">\n{body}\n</section>\n', encoding="utf-8")

# ---------- 开篇 ----------
page("opening", '''<div class="open2">
<p class="pre">企业的一切，最终都会沉淀为数据。<br>数据从不说谎，它只是一直沉默。</p>
<div class="rule"></div>
<p class="main">让数据<em>开口</em>，<br>也让它去<em>做事</em>。</p>
<p class="by">CZON AGENT · 知远驭盛</p>
</div>
<aside>两句铺垫，一句主张。停顿后再翻页。</aside>''', "grad")

# ---------- 章节页 ----------
CH = {"chap1": ("01", "时代之变", "每一次生产力革命，<br>最后都要落到账本上。", "AI 已经无处不在，企业的账本变了吗？"),
      "chap2": ("02", "症结所在", "模型读过整个互联网，<br>却没读过你的一张单据。", "换一个更强的模型，问题就解决了吗？"),
      "chap3": ("03", "我们的回答", "克制，<br>是企业级智能的最高形式。", "一个智能体，凭什么进入企业的生产系统？"),
      "chap4": ("04", "落地场景", "答案，<br>本来就在你的数据里。", "第一个场景，应该从哪里开始？"),
      "chap5": ("05", "携手合作", "代码会越来越便宜，<br>数据和责任不会。", "当软件变得便宜，企业该为什么付费？")}
for k, (n, name, line, q) in CH.items():
    page(k, f'<div class="ch"><b>{n}</b><span>{name}</span></div>\n<p class="big">{line}</p>\n<p class="qline">{q}</p>\n<aside>{name}。</aside>', "grad chap")

# ---------- 价值落差 ----------
dots = dot_multiples([(88, "在至少一个职能使用 AI", False), (62, "至少在试验智能体", False), (39, "AI 对利润有贡献\n报告有任何 EBIT 影响", False),
                      (23, "规模化部署智能体\n至少一个职能", False), (6, "AI 高绩效企业\nEBIT 5% 以上来自 AI", True)], w=1060, cell=16, gap=5)
page("value", f'''<h2 class="epi">用上 AI 的企业很多，见到回报的很少</h2>
<p class="ans">每 100 家企业里，88 家已经在用 AI，只有 6 家拿到了显著回报。拉开差距的，是<b>工作方式有没有跟着 AI 一起改</b>。</p>
<div class="stage"><div class="figs" style="grid-template-columns:1.62fr 1fr;">
<div class="fig"><h4>每 100 家受访企业中</h4><p class="u">每个方阵代表 100 家企业，着色部分为符合条件的企业数，2025</p>{dots}
<p class="src"><b>来源</b>McKinsey《The state of AI in 2025: Agents, innovation, and transformation》，2025 年 11 月。</p></div>
<div class="fig dark"><h4>高绩效企业做对了什么</h4><p class="u">表示“已从根本上重新设计工作流程”的比例</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px;">
{ring(75, "≈3/4", "AI 高绩效企业", "重新设计流程", color="url(#g-teal)", size=230, track="rgba(255,255,255,.1)", text="#fff")}
{ring(25, "≈1/4", "其他企业", "重新设计流程", color="rgba(255,255,255,.45)", size=230, track="rgba(255,255,255,.1)", text="#fff")}
</div>
<p style="margin:10px 0 0;font-size:19px;line-height:1.7;color:rgba(255,255,255,.82);">czon 的落地方法从流程出发：先找到一项业务里最费人的环节，把它重新设计成“人交代、智能体办、人确认”。</p>
<p class="src"><b>注</b>高绩效企业约占受访者 6%。</p></div>
</div></div>
<aside>普及与回报的落差。5 个方阵从左到右读；右侧讲高绩效企业的共同点，以及 czon 的落地方法。</aside>''')

# ---------- 趋势与淘汰 ----------
page("trend", f'''<h2 class="epi">智能体会成为企业软件的标配，也会淘汰一大批项目</h2>
<p class="ans">Gartner 预测四成以上智能体项目会在 2027 年底前被取消，原因是成本、价值和风险。czon 的每一项设计，都对着这三个原因。</p>
<div class="stage"><div class="figs" style="grid-template-columns:1.3fr 1fr;">
<div class="fig"><h4>标配化与淘汰同时发生</h4><p class="u">Gartner 预测</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;">
{ring(33, "33%", "含智能体能力的企业软件", "2028 年｜2024 年不足 1%", size=250)}
{ring(15, "15%", "由智能体自主做出的日常决策", "2028 年｜2024 年为 0", color="url(#g-teal)", size=250)}
{ring(40, "40%+", "智能体项目将被取消", "2027 年底前", color=ORANGE, size=250, track="rgba(194,65,12,.1)")}
</div>
<p class="src"><b>来源</b>Gartner 新闻稿，2025-06-25；《Top Strategic Technology Trends for 2025: Agentic AI》。</p></div>
<div class="fig"><h4>项目被叫停的三个原因，czon 怎样应对</h4><p class="u">原因来自 Gartner；应对为 czon 的产品设计</p>
<div class="pairs">
<div class="pr"><div class="p"><b>成本失控</b>试点时看不出的调用与运维成本</div><div class="ar">→</div><div class="s"><b>额度与用量</b>部门、个人月度额度，用多少一目了然</div></div>
<div class="pr"><div class="p"><b>价值不清</b>找不到可衡量回报的环节</div><div class="ar">→</div><div class="s"><b>从高频场景起步</b>试点前先定好节省工时、减少差错的指标</div></div>
<div class="pr"><div class="p"><b>风险管不住</b>权限、审计、人工确认缺位</div><div class="ar">→</div><div class="s"><b>权限与边界</b>按角色取数，对外与涉账动作等人确认</div></div>
</div></div>
</div></div>
<aside>三个圆环：两个是“标配化”，一个是“淘汰”。右侧把淘汰原因逐一对应到 czon 的设计。</aside>''')

# ---------- 口径决定准确率 ----------
page("context", f'''<h2 class="epi">回答准不准，取决于口径和语义，换模型的作用有限</h2>
<p class="ans">同一组企业数据问题，补上业务语义，正确率从 16% 升到 54%；按定义好的口径计算，接近全对。czon 把口径写进技能，走的正是这条路。</p>
<div class="stage"><div class="figs" style="grid-template-columns:1.25fr 1fr;">
<div class="fig"><h4>让 AI 回答企业数据库里的问题，正确率如何一步步提升</h4><p class="u">%，同一组业务问题</p>{waterfall()}
<p class="src"><b>来源</b>data.world 2023 年 Text-to-SQL 基准研究（16%、54%）；dbt Labs 2026 年语义层测试（语义层覆盖的问题接近全对）。转引自 KnowFlow，2026-11。</p></div>
<div class="fig"><h4>czon 的做法：先定口径，再去查数</h4><p class="u">指标卡由业务部门确认后发布</p>
<div class="mock" style="flex:none;margin-top:4px;">
<div class="top"><span class="ttl" style="margin:0;">指标 · 毛利率</span><span class="sp"></span><span class="pill">第 3 版</span><span class="st done">财务部已确认</span></div>
<div style="padding:14px 20px 16px;"><table class="tbl" style="font-size:16px;">
<tr><th style="width:90px;">公式</th><td>（收入 − 成本）÷ 收入</td></tr><tr><th>收入</th><td>不含税，扣除退货与折让</td></tr>
<tr><th>成本</th><td>实际成本：料 + 工 + 费</td></tr><tr><th>期间</th><td>按开票日期；未结账月份标“预估”</td></tr></table></div></div>
<p class="qt" style="margin-top:16px;font-size:18px;">直接写 SQL 出错时，给出的是一个看着像对的数；按口径计算，算不出就会直接报错。<cite>dbt Labs 测试结论</cite></p></div>
</div></div>
<aside>瀑布图：16% → +38 个百分点 → +46 个百分点 → 接近全对。右侧是 czon 的指标卡。</aside>''')

# ---------- 四类错误与防线 ----------
rows = [("条款被切碎", "文档切块入库，只取回一段，回答缺了一半条件", "整节读取，引用原文", "先看目录、按章节读全文；回答里的引用只能指向实际取回的原文"),
        ("叫法对不上", "员工说“报销”，制度里写“费用核销”，资料找不到", "同义词与术语表", "现场叫法、俗称、编码写进知识卡，检索时自动对照"),
        ("引了旧版本", "制度改了三版，智能体还在引用已废止的版本", "版本与生效管理", "每条知识标明版本、生效日期和负责人，过期自动下架"),
        ("口径没有定", "同一个问题问两遍，算出两个数，都像是对的", "口径写进技能", "指标由业务部门确认后发布，按口径计算，结果可追溯")]
body = ''.join(f'<div class="pr"><div class="p"><b>{a}</b>{b}</div><div class="ar">→</div><div class="s"><b>{c}</b>{d}</div></div>' for a, b, c, d in rows)
page("fails", f'''<h2 class="epi">智能体在企业里答错，多半错在上下文</h2>
<p class="ans">资料没取全、叫法对不上、版本用错、口径没定，这四种错误换更强的模型多半照样会犯。czon 在每一处都设了一道防线。</p>
<div class="stage"><div class="fig" style="padding:22px 40px;">
<div class="pairs"><div class="pr" style="padding:0 0 8px;"><div class="hd">常见错误</div><div></div><div class="hd">czon 的防线</div></div>{body}</div>
</div></div>
<p class="src-note"><b>参考</b>错误类型归纳参考 KnowFlow《我们为什么在 DeepSeek Harness 上做企业级私有化 Harness》，2026-11。</p>
<aside>左边是错误，右边是 czon 的机制。</aside>''')

# ---------- 五层地基 ----------
L5 = [("AI 应用", "对话 · 问答 · 办事", "czon 智能体", "员工从任意入口交代任务", "top"),
      ("业务语义", "客户 · 订单 · 合同 · 审批关系", "技能中的业务对象", "从业务系统中抽取，写进技能", ""),
      ("知识与口径", "制度 · SOP · 指标 · 历史异常", "知识卡与指标卡", "有版本、有负责人、可下架", ""),
      ("数据治理", "主数据 · 数据质量 · 责任人", "就绪度评估", "开工前先看底子，缺什么写进报告", ""),
      ("业务系统", "ERP · MES · WMS · CRM · OA", "系统连接技能", "直接读写，数据不迁移", "core")]
lay = ""
for a, b, c, d, cls in L5:
    lay += f'''<div class="lrow {cls}"><div class="lnm"><b>{a}</b><span>{b}</span></div><div class="lcz"><b>{c}</b><span>{d}</span></div></div>'''
page("iceberg", f'''<h2 class="epi">可靠的智能体，要建在五层地基上</h2>
<p class="ans">多数方案只画了最上面的应用层，下面四层才是真正的工作量。czon 在每一层都有对应的能力，底子不足的部分，开工前就会说清楚。</p>
<div class="stage"><div class="l5">
<div class="lhd"><span>企业 AI 的五层</span><span>czon 在这一层做什么</span></div>{lay}
<div class="lside"><b>自下而上建设</b><span>底子不行，上面做得越多，后面返工越多</span></div>
</div></div>
<aside>五层结构，右列为 czon 的对应能力。</aside>''')

# ---------- 外壳的作用 ----------
def delta(v, unit, lab, note):
    return uniq(f'''<div class="dl"><div class="dv">{v}<small>{unit}</small></div><div class="dk">{lab}</div><div class="dn">{note}</div>
<svg viewBox="0 0 220 60"><path d="M0 52 C 60 50, 110 40, 150 24 S 200 6, 220 4" fill="none" stroke="url(#g-teal)" stroke-width="4" stroke-linecap="round"/>
<defs><linearGradient id="g-teal" x1="0" x2="1"><stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{V2}"/></linearGradient></defs></svg>''') + '</div>'
page("harness", f'''<h2 class="epi">同一个模型，换一层“外壳”，效果就不一样</h2>
<p class="ans">Google 开源的 Harness2 不改模型，只优化模型外面的提示、记忆、工具和任务分配，专业任务就有两位数的提升。czon 的技能、口径和工具策略，正属于这一层。</p>
<div class="stage"><div class="figs" style="grid-template-columns:1.25fr 1fr;">
<div class="fig"><h4>只优化外壳一步，相对基础版本的提升</h4><p class="u">模型：GLM-5、Gemini 3.5 Flash；注意单位不同</p>
<div class="dls">{delta("+11.5", "分", "办公任务基准", "得分提升")}{delta("+11.8", "个百分点", "法律任务", "通过率提升")}{delta("+4.5", "分", "专业任务基准", "得分提升")}</div>
<p class="src"><b>来源</b>Google Research 开源项目 Harness2（Apache 2.0）单步优化实测，据公众号文章《谷歌开源 Harness2：不训模型，自动进化智能体外壳》，2026-11-24。</p></div>
<div class="fig"><h4>“外壳”的五个部分，在 czon 里是什么</h4><p class="u">模型之外的运行层</p>
<div class="pairs">
<div class="pr" style="padding:12px 0;"><div class="p"><b>提示与规则</b></div><div class="ar">→</div><div class="s"><b>技能卡</b>触发条件、规则、边界</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>上下文</b></div><div class="ar">→</div><div class="s"><b>知识卡 · 指标卡</b>有效版本、计算口径</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>工具</b></div><div class="ar">→</div><div class="s"><b>工具策略</b>能调什么、何时等人确认</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>记忆与经验</b></div><div class="ar">→</div><div class="s"><b>技能迭代</b>调用记录、人工改写率</div></div>
<div class="pr" style="padding:12px 0;"><div class="p"><b>任务分配</b></div><div class="ar">→</div><div class="s"><b>内核调度</b>多会话并行、可中断</div></div>
</div></div>
</div></div>
<aside>证据：外壳对效果的影响。czon 的价值正在这一层：模型可以换，外壳是企业自己的资产。</aside>''')

# ---------- 场景优先级 ----------
pts = [("订单交期", 62, 90, 40, True), ("物料齐套", 80, 76, 46, True), ("经营分析", 90, 58, 36, True),
       ("仓储库存", 80, 34, 30, False), ("采购供应", 60, 55, 30, False), ("生产计划", 32, 84, 38, False),
       ("质量管理", 26, 64, 30, False), ("生产执行", 40, 46, 28, False), ("设备管理", 56, 30, 24, False)]
page("priority", f'''<h2 class="epi">第一个场景，选价值高、数据已经就绪的那一个</h2>
<p class="ans">我们用两把尺子给场景排序：业务价值看频次、耗时和影响，数据就绪度看数据在不在系统里、口径定没定。右上角的场景，最适合先做。</p>
<div class="stage"><div class="figs" style="grid-template-columns:1.55fr 1fr;">
<div class="fig" style="padding-bottom:14px;"><h4>制造企业九类岗位场景的优先级</h4><p class="u">气泡大小 = 发生频次；位置为一家典型离散制造企业的评估示意</p>{bubble_matrix(pts)}</div>
<div class="fig dark"><h4>政策也在给出方向</h4><p class="u">国资委公布的央企 AI 高价值场景</p>
<div style="display:flex;align-items:baseline;gap:14px;margin:8px 0 4px;"><span class="stat" style="font-size:88px;">100</span><span style="font-size:20px;color:rgba(255,255,255,.75);">项场景　2025 年 40 项 + 2026 年 60 项</span></div>
<div style="display:flex;height:46px;border-radius:10px;overflow:hidden;margin:18px 0 10px;font-size:17px;font-weight:700;">
<div style="flex:42;background:linear-gradient(90deg,{TEAL},{V1});display:flex;align-items:center;padding-left:14px;">42</div>
<div style="flex:28;background:rgba(255,255,255,.28);display:flex;align-items:center;padding-left:12px;">28</div>
<div style="flex:30;background:rgba(255,255,255,.1);display:flex;align-items:center;padding-left:12px;color:rgba(255,255,255,.7);">30</div></div>
<div class="legend" style="color:rgba(255,255,255,.75);"><span><i style="background:{TEAL}"></i>制造业可直接复用</span><span><i style="background:rgba(255,255,255,.4)"></i>轻度适配</span><span><i style="background:rgba(255,255,255,.15)"></i>暂不适用</span></div>
<p style="margin:22px 0 0;font-size:19px;line-height:1.7;color:rgba(255,255,255,.82);">名单能缩小范围，但起点要按自己的数据和系统来定：同样是“审图”，电路图查连接关系，机械图查尺寸公差。</p>
<p class="src"><b>来源</b>国务院国资委，2025、2026 年世界人工智能大会发布；分档据小红书 @工厂新知局 专家筛选，2026-12。</p></div>
</div></div>
<aside>场景优先级矩阵为 czon 的评估方法，位置为示意。右侧为政策背景。</aside>''')

# ---------- 软件价值迁移 ----------
seats = '<svg viewBox="0 0 560 250" font-family="Arial,PingFang SC,Microsoft YaHei">'
for i in range(30):
    x, y = 6 + (i % 10) * 26, 20 + (i // 10) * 30
    seats += f'<rect x="{x}" y="{y}" width="18" height="18" rx="9" fill="#9C97AE" fill-opacity=".5"/>'
seats += '<text x="130" y="150" text-anchor="middle" font-size="44" font-weight="bold" fill="#5D5873">30 席</text><text x="130" y="176" text-anchor="middle" font-size="15" fill="#9C97AE">30 名客服各一个账号</text>'
seats += '<path d="M282 70 H326" stroke="#5B2BC9" stroke-width="3"/><path d="M326 62 l12 8 l-12 8z" fill="#5B2BC9"/>'
for i in range(5):
    seats += f'<rect x="{360 + i * 30}" y="22" width="22" height="22" rx="6" fill="url(#g-main)"/>'
seats += '<rect x="360" y="56" width="18" height="18" rx="9" fill="#5B2BC9"/><text x="386" y="70" font-size="14" fill="#5D5873">+1 名监督经理</text>'
seats += '<text x="440" y="150" text-anchor="middle" font-size="44" font-weight="bold" fill="#5B2BC9">6 席</text><text x="440" y="176" text-anchor="middle" font-size="15" fill="#9C97AE">5 个智能体走接口，不占账号</text>'
seats += '<text x="0" y="230" font-size="17" fill="#1B1630">订阅软件毛利率通常在 <tspan font-weight="bold" fill="#5B2BC9">70%–90%</tspan>，按席位收费的前提是“操作者是人”。</text>'
seats = uniq(seats + '<defs><linearGradient id="g-main" x1="0" x2="1"><stop offset="0" stop-color="#5B53D9"/><stop offset="1" stop-color="#7232DF"/></linearGradient></defs></svg>')
page("economics", f'''<h2 class="epi">智能体时代，企业为软件付费的理由变了</h2>
<p class="ans">当操作者变成智能体，按席位收费、靠界面锁定的逻辑会松动。真正值钱的是<b>数据、规则和有人负责的落地</b>，这也是知远驭盛提供价值的地方。</p>
<div class="stage"><div class="figs c2e">
<div class="fig"><h4>操作者变成智能体后，席位的算术就变了</h4><p class="u">示例：一个客服团队部署智能体前后的账号数</p>{seats}
<p class="src"><b>来源</b>公众号「架构师之道」《当写代码变得便宜，软件行业会发生什么》，2026-12。</p></div>
<div class="fig"><h4>知远驭盛的价值放在代码之外</h4><p class="u">企业与我们合作，得到的是什么</p>
<div class="pairs">
<div class="pr"><div class="p"><b>开源内核</b>代码公开，企业随时可以带走</div><div class="ar">→</div><div class="s"><b>不锁定</b>不按席位收费，数据留在企业</div></div>
<div class="pr"><div class="p"><b>驻场落地</b>懂业务的团队在现场调通</div><div class="ar">→</div><div class="s"><b>有人负责</b>效果验证与后续支持</div></div>
<div class="pr"><div class="p"><b>技能与口径共建</b>把经验和规则写成资产</div><div class="ar">→</div><div class="s"><b>属于企业</b>人员变动，能力不流失</div></div>
</div>
<p class="qt" style="margin-top:14px;font-size:18px;">代码可以被生成，但责任、信任和系统记录不能。<cite>《当写代码变得便宜，软件行业会发生什么》</cite></p></div>
</div></div>
<aside>左边是行业变化的证据，右边是知远驭盛的合作方式。</aside>''')

# ---------- 就绪度评估 ----------
page("ready", f'''<h2 class="epi">先看清底子，再上智能</h2>
<p class="ans">项目开始前，我们用一周左右做就绪度评估，五个维度逐项打分。底子不足就直说，先补底子；该信息化团队做的事，不塞进一个 AI 项目。</p>
<div class="stage"><div class="figs" style="grid-template-columns:1fr 1.15fr;">
<div class="fig" style="align-items:center;"><h4 style="align-self:flex-start;">就绪度评估（示例）</h4><p class="u" style="align-self:flex-start;">某离散制造企业，5 分制</p>
{radar(["数据", "口径", "权限", "知识", "价值"], [([4, 4, 4, 3.5, 4], V1, False, "试点门槛"), ([3.5, 2, 2.5, 1.5, 4.5], V2, True, "现状")])}
<div class="legend"><span><i style="background:{V2}"></i>现状</span><span><i style="background:none;border:2px dashed {V1};"></i>试点门槛</span></div></div>
<div class="fig"><h4>评估看什么，交付什么</h4><p class="u">示例企业的主要发现</p>
<div class="pairs">
<div class="pr" style="padding:13px 0;"><div class="p"><b>数据　3.5</b>订单、库存在 ERP；工时在 Excel</div><div class="ar">→</div><div class="s"><b>接入清单</b>先接 ERP、WMS</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>口径　2.0</b>毛利有三种算法</div><div class="ar">→</div><div class="s"><b>指标卡</b>财务确认后发布</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>权限　2.5</b>系统权限与岗位不一致</div><div class="ar">→</div><div class="s"><b>角色映射表</b>按岗位授权技能</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>知识　1.5</b>SOP 多版本并存</div><div class="ar">→</div><div class="s"><b>知识卡模板</b>标版本与负责人</div></div>
<div class="pr" style="padding:13px 0;"><div class="p"><b>价值　4.5</b>齐套排查每周耗时 10 小时以上</div><div class="ar">→</div><div class="s"><b>首个试点</b>物料齐套</div></div>
</div></div>
</div></div>
<aside>就绪度评估：雷达图为示例企业，数据为示意。</aside>''')

# ---------- 落地节奏 ----------
page("start", f'''<h2 class="epi">先跑通一件事，再改变一群人</h2>
<p class="ans">从评估到首个试点上线，大约三个月。每个阶段都有明确的交付物，用真实数据验证后，再决定往哪些岗位扩展。</p>
<div class="stage"><div class="fig" style="padding:30px 36px 20px;"><h4>典型落地节奏</h4><p class="u">周，以评估结果为准</p>
{gantt([("诊断", "系统、数据、权限摸底", 1, 2, "就绪度评估报告", "url(#g-teal)"),
        ("技能", "规则与口径写成技能", 2, 5, "首批技能 · 指标卡", "url(#g-main)"),
        ("试点", "真实业务全程跑通", 5, 10, "效果记录 · 工时与差错对比", "url(#g-main)"),
        ("推广", "按效果扩展岗位", 10, 12, "推广计划", "rgba(91,43,201,.45)")])}
<p class="src"><b>说明</b>◆ 为阶段验收点。实施团队驻场，使用企业真实数据调试和验证。</p></div></div>
<aside>甘特图：四个阶段与交付物。周期为典型示意。</aside>''')
print("ok")
