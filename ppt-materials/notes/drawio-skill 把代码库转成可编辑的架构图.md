# drawio-skill 把代码库转成可编辑的架构图

> 来源：微信公众号文章｜2026-12-04
> 原文：[查看原文](https://mp.weixin.qq.com/s/iE_7-0G9pE-m_bsVzrmvsA)
> 说明：文章正文无配图，封面图已本地化。

## 一句话

drawio-skill 能把代码库、Terraform/Kubernetes 配置、SQL 和 API schema 转成**可编辑的 draw.io 架构图**，并支持同步变更、检查架构规则与导出图表。

## 核心能力

- **输入**：代码库、IaC 配置（Terraform / Kubernetes）、SQL schema、API schema
- **输出**：可编辑的 draw.io 架构图，而不是一次性图片
- **同步**：代码变更后，架构图可以跟着更新
- **治理**：检查架构规则
- **导出**：图表导出，便于放进文档或 PPT

## 项目信息

- 仓库有 **11.1k Stars**，MIT 许可证
- 提供可供 **Codex** 和 **OpenCode** 加载的 Agent Skill
- 安装：`npx skills add Agents365-ai/drawio-skill -g`
- 同一份 `SKILL.md` 可用于 Codex 和 OpenCode，**无需 Claude 专属改写**
- 手动安装时，仓库文档列出的技能目录分别是 `~/.agents/skills/` 和 `~/.config/opencode/skills/`

## 对 PPT 的价值

适合把系统架构从代码或配置自动生成，省去手画架构图的时间；可用于技术汇报、方案设计和架构评审页。因为是「可编辑」的 draw.io 文件，后续还能在 draw.io 里继续调整。

需要留意的是：自动生成的图仍应人工复核，尤其是架构规则检查结果和关键组件关系。

## 原图

![[99_附件/drawio-skill 把代码库转成可编辑的架构图/01.jpg]]

## 关联

- [[设计排版 MOC]]
- [[让 AI 做出麦肯锡级 PPT 封面]]

## 标签

#设计排版 #drawio #架构图 #AI工具 #代码可视化 #AgentSkill
