# 安装与使用说明

| 要学什么 | 技能名 | 目录 |
| --- | --- | --- |
| 数字逻辑、时序、跨时钟域、Verilog 与硬件实践 | `digital-electronics-tutor` | [数字电路导师](../skills/digital-electronics-tutor/) |
| 器件、电路及 15 门电子工程课程的推导与实验 | `electronic-engineering-tutor` | [电子工程全科导师](../skills/electronic-engineering-tutor/) |

先查看你的客户端是否支持 Agent Skills、在应用内导入技能，或只能接受聊天和项目指令。想让助手代为判断并执行，可复制[描述性安装语言](INSTALL-PROMPTS.md)。

## 本地 Agent

### 用 GitHub CLI

在你实际使用技能的 Git 项目里，运行下面与你目标一致的一行。示例以 Codex 为目标，默认项目范围。

```sh
gh skill install TimeTravelCoder/skills digital-electronics-tutor --agent codex --scope project
gh skill install TimeTravelCoder/skills electronic-engineering-tutor --agent codex --scope project
```

| 客户端 | `--agent` 标识 |
| --- | --- |
| Codex | `codex` |
| Claude Code | `claude-code` |
| Cursor | `cursor` |
| Google Antigravity | `antigravity` |
| GitHub Copilot | `github-copilot` |
| Gemini CLI | `gemini-cli` |
| OpenCode | `opencode` |

用 `gh skill install --help` 查看你安装的 GitHub CLI 支持的其他代理。要在本机跨项目使用，选 `--scope user`。有多个工作区时，先确认命令运行在哪个项目，远程 Agent 则使用自己的执行环境。安装后可用 `gh skill list` 核对文件位置，再在实际客户端检查能否加载。两者分别验证文件安装和客户端发现。 [GitHub CLI 安装](https://cli.github.com/manual/gh_skill_install) · [列出已安装技能](https://cli.github.com/manual/gh_skill_list)

### 手动复制

下载并解压完整技能 ZIP，或从 Git 仓库取得 `skills/<技能名>/`。只复制要用的那一个完整目录，保留 `SKILL.md` 和随附的参考、资源及脚本。以数字电路导师为例，Codex 项目范围的入口为 `<项目>/.agents/skills/digital-electronics-tutor/SKILL.md`。Claude Code 项目范围使用 `.claude/skills/`，Cline 使用 `.cline/skills/`。 [数字电路导师的客户端路径表](../skills/digital-electronics-tutor/references/platform-compatibility.md#本地-agent) · [全科导师的客户端路径表](../skills/electronic-engineering-tutor/README.md#本地代理)

## 应用内上传

### 数字电路导师

| 应用 | ZIP 与入口 |
| --- | --- |
| Gemini Skills | 用 [Gemini 导入 ZIP](../downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor-gemini-import.zip?raw=true)，ZIP 顶层有 `SKILL.md`。打开 **自定义 → Skills → 创建 → 上传**。 [Google 官方帮助](https://support.google.com/gemini/answer/17094296?hl=en) |
| Claude 网页版 | 用 [完整 Skill ZIP](../downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor.zip?raw=true)，ZIP 顶层为同名技能文件夹。打开 **Customize → Skills → Create skill → Upload a skill**。 [Claude 官方帮助](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) |
| WorkBuddy 桌面版 | 打开 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**，可选[顶层含 SKILL.md 的 ZIP](../downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor-gemini-import.zip?raw=true)。在「已安装」检查状态。 [WorkBuddy 官方帮助](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market#上传技能) |
| ChatGPT 技能工作区、Kimi Work 桌面 | 从账户可用的技能导入入口选择它接受的文件格式。接受带文件夹的 ZIP 时使用[完整 Skill ZIP](../downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor.zip?raw=true)。 [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Kimi Skills](https://www.kimi.ai/features/skills) |

Gemini / WorkBuddy 导入包内的 `.cir.txt`、`.circ.txt`、`.v.txt` 和 `.sv.txt` 是可读的实验源文件。要在本机模拟器运行，可直接用完整包，或将这些源文件另存并去掉最后的 `.txt`。

### 电子工程全科导师

| 应用 | 选择包 |
| --- | --- |
| Gemini Skills、WorkBuddy | [全科导师应用内导入 ZIP](../downloads/electronic-engineering-tutor/2.1.0/electronic-engineering-tutor-web.zip?raw=true)，顶层直接含 `SKILL.md` |
| Claude 网页版 / Cowork | [全科导师完整 Skill ZIP](../downloads/electronic-engineering-tutor/2.1.0/electronic-engineering-tutor.zip?raw=true)，ZIP 顶层是技能文件夹 |
| ChatGPT 技能工作区、Kimi Work 桌面 | 从可用入口按界面接受的格式上传，或使用下一节的通用指令 |

若需要重新打包，在仓库根目录运行 `python3 scripts/export_skill.py`，需 Python 3.9+，可用 `--output-dir` 指定输出。 [全科导师应用内导入](../skills/electronic-engineering-tutor/README.md#应用内导入) · [打包脚本](../scripts/export_skill.py)

## 普通聊天或项目指令

复制数字电路导师的[通用指令](../skills/digital-electronics-tutor/portable/TUTOR-PROMPT.md)或全科导师的[通用指令](../skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md)，作为新聊天的首条消息。有项目指令或助手指令的产品，也可把全文粘贴到对应设置。数字电路导师有[精简指令](../skills/digital-electronics-tutor/portable/PROMPT-LITE.txt)和[可选知识附件](../skills/digital-electronics-tutor/portable/KNOWLEDGE.md)。全科导师也提供[精简指令](../skills/electronic-engineering-tutor/portable/PROMPT-LITE.txt)和[按主题选取的知识附件](../skills/electronic-engineering-tutor/README.md#通用指令与知识附件)。需要在另一聊天继续时，使用已有项目或重新提供这段指令。

## 首次使用与验收

1. 重开目标客户端的会话。在 Codex 输入 `$digital-electronics-tutor`，在 Claude Code、Antigravity App 或 CLI 输入 `/digital-electronics-tutor`。其他入口从技能列表选择，或在提问时点名。使用全科导师时换成 `electronic-engineering-tutor`。
2. 数字电路导师可问：「从电压和 MOS 开关解释 CMOS 与非门。先定义术语，给出 PMOS 和 NMOS 的串并联，以及按 00、01、10、11 排列的真值表。」预期是 PMOS 并联、NMOS 串联，输出依次为 1、1、1、0。全科导师可问：「为什么叫跨导？先讲电导，再给出定义、单位和适用条件。」
3. 文件已复制、技能已加载、示例已运行是三个不同的结果。若只验证到文件位置，加载仍待确认。若没有仿真环境，保留理论预测和复现实验，标注「待运行」。 [数字电路导师的验证记录](../skills/digital-electronics-tutor/tests/verification.md)

### 更新或找不到技能

- 通过 GitHub CLI 安装过时，可先运行 `gh skill update digital-electronics-tutor --dry-run`。确认目标目录和范围后再对该技能执行更新。用 `--dir` 可限定自定义父目录。手动安装的副本先备份本地修改，再用新文件夹更新。 [GitHub CLI 更新](https://cli.github.com/manual/gh_skill_update)
- 未发现技能时，检查客户端工作区、父目录、`SKILL.md` 大小写、文件夹是否多嵌一层，以及是否有同名旧副本。应用内确认技能已启用。若账号没有相应入口，使用通用指令继续学习。
