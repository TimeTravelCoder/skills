# Skills

个人技能库，用于保存可复用的 AI 教学和工作流程。每项技能放在 skills/<技能名>/ 中，以 SKILL.md 为入口，随包维护参考资料、例题和验证文件。

## 技能目录

| 技能 | 用途 | 开始使用 |
| --- | --- | --- |
| 电子工程全科导师 v2.1.0 | 中文讲解 15 门电子工程课程，并覆盖工程数学、DSP、通信、仿真、硬件调试和 Obsidian 笔记 | [平台与安装指南](skills/electronic-engineering-tutor/README.md) · [通用聊天指令](skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md) · [SKILL.md](skills/electronic-engineering-tutor/SKILL.md) |
| 数字电子电路与数字系统导师 v1.1.0 | 用中文学习 CMOS、组合逻辑、时序与 CDC、Verilog 和硬件实践 | [使用说明](skills/digital-electronics-tutor/README.md) · [通用聊天指令](skills/digital-electronics-tutor/portable/TUTOR-PROMPT.md) · [SKILL.md](skills/digital-electronics-tutor/SKILL.md) |

## 安装数字电子电路与数字系统导师

数字电路导师 v1.1.0 从电压、MOS 开关与 CMOS 电路讲到真值表、卡诺图、时序、跨时钟域和 Verilog，含 LTspice、Logisim 与 HDL 实验、Obsidian 模板和硬件项目路线。

### Codex、Claude Code、Cursor、Antigravity、Copilot 等代理

在要使用技能的项目目录运行以下命令。把 `codex` 换成所用代理的标识，也可按[各平台指南](skills/digital-electronics-tutor/references/platform-compatibility.md)复制整个 `skills/digital-electronics-tutor/` 文件夹。

```sh
gh skill install TimeTravelCoder/skills digital-electronics-tutor --agent codex --scope project
```

> 请从 https://github.com/TimeTravelCoder/skills 安装 `digital-electronics-tutor`。请根据当前客户端选择目录，保留整个 `skills/digital-electronics-tutor/`。装好后检查技能列表，并告诉我如何调用。

### 网页、桌面应用和普通聊天

| 平台 | 选择方式 |
| --- | --- |
| Gemini Skills | 下载 [Gemini 导入 ZIP](downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor-gemini-import.zip?raw=true)，在 **自定义 → Skills → 创建 → 上传** 导入。 |
| Claude 网页版 | 下载 [完整 Skill ZIP](downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor.zip?raw=true)，在 **Customize → Skills → Create skill → Upload a skill** 导入。 |
| WorkBuddy 桌面版 | 打开 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**，选择 [ZIP 根目录含 SKILL.md 的包](downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor-gemini-import.zip?raw=true)。 |
| ChatGPT、DeepSeek、Kimi、通义、豆包等普通聊天 | 粘贴[通用指令](skills/digital-electronics-tutor/portable/TUTOR-PROMPT.md)。有附件功能时可加[知识资料](skills/digital-electronics-tutor/portable/KNOWLEDGE.md)，输入框较短时可用[精简指令](skills/digital-electronics-tutor/portable/PROMPT-LITE.txt)。 |

试用题目：「从电压和 MOS 开关讲 CMOS 与非门，先定义新术语，再用四行真值表核对。」实验执行状态和平台验证范围见[验证记录](skills/digital-electronics-tutor/tests/verification.md)。

## 安装电子工程全科导师

### 让 AI 帮你安装

> 请从 https://github.com/TimeTravelCoder/skills 使用「电子工程全科导师」（electronic-engineering-tutor）。先确认当前客户端和工作区提供的能力。支持 Agent Skills 时，按仓库指南把 skills/electronic-engineering-tutor/ 整个目录安装到当前项目，确认它能被发现后告诉我调用方式。需要应用内上传时，请按该平台生成对应 ZIP。只有普通聊天时，请读取该目录的 CHAT-INSTRUCTIONS.md，然后按指令继续教学。

### 本地或项目代理

在要使用技能的项目目录里运行以下命令。需要支持 gh skill 的 GitHub CLI。以 Codex 为例。

```sh
gh skill install TimeTravelCoder/skills electronic-engineering-tutor --agent codex --scope project
```

在 [平台指南](skills/electronic-engineering-tutor/README.md)里查 Claude Code、Antigravity、Cursor、Copilot、Gemini CLI、OpenCode、Cline、OpenClaw、Devin Local 的路径和调用方式。可以用 gh skill install --help 核对本机 CLI 支持的代理，也可直接复制完整技能文件夹。[GitHub CLI 安装文档](https://cli.github.com/manual/gh_skill_install)

### 网页端与桌面应用

按应用选择下表中的 ZIP。需要从源码重新打包时，在仓库根目录执行以下命令，需要 Python 3.9 或更新版本。

```sh
git clone https://github.com/TimeTravelCoder/skills.git
cd skills
python3 scripts/export_skill.py
```

| 平台 | 选择 |
| --- | --- |
| Gemini Skills、WorkBuddy 桌面版 | 使用 electronic-engineering-tutor-web.zip。Gemini 从自定义的 Skills 页面上传，WorkBuddy 从技能页的「添加技能 → 上传技能」导入。 |
| Claude 网页版 / Cowork | 使用 electronic-engineering-tutor.zip，在 Customize → Skills 中上传。 |
| 支持技能上传的 ChatGPT 工作区 | 从 Plugins → Skills → Add 进入，按界面接受的格式选择技能文件。 |
| 普通聊天、项目指令或模型 API | 复制[通用聊天指令](skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md)或[精简指令](skills/electronic-engineering-tutor/portable/PROMPT-LITE.txt)，有附件能力时添加[知识文件](skills/electronic-engineering-tutor/README.md#通用指令与知识附件)。 |

从 [MOSFET 夹断课例](skills/electronic-engineering-tutor/examples/mosfet-lesson.md) 或 [离线 RC 交互](skills/electronic-engineering-tutor/examples/visuals/rc-explorer.html) 开始。[验证记录](skills/electronic-engineering-tutor/VALIDATION.md)注明实际运行过的工具与结果。
