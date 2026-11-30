# 电子工程全科导师 v2.1.0

用中文从现象、术语与物理机理推导模型，再做数值、仿真、测量和硬件设计。一个 [SKILL.md](SKILL.md) 按需加载 15 门课程，以及工程数学、DSP 和通信。课程规划、专业图解、Obsidian 和工程审查见[课程地图](references/curriculum-map.md)与[模板索引](templates/index.md)。

## 选用方式

| 当前使用环境 | 操作 |
| --- | --- |
| 原生 Agent Skills | 把整个 electronic-engineering-tutor 文件夹复制到宿主的技能目录，或按下文上传 ZIP。 |
| 能读取项目文件、需要显式指定入口 | 把完整目录放入可读工作区，在对话中给出实际路径，并让代理读取其中的 SKILL.md。 |
| 普通聊天、自定义指令、项目指令、模型 API | 粘贴通用指令，需要时另附知识文件。 |
| 仍可编辑的 Gemini Gem | 依照[Gem 设置](GEM-INSTRUCTIONS.md)粘贴通用指令并选附件。 |

平台说明核验于 2026-11-30。实际发现路径、上传入口和运行工具依账号、客户端、授权和工作区设置确认。[Agent Skills 规范](https://agentskills.io/specification)

## 本地代理

下表给出技能文件夹的父目录。最终入口示例是 .agents/skills/electronic-engineering-tutor/SKILL.md。共享同一项目的多个代理时，优先选择它们共同支持的 .agents/skills/。只为所需的发现路径放置同名技能。

| 代理 | 项目级 | 用户级 | 如何调用 |
| --- | --- | --- | --- |
| Codex | .agents/skills/ | ~/.agents/skills/ | 技能选择器，或输入 $electronic-engineering-tutor。[官方说明](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | .claude/skills/ | ~/.claude/skills/ | /electronic-engineering-tutor。[官方说明](https://code.claude.com/docs/en/skills) |
| Google Antigravity App、CLI、独立 IDE | .agents/skills/ | ~/.gemini/config/skills/ | App 或 CLI 输入 /electronic-engineering-tutor，CLI 可 /skills reload。IDE 在代理侧栏的 Customizations 查看。[官方说明](https://antigravity.google/docs/skills) |
| Gemini CLI | .agents/skills/ | ~/.agents/skills/ | /skills list 后在提问中点名。也支持 .gemini/skills/ 及其用户级目录。[官方说明](https://geminicli.com/docs/cli/skills/) |
| Cursor | .agents/skills/ 或 .cursor/skills/ | ~/.agents/skills/ 或 ~/.cursor/skills/ | 在 / 菜单选择或点名。云代理单独管理个人技能同步。[官方说明](https://cursor.com/docs/skills) |
| GitHub Copilot | .agents/skills/ 或 .github/skills/ | CLI 可用 ~/.copilot/skills/ 或 ~/.agents/skills/ | VS Code 从聊天 / 菜单选择，CLI 可用 /skills get electronic-engineering-tutor。云代理从仓库配置加载。[VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) · [CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) |
| OpenCode | .opencode/skills/ 或 .agents/skills/ | ~/.config/opencode/skills/ | 在提问中点名，让代理调用相应技能。[官方说明](https://opencode.ai/docs/skills/) |
| Cline | .cline/skills/ | ~/.cline/skills/ | 在 Skills 面板确认启用，再在问题中点名。[官方说明](https://docs.cline.bot/customization/skills) |
| OpenClaw | 工作区的 skills/ | ~/.openclaw/skills/ | /electronic-engineering-tutor，或用技能列表确认可用。[官方说明](https://docs.openclaw.ai/tools/skills) |
| Devin Local | .devin/skills/ 或 .agents/skills/ | ~/.config/devin/skills/ | /electronic-engineering-tutor。[官方说明](https://docs.devin.ai/desktop/devin-local/customizations) |

用 GitHub CLI 安装时，可使用以下命令。代理标识依 gh skill install --help 选择，例如 codex、claude-code、cursor、antigravity、gemini-cli、github-copilot、opencode。具体客户端存在别名或目录差异时，可根据上表复制文件夹。[GitHub CLI](https://cli.github.com/manual/gh_skill_install)

```sh
gh skill install TimeTravelCoder/skills electronic-engineering-tutor --agent codex --scope project
```

对只支持项目文件的代理，可以说：

> 请读取工作区电子工程导师目录里的 SKILL.md。从该文件所在的目录解析参考路径，依据主题只读取有关章节。当前学习问题是：为什么 RC 低通的时间常数越大，截止频率越低？

## 应用内导入

两个 ZIP 均可从[仓库首页的下载表](https://github.com/TimeTravelCoder/skills#网页端与桌面应用)取得。从仓库根目录运行 `python3 scripts/export_skill.py` 可生成两个 ZIP。需要 Python 3.9+。可加 `--output-dir <目录>` 指定保存位置。

| 应用 | 导入和执行 |
| --- | --- |
| Gemini 网页端或 Mac | 在 Skills 页面通过 **创建 → 上传** 选择 electronic-engineering-tutor-web.zip。其顶层直接含 SKILL.md，统一将 EDA 源文件用兼容的文本扩展名保存。在聊天中从技能选择器挑选或按名称启用。交互教学页可下载后用浏览器打开。[导入规则](https://support.google.com/gemini/answer/18977944) · [技能文件类型](https://support.google.com/gemini/answer/17094296) |
| WorkBuddy 桌面版 | 在 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能** 选择 electronic-engineering-tutor-web.zip，再在「已安装」查找技能。[官方说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market#上传技能) |
| Claude 网页版 / Cowork | 在 **Customize → Skills → Create skill → Upload a skill** 选择 electronic-engineering-tutor.zip。ZIP 有一个与技能同名的顶层目录。需要相应的代码执行能力与上传权限。Cowork 的账号技能同步依当前设置。[上传步骤](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [ZIP 结构](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [同步说明](https://code.claude.com/docs/en/skills) |
| ChatGPT 的技能上传 | 有上传权限的工作区从 **Plugins → Skills → Add → Upload from your computer** 进入，按界面接受的格式选择。也可在 ChatGPT 项目说明中粘贴通用指令，并把知识文件作为项目附件。[技能官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [项目官方说明](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| Gemini Gem | 仍显示可编辑的 Gem 时按[Gem 指令入口](GEM-INSTRUCTIONS.md)配置。新建的长期用法可按账号提供的 Gemini Skills 入口选择。[迁移说明](https://support.google.com/gemini/answer/18560919) |

网页上传版将 .cir、.circ 和 .sv 教学源码保存为相应的 .txt 附件。下载后去掉最后一段 .txt 即可用配套工具打开，完整 ZIP 保留可直接运行的文件名。

## 通用指令与知识附件

普通 ChatGPT、Claude、Gemini、DeepSeek、Kimi、通义等聊天可使用[通用中文教学指令](CHAT-INSTRUCTIONS.md)。输入框较短时可使用[精简指令](portable/PROMPT-LITE.txt)。需要长期配置时，把全文放入该产品提供的项目说明、自定义指令或应用的系统指令。在模型 API 或自建代理中，将本页指定的通用指令作为应用指令，把所需章节另作参考上下文。支持标准技能的框架也可直接加载完整目录。仿真、文件、联网和图形预览依赖实际宿主能力。

有附件时按主题选择：

- [电路、模拟、数字、信号、器件、工程数学与 DSP](portable/knowledge-01-foundations.txt)
- [电源、MCU、嵌入式、PCB、电磁、传感器与电机](portable/knowledge-02-hardware.txt)
- [控制、FPGA、通信、教学、仿真、硬件验证与笔记](portable/knowledge-03-systems-practice.txt)

## 示例与快速检查

- **理论与交互**　[RC 滤波器](examples/visuals/rc-explorer.html) · [NMOS 输出特性](assets/nmos-output.html) · [NMOS 夹断推导](examples/mosfet-lesson.md)
- **可运行实验**　[LTspice RC](examples/ltspice/rc-lab.md) · [NMOS 扫描与原有 LTspice 数据](references/mosfet-example.md) · [Logisim 全加器](examples/logisim/full-adder.md) · [HDL 计数器](examples/hdl/counter.md)
- **测试提示**　“从节点电流定律推导 1 kΩ、100 nF 的 RC 低通。先定义术语，解释 time constant 与截止频率，再给运行状态明确的验证方法。”检查时间常数 100 µs、截止频率约 1591.55 Hz、零初态与接线。再用“假设当前只能回复文本”检查图、代码和仿真状态是否如实表述。
- [验证记录](VALIDATION.md)列明实际核验范围。
