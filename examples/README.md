# 本书的工程练习

- [LED 原理图](led-practice/led-practice.kicad_sch)：第 20 章的可编辑 KiCad 示例，含连接器、电阻与 LED；本地符号库随工程提供。连接器代表外部 3.3 V 逻辑信号和地，不是稳压电源。实际 LED 的完整料号和封装极性仍需核对。
- [CAN 接口练习](can-interface/can-interface.kicad_sch)：第 15 章的独立收发器原理图，含 TJA1051T/3、VCC/VIO 去耦、静默模式下拉、可选终端与外部供电/MCU/总线接口。J101、J102、J103 是教学边界，未指定真实连接器料号或封装，不是完整 CAN 节点。
- [CAN 节点设计契约](can-node/design-contract.json)：第 21、22 章的连接关系和待选器件清单。它是人工制定的设计输入，不是 KiCad 导出的网表，不能直接用于 PCB 或生产。

打开 LED 工程时保留同目录的符号库及 sym-lib-table。KiCad 9 可读取较早版本的 S-expression 文件；CI 显式安装 KiCad 9，并检查实际主版本，避免系统默认 KiCad 7 无法解析。若软件提示升级，请在副本上保存。当前未在本地 GUI 里实际打开，CI 将验证两份工程的解析、网表和 ERC，并输出 SVG；实物未验证。上一轮 CI 的 LED 文件加载失败，版本调整后须重新确认结果。

```sh
python3 examples/check_examples.py
kicad-cli sch export netlist --format kicadxml -o /tmp/led.xml examples/led-practice/led-practice.kicad_sch
python3 examples/check_examples.py --led-netlist /tmp/led.xml
kicad-cli sch erc --severity-all examples/led-practice/led-practice.kicad_sch
```

网表比较检查 LED 与 CAN 接口练习的每一条网络的完整端点集合，ERC 报告另行保留。CAN 契约检查只验证文档内部端点唯一性及关键连接，不代替实际原理图、器件选型、ERC、布局或硬件验证。CAN 的暂定器件位号用于后续绘图；字母端子表示逻辑端子，不能直接映射到实际焊盘。
