# 数字电路导师跨平台使用说明

适用版本 1.1.0。平台资料核对于 2026-11-30。若你是第一次用，先选一条与你的产品入口匹配的路径。

| 你的入口 | 使用文件 | 做法 |
|---|---|---|
| 本地 Agent 可读技能目录 | `digital-electronics-tutor.zip` | 解压，把完整 `digital-electronics-tutor` 文件夹放入平台的技能目录 |
| 平台能导入 Agent Skill ZIP | 按下面的云端表选择 ZIP | 保留各平台要求的 ZIP 层级 |
| 有项目指令、助手指令或系统指令 | `TUTOR-PROMPT.md` | 复制内容到指令区域。可把 `KNOWLEDGE.md` 作为知识附件 |
| 只有普通聊天框 | `TUTOR-PROMPT.md` 或 `PROMPT-LITE.txt` | 粘贴后另发具体问题。新聊天需要重新提供指令 |

## 本地 Agent

多个工具共用一个项目时，可先把全包解压到 `<项目>/.agents/skills/digital-electronics-tutor/SKILL.md` 对应的位置。下表专用路径均表示父目录，下一层是 `digital-electronics-tutor`，其中有入口 `SKILL.md` 和原有子目录。每个平台选一个有效位置即可。

| 产品 | 项目根下的目录 | 本机个人目录 | 官方文档 |
|---|---|---|---|
| Codex CLI、IDE 扩展 | `.agents/skills/` | `~/.agents/skills/` | [Codex](https://learn.chatgpt.com/docs/build-skills) |
| Google Antigravity App、CLI、IDE | `.agents/skills/` | `~/.gemini/config/skills/` | [Antigravity](https://antigravity.google/docs/skills) |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | [Claude Code](https://code.claude.com/docs/en/skills) |
| GitHub Copilot CLI、代理等支持技能的入口 | `.agents/skills/` 或 `.github/skills/` | `~/.agents/skills/` 或 `~/.copilot/skills/` | [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |
| Cursor 本地代理 | `.agents/skills/` 或 `.cursor/skills/` | `~/.agents/skills/` 或 `~/.cursor/skills/` | [Cursor](https://cursor.com/help/customization/skills) |
| OpenCode | `.agents/skills/` 或 `.opencode/skills/` | `~/.agents/skills/` 或 `~/.config/opencode/skills/` | [OpenCode](https://opencode.ai/docs/skills) |
| Qwen Code | `.agents/skills/` 或 `.qwen/skills/` | `~/.agents/skills/` 或 `~/.qwen/skills/` | [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) |
| Kimi Code CLI | `.agents/skills/` 或 `.kimi-code/skills/` | `~/.agents/skills/` 或默认 `~/.kimi-code/skills/` | [Kimi Code CLI](https://www.kimi.com/code/docs/kimi-code-cli/customization/skills.html) |
| Gemini CLI | `.agents/skills/` 或 `.gemini/skills/` | `~/.agents/skills/` 或 `~/.gemini/skills/` | [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [迁往 Antigravity CLI](https://antigravity.google/docs/cli/gcli-migration/) |
| Cline | `.cline/skills/` | `~/.cline/skills/` | [Cline](https://docs.cline.bot/customization/skills) |
| Kiro | `.kiro/skills/` | `~/.kiro/skills/`（IDE、CLI） | [Kiro](https://kiro.dev/docs/skills/) |
| Amp | `.agents/skills/` | `~/.config/agents/skills/` 或 `~/.agents/skills/` | [Amp](https://ampcode.com/docs/customize/skills) |
| OpenClaw | `skills/` 或 `.agents/skills/`（相对其代理工作区） | 默认状态目录下可用 `~/.agents/skills/`，也可用配置的状态目录 `skills/` | [OpenClaw](https://docs.openclaw.ai/tools/skills) |
| Hermes Agent | `.hermes/skills/` 或 `.agents/skills/`（Git 项目） | `~/.hermes/skills/`，或在 `skills.external_dirs` 中登记共享目录 | [Hermes Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) |
| Devin Local | `.devin/skills/` 或 `.agents/skills/`，还读取旧位置 `.windsurf/skills/` | `~/.config/devin/skills/` 或 `~/.agents/skills/` | [Devin Local](https://docs.devin.ai/desktop/devin-local/customizations) |

### 发现与调用

1. 打开该项目。Codex 可用 `$digital-electronics-tutor`，Claude Code 可用 `/digital-electronics-tutor`，Antigravity App 或 CLI 可用同一斜杠命令，OpenCode 可用 `@digital-electronics-tutor`。在其他客户端，从其技能列表选择，或让代理使用这个名字的技能。
2. Antigravity App 在项目的 Customizations 查看技能，IDE 在代理侧栏 Customizations 查看。运行中的 CLI 可用 `/skills reload` 或新开会话。Gemini CLI 可用 `/skills list` 查看，并核对项目目录信任状态。 [Antigravity](https://antigravity.google/docs/skills) · [Gemini CLI](https://geminicli.com/docs/cli/tutorials/skills-getting-started/)
3. 若找不到技能，检查打开的工作区是否正确、`SKILL.md` 是否大小写完全一致、是否多套了一层同名文件夹。远程代理应在其实际工作区能读取这份技能。用户级目录能否同步到云端取决于产品入口和设置。 [Cursor 本地与云端技能](https://cursor.com/help/customization/skills) · [OpenClaw 按工作区加载](https://docs.openclaw.ai/tools/skills)

此结构按 [Agent Skills 规范](https://agentskills.io/specification) 编写。其他实现优先使用该实现公布的技能目录和显式调用方式。

## 网页、桌面和 API

| 平台入口 | 文件与方式 | 官方文档 |
|---|---|---|
| Gemini Apps 的 Skills | 使用 `digital-electronics-tutor-gemini-import.zip`，其第一层为 `SKILL.md`。网页或 Mac 应用打开 Customize → Skills → Create → Upload。原生实验后缀在该包中增加 `.txt`，恢复到本地运行时去掉末尾 `.txt` | [导入说明](https://support.google.com/gemini/answer/17094296?hl=en) |
| 仍提供旧版 Gemini Gem 的账户 | 把 `TUTOR-PROMPT.md` 粘贴到 Instructions，按需添加知识附件。Google 自 2026 年 11 月起分账号迁移，成年个人账号优先走上面的 Skills 入口 | [Gem 指令](https://support.google.com/gemini/answer/15146780) · [迁移安排](https://support.google.com/gemini/answer/18560919?hl=en) |
| Claude 网页版 | 支持自定义技能的账户在 Customize → Skills 上传完整 ZIP。ZIP 第一层是技能文件夹。若使用 Claude Projects，可复制通用指令到项目指令并按需上传知识附件 | [Claude 技能包](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Claude Projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) |
| ChatGPT | 有 Skills 上传入口的工作区可从 Skills → Add → Upload from your computer 进入。如界面接受 ZIP，可选择完整包。也可在 ChatGPT Projects 的项目设置加入通用指令，再上传知识附件。在账号未显示上传入口时使用项目或普通聊天 | [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| Kimi Work 桌面 | 官方文档列出 ZIP 或 MD 技能导入。优先选择完整包。若界面仅接受单文件，可选 `SKILL.md`，或直接使用自包含指令 | [Kimi Skills](https://www.kimi.ai/features/skills) |
| OpenAI Responses API、Claude API | 具备相应代码执行环境的原生 Skill，可按各自 API 文档使用完整目录包。API 集成仅有模型指令时，复制 `TUTOR-PROMPT.md` 到相应指令字段，按需传入知识内容 | [OpenAI API Skills](https://developers.openai.com/api/docs/guides/tools-skills) · [Claude API Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |

DeepSeek、通义、豆包、腾讯元宝、Kimi 或其他普通聊天入口，直接采用表首的「只有普通聊天框」方法。若输入框或自定义指令字段有长度限制，可用 `PROMPT-LITE.txt`。对于在工作流或本地模型宿主配置的助手，把完整通用指令作为该助手的指令，并明确将学员问题当作普通用户输入。只有支持项目资料或附件时才需要额外上传 `KNOWLEDGE.md`。

## 导入后的检查

在新对话使用同一道题，以便横向比较：

> 用数字电路导师教我为什么 2 ns 的异步脉冲会被周期 20 ns 的时钟漏掉。先定义必要术语，用统一时间轴说明，并指出你是否实际做了仿真。

符合预期的讲解会说明相邻采样沿之间可能完整容纳该脉冲，解释两级同步器适用的持续单比特条件，并注明简图是示意。第二道可试「用 ABCD 行列绕边化简 1 在 m0、m2、m8，无关项 m10 的卡诺图」，结果应为 $\bar B\bar D$，四角成组。只具聊天或文件查看能力时也能完成两道题。执行 LTspice、Logisim 或 HDL 工具仍依赖当前运行环境。
