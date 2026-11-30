# Skills

用中文学习电子工程的个人 AI 技能库。可安装到支持 Agent Skills 的工具，也可把教学指令复制到普通聊天。

## 选择技能

| 技能 | 适合学习 | 入口 |
| --- | --- | --- |
| **电子工程全科导师 v2.1.0** | 系统学习 15 门电子工程课程，涵盖模电、数电、电源、嵌入式、PCB、控制等，并补充工程数学、DSP 和通信 | [使用指南](skills/electronic-engineering-tutor/README.md) · [SKILL.md](skills/electronic-engineering-tutor/SKILL.md) |
| **数字电子电路与数字系统导师 v1.1.0** | 专攻 CMOS、组合逻辑、时序与跨时钟域（CDC）、Verilog 和数字硬件验证 | [使用指南](skills/digital-electronics-tutor/README.md) · [SKILL.md](skills/digital-electronics-tutor/SKILL.md) |

## 下载 ZIP 或复制指令

| 技能 | Claude 网页版 / Cowork | Gemini Skills / WorkBuddy | 普通聊天 |
| --- | --- | --- | --- |
| 电子工程全科导师 | [完整 ZIP](downloads/electronic-engineering-tutor/2.1.0/electronic-engineering-tutor.zip?raw=true) | [网页导入 ZIP](downloads/electronic-engineering-tutor/2.1.0/electronic-engineering-tutor-web.zip?raw=true) | [通用指令](skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md) · [精简版](skills/electronic-engineering-tutor/portable/PROMPT-LITE.txt) |
| 数字电子电路与数字系统导师 | [完整 ZIP](downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor.zip?raw=true) | [网页导入 ZIP](downloads/digital-electronics-tutor/1.1.0/digital-electronics-tutor-gemini-import.zip?raw=true) | [通用指令](skills/digital-electronics-tutor/portable/TUTOR-PROMPT.md) · [精简版](skills/digital-electronics-tutor/portable/PROMPT-LITE.txt) |

- **Claude 网页版 / Cowork**　打开 **Customize → Skills → Create skill → Upload a skill**，上传完整 ZIP。
- **Gemini Skills**　在 **自定义 → Skills → 创建 → 上传** 选择网页导入 ZIP。
- **WorkBuddy**　在 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能** 选择网页导入 ZIP。
- **开通技能上传的 ChatGPT 工作区**　从 **Plugins → Skills → Add** 进入，按界面提示选择文件。
- **普通聊天、项目指令或模型 API**　粘贴通用指令后提出学习问题。支持附件时可补充[全科知识文件](skills/electronic-engineering-tutor/README.md#通用指令与知识附件)或[数字电路知识文件](skills/digital-electronics-tutor/portable/KNOWLEDGE.md)。

## 安装到 Codex、Claude Code、Cursor 等 Agent

在要使用技能的项目中，用支持 `gh skill` 的 GitHub CLI 执行所选技能对应的一行。以下以 Codex 为例。

```sh
gh skill install TimeTravelCoder/skills electronic-engineering-tutor --agent codex --scope project
gh skill install TimeTravelCoder/skills digital-electronics-tutor --agent codex --scope project
```

其他 Agent 可按各自的指南选择代理标识，或手动复制整个技能目录。[全科导师平台指南](skills/electronic-engineering-tutor/README.md#本地代理) · [数字电路导师平台指南](skills/digital-electronics-tutor/references/platform-compatibility.md) · [GitHub CLI 文档](https://cli.github.com/manual/gh_skill_install)

也可把下面这段话发给你的 AI 助手，把方括号里的内容换成选好的技能名，例如 `electronic-engineering-tutor`。

> 请读取 https://github.com/TimeTravelCoder/skills 的 README，在当前客户端使用［技能名］。支持 Agent Skills 时，把仓库里对应的完整技能目录安装到当前项目，检查客户端能否发现它，并告诉我调用方式。需要手动导入时，请给我对应的 ZIP 下载链接和上传入口。只有普通聊天时，请读取对应的通用聊天指令，并按它开始教学。

## 试一道题

- **全科导师**　“从节点电流定律推导 RC 低通的时间常数和截止频率，再用 1 kΩ、100 nF 核对。” [RC 交互实验](skills/electronic-engineering-tutor/examples/visuals/rc-explorer.html) · [MOSFET 夹断课例](skills/electronic-engineering-tutor/examples/mosfet-lesson.md) · [验证记录](skills/electronic-engineering-tutor/VALIDATION.md)
- **数字电路导师**　“从电压和 MOS 开关讲 CMOS 与非门，再用四行真值表核对。” [数字电路交互实验](skills/digital-electronics-tutor/examples/interactive.html) · [验证记录](skills/digital-electronics-tutor/tests/verification.md)

如需从源码重新生成全科导师的两个 ZIP，可克隆本仓库，在仓库根目录用 Python 3.9 或更新版本运行 `python3 scripts/export_skill.py`。
