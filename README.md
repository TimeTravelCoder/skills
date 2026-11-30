# Skills

个人技能库，用于保存可复用的 AI 教学和工作流程。每项技能放在 `skills/<技能名>/`，入口为 `SKILL.md`，参考资料、示例和使用说明各自随包维护。

## 技能目录

| 技能 | 用途 | 使用方式 |
| --- | --- | --- |
| 电子工程全科导师 | 用中文讲清术语、物理机制和公式，配合电路图、LTspice 实验与硬件项目 | [各平台安装指南](skills/electronic-engineering-tutor/README.md) · [通用聊天指令](skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md) · [SKILL.md](skills/electronic-engineering-tutor/SKILL.md) |

## 安装电子工程全科导师

### 让 AI 帮你安装

把下面这段话复制到你正在使用的 AI 助手里。

> 请从 https://github.com/TimeTravelCoder/skills 安装「电子工程全科导师」（`electronic-engineering-tutor`）。先识别你当前的客户端和工作区，再按仓库 README 中对应平台的方式执行。能按项目安装时，装到当前项目。请安装 `skills/electronic-engineering-tutor/` 这一个完整目录，保留 `SKILL.md`、参考资料和实验文件。完成后，检查技能列表或加载结果，告诉我安装位置和调用方式。如果客户端需要我手动上传，先帮我生成适用的 ZIP，再告诉我具体上传入口。

### Codex、Claude Code、Cursor、Antigravity、Copilot 等代理

在你要使用技能的项目目录里运行以下命令。需要支持 `gh skill` 的 GitHub CLI。下面以 Codex 为例。

```sh
gh skill install TimeTravelCoder/skills electronic-engineering-tutor --agent codex --scope project
```

| 目标代理 | `--agent` 的值 |
| --- | --- |
| Codex | `codex` |
| Claude Code | `claude-code` |
| Cursor | `cursor` |
| Google Antigravity | `antigravity` |
| GitHub Copilot | `github-copilot` |
| Gemini CLI | `gemini-cli` |
| OpenCode | `opencode` |

使用 `--scope user` 可安装给当前系统用户的所有项目。也可手动复制完整的 `skills/electronic-engineering-tutor/` 文件夹。各代理的目录和调用方式见[详细安装指南](skills/electronic-engineering-tutor/README.md)。

### WorkBuddy、Gemini 网页版和 Claude 网页版

如果手头已有对应 ZIP，可以直接上传。也可以用 Git 生成两个上传包。

```sh
git clone https://github.com/TimeTravelCoder/skills.git
cd skills
git archive --format=zip -o electronic-engineering-tutor.zip HEAD:skills/electronic-engineering-tutor
git archive --format=zip --prefix=electronic-engineering-tutor/ -o electronic-engineering-tutor-claude.zip HEAD:skills/electronic-engineering-tutor
```

| 平台 | 上传入口与文件 |
| --- | --- |
| WorkBuddy 桌面版 | **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**，选 `electronic-engineering-tutor.zip`。 |
| Gemini 网页版 | **自定义 → Skills → 创建 → 上传**，选 `electronic-engineering-tutor.zip`。 |
| Claude 网页版 | **Customize → Skills → Create skill → Upload a skill**，选 `electronic-engineering-tutor-claude.zip`。 |

普通 AI 聊天可直接粘贴[通用聊天指令](skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md)，然后输入学习主题。
