# 全加器与 D 触发器的 HDL 实验

硬件描述语言（HDL）在这里描述两种电路。一个全加器由异或、与、或并行组合，另一段描述带高有效同步复位的上升沿 D 触发器。复位在沿到来时优先，引脚名为 `rst`。仿真开始时 Q 无确定初值；真实器件上电行为根据器件与实现核对。

需要 Python 3.9+、`iverilog` 与 `vvp`。Windows 可用 `py -3` 替换 `python3`。从包根目录执行：

```sh
python3 examples/hdl/run.py
```

脚本在新建临时目录编译 [full_adder.v](full_adder.v)、[dff.v](dff.v) 和 [tb_digital.sv](tb_digital.sv)，并显示 `digital.vcd` 的位置。VCD（Value Change Dump）是记录信号随时间变化的文件，可用 GTKWave 查看。理论通过时应见两行 PASS，退出为 0。测试用普通整数加法核对 8 个输入向量，并检查未知初态、合法采样沿、沿间保持与同步复位优先。测试平台中的时间延迟、结束、断言和波形转储用于仿真。

如果出现采样竞态，确认激励与时钟沿分开，断言在非阻塞更新之后执行。做变式时可将 D 触发器改成带使能的寄存器，并分别检查使能低且复位高、使能低且复位低、有使能的数据更新。该实验是功能验证，芯片的时钟到输出延迟与 CDC 仍需相应工具和物理约束。

[Icarus 官方入门](https://steveicarus.github.io/iverilog/usage/getting_started.html)
