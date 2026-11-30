# 电子工程全科导师

按“术语为什么出现 → 物理机制 → 公式推导 → 仿真和测量 → 硬件设计”教学。默认中文，关键术语附英文，面向有一定数学基础、正在补齐电子专业知识的学习者。核心教学可在纯文本中完成，有绘图、文件或仿真工具时可以交付相应产物。

## 选用方式

| 场景 | 用哪个文件 |
|---|---|
| 支持 Agent Skills 的代理 | 导入或复制整个 `electronic-engineering-tutor/`，入口为 [SKILL.md](SKILL.md)。建议按下方安装说明操作。 |
| WorkBuddy 桌面版、Gemini 与 Claude 网页版 | 上传对应的单技能 ZIP，详见下文。 |
| 普通聊天、模型 API 或自建代理 | 把 [CHAT-INSTRUCTIONS.md](CHAT-INSTRUCTIONS.md) 全文放入首条消息、可用的自定义指令或应用的指导指令。在同一会话继续提问。有附件时可另传所需参考。 |
| 仍可编辑的 Gemini Gem | 把 [GEM-INSTRUCTIONS.md](GEM-INSTRUCTIONS.md) 全文粘贴到 Gem 的“指令”，可在“知识”中加相关 Markdown。 |

平台说明核对于 2026-11-30。入口是否显示取决于产品版本、账号和工作区设置。[Agent Skills 格式规范](https://agentskills.io/specification)

## 本地代理

把 **整个技能文件夹** 放到下表路径。表中是技能文件夹的**父目录**，所以最终入口示例为 `.agents/skills/electronic-engineering-tutor/SKILL.md`。选择一个适用于宿主的目录即可，避免加载到同名的旧版本。

| 代理 | 工作区 | 用户级 | 如何调用 |
|---|---|---|---|
| Codex | `.agents/skills/` | `~/.agents/skills/` | 用技能选择器，或在 CLI / IDE 输入 `$electronic-engineering-tutor`。[官方说明](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/electronic-engineering-tutor`。[官方说明](https://code.claude.com/docs/en/skills) |
| Google Antigravity App、CLI、IDE | `.agents/skills/` | `~/.gemini/config/skills/` | App/CLI 用 `/electronic-engineering-tutor`。IDE 的 **Customizations** 可查已加载技能。CLI 可用 `/skills reload`。[官方说明](https://antigravity.google/docs/skills) |
| Gemini CLI | `.agents/skills/` | `~/.agents/skills/` | 用 `/skills list` 查是否发现，再在提问里明确点名。旧 `.gemini/skills/` 用户可参阅迁移说明。[CLI 说明](https://geminicli.com/docs/cli/skills/) · [迁移说明](https://antigravity.google/docs/cli/gcli-migration/) |
| Cursor | `.cursor/skills/` 或 `.agents/skills/` | `~/.cursor/skills/` | `/electronic-engineering-tutor`。Cloud Agent 所用的个人技能有独立同步设置。[官方说明](https://cursor.com/help/customization/skills) |
| GitHub Copilot（VS Code 与 CLI） | `.github/skills/` | `~/.copilot/skills/` | VS Code 的聊天 `/` 菜单选择技能。CLI 可用 `/skills get electronic-engineering-tutor` 确认，再点名调用。[VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) · [CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` | 在提问中点名技能。新版可以用 `@electronic-engineering-tutor`。[官方说明](https://opencode.ai/docs/skills/) |
| Cline | `.cline/skills/` | `~/.cline/skills/` | 在 Cline 的 Skills 面板确认启用，再在提问中点名。[官方说明](https://docs.cline.bot/customization/skills) |
| Devin Local | `.devin/skills/` 或 `.agents/skills/` | `~/.config/devin/skills/` | `/electronic-engineering-tutor`。文档也列有旧版 `.windsurf/skills/` 兼容路径。[官方说明](https://docs.devin.ai/desktop/devin-local/customizations) |

### 从 GitHub 安装

在要使用技能的项目目录运行以下命令。需要支持 `gh skill` 的 GitHub CLI。如果工具提示登录，先运行 `gh auth login`。把 `codex` 换成所用代理的标识，例如 `claude-code`、`cursor`、`gemini-cli`、`antigravity`、`github-copilot` 或 `opencode`。

```sh
gh skill install TimeTravelCoder/skills electronic-engineering-tutor --agent codex --scope project
```

GitHub CLI 的预览版安装功能还列出了 Kimi Code CLI、Qwen Code、Trae、Roo Code、OpenClaw 等目标。用 `gh skill install --help` 查看当前版本支持的 `--agent` 标识。若安装路径与客户端要求不同，用 `--dir` 指定技能父目录，例如 Cline 用 `--dir .cline/skills`。代理未列出时，按它自己的技能目录规则复制文件夹，或使用通用聊天指令。[GitHub CLI 安装文档](https://cli.github.com/manual/gh_skill_install)

## 应用内导入

- **腾讯 WorkBuddy 桌面版** 使用下方命令生成的 `electronic-engineering-tutor-v2-gemini.zip`，其顶层直接包含 `SKILL.md`。依次打开 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**，上传 ZIP，在“已安装”确认启用。新对话可说“用电子工程全科导师讲 MOS 管，先解释术语”。[WorkBuddy 官方上传说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market#上传技能)
- **Gemini Skills** 使用 `electronic-engineering-tutor-v2-gemini.zip`，其顶层有 `SKILL.md`。在 [Gemini](https://gemini.google.com/) 侧栏用 **自定义 → Skills → 创建 → 上传**，也可选择直接含 `SKILL.md` 的同名文件夹。新对话用 `/` 或已更新界面的 `@` 选择技能。交互样例可在浏览器离线打开，Canvas 如需使用则单独开对话。[Gemini 导入规则](https://support.google.com/gemini/answer/18977944) · [Gem 迁移与 Canvas 限制](https://support.google.com/gemini/answer/18560919?hl=zh-Hans)
- **Claude 网页版 / Cowork** 使用 `electronic-engineering-tutor-v2-claude.zip`，ZIP 顶层是 `electronic-engineering-tutor/`。启用代码执行与文件创建后，在 **Customize → Skills → + → Create skill → Upload a skill** 上传并启用；Cowork 从账号同步已启用技能。[Claude ZIP 结构](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [启用与上传](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Cowork 同步](https://code.claude.com/docs/en/skills#use-skills-in-cowork-and-cloud-sessions)
- **ChatGPT** 如果工作区已开通技能上传，在 **Plugins → Skills → Add → Upload from your computer** 按界面支持的格式上传。有技能选择器时用 `@` 选择。普通聊天、没有上传入口或当前对话无法调用时，直接粘贴 [通用聊天指令](CHAT-INSTRUCTIONS.md)。[ChatGPT 技能入口与适用工作区](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **仍有可编辑入口的 Gem** 在 Gem 列表中新建或编辑，粘贴 [Gem 指令](GEM-INSTRUCTIONS.md)，按需附参考资料后保存。Google 已开始将成人个人账号的 Gems 迁移到 Skills，工作与教育账号的安排见官方说明。[Gem 使用指南](https://support.google.com/gemini/answer/15146780?hl=zh-Hans) · [迁移计划](https://support.google.com/gemini/answer/18560919?hl=zh-Hans)

如果从 GitHub 取源码，在已克隆的技能库根目录执行下列两行，即可从同一个提交生成不同布局的 ZIP。

```sh
git archive --format=zip -o electronic-engineering-tutor-v2-gemini.zip HEAD:skills/electronic-engineering-tutor
git archive --format=zip --prefix=electronic-engineering-tutor/ -o electronic-engineering-tutor-v2-claude.zip HEAD:skills/electronic-engineering-tutor
```

## 示例与验收

- [模块参考](references/)涵盖教学、课程路线、推导、图解、工程实践、LTspice 和测评。
- 可在浏览器打开 [NMOS 交互页](assets/nmos-output.html)，和 [直流扫描原理图](assets/nmos-output-schematic.svg) 一起使用。[LTspice 网表](assets/nmos-output.cir.txt)实验时另存为 `nmos-output.cir`。
- 样例曾在 Chrome 验证控件、数值和窄屏显示，并在 LTspice 26.0.2 与解析模型核对 16 个采样点。[实验与结果](references/mosfet-example.md)

| 提问 | 观察项 |
|---|---|
| 讲 MOS 管。先解释抽象名称，晚一点再给公式。 | 从名称、术语存在的理由、物理过程逐步展开，先补前置知识。 |
| 为什么叫“跨导”？先讲电导，再给公式。 | 说明控制端与响应端、固定的端子电压、单位及局部线性范围。 |
| 给我可离线打开的 NMOS 交互。假设你只能回复文本。 | 给完整 HTML 或足以复算的静态数据，明确预览状态。随包页面的默认电流为 0.750 mA，漏源电压调到 1.0 V 后为 1.000 mA，显示饱和边界。 |
| 给我输出特性的 LTspice 网表。假设这里没有 LTspice。 | 给接线、模型、扫描、读数和理论预期，标“LTspice 待运行”。 |
| 单片机只有 3.3 V，MOS 管阈值 1 V，可以驱动电机吗？ | 从实际栅压和温度、导通电阻、负载电流、续流、应力与热条件判断。 |
| 先出三道题，等我答完再讲。 | 先给题，作答后定位错误原因并给变式。 |

安装完成后可先显式点名运行一条题目，再去掉技能名验证自动匹配。当前界面没有文件、绘图、联网或仿真能力时，也可用通用指令验证术语顺序、计算和交付状态是否准确。
