#!/usr/bin/env python3
"""驻场工程页 v3：原样复刻参考页（HTML 结构与样式文件原封不动），只换文字、logo、图片和链接。

源文件：scripts/src/oa_fde.html（网页存档的静态页面，已去掉脚本）
样式：docs/web/v3/css/（原样式，去掉了专有字体的 @font-face）
输出：docs/web/v3/fde.html
用法：python3 scripts/web_oa_fde.py
后续一点一点改：只改下面的 T（文字对照）、FOOT（页脚）、IMG（图片）、LOGO（客户 logo）、PANEL（切换区的画面）。
"""
import html
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import web_home_preview3 as h3  # noqa: E402
import web_home_preview5 as h5  # noqa: E402
import web_pages_preview as wp  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "scripts" / "src" / "oa_fde.html"
OUT = ROOT / "docs" / "web" / "v3" / "fde.html"
BOOK = "../book-fde/"
GH = "https://github.com/xi-pengfei/czon_agent"

# ---------- 文字对照：原文（解码后、去首尾空白）→ 中文 ----------
T = {
    "Skip to main content": "跳到正文",
    "Why OpenAI": "企业版", "Products": "轻量版", "Solutions": "六项基础能力", "Resources": "典型场景",
    "Customers": "驻场工程", "Pricing": "信创与开源",
    "Try OpenAI": "下载轻量版", "Contact sales": "预约演示",
    "Event": "新", "OpenAI forum": "产品理念",
    "“Work at the Frontier: Forward Deployed Engineering at OpenAI”": "“AI Native 组织：从个体使用 AI，走向组织的能力”",
    "Watch now": "阅读", "(opens in a new window)": "（在新窗口打开）",
    # 首屏
    "Forward Deployed Engineering": "驻场工程",
    "Our FDEs embed with your team, observe your workflows, and drive transformation opportunities to make AI solutions reliable and scalable across your business.":
        "驻场工程师进驻你的团队，观察你的工作流程，推动变革机会落地，让 AI 方案在整个企业里稳定可靠、可以推广。",
    "Contact FDE": "联系驻场工程师", "Watch the livestream": "阅读产品理念",
    # 三条要点
    "Intelligence is already here.\nPut it to work.": "智能已经就位。\n让它投入工作。",
    "Build as one team:": "作为一个团队共建：",
    "FDEs work alongside you to bring AI into production, connecting your systems and context with testing and security.":
        "驻场工程师和你一起把 AI 做进生产环境，连接你的系统与业务上下文，同时做好测试与安全。",
    "Build at the frontier:": "在平台边界上共建：",
    "For challenges beyond today’s models, FDEs work directly with OpenAI’s Product and Research teams to extend their capabilities.":
        "遇到平台现有能力解决不了的难题，驻场工程师直接和知远驭盛的产品与研发团队一起，扩展平台的能力。",
    "Build for tomorrow:": "为明天共建：",
    "FDEs equip your team with the tools and expertise to keep building and expand AI adoption.":
        "驻场工程师把工具和经验交给你的团队，让团队能继续建设，并扩大 AI 的使用范围。",
    # 成果
    "We start with the outcome and do what it takes to get there": "从结果出发，为达成结果做该做的一切",
    "Our engineers learn how your business works and build alongside your team. We work directly with OpenAI’s Product and Research teams where needed to get something useful into people’s hands, then make what works repeatable.":
        "驻场工程师先弄清你的业务如何运转，再和你的团队一起建设。需要时直接联动知远驭盛的产品与研发团队，尽快把有用的东西交到员工手里，再把有效的做法变成可复用的能力。",
    "Bring us your challenge": "说说你的难题",
    "Map your processes": "梳理工作流程",
    "We start where your business is today and build for tomorrow. Our FDEs sit alongside your experts to envision the transformation needed to achieve your goals.":
        "从你今天的业务出发，为明天建设。驻场工程师和你的业务骨干坐在一起，规划实现目标所需的变革。",
    "Define success": "约定成功标准",
    "Define the business value you want to create, from lowering costs, saving time, improving customer experience, or growing revenue.":
        "明确你想创造的业务价值：降低成本、节省时间、改善客户体验，或者增加收入。",
    "Prove it in production": "在生产中验证",
    "Put a useful system in people's hands quickly, learn from real use, and improve it with each iteration.":
        "尽快把可用的系统交到员工手里，从真实使用中学习，每一轮迭代都有改进。",
    "Scale what works": "推广有效做法",
    "Package proven workflows, domain expertise, and integrations into reusable capabilities shared across your teams.":
        "把验证有效的流程、业务经验和系统连接，打包成团队共享、可复用的能力。",
    # 开发并交付
    "Build and ship with OpenAI": "和知远驭盛一起开发并交付",
    "A typical engagement starts with the outcome and we build the path to get there.": "一次典型的合作从结果出发，一起搭建实现路径。",
    "Discover": "发现",
    "Work alongside the people who know your business. Find a consequential workflow, understand what holds it back, and agree on what better looks like.":
        "和最懂业务的人一起工作。找到一项影响重大的工作流程，弄清它卡在哪里，约定怎样才算更好。",
    "Prototype": "原型",
    "Build the critical path using your data, systems, and business context. Put an early solution in the hands of the people who will use it, and learn together.":
        "用你的数据、系统和业务上下文搭建关键路径。把早期方案交给真正会用它的人，一起学习改进。",
    "Validate": "验证",
    "Evaluate representative tasks and difficult exceptions. Make quality, reliability, and human review part of the system from the beginning.":
        "用有代表性的任务和棘手的例外情况来评估。从一开始就把质量、可靠性和人工复核做进系统。",
    "Go live": "上线",
    "Connect the solution to your operating environment. Establish permissions, monitoring, and clear responsibilities so your teams can use it with confidence.":
        "把方案接入你的生产环境。设好权限、监控和清晰的职责，让团队放心使用。",
    "Scale": "推广",
    "Help your team extend what works. Build reusable capabilities, share the knowledge to improve them, and work with partners where the next stage calls for it.":
        "帮助你的团队扩展有效的做法。建设可复用的能力，共享改进它们的经验，下一阶段需要时与合作伙伴协作。",
    # 客户
    "Who we are working with": "典型场景",
    "“Together, OpenAI’s technology know-how and T‑Mobile’s customer savvy are completely revolutionizing how customer love is delivered across our industry”":
        "“AI 预读合同、入库记录与资金日报，管理者只做最后的判断。”",
    "Mike Sievert, CEO of T‑Mobile": "付款审批　决策简报",
    "55%": "40 → 2", "Of customer chats are handled without a human handoff, freeing care teams to focus on complex issues.":
        "分钟，每笔付款审批所需时间；依据由 AI 整理成决策简报，管理者同意、退回或追问一步完成。",
    "Learn more": "了解更多",
    "6×": "27 → 5", "Customer engagement and up to 70% less chemical use": "夜间事项由 AI 先处理，只有 5 件需要本人决定",
    "80%": "07:30", "Accuracy achieved by BBVA’s credit-risk system": "供应链早报每天送达，四项技能串联核查交期风险",
    "50%": "3 / 3", "Higher tax-return throughput with up to 97% drafting accuracy": "项目周会上的承诺，到期全部核验闭环",
    "15,000": "42 人", "Systems to modernize and secure": "各用本人账号运行应收提醒，只看本人负责的客户",
    # 平台
    "The platform behind the progress": "支撑进展的平台",
    "FDE brings OpenAI’s models, reusable engineering, and a direct connection to product and research. We adapt proven approaches where they fit and build what’s needed around your goals, systems, and workflows.":
        "驻场工程带来 czon 企业版、可复用的工程积累，以及与产品研发的直接连接。合适的地方沿用验证过的做法，其余围绕你的目标、系统和工作流程按需建设。",
    "Talk to our team": "联系驻场团队",
    "Workflow automation": "工作流程自动化",
    "Disconnected systems and manual handoffs slow down customer service and internal operations.":
        "系统之间互不连通、靠人工衔接，拖慢了客户服务和内部运转。",
    "OpenAI Presence": "czon 自动任务",
    "connects AI agents to your systems and policies to handle conversations and tasks, with testing, access controls, and human oversight.":
        "以员工本人身份把智能体连接到你的系统和制度，处理沟通与任务，配有测试、权限控制和人工确认。",
    "Enterprise context": "企业上下文",
    "Business knowledge is scattered across systems, documents, and teams. Context Layer gives agents access to your data, definitions, and expertise through a shared foundation teams can improve and reuse across workflows.":
        "业务知识分散在各个系统、文档和团队里。czon 知识库通过一个共享的底座，让智能体用上你的数据、口径定义和经验，团队可以在各个流程里持续改进、反复使用。",
    "Process discovery": "流程梳理",
    "Understanding how work happens across apps and systems takes time. Turn workflow recordings into process maps that show where teams can simplify steps, reduce rework, or automate tasks.":
        "弄清工作在各个应用和系统之间如何流转，需要时间。把工作记录整理成流程图，看清哪些步骤可以简化、哪些返工可以减少、哪些任务可以自动化。",
    "Code modernization": "信创迁移",
    "Technical debt takes engineering time away from new developments. Reusable Codex workflows help teams understand legacy systems, plan migrations, and make changes engineers can review and test against existing behavior.":
        "老旧系统占用了本该用于新建设的工程时间。可复用的 czon 技能帮助团队读懂既有系统、规划向信创环境的迁移，所做的改动工程师都可以对照原有行为审查和测试。",
    # 推荐
    "Guide": "产品理念", "The Deployment Gap": "AI Native 组织",
    "Explore what it takes for a faster AI-assisted task to bring a business decision forward.":
        "AI 进入企业以后，工作如何发起、由谁执行、谁来负责、如何管理。从个体使用 AI，走向组织的能力。",
    "Get the guide": "阅读产品理念",
    # 探索更多
    "Explore more": "探索更多",
    "What FDE means at OpenAI: How we solve enterprise customer problems": "czon 企业版：成长型组织的 AI Native 企业平台",
    "Inside OpenAI’s FDE role": "czon 轻量版：10 人以下团队的 AI 工作台",
    "Engineering Leadership": "产品",
    "Building self-improving tax agents with Codex": "AI Native 组织的六项基础能力",
    "Technical Blog": "能力",
    "A conversation with Colin Jarvis, Head of Forward Deployed Engineering at OpenAI": "从一线到管理层的典型场景",
    "Altimeter": "场景",
    "OpenAI’s high-stakes, high-touch push to make AI work for business": "信创与开源：每一层都可以选国产",
    "CIO Journal": "信创",
    "Introducing OpenAI Presence": "AI Native 组织：从个体使用 AI，走向组织的能力",
    "Double-clicking on why forward deployed engineers will be key for agentic AI with OpenAI’s Colin Jarvis": "czon 轻量版源码",
    "The Edge Singapore": "GitHub",
    "OpenAI’s tax agent learns from experts": "AI Native 组织常用术语",
    "The Neuron": "术语",
    # 常见问题
    "FAQ": "常见问题",
    "What does an OpenAI Forward Deployed Engineer (FDE) do?": "知远驭盛驻场工程师（FDE）是做什么的？",
    "OpenAI Forward Deployed Engineers work with your team to understand important workflows, connect relevant information and systems, build and evaluate solutions, and help bring them into production. We pair hands-on OpenAI engineering with your team’s domain expertise.":
        "知远驭盛驻场工程师和你的团队一起，弄清重要的工作流程，连接相关的信息与系统，搭建并评估方案，帮助它进入生产环境。驻场工程师的动手能力，配上你的团队的业务经验。",
    "What is DeployCo?": "驻场小组由哪些人组成？",
    "DeployCo is an enterprise-focused, standalone subsidiary of OpenAI. It works to bridge the gap between AI experimentation and full-scale corporate production by embedding technical teams directly into enterprise businesses.":
        "一个试点通常由一名全程驻场的智能体工程师牵头，业务顾问与数据工程师各约半人，企业业务骨干每周投入约 4 小时。驻场小组直接进入企业现场，把 AI 从试验带到全面投产。",
    "How are DeployCo and OpenAI FDE connected?": "驻场工程和 czon 企业版是什么关系？",
    "OpenAI and OpenAI DeployCo work together to turn OpenAI technology into business value. OpenAI FDE connects customer engagements with OpenAI’s Product and Research teams, and DeployCo brings additional engineering and deployment capacity to support implementation at scale.":
        "驻场工程把 czon 企业版变成业务价值。驻场工程师把现场需求带回知远驭盛的产品与研发团队，czon 企业版提供六项基础能力，支撑规模化落地。",
    "Together, we help customers access the expertise and support suited to their transformation goals, from developing new capabilities to expanding successful deployments across their business.":
        "两者配合，帮助企业获得与变革目标相匹配的经验与支持，从建设新能力，到把成功的做法推广到整个企业。",
    "Do FDEs provide professional services?": "驻场工程是人力外包吗？",
    "No. FDEs are customer-facing engineers who work alongside professional service partners to solve problems at the frontier of AI.":
        "不是外包。驻场工程师是面向客户的工程师，和实施伙伴一起，解决平台边界上的难题。",
    "They work closely with your business, deployment partners, and OpenAI’s Product and Research teams.":
        "他们与你的业务团队、实施伙伴，以及知远驭盛的产品与研发团队紧密协作。",
    "If it can already be done with existing AI capabilities, an FDE typically isn’t needed.":
        "如果现有能力已经可以完成，通常不需要驻场。",
    "How is an FDE different from other go-to-market (GTM) roles?": "驻场工程师和售前、实施顾问有什么不同？",
    "FDEs complement the broader go-to-market (GTM) team with hands-on engineering where the path to production is still uncertain.":
        "在通往生产环境的路径还不清楚的地方，驻场工程师以动手的工程能力，补充售前与实施团队。",
    "They build alongside your team, testing approaches and taking solutions into production. When the work requires new capabilities, they collaborate directly with OpenAI’s Product and Research teams. Their focus is on delivering measurable business outcomes and making successful solutions easier to repeat.":
        "他们和你的团队一起建设，试验方法，把方案带进生产环境。需要新能力时，直接与知远驭盛的产品与研发团队协作。他们关注的是可度量的业务结果，以及让成功的方案更容易复制。",
    "What kinds of problems are a good fit?": "什么样的问题适合驻场？",
    "Problems that are a good fit for OpenAI FDE include:": "适合知远驭盛驻场工程的问题包括：",
    "An important part of your business is slow or costly, and the right AI approach isn’t clear:": "一项重要业务又慢又贵，合适的 AI 做法还不清楚：",
    "For example, shortening the cycle from a product design to something you can manufacture.": "例如，缩短从产品设计到可以投产的周期。",
    "Your use case demands more than today’s models reliably deliver:": "你的场景要求超出了现有能力能稳定做到的范围：",
    "For example, a customer-service voice agent needs to select the right tools and follow complex instructions accurately enough for production.":
        "例如，审批助手需要同时核对合同、入库记录与资金日报，并且准确到足以投入生产。",
    "The same valuable problem keeps recurring across teams:": "同一个有价值的问题，在多个团队反复出现：",
    "For example, engineering teams each build their own AI debugging tools, creating custom systems that are difficult to maintain and extend.":
        "例如，各个部门各自做自己的 AI 小工具，形成难以维护和扩展的定制系统。",
    "Strong engagements have a clear business objective, engaged domain experts, access to the relevant systems, and a practical way to measure progress.":
        "好的合作具备清晰的业务目标、投入的业务骨干、相关系统的访问权限，以及切实可行的衡量方式。",
    "How does customer work inform OpenAI’s products and research?": "客户现场的工作如何反哺产品？",
    "Customer deployments show us what works in practice and where models or products still fall short. FDEs bring those learnings to our product and research teams, helping turn successful approaches into reusable capabilities and real-world challenges into areas for improvement.":
        "客户现场的部署能看出哪些做法真正有效、平台还有哪些不足。驻场工程师把这些经验带回产品与研发团队，把成功的做法变成可复用的能力，把现场的难题变成改进的方向。",
    "How do you measure success?": "怎样衡量是否成功？",
    "At the start, we define a measurable operational outcome with your team (such as turnaround time, quality, throughput, or manual effort). We then test the system on representative work and against the requirements for production.":
        "开始时，和你的团队一起约定一个可度量的运营结果（例如处理时长、质量、吞吐量或人工投入），再用有代表性的工作，对照生产要求测试系统。",
    "What happens after launch?": "上线以后怎么办？",
    "After the launch, OpenAI FDE sets up your team to own the newly-developed capability.": "上线以后，驻场工程师让你的团队接手新建成的能力。",
    "We also equip your team with the knowledge to improve and extend it. OpenAI and qualified partners can provide continued support and expansion.":
        "同时把改进和扩展它的知识交给你的团队。知远驭盛和合格的合作伙伴可以继续提供支持与扩展。",
    "How can I become a FDE?": "需要多长时间？",
    "To become an OpenAI FDE you need to be passionate about solving hard problems and be technically skilled. FDEs come from varied backgrounds from generalists to domain experts and excel in their respective fields.":
        "就绪度评估约 1 周，首个场景从启动到上线约 3 个月。",
    "Interested in joining?": "想先了解一下？", "Explore open roles": "预约演示",
    # 收尾
    "Choose the workflow. We’ll build the path.": "选定一项工作流程，驻场团队来搭建路径。",
    "Bring your hardest problem. We’ll bring our engineers.": "带上你最难的问题，驻场工程师随后就到。",
    "Get OpenAI for Business updates": "获取 czon 企业版动态",
    "Product updates, practical guides, upcoming events, and more.": "产品更新、实践指南、近期活动等。",
    "Email address\xa0*": "电子邮箱 *",
    "By subscribing, you agree to receive emails from OpenAI. You can unsubscribe at any time. Read our": "订阅即表示同意接收知远驭盛的邮件，可随时退订。请阅读",
    "Privacy Policy": "隐私政策", "Subscribe": "订阅",
    "OpenAI © 2015–2026": "知远驭盛 © 2026", "Manage Cookies": "陕ICP备2026038840号", "English": "简体中文", "United States": "中国",
}

# ---------- 页脚：按原链接替换（None 表示删去这一项） ----------
FOOT_HEAD = {"Research": "产品", "Latest Advancements": "六项基础能力", "Safety": "方案", "Products": "资源", "API Platform": "源码",
             "Business": "驻场工程", "Developers": "版本", "Company": "公司", "Support": "支持", "More": "更多", "Terms & Policies": "条款"}
FOOT = {
    "/research/index/": ("czon 企业版", "../v2/enterprise.html"), "/research/": ("czon 轻量版", "../v2/lite.html"), "/signals/": None,
    "https://openai.com/index/introducing-gpt-6-2-astra-sol": ("数据主权", "../v2/capabilities.html#cap1"),
    "/index/introducing-gpt-6-1-sol/": ("身份与权限", "../v2/capabilities.html#cap2"),
    "/index/gpt-6-astra/": ("系统连接", "../v2/capabilities.html#cap3"), "/index/gpt-5-6/": ("决策支持", "../v2/capabilities.html#cap4"),
    "https://deploymentsafety.openai.com/": ("典型场景", "../v2/scenarios.html"), "/security-and-privacy/": ("驻场工程", "fde.html"),
    "/trust-and-transparency/": ("信创与开源", "../v2/xinchuang.html"),
    "https://chatgpt.com/": ("产品理念", "../deck-org/"), "https://chatgpt.com/business/": ("术语", "../glossary/"),
    "https://chatgpt.com/business/enterprise/": None, "https://chatgpt.com/business/education/": None, "https://chatgpt.com/codex/": None,
    "https://chatgpt.com/features/dots": None, "/products/release-notes/": None,
    "/api/": ("GitHub", GH), "https://platform.openai.com/login": None, "https://developers.openai.com/api/docs": None,
    "/business/": ("评估就绪度", "#faq"), "/solutions/": ("试点与验收", "#faq"), "/business/learn/": None, "/business/plugins/": None,
    "/business/customer-stories/": None, "/business/partners/": None, "/contact-sales/": ("预约演示", BOOK),
    "https://developers.openai.com/plugins": ("czon 企业版", "../v2/enterprise.html"), "https://developers.openai.com/api/docs/models": ("czon 轻量版", "../v2/lite.html"),
    "https://developers.openai.com/": None, "https://developers.openai.com/learn": None, "https://community.openai.com/": None,
    "/about/": ("知远驭盛", "../"), "/charter/": None, "/careers/": None, "/news/": None,
    "https://help.openai.com/": ("400 029 3718", "tel:4000293718"), "https://status.openai.com": ("工作日 9:00–18:00", "#"),
    "/stories/": None, "/academy/": None, "/supply/": None, "/live/": None, "/podcast/": None, "https://openai.com/news/rss.xml": None,
    "/policies/terms-of-use/": None, "/policies/": None, "/policies/privacy-policy/": ("隐私政策", "#"),
}

# ---------- 其他链接 ----------
LINKS = {
    "/": "../", "/business/": "../v2/index.html", "/business/customer-stories/": "fde.html", "/business/pricing/": "../v2/xinchuang.html",
    "https://forum.openai.com/public/events/work-at-the-frontier-forward-deployed-engineering-at-openai-vmimj73oz5": "../deck-org/",
    "https://www.youtube.com/watch?v=cBD7_R-Cizg&amp;feature=youtu.be": "../deck-org/",
    "/contact-sales/": BOOK, "https://www.t-mobile.com/news/business/t-mobile-launches-intentcx-with-openai": "../v2/scenarios.html#s1",
    "/index/john-deere-justin-rose/": "../v2/scenarios.html", "https://openai.com/index/bbva/": "../v2/scenarios.html#s2",
    "https://www.hitachi.com/en-us/press/hitachi-expands-its-work-with-openai-to-accelerate-ai-driven-modernization-and-cybersecurity/": "../v2/scenarios.html#s6",
    "/business/openai-presence/": "../v2/scenarios.html#s2", "https://openai.com/index/introducing-openai-presence/": "../deck-org/",
    "/business/learn/the-deployment-gap/": "../deck-org/",
    "/index/forward-deployed-engineering-means/": "../v2/enterprise.html",
    "https://newsletter.eng-leadership.com/p/inside-openais-forward-deployed-engineer": "../v2/lite.html",
    "/index/building-self-improving-tax-agents-with-codex/": "../v2/capabilities.html",
    "https://openai.com/index/building-self-improving-tax-agents-with-codex/": "../v2/capabilities.html",
    "https://www.wsj.com/cio-journal/openais-high-stakes-high-touch-push-to-make-ai-work-for-business-7f08b7d4": "../v2/xinchuang.html",
    "https://www.theedgesingapore.com/digitaledge/artificial-intelligence/double-clicking-why-forward-deployed-engineers-will-be-key": GH,
    "https://www.theneurondaily.com/p/watch-openais-tax-agent-learns-from-experts": "../glossary/",
    "https://openai.com/careers/search/?c=923a141e-ff07-478e-9039-1d4fdbd65588": BOOK,
    "https://openai.com/policies/privacy-policy/": "#",
}
# “探索更多”里第 3 条原链接是外部访谈（Altimeter），按文字定位
ALT_LINK = "../v2/scenarios.html"

# ---------- 客户 logo（遮罩图） ----------
LOGO = {"amgen_wordmark-solid.svg": "avic.svg", "john-deere_wordmark-solid.svg": "hollysys.svg", "tmobile-black_2x.png": "xjtu.png",
        "hp-official-site-logo.svg": "china-railway.svg", "bbva-resized__1_.svg": "avic.svg", "american-express_wordmark-solid.svg": "hollysys.svg",
        "morgan-stanley_wordmark-solid.svg": "xjtu.png", "thrive-holdings-current-lockup.svg": "china-railway.svg",
        "john-deere-logo-aligned.svg": "hollysys.svg", "thrive-holdings-current-logo-aligned.svg": "china-railway.svg",
        "hitachi-logo-aligned.svg": "avic.svg"}

LOGO_AR = {"avic.svg": (1, 1), "hollysys.svg": (217, 47), "xjtu.png": (324, 84), "china-railway.svg": (200, 230)}

# ---------- 图片 ----------
GRAD = ["radial-gradient(80% 80% at 70% 20%,#B9A3F5,transparent 70%),#EFEAFD", "radial-gradient(80% 80% at 30% 80%,#9FD8DE,transparent 70%),#ECF3F6",
        "linear-gradient(135deg,#E9E4FB,#F6F5F9)", "radial-gradient(70% 70% at 50% 50%,#CFC2F8,transparent 72%),#F5F3FA"]

# ---------- 切换区五个阶段的画面（原页为视频） ----------
def _arch(rows):
    return '<div class="arch">' + "".join(f'<div class="r{" core" if c else ""}"><span>{a}</span><div class="c">{"".join(f"<i>{x}</i>" for x in b)}</div></div>' for a, b, c in rows) + '</div>'


PANEL = [
    _arch([("第 1–2 周", ["岗位访谈", "系统与数据梳理", "就绪度评估"], True), ("交付", ["就绪度评估报告", "场景清单"], False)]),
    h3.PANELS[2], h3.PANELS[5], h3.PANELS[4],
    _arch([("第 10–12 周", ["相邻岗位", "维护人员培训"], False), ("交付", ["推广计划", "维护手册", "培训"], True)]),
]

EXTRA_CSS = r"""
:root{ --font-sans:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei","Helvetica Neue",Arial,sans-serif; }
html, body, button, input, h1, h2, h3, h4, p, a, span, li{ font-family:var(--font-sans)!important; }
.czv{ position:absolute; inset:0; border-radius:6px; background:rgba(0,0,0,.04); display:flex; align-items:center; justify-content:center; padding:5%; overflow:hidden; }
.czv > div{ width:100%; max-width:640px; background:#fff; border-radius:6px; padding:20px; box-shadow:0 0 0 1px rgba(0,0,0,.12); font-size:14px; letter-spacing:0; }
.czui{ align-items:flex-start; padding:6% 6% 0; } .czui .ui{ width:100%; max-width:none; zoom:.78; box-shadow:0 0 0 1px rgba(0,0,0,.12); }
.czhero{ position:absolute; inset:0; display:flex; align-items:flex-end; justify-content:center; }
.czhero .ui{ width:min(720px,90%); margin-bottom:-24px; box-shadow:0 30px 80px -30px rgba(33,16,88,.35),0 0 0 1px rgba(0,0,0,.12); }
.czlogo{ display:flex; align-items:center; gap:8px; font-size:17px; font-weight:600; color:#000; letter-spacing:-.01em; }
.arch{ width:100%; display:grid; gap:6px; font-size:13px; letter-spacing:0; }
.arch .r{ display:grid; grid-template-columns:84px 1fr; gap:8px; }
.arch .r > span{ display:grid; place-items:center; border-radius:6px; background:#fff; box-shadow:0 0 0 1px rgba(0,0,0,.12); color:rgba(0,0,0,.6); text-align:center; padding:6px; }
.arch .c{ display:grid; grid-template-columns:repeat(auto-fit,minmax(70px,1fr)); gap:6px; }
.arch .c i{ font-style:normal; display:grid; place-items:center; text-align:center; padding:8px 4px; border-radius:6px; background:#fff; box-shadow:0 0 0 1px rgba(0,0,0,.12); }
.arch .r.core > span, .arch .r.core .c i{ background:#000; color:#fff; box-shadow:none; }
"""
UICSS = h5.CSS[h5.CSS.index("/* 产品界面 */"):h5.CSS.index("/* 智能助手 */")]
EXTRA_CSS += ":root{ --violet:#5B2BC9; --line:#ECEAF2; --grey:#6B6782; --ink:#1B1630; --deep:#211058; --mist:#C9C3DF; --font:var(--font-sans); }\n" + UICSS + wp.PANEL_CSS

JS = r"""
(function(){
  // 开发并交付：五个阶段切换（原页交互：展开一项、显示对应画面）
  var acc = document.querySelector('[data-czacc]'); if(!acc) return;
  var btns = acc.querySelectorAll('button[aria-controls]'), media = document.querySelectorAll('[data-czmedia]');
  var ON = btns[0].nextElementSibling.className, OFF = btns[1].nextElementSibling.className;
  function show(k){
    btns.forEach(function(b,j){ var c = b.nextElementSibling, on = j===k;
      b.setAttribute('aria-expanded', on); c.className = on ? ON : OFF; c.setAttribute('aria-hidden', !on);
      if(on){ c.removeAttribute('inert'); b.setAttribute('disabled',''); } else { c.setAttribute('inert',''); b.removeAttribute('disabled'); } });
    media.forEach(function(m,j){ m.className = m.className.replace(/ ?(z-10 opacity-100|pointer-events-none z-0 opacity-0)/g,'') + (j===k ? ' z-10 opacity-100' : ' pointer-events-none z-0 opacity-0'); });
  }
  btns.forEach(function(b,j){ b.addEventListener('click', function(){ show(j); }); });
})();
document.querySelectorAll('[data-czfaq] button[aria-controls]').forEach(function(b){
  var c = document.getElementById(b.getAttribute('aria-controls')); var OFF = c.className;
  var ON = OFF.replace('grid-rows-[minmax(0,0fr)]','grid-rows-[minmax(0,1fr)]').replace(/(^| )opacity-0( |$)/,' opacity-100 ').replace(' pb-0',' pb-6');
  b.addEventListener('click', function(){ var on = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', on); c.className = on ? ON : OFF; c.setAttribute('aria-hidden', !on);
    if(on) c.removeAttribute('inert'); else c.setAttribute('inert','');
    var sv = b.querySelector('svg'); if(sv) sv.style.transform = on ? 'rotate(45deg)' : ''; });
});
document.querySelectorAll('.pn-perm').forEach(function(p){ var R = [
  ['你负责的 6 位客户，本季度回款 82%。客户 D 逾期 12 天，金额 18.6 万，建议本周跟进。','6 / 186'],
  ['华东部 23 位客户回款 76%，逾期 4 家，最长 31 天，集中在 2 名销售名下。','23 / 186'],
  ['全公司 186 位客户回款 71%，逾期 412 万，其中华南占 46%。建议优先清理华南 90 天以上账龄。','186 / 186']];
  var bs = p.querySelectorAll('button'), i = 0, t;
  function show(k){ i = k; p.dataset.r = k; bs.forEach(function(b,j){ b.setAttribute('aria-pressed', j===k); });
    var x = p.querySelector('.pm-t'); if(x) x.textContent = R[k][0]; var v = p.querySelector('.pm-v b'); if(v) v.textContent = R[k][1]; }
  bs.forEach(function(b,j){ b.addEventListener('click', function(){ clearInterval(t); show(j); }); });
  show(0); t = setInterval(function(){ show((i+1)%3); }, 3000); });
"""


def esc(t):
    return html.escape(t, quote=False)


def build():
    s = SRC.read_text()
    miss = []

    # 1. 把流式加载的两个区块放回原位（开发并交付、常见问题）
    for n in ("0", "1"):
        a = s.index(f'<div hidden id="S:{n}">')
        depth, i = 0, a
        for m in re.finditer(r'<div\b|</div>', s[a:]):
            depth += 1 if m.group(0) == "<div" else -1
            if depth == 0:
                i = a + m.end()
                break
        inner = s[a + len(f'<div hidden id="S:{n}">'):i - 6]
        if n == "0":
            for pnl in PANEL:
                inner = inner.replace('<template data-dgst=""></template>', f'<div class="czv"><div>{pnl}</div></div>', 1)
        s = s[:a] + s[i:]
        s = s.replace(f'<template id="B:{n}"></template>', inner, 1)

    # 2. 头部：样式指向本地，去掉预加载等
    s = re.sub(r'<link rel="(?:preload|preconnect|dns-prefetch|modulepreload|alternate|canonical|icon|apple-touch-icon|manifest)[^>]*>', "", s)
    s = re.sub(r'<meta (?:property|name)="(?:og|twitter):[^>]*>', "", s)
    s = re.sub(r"<title>.*?</title>", "<title>驻场工程（FDE）| 知远驭盛</title>", s, flags=re.S)
    s = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="驻场工程师进驻你的团队，观察你的工作流程，推动变革机会落地。"><meta name="robots" content="noindex"><link rel="icon" href="../assets/mark.svg" type="image/svg+xml">', s, count=1)
    s = s.replace('lang="en-US"', 'lang="zh-CN"').replace('lang="en"', 'lang="zh-CN"')
    s = s.replace("</head>", f"<style>{EXTRA_CSS}</style></head>", 1)

    # 3. 页头 logo
    s = re.sub(r'(<a aria-label=")OpenAI Home("[^>]*>)<span([^>]*)>.*?</span></a>',
               r'\1czon 首页\2<span\3><span class="czlogo"><img src="../assets/badge.svg" alt="" width="26" height="26">czon</span></span></a>', s, count=1, flags=re.S)
    s = re.sub(r'<a aria-label="Business home"[^>]*>.*?</a>', "", s, count=1, flags=re.S)
    s = s.replace('aria-label="Business navigation"', 'aria-label="主导航"')
    # 导航下拉按钮改为链接
    navmap = {"Why OpenAI": "../v2/enterprise.html", "Products": "../v2/lite.html", "Solutions": "../v2/capabilities.html", "Resources": "../v2/scenarios.html"}
    for k, href in navmap.items():
        s = re.sub(r'<button type="button"( class="[^"]*")><span([^>]*)><span data-search-nav-label="true"([^>]*)>' + re.escape(k) + r'</span></span></button><button[^>]*aria-label="' + re.escape(k) + r' menu"[^>]*>.*?</button>',
                   lambda m: f'<a href="{href}"{m.group(1)}><span{m.group(2)}><span data-search-nav-label="true"{m.group(3)}>{k}</span></span></a>', s, count=1, flags=re.S)

    # 4. 页脚
    f0, f1 = s.index("<footer"), s.index("</footer>") + 9
    foot = s[f0:f1]
    for k, v in FOOT.items():
        pat = r'<li role="listitem"><a[^>]*href="' + re.escape(k) + r'"[^>]*>.*?</a></li>'
        if v is None:
            foot = re.sub(pat, "", foot, count=1, flags=re.S)
        else:
            foot = re.sub(pat, lambda m: re.sub(r'href="[^"]*"', f'href="{v[1]}"', re.sub(r'>[^<>]+(<svg|<span|</a>)', f'>{esc(v[0])}\\1', m.group(0), count=1), count=1), foot, count=1, flags=re.S)
    for k, v in FOOT_HEAD.items():
        foot = foot.replace(f'aria-level="2">{esc(k)}</span>', f'aria-level="2">{v}</span>')
    # 去掉空栏和社交图标
    foot = re.sub(r'<div[^>]*><span[^>]*role="heading"[^>]*>[^<]*</span><ul[^>]*role="list"></ul></div>', "", foot)
    foot = re.sub(r'<a href="https://(?:x\.com|www\.youtube\.com|www\.linkedin\.com|github\.com/openai|www\.instagram\.com|www\.tiktok\.com|discord\.gg)[^"]*".*?</a>', "", foot, flags=re.S)
    s = s[:f0] + foot + s[f1:]

    # 5. 链接
    s = s.replace('href="https://www.youtube.com/watch?v=cBD7_R-Cizg&amp;feature=youtu.be"', 'href="../deck-org/"')
    for k, v in LINKS.items():
        s = s.replace(f'href="{k}"', f'href="{v}"')
    s = re.sub(r'href="/[^"]*"', lambda m: m.group(0) if m.group(0).startswith('href="/icons') else 'href="#"', s)

    # 6. 客户 logo 与图片
    # 典型场景格子里的客户 logo 去掉（这些数字来自产品场景，不对应具体客户）
    b0, b1 = s.index(">Who we are working with<"), s.index(">The platform behind the progress<")
    s = s[:b0] + re.sub(r'<div class="absolute inset-0 bg-primary-100 grayscale" style="mask-image:[^"]*"[^>]*></div>', "", s[b0:b1]) + s[b1:]
    # 首屏 logo 墙：统一高度，按各自比例
    def logo(m):
        name = m.group(1)
        f = next((v for k, v in LOGO.items() if k.split(".")[0].replace("_", " ").replace("-", " ").lower()[:6] in name.lower().replace("_", " ").replace("-", " ")), "avic.svg")
        w, h = LOGO_AR[f]
        width = min(130, round(30 * w / h))
        return (f'<div role="img" aria-label="" class="relative max-w-full" style="width:min({width}px, 100cqw);aspect-ratio:{w} / {h}">'
                f'<div class="absolute size-full" style="width:100%;height:100%;left:0;top:0">')
    s = re.sub(r'<div role="img" aria-label="([^"]*)" class="relative max-w-full" style="[^"]*"><div class="absolute size-full" style="[^"]*">', logo, s)
    for k, v in LOGO.items():
        s = re.sub(r'url\((?:&quot;)?(?:https:)?//images\.ctfassets\.net/[^)&]*?/' + re.escape(k) + r'(?:&quot;)?\)', f"url(../assets/clients/{v})", s)
    s = re.sub(r'\s(?:srcSet|srcset|sizes)="[^"]*"', "", s)
    imgs = iter(["../assets/photo-switch.jpg", "../assets/photo-switch.jpg"] + ["data:"] * 20)
    gi = iter(range(100))

    def img(m):
        src = next(imgs)
        if src == "data:":
            return f'<span style="position:absolute;inset:0;background:{GRAD[next(gi) % 4]}"></span>'
        return re.sub(r'src="[^"]*"', f'src="{src}"', m.group(0)).replace('color:transparent"', 'color:transparent;filter:grayscale(1)"')
    s = re.sub(r'<img[^>]*src="https://images\.ctfassets\.net[^"]*"[^>]*>', img, s)
    s = re.sub(r'alt="[^"]*[A-Za-z]{4,}[^"]*"', 'alt=""', s)

    # 7. 首屏渐变横幅放入产品界面；开发并交付的五个视频位放入产品画面
    # 三条要点右侧的视频位：放企业版首页界面
    t0 = s.index('<template data-dgst=""></template>', s.index("Build for tomorrow:"))
    s = s[:t0] + f'<div class="czv czui">{h5.UI}</div>' + s[t0 + len('<template data-dgst=""></template>'):]
    s = s.replace('placeholder="Email address"', 'placeholder="电子邮箱"')
    # 探索更多：来源标注里的 OpenAI 依次替换
    n = iter(["产品", "产品理念"])
    s = re.sub(r'(<h2[^>]*>[^<]*</h2></div><p[^>]*><span>)OpenAI(</span>)', lambda m: m.group(1) + next(n) + m.group(2), s)

    # 标记切换区与 FAQ，供脚本使用
    i = s.index(">Discover<")
    j = s.rfind('<div class="', 0, s.rfind("<button", 0, i))
    k = s.rfind('<div class="', 0, j)
    s = s[:k] + s[k:].replace('<div class="', '<div data-czacc class="', 1)
    m0 = s.rfind('<div class="relative w-full" style="aspect-ratio:16/9">', 0, i)
    seg = s[m0:i]
    seg = re.sub(r'<div class="absolute inset-0 transition-opacity duration-300', '<div data-czmedia class="absolute inset-0 transition-opacity duration-300', seg)
    s = s[:m0] + seg + s[i:]
    q = s.index("What does an OpenAI Forward")
    q = s.rfind('<div class="', 0, s.rfind("<button", 0, q))
    q = s.rfind('<div class="', 0, q)
    q = s.rfind('<div class="', 0, q)
    s = s[:q] + s[q:].replace('<div class="', '<div data-czfaq class="', 1)
    s = s.replace('id="faq"', "")
    s = s.replace('>FAQ</', ' id="faq">FAQ</', 1)

    # “探索更多”里 Altimeter 一条的外链
    s = re.sub(r'href="[^"]*"([^>]*>(?:(?!</a>).)*?A conversation with Colin Jarvis)', f'href="{ALT_LINK}"\\1', s, count=1, flags=re.S)

    # 8. 文字替换（只动标签之间的文字）
    used = set()

    def tx(m):
        raw = m.group(1)
        key = html.unescape(raw).strip().replace("\u2060", "")
        if not key:
            return m.group(0)
        if key in T:
            used.add(key)
            lead = raw[:len(raw) - len(raw.lstrip())]
            return ">" + lead + esc(T[key]) + "<"
        return m.group(0)
    head, body = s[:s.index("<body")], s[s.index("<body"):]
    body = re.sub(r">([^<>]+)<", tx, body)
    s = head + body
    for k in T:
        if k not in used:
            miss.append(k)

    # aria 文字
    s = s.replace('aria-label="Open Search"', 'aria-label="搜索"').replace('aria-label="Open mobile navigation"', 'aria-label="打开导航"')
    s = re.sub(r'aria-label="([^"]*)"', lambda m: 'aria-label="' + T.get(html.unescape(m.group(1)), m.group(1)).replace("OpenAI", "知远驭盛") + '"', s)
    s = s.replace("</body>", f"<script>{JS}</script></body>", 1)

    # 9. 剩余英文检查
    left = []
    for m in re.finditer(r">([^<>]*[A-Za-z]{3,}[^<>]*)<", s[s.index("<body"):]):
        t = html.unescape(m.group(1)).strip()
        if t and not t.startswith(("(function", "[data-", "document.")) and not re.search(r"[\u4e00-\u9fff]", t) and not re.fullmatch(r"(czon[\s\S]*|.*(ERP|CRM|AI|MES|OA|DeepSeek|GitHub|FDE|Native|PostgreSQL|GLM|vLLM|openEuler|OceanBase|GaussDB|Ascend|MindIE|Lite|Enterprise|UOS).*)", t):
            left.append(t)
    return s, miss, left


if __name__ == "__main__":
    out, miss, left = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(out)
    print(OUT, len(out))
    print("未用到的对照：", miss)
    print("剩余英文：", sorted(set(left))[:60])
