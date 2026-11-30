# 中文电子工程 AI 技能库

从术语和物理直觉入手，逐步学习公式推导、电路仿真和硬件设计。两项技能都可以安装到支持 Agent Skills 的客户端，也可以把教学指令复制到普通 AI 聊天。

## 选择技能

| 技能 | 适合学什么 | 技能名 |
| --- | --- | --- |
| [电子工程全科导师](skills/electronic-engineering-tutor/README.md) · v2.1.0 | 系统学习 15 门课程，涵盖电路、模电、数电、电源、嵌入式、PCB、控制等，另有工程数学、DSP 和通信 | `electronic-engineering-tutor` |
| [数字电子电路与数字系统导师](skills/digital-electronics-tutor/README.md) · v1.1.0 | 专攻 CMOS、组合逻辑、时序、跨时钟域（CDC）、Verilog 和数字硬件验证 | `digital-electronics-tutor` |

## 安装与使用说明

[让 AI 帮你安装](#描述性安装语言) · [WorkBuddy、Gemini、Claude 下载](#网页端与桌面应用) · [本地 Agent 命令](#安装到本地-agent) · [普通 AI 聊天](#普通-ai-聊天)

### 描述性安装语言

把下面这段话发给正在使用的 AI 助手，将方括号里的内容换成上表的技能名。

```text
请从 https://github.com/TimeTravelCoder/skills 安装【填入技能名】。先按仓库 README 识别当前客户端和工作区，优先装到当前项目。请安装这个技能的完整目录，保留 SKILL.md、参考资料和实验文件，并保留已有的本地修改。完成后检查客户端是否能加载该技能，告诉我安装位置、调用方式和验证结果。若需要我手动上传，请给我对应的 ZIP 下载链接和上传入口。若只能聊天，请读取该技能的通用指令并在本对话中使用。
```

也可以直接复制已填好技能名的版本。[安装全科导师](docs/INSTALL-PROMPTS.md#首次安装电子工程全科导师) · [安装数字电路导师](docs/INSTALL-PROMPTS.md#首次安装数字电路导师) · [更新及上传话术](docs/INSTALL-PROMPTS.md)

### 网页端与桌面应用

按你的客户端选一列，下载所选技能的 ZIP。

| 技能 | WorkBuddy / Gemini Skills | Claude 网页版 / Cowork |
| --- | --- | --- |
| 电子工程全科导师 | [下载导入 ZIP](downloads/electronic-engineering-tutor/2.1.0/electronic-engineering-tutor-web.zip?raw=true) | [下载完整 ZIP](downloads/electronic-engineering-tutor/2.1.0/electronic-engineering-tutor.zip?raw=true) |
| 数字电子电路与数字系统导师 | [下载导入 ZIP](downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor-gemini-import.zip?raw=true) | [下载完整 ZIP](downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor.zip?raw=true) |

| 客户端 | 上传入口 |
| --- | --- |
| WorkBuddy | **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**。上传后在「已安装」确认启用。 |
| Gemini Skills | **自定义 → Skills → 创建 → 上传**。 |
| Claude 网页版 / Cowork | **Customize → Skills → Create skill → Upload a skill**。在 Claude 网页版上传并启用，Cowork 使用账号同步的技能。 |

WorkBuddy 和 Gemini 的导入包在 ZIP 顶层放置 `SKILL.md`。Claude 的完整包在 ZIP 顶层放置与技能同名的文件夹。有技能上传入口的 ChatGPT 工作区或 Kimi Work，可按客户端提示选择支持的格式。[分平台上传说明](docs/INSTALLATION.md#应用内上传)

### 安装到本地 Agent

打开要使用技能的 Git 项目，在终端运行你要安装的那一行。需要支持 `gh skill` 的 GitHub CLI，以下以 Codex 为例。

```sh
gh skill install TimeTravelCoder/skills electronic-engineering-tutor --agent codex --scope project
gh skill install TimeTravelCoder/skills digital-electronics-tutor --agent codex --scope project
```

| 客户端 | `--agent` 参数 |
| --- | --- |
| Codex | `codex` |
| Claude Code | `claude-code` |
| Cursor | `cursor` |
| Google Antigravity | `antigravity` |
| GitHub Copilot | `github-copilot` |
| Gemini CLI | `gemini-cli` |
| OpenCode | `opencode` |

跨项目使用时，把 `--scope project` 换成 `--scope user`。手动安装时，下载上表的完整 ZIP，解压并把整个技能文件夹放入客户端的技能目录。例如 Codex 项目级安装的入口是 `.agents/skills/<技能名>/SKILL.md`。[手动安装及其他客户端](docs/INSTALLATION.md#手动复制) · [GitHub CLI 文档](https://cli.github.com/manual/gh_skill_install)

### 普通 AI 聊天

在 ChatGPT、DeepSeek、Kimi、通义等普通对话中，复制一份指令到新对话，再发学习主题。想在同一个项目里持续使用，也可以把全文放入项目指令。

| 技能 | 可粘贴的指令 |
| --- | --- |
| 电子工程全科导师 | [通用版](skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md) · [精简版](skills/electronic-engineering-tutor/portable/PROMPT-LITE.txt) |
| 数字电子电路与数字系统导师 | [通用版](skills/digital-electronics-tutor/portable/TUTOR-PROMPT.md) · [精简版](skills/digital-electronics-tutor/portable/PROMPT-LITE.txt) |

支持附件时，可按需加入[全科知识文件](skills/electronic-engineering-tutor/README.md#通用指令与知识附件)或[数字电路知识文件](skills/digital-electronics-tutor/portable/KNOWLEDGE.md)。

## 开始学习

安装后打开一个新对话，在技能列表里选中导师，或在提问里点名。在 Codex 可输入 `$electronic-engineering-tutor` 或 `$digital-electronics-tutor`。在 Claude Code 或 Antigravity App / CLI 中，用 `/` 加同一个技能名。普通聊天粘贴指令后就可以提问。

| 想试哪项技能 | 可以问 | 用什么核对 |
| --- | --- | --- |
| 全科导师 | 从节点电流定律推导 RC 低通。先解释时间常数和截止频率，再用 1 kΩ、100 nF 算出结果。 | 时间常数 100 µs，截止频率约 1.59 kHz。[RC 交互实验](skills/electronic-engineering-tutor/examples/visuals/rc-explorer.html) · [MOSFET 夹断课例](skills/electronic-engineering-tutor/examples/mosfet-lesson.md) |
| 数字电路导师 | 从 MOS 开关解释 CMOS 与非门，说明晶体管怎么串并联，再核对四行真值表。 | PMOS 并联、NMOS 串联，按 00、01、10、11 输入时输出依次为 1、1、1、0。[数字电路交互实验](skills/digital-electronics-tutor/examples/interactive.html) |

要实际操作交互实验，打开实验链接，在 GitHub 选择 **Download raw file** 下载 HTML，再用浏览器打开。[全科导师验证记录](skills/electronic-engineering-tutor/VALIDATION.md) · [数字电路导师验证记录](skills/digital-electronics-tutor/tests/verification.md)

## 更新与排查

- **找不到技能**　使用 GitHub CLI 安装时可先运行 `gh skill list` 检查文件位置，再到客户端的技能列表确认是否已加载。应用内上传的技能可在「已安装」确认启用。[首次使用与排查](docs/INSTALLATION.md#首次使用与验收)
- **已有旧版本**　按原来的安装方式更新，先核对客户端实际加载的目录。[更新步骤](docs/INSTALLATION.md#更新或找不到技能) · [让 AI 帮你更新](docs/INSTALL-PROMPTS.md#更新已安装的数字电路导师)
- **想从源码生成全科导师 ZIP**　在仓库根目录运行 `python3 scripts/export_skill.py`，需要 Python 3.9 或以上版本。[打包脚本](scripts/export_skill.py)
