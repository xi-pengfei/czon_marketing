# czon logo 定稿

## 标志（`标志/`）

| 文件 | 用途 |
|---|---|
| 徽章-圆角方-浅底用.svg | 白纸、浅色背景；App 图标 |
| 徽章-圆形-浅底用.svg | 白纸、浅色背景；名片、文档页眉、头像 |
| 反色-浅底用.svg | 白纸、浅色背景（节点为墨黑） |
| 反色-深底用.svg | 深色背景（节点为白色） |

## 带字组合（`组合/`）

- `czon-agent-lower-*`：全小写 czon agent（推荐）
- `czon-agent-title-*` / `czon-agent-upper-*`：首字母大写、全大写，供对比
- `AI-Native-*`：标志 + AI Native / 先行一步（两行）
- `完整横排-*`：标志 + czon agent + AI Native · 先行一步
- `完整竖排-*`：竖排，用于封面、海报、易拉宝

文件名后缀说明用在什么背景上：`浅底用` / `深底用`。

## 颜色

| 用途 | 色值 |
|---|---|
| 墨黑（浅底节点、徽章底） | `#16181D` |
| 白（深底节点） | `#F2F1EC` |
| 金（亮起的节点） | `#E9A92E` |
| 次要文字（浅底 / 深底） | `#7A7F8A` / `#9CA2AD` |

## 字体

文字已全部转为路径，不需要安装字体。原字体：英文 Manrope，中文思源黑体（Noto Sans SC），均为 SIL Open Font License，可商用。

重新生成：`FONT_DIR=<字体目录> python3 scripts/build_logo_final.py`（需要 fontTools）。
