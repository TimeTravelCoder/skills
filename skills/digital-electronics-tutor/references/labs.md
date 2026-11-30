# 实验工具与记录

| 学习层级 | 工具与完整实验 |
|---|---|
| 晶体管与模拟波形 | [LTspice 反相器、NAND、NOR](../examples/spice/README.md)，包括负载、瞬态采样、传播延迟及直流扫描 |
| 门与模块 | [Logisim-evolution 全加器](../examples/logisim/README.md)，用测试向量核对所有输入。扩展到同步计数器时逐拍记录复位与回绕 |
| RTL 功能 | [Verilog 与 Icarus 实验](../examples/hdl/README.md)，自动判断全加器与 D 触发器，生成 VCD |
| 交互概念课 | [离线 HTML](../examples/interactive.html)，在浏览器打开，含反相器、六种基本门、全加器、触发器及建立时间 |
| 验证小工具 | [logic_table.py](../scripts/logic_table.py) 打印门与全加器表，最小化一至四变量 SOP；[timing_check.py](../scripts/timing_check.py) 算同步路径建立/保持裕量 |

交付实验用[模板](../templates/lab.md)。运行前确认工具或能访问的本地可执行程序及版本。没有工具时交付完整输入、复现步骤、预期和验收阈值，结果标为「待运行」。看他人波形要保留资料来源。真实器件验证记录测试点、探头地参考、供电、输入速度、阈值与负载。每次改一个关键参数，以便区分原因。

若平台提供纯文本资源而未提供专用模拟器，使用可读源文件、浏览器示例或离线复现；以 [包的验证记录](../tests/verification.md)作为对应版本的证据。
