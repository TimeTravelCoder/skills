# Logisim-evolution 实验 · 一位全加器

在网页上传版下载工程后，把 full-adder.circ.txt 改名为 full-adder.circ，再用 Logisim 打开。

两个二进制位与来自低位的进位相加，输出一个和位与一个向高位的进位。输入是 A、B、Cin，输出是 Sum、Cout。先按二进制的数值写 \(A+B+Cin=2\,Cout+Sum\)，再用真值表得到：

- \(P=A\oplus B\)，表示输入位中仅一个为 1。
- \(Sum=P\oplus Cin\)。
- \(Cout=G\lor H\)，其中 \(G=A\land B\)，\(H=P\land Cin\)。

[全加器工程](full-adder.circ)使用两个 XOR、两个 AND 和一个 OR。同名隧道连接同一网络。打开工程，选择戳选工具切换输入，观察 P、G、H、Sum、Cout。用[八组测试向量](full-adder-vectors.txt)自动核对所有组合输入。

采用项目文档中的命令。将 JAR 的实际路径替换为本机文件名，在工程文件所在目录执行。5.1.0 的命令行测试需要可用的图形会话。

```sh
java -jar logisim-evolution.jar \
  --test-vector full_adder full-adder-vectors.txt full-adder.circ
```

验收为八组全部通过。若失败，检查端口标签、输出引脚类型和位宽、每个隧道标签、Cin 和 OR 输入。扩展题是把四个全加器级联，说明传播延迟会怎样约束高位稳定时间。功能测试的证据是门级逻辑，实际电压阈值和器件延迟在对应物理模型或器件下另外验证。
