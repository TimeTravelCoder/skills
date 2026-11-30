# 技能包验证记录

验证日期为 2026-11-30。以下结果针对包内文件和本次检查的运行环境。

| 检查项 | 结果 |
| --- | --- |
| Agent Skills 清单 | 使用 Codex 自带的校验器解析 YAML，检查技能名、描述和格式。包内检查脚本验证单一入口、15 个编号模块、三个跨科参考、Markdown 相对链接、静态示例和 ZIP 文件一致性。 |
| 教学分流 | 独立检查从半导体模块定位到 MOS 理想区间推导、数值基准和仿真文件。关键澄清已写入示例与图稿。 |
| Logisim-evolution 5.1.0 | 用 Java 25.0.5.1，在可用的图形会话中运行项目测试向量。8 组通过，0 组失败。 |
| Icarus Verilog 13.0 | 以 SystemVerilog 2012 编译四位计数器，普通自检与 VCD 输出均通过。覆盖同步复位、复位优先级、使能保持、计数及回绕。 |
| SPICE 数值 | ngspice 45.2 运行三个网表，AC 测量表达式在临时副本中使用 ngspice 的 vm(out)。所得截止频率 1591.56 Hz、时间常数 99.99924 µs。NMOS 电压源支路读数为 −0.180 mA 和 −0.500 mA，等于对应漏极电流的相反数。四项均在解析值的 1% 内。 |
| LTspice | 保留仓库原有的 [NMOS 多组扫描实验](references/mosfet-example.md)，该实验的既有记录显示 LTspice 26.0.2 通过 16 个采样点。新加入的三份网表利用上表 ngspice 测量核对，LTspice 运行待按实验指南确认。 |
| HTML 与 SVG | 在 Chrome 158 中运行 RC 实验，核对默认值、键盘操作、参数上下限、复位与 390 像素视口。检查 RC 原理图、NMOS 截面及输出特性 SVG 的实际渲染。 |
| 跨平台移植 | 按官方文档核对各主要代理路径、商业客户端入口与 Gemini、Claude 的 ZIP 结构。检查完整 ZIP 与网页 ZIP 的清单、资源链接和实验源码，确认通用聊天指令可单独使用，三份纯文本附件包含全部 15 门课。账户内上传与加载状态由实际使用环境决定。 |

## 复核包结构

完整 ZIP 解压后进入技能目录，用 Python 3.9 或更新版本运行[包检查脚本](scripts/check_package.py)。脚本只读取文件，使用 Python 标准库。

```sh
python3 scripts/check_package.py
python3 scripts/check_package.py --zip ../electronic-engineering-tutor.zip
```

实验复跑步骤见 [RC 与 LTspice](examples/ltspice/rc-lab.md)、[NMOS 曲线](examples/mosfet-lesson.md)、[Logisim 全加器](examples/logisim/full-adder.md)及[HDL 计数器](examples/hdl/counter.md)。平台出处见[平台指南](README.md)。
