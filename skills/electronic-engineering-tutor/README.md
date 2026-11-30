# 电子工程全科导师

根据“模拟电路 MOS 管讲解”中的完整 Gemini 提示词和学习偏好整理。面向有一定数学基础、正在补齐电子专业基础的学习者，也可用于大学电子类课程跟学。重点是从术语、物理机制和因果关系走到公式、图、仿真、测量与设计。

平台说明核对日期为 2026-11-30。解压时建议让文件落在同名的 `electronic-engineering-tutor` 文件夹中，以便整目录移入 Antigravity。压缩包的第一层直接包含 `SKILL.md`，适合直接上传至 Gemini Skills。

| 文件 | 用途 |
|---|---|
| [SKILL.md](SKILL.md) | 两个平台共用的技能入口，包含名称、触发说明、核心教学行为和参考索引。 |
| [GEM-INSTRUCTIONS.md](GEM-INSTRUCTIONS.md) | 可独立粘贴的 Gem 指令，也可作为普通聊天的首条消息。 |
| [references/](references/) | 八份教学、公式、图解、实践、仿真、测评和 MOSFET 示例资料。 |
| [assets/nmos-output.html](assets/nmos-output.html) | 单文件离线交互页，三个电压滑块同步更新曲线与工作点。 |
| [assets/nmos-output-schematic.svg](assets/nmos-output-schematic.svg) | 同一实验的标准符号原理图。 |
| [assets/nmos-output.cir.txt](assets/nmos-output.cir.txt) | LTspice 样例。保留文本扩展名用于 Gemini 导入。实验时另存为 `nmos-output.cir`。 |

## Gemini Skills

1. 在 [Gemini 网页版](https://gemini.google.com/)或 Mac 版 Gemini 打开侧栏，依次选择 **自定义 → Skills → 创建 → 上传**。有些界面在“更多”中显示“自定义”。
2. 上传 `electronic-engineering-tutor.zip`。也可以解压后选中直接包含 `SKILL.md` 的 `electronic-engineering-tutor` 文件夹。审核名称、说明、指令与附带的参考文件后，点击 **创建**。
3. 发起新对话，在输入框敲 `/` 或已更新界面的 `@` 并选择 `electronic-engineering-tutor`。启用后 Gemini 也可根据提问自动调用。
4. 如果当前无法上传但可手动创建，名称用 `electronic-engineering-tutor`，说明可用 `SKILL.md` 的 `description`，指令可整段粘贴 [GEM-INSTRUCTIONS.md](GEM-INSTRUCTIONS.md)。需要预览交互时，直接打开随包 HTML，或将独立 HTML 放到另一个 Canvas 对话中预览。Google 当前说明 Gemini Skills 暂无法与 Canvas 同时使用。

按 Google 的迁移计划，已满 18 岁的个人账号自 2026-11-17 起，Gem 转为 Skill，旧 Gem 成为只读；自 2026-12-17 起移除旧 Gem 入口。Workspace 商务、企业、公益版以及教育版分别安排在 2027 年 3 月和 6 月。以下 Gem 步骤适用于仍有可编辑 Gem 入口的账号。[Gem 迁移时间和工具限制](https://support.google.com/gemini/answer/18560919?hl=zh-Hans) · [创建与管理 Skills](https://support.google.com/gemini/answer/17094296) · [导入格式](https://support.google.com/gemini/answer/18977944)

## 仍可编辑 Gem 的账号

1. 打开 [Gemini 网页版](https://gemini.google.com/)，进入 **Gem → 新建 Gem**，名称可填“电子工程全科导师”。
2. 打开 [GEM-INSTRUCTIONS.md](GEM-INSTRUCTIONS.md)，复制全文粘贴到 **指令**。可在 **知识 → 添加文件** 按需要上传 `references/` 下选定的 Markdown 文档。
3. 在预览区域试问一个问题，再点击 **保存**。如果附件格式或入口受限，直接使用完整指令即可。在普通 Gemini 对话中也可粘贴同一指令，后接本次学习主题。[Google Gem 使用指南](https://support.google.com/gemini/answer/15146780?hl=zh-Hans)

## Google Antigravity

将解压得到的整个 `electronic-engineering-tutor` 文件夹放入以下任一位置。如果目标位置已经有同名文件夹，先检查已有内容，再选择合适的安装范围或合并所需文件。

| 范围 | 最终技能入口 |
|---|---|
| 当前工作区 | `<工作区根目录>/.agents/skills/electronic-engineering-tutor/SKILL.md` |
| 全局 | `~/.gemini/config/skills/electronic-engineering-tutor/SKILL.md` |

打开该工作区后开始新对话，输入 `/electronic-engineering-tutor`，或在问题中显式点名此技能。Antigravity App 也可自动匹配提问。CLI 已启动时可运行 `/skills reload`，或开始新对话。IDE 中可从代理侧栏的 **Customizations** 查看技能状态。macOS 的 Finder 可用 **Command + Shift + .** 显示隐藏目录。[Google Antigravity 技能文档](https://antigravity.google/docs/skills) · [Agent Skills 文件规范](https://agentskills.io/specification)

## 试用与验收

| 提问 | 应观察到的表现 |
|---|---|
| 模拟电子电路：MOS 管。每个抽象名称先解释。 | 逐步解释名称、引入原因、物理过程和用途，给本节的知识路线。术语解释在公式之前。 |
| 跨导为什么叫“跨”？先讲电导再讲公式。 | 区分同一支路的电导与跨端口的控制斜率，说明固定的端子电压、单位与局部线性范围。 |
| 给我可离线打开的 NMOS 交互演示。 | 滑块同步驱动计算、状态和曲线。初值为 0.750 mA，漏源电压调到 1.0 V 时读到 1.000 mA 并显示饱和边界。 |
| 用 LTspice 做 MOSFET 输出特性，给我网表和读数方法。 | 说明扫描与步进，提供电路、模型和测量表达式，按实际执行情况标记理论值和仿真值。 |
| MCU 用 3.3 V 控制低侧电机。阈值 1 V 的管子够用吗？ | 要求数据手册和实际栅压、负载、电流、耐压、续流与热条件，解释如何判断充分导通。 |
| 出三道题检查我学没学会，等我回答再讲。 | 先给题，之后按错误根因反馈并给变式。 |

本包已检查技能格式和文件链接，用 Chrome 验证交互读数、工作区切换、重置和窄屏布局，并用 LTspice 26.0.2 比较了 16 个仿真与解析采样点。结果见 [MOSFET 示例](references/mosfet-example.md)。Gemini 与 Antigravity 的实际导入、启用和对话效果可按上表现场验收。
