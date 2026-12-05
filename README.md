![ANR 学术论文叙事重构](assets/anr-banner.png)

# ANR｜学术论文叙事重构

**Academic Narrative Reconstruction**

> 以作者的视角构建逻辑，以读者的视角检验逻辑，以朴实的语言表达逻辑。

ANR 是一个面向学术论文的 Agent Skill，帮助研究者从已有研究框架、实证结果或论文初稿出发，梳理研究问题、论证逻辑与研究价值，重构清晰、有依据的论文叙事。

首版重点面向经济学、会计学、审计学、金融学和管理学等领域的实证研究。其他学科可以参考使用，但需要结合研究方法和学科规范调整。

[适合谁](#适合谁) · [能做什么](#能做什么) · [快速开始](#快速开始) · [安装](#安装) · [工作流程](#工作流程) · [使用边界](#使用边界) · [许可证](#许可证)

## 为什么做 ANR

一篇论文有了研究设计和实证结果，并不意味着研究价值已经被清楚地表达出来。研究者可能仍然面临这些问题：

- 研究问题是什么，为什么值得研究？
- 已有结果能够支持哪些结论，贡献应该如何表述？
- 引言、文献、假设和结论是否围绕同一条主线展开？
- 段落之间是否形成了清晰的论证，而不是简单堆叠材料？

ANR 围绕这些问题组织工作：先理解已有研究，再诊断问题、梳理论证，最后结合作者的判断修改表达。它关注的不只是句子是否通顺，也关注研究事实与论文叙事是否一致。

## 适合谁

- 已有研究框架、实证结果或论文初稿，希望梳理研究定位和贡献的研究者。
- 遇到引言逻辑不清、章节衔接不畅或结论表达不足的论文作者。
- 希望根据导师或审稿意见，重新检查论文论证结构的研究者。
- 希望在保留事实和引用的前提下，改善学术表达的作者。

## 能做什么

| 功能 | 作用 |
| --- | --- |
| 论文诊断 | 梳理研究定位、论证逻辑和章节组织中的问题。 |
| 研究价值挖掘 | 从已有研究结果出发，分析可能的经济意义和认知增量。 |
| 原子逻辑拆解 | 拆分关键命题，检查论点、论据及其关系。 |
| 叙事主线设计 | 围绕研究目的组织全文论证。 |
| 全文或章节重构 | 根据任务范围调整结构并修改正文。 |
| 语言风格名片 | 可选地根据用户提供的写作样本总结表达习惯。 |
| 读者复核与验收 | 检查论证、事实、引用和全文表达的一致性。 |

## 快速开始

安装后，将论文、研究框架、已有结果或导师意见交给支持 Skill 的 Agent，并说明希望处理的范围。可以直接使用以下提示词：

| 想做什么 | 可以这样说 |
| --- | --- |
| 诊断全文 | 使用 academic-narrative-reconstruction，诊断这篇论文的研究定位、论证逻辑和章节结构。先提出问题，不要直接重写全文。 |
| 梳理研究价值 | 根据这篇论文已有的结果，分析可能的经济意义、替代解释和研究贡献，区分已有证据与推测。 |
| 重构引言 | 请重构引言：先拆解关键命题和段落功能，再调整叙事顺序并修改正文，保留研究事实和引用。 |
| 分析写作风格 | 启用语言风格名片，根据我提供的写作样本总结表达习惯，先给我确认，再用于后续润色。 |
| 读者视角复核 | 从读者视角检查本文的核心主张、论证逻辑、证据和引用是否一致，并列出尚未核查的事项。 |

如果结果尚未完成，可以先提供研究设计和已有发现。此时产生的叙事是暂定方案，需要区分已知事实、预期和待检验事项。

## 安装

本项目的可安装 Skill 是 `academic-narrative-reconstruction/` 目录。请保留完整目录，包括 `SKILL.md`、`references/`、`assets/` 和 `scripts/`，不要只复制 `SKILL.md`。

### Codex

下载或克隆本仓库，将完整的 `academic-narrative-reconstruction` 文件夹复制到以下位置之一：

- 个人使用：`~/.agents/skills/`
- 当前项目：项目目录下的 `.agents/skills/`

随后在支持 Skill 的 Codex 会话中选择或请求使用 `academic-narrative-reconstruction`。具体入口和加载方式取决于客户端版本。

### Claude Code

先安装并登录 [Claude Code](https://code.claude.com/docs/en/overview)，再下载本仓库，将完整的 `academic-narrative-reconstruction` 文件夹复制到以下位置之一：

- 个人使用：`~/.claude/skills/academic-narrative-reconstruction/`
- 当前论文项目：`项目目录/.claude/skills/academic-narrative-reconstruction/`

例如，在 macOS、Linux 或 Git Bash 中，从本仓库根目录运行以下命令，安装到个人技能目录：

```bash
mkdir -p ~/.claude/skills
cp -R academic-narrative-reconstruction ~/.claude/skills/
```

Windows PowerShell 用户可在本仓库根目录运行：

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse academic-narrative-reconstruction "$HOME/.claude/skills/"
```

请确保复制后的路径中直接包含 `SKILL.md`，并保留 `references/`、`assets/` 和 `scripts/`。如果目标目录已存在旧版，请先检查内容，避免意外覆盖个人修改。

在论文项目目录启动 Claude Code，输入 `/academic-narrative-reconstruction`，并附上论文材料和任务要求；也可以直接描述任务，让 Claude 按需选择技能。例如：

```text
/academic-narrative-reconstruction 请诊断这篇论文的研究定位与论证逻辑，先列出问题，不要直接重写全文。
```

详见 [Claude Code Skills 官方文档](https://code.claude.com/docs/en/skills)。

### WorkBuddy 与其他客户端

在支持导入本地 Skill 的客户端中，选择 `academic-narrative-reconstruction` 文件夹或包含该文件夹的 ZIP 包。不同客户端对导入方式、文件访问和脚本执行的支持可能不同，请以客户端提示为准。

## 工作流程

完整任务可以按以下顺序推进；诊断、单章修改等局部任务按需选择步骤。

1. **读取材料**：理解论文、研究框架、结果和任务要求。
2. **选择语言风格**：按需启用风格名片，也可以跳过。
3. **诊断与事实盘点**：识别问题，区分已知事实和待确认事项。
4. **分析价值与主线**：梳理研究问题、发现和可能的贡献。
5. **确认研究目的**：与作者确认影响全文叙事的重要选择。
6. **调整结构并修改正文**：围绕已确认的研究目的开展重构。
7. **读者与语言复核**：检查段落任务、表达和论证衔接。
8. **全文一致性验收**：检查主张、事实、结果和引用是否一致。

## 语言风格模块

语言风格模块默认关闭。用户可以提供已清洗、同类型、同语言的写作样本，或使用已有风格名片。项目中的可选 Python 脚本用于统计句长、连接词等特征并提示潜在问题；脚本不依赖第三方 Python 包。

在 Skill 目录下运行示例：

```bash
python scripts/analyze_style.py sample.txt --lang zh
python scripts/check_style.py draft.txt profile.json --section introduction
```

统计结果不能替代对语义、上下文和学术准确性的判断。配置方法见 `academic-narrative-reconstruction/assets/style-config-guide.md`。

## 使用边界

- 以作者提供的材料和已有研究事实为基础，不应编造数据、结果或文献。
- 实证设计用于理解研究和限定叙事；本项目不默认替代完整的方法或统计审查。
- 文献真实性、研究判断及最终文本需要作者核查和负责。
- 本地脚本和结构测试不等于论文写作效果的验证，也不保证发表或录用。
- 不要把未获授权的论文、个人写作样本或隐私材料提交到公开仓库。

## 项目结构

```text
.
├── academic-narrative-reconstruction/
│   ├── SKILL.md        # 技能入口与工作流
│   ├── references/     # 方法与复核参考资料
│   ├── assets/         # 模板与风格配置
│   └── scripts/        # 可选的风格分析脚本
├── evals/              # 模拟案例与测试
├── CHANGELOG.md        # 版本记录
├── TEST-REPORT.md      # 本地测试说明
└── LICENSE             # MIT 许可证
```

## 测试

在仓库根目录运行：

```bash
python -X utf8 evals/test_scripts.py
```

测试覆盖脚本、命令行调用及部分引用结构。测试结果和局限见 `TEST-REPORT.md`。

## 作者与许可证

作者：王铭勋。

本项目采用 [MIT License](LICENSE)。
