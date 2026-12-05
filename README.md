# czon 市场物料

czon 公司及产品介绍演示、官网改版的工作仓库。文件交换和展示都通过这个仓库进行。

**在线展示**：https://xi-pengfei.github.io/czon_marketing/

- logo 评审：https://xi-pengfei.github.io/czon_marketing/logo/
- 网页版演示：https://xi-pengfei.github.io/czon_marketing/deck/
- 视觉规范：https://xi-pengfei.github.io/czon_marketing/vi/

## 目录

| 目录 | 内容 |
|---|---|
| `docs/` | GitHub Pages 站点根目录（构建产物，不要手动改） |
| `docs/deck/` | 网页版演示 |
| `docs/vi/` | 视觉规范手册（由 `scripts/build_vi.py` 生成，样式在 `vi/vi.css`） |
| `docs/logo/` | logo 评审页（由 `scripts/build_site.py` 生成） |
| `deck/` | 演示源文件：`deck.json` 是页序，`deck.css` 是共用样式，`slides/` 每页一个文件 |
| `文案/` | 逐页文案 |
| `素材/` | 你提供的素材，需求见 [素材/需求清单.md](素材/需求清单.md) |
| `scripts/` | 构建脚本 |

## 更新演示

修改 `deck/` 下的文件后执行：

```bash
python3 scripts/build_deck.py
python3 scripts/build_vi.py   # 视觉规范手册
```

它会重新生成 `docs/deck/index.html`，提交推送后在线页面随之更新。

## 演示操作

方向键、空格或点击屏幕左右两侧翻页；按 `F` 全屏；网址末尾加 `#5` 可以直接跳到第 5 页。

## 注意

本仓库是公开的。客户资料放在 `素材/内部资料/`，该目录不会上传。
