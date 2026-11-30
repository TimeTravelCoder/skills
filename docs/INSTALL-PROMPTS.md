# 描述性安装语言

选一段粘贴给你正在使用的 AI 或 Agent。安装话术会让有权限的客户端实际执行，并让需要应用内导入的客户端给出具体操作。[安装与使用说明](INSTALLATION.md)

## 首次安装数字电路导师

```text
请从 https://github.com/TimeTravelCoder/skills 安装「数字电子电路与数字系统导师」digital-electronics-tutor。

1. 先读取仓库的 docs/INSTALLATION.md，识别当前客户端、它实际使用的工作区，以及是否具备安装 Agent Skills 的能力。优先装到当前项目。如果我明确要求所有项目可用，再选择用户范围。
2. 如果当前客户端能安装文件，请实际安装 skills/digital-electronics-tutor/ 这一个完整目录，保留 SKILL.md、参考、示例、模板和脚本。已存在同名副本时先核对路径、来源与版本，保留本地自定义改动。
3. 如果需要在应用内手动导入，请从仓库下载项选择符合该客户端目录结构的 ZIP，给我下载链接和菜单路径。如果当前只有普通聊天，请读取 skills/digital-electronics-tutor/portable/TUTOR-PROMPT.md 并按它在本对话教学。
4. 安装后检查技能列表或新会话是否能加载，报告实际安装位置、调用方式与验证结果。用「从 MOS 开关解释 CMOS 与非门，并核对四行真值表」做一次检验。若只能确认文件已写入，请把客户端加载列为待验证。若没运行模拟器，请把波形或数值写成示意或理论预测。
```

## 首次安装电子工程全科导师

```text
请从 https://github.com/TimeTravelCoder/skills 安装「电子工程全科导师」electronic-engineering-tutor。

请先按 docs/INSTALLATION.md 判断当前客户端和工作区。能按项目安装时就装到当前项目。只安装 skills/electronic-engineering-tutor/ 这一项，保留入口、模块、参考和实验文件。已有同名版本时先核对来源与位置，保留本地自定义改动。

如果当前客户端需要应用内上传，请从仓库下载表选择适合该客户端的 v2.1.0 ZIP，再给我下载链接和菜单路径。如果只有聊天能力，请读取 skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md 并按它教学。

完成后告诉我实际位置、调用方式，以及是文件已复制还是已在客户端加载。用「先解释电导，再解释为什么叫跨导，并给出单位」做一次检验。未验证的步骤请明确标出。
```

## 更新已安装的数字电路导师

```text
请把我在当前客户端使用的 digital-electronics-tutor 更新到 https://github.com/TimeTravelCoder/skills 中对应版本。先查当前的项目级和用户级副本、安装来源以及客户端实际加载哪一份。对从 GitHub CLI 安装的副本，先查看该技能的更新预览。对手动安装的副本，先比较本地自定义改动，再更新目标目录。若需应用内替换，给出匹配的 ZIP 和操作步骤。最后报告更新的路径、版本或提交号、调用方式与验证结果。
```

## 准备网页或桌面应用上传

下面以数字电路导师为例。安装全科导师时，把技能名换成 `electronic-engineering-tutor`。

```text
我想在当前应用导入 digital-electronics-tutor。请查看 https://github.com/TimeTravelCoder/skills 仓库的下载表，按本客户端要求选择一种 ZIP，告诉我可点击的下载地址、上传菜单路径，以及上传后在哪确认启用。Gemini Skills 使用顶层直接含 SKILL.md 的包。Claude 网页版使用带同名顶层技能目录的包。如果当前账号没有技能上传入口，请给我通用聊天指令的链接。
```

如果只想在聊天中学习，可直接复制[数字电路通用指令](../skills/digital-electronics-tutor/portable/TUTOR-PROMPT.md)或[全科导师通用指令](../skills/electronic-engineering-tutor/CHAT-INSTRUCTIONS.md)，然后发学习主题。
