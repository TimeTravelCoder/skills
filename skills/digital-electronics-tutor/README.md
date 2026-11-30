# 数字电子电路与数字系统设计导师

中文本科数字电路 Skill。由电压与 MOS 开关讲到 CMOS、逻辑电平、组合和时序、跨时钟域、RTL、器件接口与工程验证。[SKILL.md](SKILL.md) 是 Agent Skills 入口，保留完整目录才能随用随读参考、代码和示例。

| 要做的事 | 从这里开始 |
|---|---|
| 给本地 Agent 或云产品设置 Skill | [跨平台兼容与安装](references/platform-compatibility.md) |
| 使用 ChatGPT、DeepSeek、Kimi 等普通聊天 | 复制[完整通用指令](portable/TUTOR-PROMPT.md)，或使用[短指令](portable/PROMPT-LITE.txt) |
| 设置项目、Gem 或助手 | 放入完整通用指令。可加入[单文件知识附件](portable/KNOWLEDGE.md) |
| 直接试五个示例 | 在浏览器打开[离线交互实验](examples/interactive.html) |
| 实际运行模拟器 | [仿真实验手册](references/labs.md) |
| 准备开发板、PCB 或岗位作品 | [工程路线](references/hardware-roadmap.md) |
| 核对本机运行和上架证据 | [验证记录](tests/verification.md) |

通用指令可独立使用，也可与知识附件搭配。原生 Agent 入口用开放格式，并在当前环境能访问时补充图、网表、脚本和课件。实际工具与权限由所用平台提供。

## 安装与首次使用

支持 Agent Skills 的客户端可在目标项目用 `gh skill install TimeTravelCoder/skills digital-electronics-tutor --agent codex --scope project` 安装。示例以 Codex 为目标。也可按客户端文档手动放置整个技能文件夹。

需要应用内导入时，选择仓库中对应平台的 ZIP。普通聊天可直接复制[通用指令](portable/TUTOR-PROMPT.md)，再发学习主题。 [仓库安装与使用说明](https://github.com/TimeTravelCoder/skills/blob/main/docs/INSTALLATION.md) · [可复制的安装与更新话术](https://github.com/TimeTravelCoder/skills/blob/main/docs/INSTALL-PROMPTS.md)

开启新对话后，点名 `digital-electronics-tutor`，问「从 MOS 开关讲 CMOS 与非门，先解释术语，再核对串并联和四行真值表」。预期是 PMOS 并联、NMOS 串联，按 00、01、10、11 排列的输出为 1、1、1、0。

## 本地实验和检查

在解压后的技能目录运行，需 Python 3.9+。Windows 可用 `py -3` 替换 `python3`。测试交互逻辑还可选用 Node.js 18+。

```sh
python3 scripts/logic_table.py gate NAND
python3 scripts/logic_table.py kmap --vars ABCD --ones 0,2,8 --dc 10
python3 scripts/timing_check.py --period 10 --cq-max 2 --logic-max 5 --setup 1 --cq-min .8 --logic-min .7 --hold .8
python3 -B -m unittest discover -s tests -p "test_*.py" -v
node tests/test_interactive.js
```

时序工具单位为 ns。退出码 0 表示建立及保持满足，1 表示有违例，2 表示输入错误。若本机已提供 `iverilog` 和 `vvp`，运行 `python3 examples/hdl/run.py` 可编译、仿真并保存波形。

可用下面任一题启动：「先解释为什么需要状态，再从反馈推导 D 触发器」「为什么两级触发器会漏掉窄脉冲」「把一次 74HC595 调试整理为 Obsidian 笔记」。
