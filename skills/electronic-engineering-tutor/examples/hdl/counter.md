# HDL 实验 · 四位同步计数器

从网页上传版取得源码时，先去掉两个 HDL 文件末尾的 .txt，再使用下面的编译命令。

目标是练习寄存器传输级（Register-Transfer Level，RTL）描述、仿真自检和边沿判读。前置为四位二进制、D 触发器、时钟和边沿采样。

[可综合模块](counter.sv)在上升沿采样。同步高有效复位优先于使能，计数达到 15 后按模 16 回到 0。对应硬件为四位寄存器、加一器与优先选择逻辑。[测试平台](counter_tb.sv)在时钟低位设置输入，边沿之后检查输出；用四态比较也可以识别意外的 X 或 Z。

用 Icarus Verilog 编译和运行。在此目录执行，生成文件可放到自己的实验目录。

```sh
iverilog -g2012 -Wall -s counter_tb -o counter_sim counter.sv counter_tb.sv
vvp counter_sim
vvp counter_sim +vcd
```

正常输出含 PASS。可选的 +vcd 写出 counter.vcd，用 GTKWave 查看 clk、reset、enable、count。对照同步复位、复位优先、保持、全计数序列和回绕。若修改为异步复位，预测「在两个时钟沿之间断言复位」的用例如何失败。测试覆盖 RTL 行为，目标 FPGA 的时钟约束、最短/最长路径和介面电气条件需另行验证。
