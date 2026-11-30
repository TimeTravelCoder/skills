# 三种 CMOS 门的电压和传播延迟（LTspice）

前置为供电、MOS 管受栅极电压控制、电容充放电。SPICE 是按电路连接和器件模型计算电压电流的仿真程序；这里用 LTspice 看逻辑 0/1 背后的连续过程。模型为简化的 Level 1 MOS 参数、3.3 V 供电、每输出 2 pF 的规定负载。网表内置模型，免下载器件文件。

1. 把 [cmos-gates.cir](cmos-gates.cir) 复制到可写的实验目录。在 LTspice 打开网表并运行瞬态分析。显示 `V(A)`、`V(B)`、`V(YINV)`、`V(YNAND)`、`V(YNOR)`，保持同一时间轴。对照[晶体管电路图](../../assets/diagrams/cmos-gates.svg)。
2. 打开 SPICE 日志查看 `.meas` 测量。10、30、50、70 ns 分别采样 00、01、11、10。教学判据取低电压小于 0.33 V、高电压大于 2.97 V。反相器期望 1100，与非期望 1101，或非期望 1000。边沿延迟在输入和输出各自跨 1.65 V 时测出，输出下降 `inv_tphl`、输出上升 `inv_tplh`。
3. 分开运行 [inverter-dc.cir](inverter-dc.cir)，图横轴为输入电压，观察输出传输曲线。期望低输入对应近 3.3 V、高输入对应近 0 V。网表取 3.29 V 的点检查高输入，以避开扫描终点的浮点舍入。NMOS 与 PMOS 的名义强度在本模型匹配，故中点附近为切换区。可用查斜率 $dV_Y/dV_A=-1$ 的交点估计模型的输入边界。用于实际接口时以厂商保证值为准。
4. 若采样电压仍处过渡区，检查输入段、单位、最大时间步长及负载。若测量返回失败，核对测量窗口中确实出现选定方向的阈值交点。扩展时只把 `CINV` 从 2 pF 改为 4 pF，预测输出延迟增大后核对日志。

这些条件给的是理论预测及实验验收判据。装有 ngspice 命令行程序时，也可在本目录分别执行 `ngspice -b cmos-gates.cir` 和 `ngspice -b inverter-dc.cir`。本包的运行证据见[验证记录](../../tests/verification.md)。[ADI LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html)
