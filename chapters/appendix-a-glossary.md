# 附录 A 术语表

> 全书核心术语速查，按主题分组；括号内为首次展开的章节。

## 电的基础

- 电压（Voltage）：两点之间的电位差，永远相对参考点而言（第 1 章）。
- 电流（Current）：电荷的流动，必须走闭合回路（第 1 章）。
- 功率（Power）：单位时间消耗的能量，P = V × I，工程上是「预算」（第 1 章）。
- 地（Ground,GND）：电路的参考点与回流通道，全局同名网络（第 2 章）。
- 地弹（Ground Bounce）：大电流流过地电阻产生压降，污染共享地的信号（第 2 章）。
- 拓扑（Topology）：电路的连接关系，原理图记录的本质（第 3 章）。
- 压降（Voltage Drop）：电流流过元件或导线产生的电压损失（第 1、2 章）。
- 特征阻抗（Characteristic Impedance）：传输线对行进波呈现的阻抗，终端匹配的依据（第 4 章）。

## 元件

- 电阻（Resistor）：阻碍电流，四大身份为限流、分压、上下拉、终端（第 4 章）。
- 电容（Capacitor）：储存电荷、稳定电压，「电压不能突变」（第 5 章）。
- 去耦电容（Decoupling Capacitor）：芯片电源脚旁就近供瞬态电流的电容，典型 100nF（第 5 章）。
- 电感（Inductor）：储存磁能，「电流不能突变」（第 6 章）。
- 二极管（Diode）：单向导通，压降约 0.7V，肖特基约 0.3V（第 6 章）。
- 续流二极管（Freewheeling Diode）：反并联在感性负载两端，给惯性电流一条出路的二极管（第 6 章）。
- 瞬态电压抑制二极管（Transient Voltage Suppressor,TVS）：过压时雪崩导通泄放浪涌（第 6 章）。
- 双极结型晶体管（Bipolar Junction Transistor,BJT）：电流控制电流，三脚为 B、C、E（第 7 章）。
- 金属氧化物半导体场效应管（MOSFET）：电压控制电流，三脚为 G、D、S（第 7 章）。
- 导通电阻（Rds（on））：MOS 管完全导通后漏源间电阻，决定导通发热（第 7 章）。
- 封装（Package）：元件的物理外形与尺寸，如 0603、SOT-23、QFP（第 8 章）。
- 降额（Derating）：参数留余量的选型纪律，耐压留 30%~50%、功率留 50%（第 8 章）。
- E 系列（E-Series）：对数分布的标准值数列，E24 为常用档（第 4、8 章）。
- 热敏电阻（NTC）：负温度系数电阻，温度越高阻值越低，用于测温（第 11 章）。
- 光耦合器（Optocoupler）：以光为媒介传输信号、两侧电气隔离的器件（第 10、16 章）。

## 功能电路

- 低边开关（Low-Side Switch）：开关管在负载与地之间（第 7 章）。
- 高边开关（High-Side Switch）：开关管在电源与负载之间（第 7 章）。
- 上拉/下拉（Pull-up/Pull-down）：电阻将引脚默认拉到电源或地，给输入确定参考（第 4 章）。
- 分压（Voltage Divider）：两电阻串联按比例缩取电压（第 4 章）。
- 源阻抗（Source Impedance）：信号源等效内阻，制约 ADC 采样精度（第 11 章）。
- 采样保持电容（Sample-and-Hold Capacitor）：ADC 转换前存储输入电压的内部电容（第 11 章）。
- 电压跟随器（Voltage Follower）：增益为 1 的运放缓冲，高阻入低阻出（第 11 章）。
- RC 时间常数（Time Constant,τ）：τ = RC，电容充放电到 63% 的时间（第 5 章）。
- 抖动（Bounce）：机械触点闭合/断开瞬间的反复通断（第 10 章）。
- 施密特触发（Schmitt Trigger）：带迟滞的输入整形，缓慢边沿变干净（第 10 章）。
- 低压差线性稳压器（Low-Dropout Regulator,LDO）：线性稳压，干净但热耗大（第 12 章）。
- 开关稳压器（DC-DC Converter）：高频开关搬运能量，高效但有纹波（第 12 章）。
- 电源树（Power Tree）：电压轨及其派生关系的图（第 12 章）。
- 最小系统（Minimal System）：MCU 运行所需的电源、时钟、复位、Boot 四件套（第 13 章）。
- 负载电容（Load Capacitance,CL）：晶振正常振荡所需的外接电容，按手册计算（第 13 章）。

## 通信与总线

- 通用异步收发器（UART）：两线串行对讲，TX/RX 交叉连接（第 14 章）。
- 串行外设接口（Serial Peripheral Interface,SPI）：四线主从总线，CS 片选点名（第 14 章）。
- 集成电路互联总线（I²C）：两线开漏多机总线，依赖上拉电阻（第 14 章）。
- 开漏输出（Open-Drain）：只能拉低不能推高的输出结构（第 14 章）。
- 控制器局域网（Controller Area Network,CAN）：差分总线，汽车工业标准（第 15 章）。
- 差分传输（Differential Signaling）：以两线电压差表数，天然抗共模干扰（第 15 章）。
- 终端电阻（Termination Resistor）：总线端点吸收反射的匹配电阻，CAN 为 120Ω（第 15 章）。
- 共模扼流圈（Common-Mode Choke,CMC）：抑制共模噪声、放行差分信号的双绕磁件（第 15 章）。

## 原理图与工程

- 原理图（Schematic）：以标准符号记录连接关系的图纸，是工程的契约（第 3 章）。
- 位号（Reference Designator）：元件在图上的唯一名字，前缀字母来自 IEEE 315（第 17 章）。
- 网络标号（Network Label）：给导线命名，同名即相连（第 17 章）。
- 跨页连接器（Off-Page Connector）：标记信号跨页去向的符号（第 18 章）。
- 层次化设计（Hierarchical Design）：顶层方块图挂子图的多级图纸组织（第 18 章）。
- 框图（Block Diagram）：以方块表达系统模块与信号流的抽象图（第 18 章）。
- 电气规则检查（Electrical Rules Check,ERC）：EDA 对引脚连接合法性的自动检查（第 20、23 章）。
- 网表（Netlist）：原理图导出的连接清单，PCB 布线的依据（第 3、24 章）。
- 物料清单（Bill of Materials,BOM）：元件采购与生产的清单（第 8、24 章）。
- 设计评审（Design Review）：由他人检视图纸、逐条闭环意见的流程（第 23 章）。
- 测试点（Test Point,TP）：为测量预留的焊盘或过孔（第 17、19 章）。
