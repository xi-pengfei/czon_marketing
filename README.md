# czon 市场物料

czon 公司及产品介绍演示、官网改版的工作仓库。文件交换和展示都通过这个仓库进行。

**在线展示**：https://xi-pengfei.github.io/czon_marketing/

- logo 评审：https://xi-pengfei.github.io/czon_marketing/logo/
- 网页版演示：https://xi-pengfei.github.io/czon_marketing/deck/
- 视觉规范：https://xi-pengfei.github.io/czon_marketing/vi/

## 视觉规范要点（v3 · 深紫）

- 渐变页（封面、开篇、章节、结尾）：色带四色满版渐变 + 细颗粒 + 白色标志线稿水印；内容页：珍珠白 #F7F6FB + 淡淡的品牌色光 + 顶部青→紫渐变色带 + 右下角紫色标志水印；卡片、窗口、封面文字区、尾页底栏为毛玻璃。
- 每页右上角：标志在上 + 一行「AI Native 先行一步」（居中，微软雅黑 Bold，导出 PPT 时为可编辑文字）；结尾页用完整横排组合；页面内容中放大品牌时用一行组合（标志 ｜ 标语）。标语大小写按原文。
- 强调色 czon 紫 #5B2BC9；金色 #E9A92E 只属于标志节点。
- 字体只用系统自带：中文微软雅黑，英文数字 Arial，兜底黑体。不用 3D、纯色平铺、衬线字体。
- 标志文件与配色说明：[素材/logo/定稿/README.md](素材/logo/定稿/README.md)

## 目录

| 目录 | 内容 |
|---|---|
| `docs/` | GitHub Pages 站点根目录（构建产物，不要手动改） |
| `docs/deck/` | 网页版演示（正式版，由 `deck-v2/` 生成） |
| `docs/deck-v1/` | 旧版演示存档 |
| `docs/vi/` | 视觉规范手册（由 `scripts/build_vi.py` 生成，样式在 `vi/vi.css`） |
| `docs/logo/` | logo 评审页（由 `scripts/build_site.py` 生成） |
| `deck-v2/` | 正式版演示源文件：`deck.json` 是页序，`extra.css` 叠加在 `deck/deck.css` 之上，`slides/` 每页一个文件 |
| `deck/` | 共用样式与素材，以及旧版演示源文件 |
| `文案/` | 逐页文案 |
| `素材/` | 你提供的素材，需求见 [素材/需求清单.md](素材/需求清单.md) |
| `scripts/` | 构建脚本 |

## 更新演示

修改 `deck-v2/` 或生成脚本后执行：

```bash
python3 scripts/gen_deck_v2_pages.py   # 带图表的页面
python3 scripts/gen_wall.py            # 并行任务墙
python3 scripts/gen_cad.py             # 图纸 AI 化处理
python3 scripts/build_deck_v2.py       # 打包成 docs/deck/
python3 scripts/build_vi.py   # 视觉规范手册
# 标志文件（需要 Manrope、Noto Sans SC 字体，仅生成时用，不提交）
FONT_DIR=<字体目录> python3 scripts/build_logo_final.py
python3 scripts/build_logo_anim.py
```

它会重新生成 `docs/deck/index.html`，提交推送后在线页面随之更新。

## 导出 PPT

```bash
python3 scripts/export_pptx/build_pptx.py
```

从 `docs/deck/` 逐页截取高清底图，标题与副标题为可编辑文字，讲稿备注取自 `deck-v2/notes.json`。输出到 `交付/`（不入库）。需要 Google Chrome 和 python-pptx。

## 演示操作

方向键、空格或点击屏幕左右两侧翻页；`G` 总览全部页面；`N` 显示讲稿；`F` 全屏；直接输入数字跳页；网址末尾加 `#5` 可以直接打开第 5 页。鼠标移动时底部会出现控制条。

## 注意

本仓库是公开的。客户资料放在 `素材/内部资料/`，该目录不会上传。

## 官网

- 版式：方向 A（珍珠白底、品牌色柔光，深紫只用于收尾区和页脚）。字体只用微软雅黑与 Arial。
- 源：`web/assets/`（样式、表单与语言下拉脚本、场景页实景孪生 `twin.js`、助手头像 `avatar.png`、车间照片 `twin/`）+ `scripts/build_web.py`（简体、英文内容与 GEO 元数据）
- 演示里的图：`python -I scripts/web_figs.py [名称…]` 从 `docs/deck/` 截取，存到 `web/assets/figs/*.webp`。演示改版后重跑，再生成网站。每张图的标题和要点在网页正文里另有文字，供检索和 AI 引用。
- 看图效果：`build_web.py` 的 `FX` 表为每张图指定效果（放大镜 loupe、悬停跟随放大 pan、先看局部再拉远 focus），其余点击看大图；`LIVE` 里的页面（任务墙、图纸 AI 化）直接嵌入演示里的动画，生成到 `docs/web/assets/live/`。
- 标志：导航用 `素材/logo/定稿/标志/徽章-圆角方-浅底用.svg`；页脚用墙面横排标志 `素材/logo/墙面横排/横排logo-矢量.svg`，生成时把文字改为白色。
- 场景页照片：Pexels 38804512（YIHAI LASER，Pexels 许可，页面已署名）。热点位置在 `build_web.py` 的 `twin_scenes()` 里，按照片百分比坐标填写，数据均为示例。
- 语言：简体（根目录）、繁體（`zh-hant/`，由简体整页经 OpenCC s2t 转换）、English（`en/`）；右上角小地球图标下拉切换，国旗只在下拉菜单里显示
- 生成：`python -I scripts/build_web.py`（需 `pip install opencc-python-reimplemented`）→ `docs/web/`（预览：/web/；上线时把 docs/web 整个部署到 czon.cn 根目录）
- 检查：`python3 scripts/geo_check.py`（上线后加 `--live`）。持续运维步骤见 `geo/GEO运维手册.md`，监测问题清单 `geo/questions.csv`，记录模板 `geo/监测记录模板.csv`
- 预约 FDE 表单：在 book-fde 页面的 `data-endpoint` 填写接收地址后，提交的数据才会送达。
