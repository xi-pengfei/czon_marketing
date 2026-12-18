# 甘鑫科技 MES 项目交接

当前主稿为 [bid/index.html](bid/index.html)，共 24 页。下载后用 Chrome 或 Edge 打开，可离线操作。GitHub 文件浏览页只显示源码。可直接将 [CLAUDE.md](CLAUDE.md) 内容交给 Claude Code。

| 目的 | 入口 |
| --- | --- |
| 正式讲标与工位仿真 | [交互主稿](bid/index.html) · [静态 PDF](bid/MES实施方案-讲标版.pdf) |
| 逐站动画 | [四张流转动画 MP4](bid/MES四张流转动画.mp4) · [17 道工序 GIF](bid/17道工序预览.gif) |
| 讲解及答辩 | [讲标手册](bid/讲标手册-内部.md) · [招标资料和调研照片索引](references/README.md) · [调研需求](mes/需求说明.md) |
| 历史稿 | solution/ 为 16 页集成版，mes/ 为早期原型，src/ 及本目录旧 HTML、视频、截图为历次设计和验证记录。旧说明仅适用于当时版本。 |

封面可单独播放工单及 17 道工序，或选择播放完整方案。动画页用空格暂停，左右键逐步查看，页脚箭头翻页。第 5–12 页通过业务按钮办理，离线记录保存在浏览器。现场只用 bid/，历史版本可能有本机摄像头功能。

## 获取项目

已有该仓库时先检查本地未提交变更，再 fetch 并切换到 codex/ganxin-mes。新目录可用以下命令。

```sh
git clone --single-branch --branch codex/ganxin-mes https://github.com/xi-pengfei/czon_marketing.git
cd czon_marketing/ganxin-mes
```

## 更新讲标版

运行现有 HTML 无需安装依赖。修改后在本目录执行以下命令。测试基准为 Python 3、Node.js 24、Playwright 1.58.2 与 Chromium，需具备简体中文字体。

```sh
cd bid
npm install --no-save --package-lock=false playwright@1.58.2
npx playwright install chromium
python3 build.py
node test.cjs
node motion-test.cjs
node export.cjs
```

build.py 将源文件、标识和示例图片内嵌为单文件。test.cjs 检查 24 页、正常与异常路径、楼层筛选、刷新恢复，motion-test.cjs 检查四图 36 步。export.cjs 用实际流程截取可打印状态。录制动画可选安装 FFmpeg 后执行以下命令。

```sh
node motion-record.cjs
ffmpeg -y -i /tmp/mesmotion.webm -pix_fmt yuv420p -c:v libx264 -crf 16 -movflags +faststart MES四张流转动画.mp4
ffmpeg -y -ss 25 -t 38.2 -i /tmp/mesmotion.webm -filter_complex 'setpts=PTS/3.2,fps=9,scale=900:-1:flags=lanczos,split[s0][s1];[s0]palettegen=stats_mode=diff[p];[s1][p]paletteuse=dither=bayer' -loop 0 17道工序预览.gif
```

动画时长变动时重新核对 GIF 截取区间。完整讲标录屏另用 node record.cjs，输出 /tmp/gxBid.webm。

## 素材说明

现场资料用于核对业务，内部手册用于备标，均不作为现场投屏页面。目录名 private 和文件名“内部”仅说明原始用途，本分支为公开仓库，无独立访问权限。首次交接时的文件校验值保存在 SHA256SUMS，后续改动文件后需要重新生成清单。
