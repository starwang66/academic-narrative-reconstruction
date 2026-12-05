![ANR 学术论文叙事重构](assets/anr-banner.png)

# ANR｜学术论文叙事重构

**Academic Narrative Reconstruction**

> 站在作者的角度搭逻辑，站在读者的角度挑毛病，用大白话把逻辑讲清楚。

ANR 是一个给写论文用的 Agent Skill。不管你现在只有研究框架、跑出了实证结果，还是已经写了一版初稿，它都能帮你理清到底在讲什么、凭什么成立、有什么价值，然后把整篇论文的叙事重新理顺。

第一版主要针对**经济学、会计学、审计学、金融学、管理学**等实证研究。其他学科也能拿来用，不过研究方法和学科规矩得自己跟着调整。

[适合谁](#适合谁) · [能做什么](#能做什么) · [快速开始](#快速开始) · [安装](#安装) · [工作流程](#工作流程) · [使用边界](#使用边界) · [许可证](#作者与许可证)

## 为什么做 ANR

有了实证结果，不代表论文就写清楚了。写稿时很多人都会卡在这些地方：

* 我的核心问题到底是什么？为什么值得花功夫研究？
* 手头的结果能支撑哪些结论？贡献该怎么写才不虚也不缩水？
* 引言、文献、假设和结论是不是在讲同一件事？
* 段落之间是一层层往下推的，还是把材料硬凑在一起？

ANR 就是顺着这些问题干活的：先看懂你手头有什么，再找病灶、理主线，最后按你的判断改稿子。它不只看句子顺不顺，更看**事实和叙事对不对得上**。

## 适合谁

* 有了框架、结果或初稿，但还没想明白“这文章到底立得住吗、价值在哪”的人。
* 引言写得发散、章节接不上，或者结论没劲儿的作者。
* 拿着导师或审稿人意见，想重新盘一遍论证逻辑的人。
* 不想改掉事实和引用，只想把学术表达写得更清楚的人。

## 能做什么

| 功能 | 干嘛用的 |
| --- | --- |
| 论文诊断 | 找出研究定位、论证逻辑和章节安排上的问题。 |
| 研究价值挖掘 | 顺着现有结果，看看可能有什么经济意义和增量贡献。 |
| 原子逻辑拆解 | 把关键说法拆开，看看论点、论据和它们之间的关系牢不牢。 |
| 叙事主线设计 | 围绕核心目的，规划全文该怎么讲。 |
| 全文或章节重构 | 按你要改的范围，调结构、改正文。 |
| 语言风格名片 | 可选。拿你写的样本总结出你的表达习惯，后面改稿照着来。 |
| 读者复核与验收 | 站在读者角度检查主张、事实、引用和全文说法有没有打架。 |

## 快速开始

装好之后，把论文、框架、结果或审稿意见丢给支持 Skill 的 Agent，说清楚你想改哪一块就行。可以直接抄下面这些话：

| 你想干嘛 | 你可以这样说 |
| --- | --- |
| 诊断全文 | 用 academic-narrative-reconstruction 诊断一下这篇论文的定位、论证逻辑和结构。先列问题，别直接重写全文。 |
| 梳理研究价值 | 结合现有结果，分析一下可能的经济意义、替代解释和贡献。把实锤证据和推测分开。 |
| 重构引言 | 帮我改引言：先把关键命题和每段的作用拆出来，再调顺序、改正文。事实和引用别动。 |
| 分析写作风格 | 打开语言风格名片，按我给的写作样本总结一下我的表达习惯，先让我确认，后面润色再用。 |
| 读者视角复核 | 站在读者角度查一遍核心主张、逻辑、证据和引用有没有矛盾，顺便把还没核对的地方列出来。 |

如果结果还没跑完，先给研究设计和初步发现也行。这时候出来的叙事只是暂定版，哪些是已知事实、哪些是猜想、哪些还得等结果出来再定，都要标清楚。

## 安装

能直接装的是 `academic-narrative-reconstruction/` 这个文件夹。请把整个文件夹拷过去，里面包含 `SKILL.md`、`references/`、`assets/` 和 `scripts/`，**别只拷一个 `SKILL.md`**。

### Codex

下载或克隆这个仓库，把完整的 `academic-narrative-reconstruction` 文件夹放到下面其中一个位置：

* 个人全局用：`~/.agents/skills/`
* 只在当前项目用：`项目目录/.agents/skills/`

然后在 Codex 里选上或直接叫它用 `academic-narrative-reconstruction` 就行（具体操作看你的客户端版本）。

### Claude Code

先装好并登录 [Claude Code](https://code.claude.com/docs/en/overview)，再把完整的 `academic-narrative-reconstruction` 文件夹放到下面其中一个位置：

* 个人全局用：`~/.claude/skills/academic-narrative-reconstruction/`
* 当前论文项目：`项目目录/.claude/skills/academic-narrative-reconstruction/`

macOS、Linux 或 Git Bash 用户，在仓库根目录跑这几行就能装到个人目录：

```bash
mkdir -p ~/.claude/skills
cp -R academic-narrative-reconstruction ~/.claude/skills/

```

Windows PowerShell 用户在仓库根目录跑这个：

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse academic-narrative-reconstruction "$HOME/.claude/skills/"

```

拷完检查一下目标路径里是不是直接有 `SKILL.md`，以及 `references/`、`assets/`、`scripts/` 是不是都在。如果以前装过旧版，先看一眼里面有没有自己改过的东西，别直接覆盖没了。

在论文项目文件夹里打开 Claude Code，输入 `/academic-narrative-reconstruction` 再带上材料和要求就行；也可以直接说需求，让 Claude 自己挑 Skill。比如：

```text
/academic-narrative-reconstruction 帮我诊断一下这篇论文的定位和论证逻辑，先列问题，别直接重写全文。

```

更多细节可以看 [Claude Code Skills 官方文档](https://code.claude.com/docs/en/skills)。

### WorkBuddy 与其他客户端

如果客户端支持导入本地 Skill，直接选 `academic-narrative-reconstruction` 文件夹，或者打包成 ZIP 再导进去。不同客户端导入方式、文件权限和跑脚本的能力不一样，按界面提示来就行。

## 工作流程

完整走下来大概是这 8 步；如果只是看一遍问题或改某一章，挑需要的步骤用就行：

1. **读材料**：看懂你的论文、框架、结果和具体要求。
2. **选风格**：要用语言风格名片就开，不用就跳过。
3. **摸底与诊断**：挑出逻辑和结构问题，把已知事实和待确认事项分开。
4. **理价值与主线**：串起研究问题、发现和可能的贡献。
5. **定研究目的**：和你确认几个关键选择，这决定了全文怎么讲。
6. **调结构、改正文**：按定好的目的改结构、改写法。
7. **读者与语言复核**：检查每段有没有干好自己的活、顺不顺、接得上接不上。
8. **全文一致性验收**：最后通查一遍主张、事实、结果和引用有没有自相矛盾。

## 语言风格模块

这个模块默认是关的。你可以喂给它清洗过的、同类型、同语言的写作样本，或者直接用现成的风格名片。仓库里带了几个不依赖第三方库的 Python 脚本，用来数句长、看连接词等特征，顺便提示可能的问题。

在 Skill 目录下可以这样跑：

```bash
python scripts/analyze_style.py sample.txt --lang zh
python scripts/check_style.py draft.txt profile.json --section introduction

```

不过脚本算出来的数只能当参考，能不能算准、合不合语境和学术规范，还得人来判断。怎么配可以看 `academic-narrative-reconstruction/assets/style-config-guide.md`。

## 使用边界

* 一切以你提供的材料和已有研究事实为准，**不会瞎编数据、结果或文献**。
* 实证设计主要是用来帮你理清研究和框定叙事范围的，不能代替完整的方法或统计审稿。
* 文献是不是真的、研究判断靠不靠谱、最后交出去的稿子长啥样，得由作者自己把关负责。
* 本地脚本跑通、结构测过了，不代表文章就写得好，更不保证能中稿。
* 别把没授权的论文、个人写作样本或隐私材料往公开仓库里传。

## 项目结构

```text
.
├── academic-narrative-reconstruction/
│   ├── SKILL.md        # 技能入口和工作流
│   ├── references/     # 方法和复核参考资料
│   ├── assets/         # 模板和风格配置
│   └── scripts/        # 可选的风格分析脚本
├── evals/              # 模拟案例和测试
├── CHANGELOG.md        # 版本记录
├── TEST-REPORT.md      # 本地测试说明
└── LICENSE             # MIT 许可证

```

## 测试

在仓库根目录运行：

```bash
python -X utf8 evals/test_scripts.py

```

主要测的是脚本、命令行调用和部分引用结构。具体结果和局限看 `TEST-REPORT.md`。

## 作者与许可证

作者：王铭勋。

采用 [MIT License](LICENSE) 开源。