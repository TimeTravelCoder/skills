---
aliases:
  - RC低通
tags:
  - 电子工程
  - 电路分析
topic: 一阶 RC 低通
status: unknown
evidence: ""
last_review: ""
next_review: ""
---

# 一阶 RC 低通

理想电压源驱动串联电阻，输出端并联电容到地。忽略负载时，时间常数是 $\tau=RC$，截止频率是 $f_c=1/(2\pi RC)$。

## 前置

[[基尔霍夫电流定律]] · [[电容]] · [[传递函数]]

## 从节点方程到模型

$$
C\,\frac{dv_o}{dt}=\frac{v_i-v_o}{R}, \qquad
H(s)=\frac{1}{1+sRC}\quad\text{（零初始状态）}.
$$

R = 1 kΩ、C = 100 nF 时，$\tau=100\,\mu\text{s}$，$f_c\approx1.592\,\text{kHz}$。

## 验证与复测

- [实验](ltspice/rc-lab.md)给出频域和暂态的验证方法。
- [ ] 在输出加上 1 kΩ 负载，推导直流增益和时间常数。
- [ ] 独立指出探头并联电容为何会改变实测频响。

迁入个人笔记库时一并复制关联附件，或更新链接指向库中已有文件。记录独立推导或实验证据后再更新掌握等级。
