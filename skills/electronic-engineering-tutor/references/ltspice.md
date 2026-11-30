# LTspice 实验与验证

在合适的教学任务中给一份可复现实验。开头写目标、先修、预期现象。提供可还原的原理图或连接说明、参考地、激励、器件值、模型与温度。模型来自外部时记录厂商、型号、来源、版本、引脚顺序和安装路径要求。给出分析指令、测量表达式、操作步骤、数值或波形预测、误差来源和一个改变参数的实验任务。原型优先用不依赖外部库的网表，实物设计按具体器件模型复核。

| 指令 | 首次引入时的解释 |
|---|---|
| `.op` | Operating Point，求直流偏置点。在常用理想稳态等效下，电容开路、电感短路。 |
| `.dc` | DC Sweep，扫描直流量。示例用它改变独立电压源，求每个位置的稳态值。 |
| `.tran` | Transient，求时域变化。明确终止时间、瞬态激励和最大时间步长，做步长敏感性检查。 |
| `.ac` | AC Small-Signal Analysis，先找偏置点，再求线性化后的频率响应。激励要设 AC 幅值和相位，绘图可用输出/输入比值。研究削顶或起振使用合适的时域分析。 |
| `.step` | 重复执行同一种分析，每一遍使用一个指定参数、温度或模型取值。曲线保留步进标签。 |
| `.meas` | Measurement，从指定分析的数据中提取数值。写明分析类型、读数表达式、坐标、时间窗或阈值。 |

网表首行写标题，最后写 `.end`，地为节点 `0`。常用后缀 `m` 为毫，`u` 为微，`n` 为纳，`k` 为千，`Meg` 为兆。SPICE 对字母大小写不敏感，`M` 仍表示毫。MOS 原语按 D、G、S、B 排列，厂商子电路按其 `.SUBCKT` 声明顺序。检查供电和体端、浮空节点、模型加载、探针正方向。独立电压源的电流以流入正端为正。

实际运行时记录 LTspice 版本、系统、模型、扫参条件和日志或波形证据。摘出关键值并比较理论和仿真。其它 SPICE 引擎运行要写引擎名称。仅完成静态核查时标“网表已检查，LTspice 待运行”。实物测试单独记录条件、仪器、不确定性与读数，以便比较。

排查按“接线/参考地 → 值和后缀 → 器件模型与引脚 → 激励/工作点 → 分析类型 → 测量表达式/符号/时间窗 → 步长与容差”逐项验证。每次改变一个主要因素并记录前后读数。

可复制的样例见 [NMOS 输出特性](mosfet-example.md)。[Analog Devices 官方 LTspice 指南](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator/ltspice-recommended-reading-list.html)和 [官方速查表](https://www.analog.com/media/en/news-marketing-collateral/solutions-bulletins-brochures/ltspice-keyboard-shortcuts.pdf)覆盖常用设置和指令。
