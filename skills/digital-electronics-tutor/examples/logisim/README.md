# 全加器门级实验（Logisim-evolution）

前置为二进制位、异或、与、或和进位。打开 [full-adder.circ](full-adder.circ)，选择电路 `full_adder`。左侧 A、B、Cin 为输入，右侧 S、Cout 为输出。相同标签的隧道（Tunnel）是同一条逻辑导线。用手形工具切换输入，练习追踪 P、G、H。各门按[全加器连线](../full-adder.md)连接。

以 GUI 的测试向量功能载入 [full-adder-vectors.txt](full-adder-vectors.txt)，或在本目录用已安装且兼容当前版本的 Java 与 JAR 运行：

```sh
java -jar /path/to/logisim-evolution.jar --test-vector full_adder full-adder-vectors.txt full-adder.circ
```

如果纯命令行环境的 `--test-vector` 触发 Java 图形组件错误，使用下列已验证的无界面表模式，将输出与向量文件逐行比较：

```sh
java -Djava.awt.headless=true -jar /path/to/logisim-evolution.jar --tty table full-adder.circ
```

理论上 8 个向量均通过，整数参考为 `2*Cout + S = A + B + Cin`。若输出错误，参照引脚大小写、门输入和相同标签，再分别检查进位为 1 时的四行。若不能加载工程，可按连线重建五个门，仍用同一向量。扩展为 4 位时串接四个全加器并明确最低位 Cin。

官方 [测试向量文档](https://github.com/logisim-evolution/logisim-evolution/blob/main/docs/test_vector.md) · [发行版](https://github.com/logisim-evolution/logisim-evolution/releases)
