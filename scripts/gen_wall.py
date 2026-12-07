"""生成 deck-v2/slides/wall.html：从两个任务窗口拉远到上百个并行任务（参照“镜头拉远、窗口成墙”的动效）。"""
import pathlib, random
rnd = random.Random(7)
COLS, ROWS = 12, 9
SK = [("物料齐套", "计划部"), ("交期答复", "销售部"), ("毛利复盘", "财务部"), ("凭证生成", "财务部"), ("对账核销", "财务部"),
      ("排产调整", "计划部"), ("来料检验", "质量部"), ("异常判退", "质量部"), ("点检提醒", "设备部"), ("备件预警", "设备部"),
      ("催货跟进", "采购部"), ("供应商评分", "采购部"), ("呆滞物料", "仓储部"), ("库位盘点", "仓储部"), ("订单录入", "销售部"),
      ("报价测算", "销售部"), ("合同审查", "法务部"), ("费用报销", "财务部"), ("工时统计", "生产部"), ("达成率分析", "生产部")]
ST = [("done", "已完成"), ("run", "运行中"), ("wait", "待确认"), ("run", "运行中"), ("done", "已完成")]
ROWS_TXT = {"物料齐套": [("排查工单", "48 张"), ("缺料工单", "12 张"), ("短缺物料", "3 种")],
            "交期答复": [("追加数量", "3,000 件"), ("最早交期", "12 月 18 日"), ("卡点", "外协电镀")]}
def win(i, r, c):
    center = r == ROWS // 2 and c in (COLS // 2 - 1, COLS // 2)
    if center:
        name, dept = ("物料齐套", "计划部") if c == COLS // 2 - 1 else ("交期答复", "销售部")
        rows, (sc, st), v = ROWS_TXT[name], ("wait", "待确认") if name == "交期答复" else ("done", "已派发催货"), 100
    else:
        name, dept = rnd.choice(SK)
        rows = [(rnd.choice(["读取", "核对", "比对", "汇总"]) + rnd.choice(["工单", "库存", "订单", "凭证", "批次", "单据"]), f"{rnd.randint(3, 260)} 条") for _ in range(3)]
        sc, st = rnd.choice(ST)
        v = 100 if sc == "done" else rnd.randint(30, 90)
    d = 0.2 + rnd.random() * 3.5
    body = "".join(f'<div class="wr"><span>{a}</span><b>{b}</b></div>' for a, b in rows)
    return (f'<div class="wn{" c" if center else ""}"><div class="wt"><i></i><i></i><i></i><b>{name}</b><em>{dept}</em></div>'
            f'<div class="wb">{body}<div class="wp"><i style="--v:{v}%;--d:{d:.2f}s"></i></div>'
            f'<div class="ws {sc}">{st}</div></div></div>')
cells = "".join(win(i, i // COLS, i % COLS) for i in range(COLS * ROWS))
html = f'''<section id="wall" data-transition="fade">
<h2 class="epi">一句话交代一件事，上百件事同时在跑</h2>
<p class="ans">每个任务按各自的技能、权限和口径运行，互不干扰；需要人确认的停在待办，其余自动完成并留痕。驻场团队从一个岗位做起，再把经验复制到整个工厂。</p>
<div class="stage"><div class="wall-v"><div class="wall">{cells}</div>
<div class="wall-cap"><b>{COLS * ROWS}</b><span>个技能任务在各岗位并行<br>一家制造企业的一个工作日（示意）</span></div></div></div>
<aside>动效：镜头先对准物料齐套和交期答复两个任务，再拉远，露出全厂同时运行的上百个任务。</aside>
</section>
'''
pathlib.Path("deck-v2/slides/wall.html").write_text(html, encoding="utf-8")
print("ok", COLS * ROWS)
