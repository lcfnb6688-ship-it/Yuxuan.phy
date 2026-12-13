# 彩色制造文件

## 为什么不能只改后缀

普通 Gerber ZIP 不含彩色图片生产数据。嘉立创 EDA 的彩色丝印需要从 EDA 原生导出专用文件：

| 文件 | 用途 |
|---|---|
| `Fabrication_ColorfulTopSilkscreen.FCTS` | 正面彩色丝印 |
| `Fabrication_ColorfulBottomSilkscreen.FCBS` | 背面彩色丝印 |
| `Fabrication_ColorfulBoardOutlineLayer.FCBO` | 彩色工艺边界 |
| `Fabrication_ColorfulBoardOutlineMark.FCBM` | 对位与定位信息 |

把 PNG/JPG 或普通 `.GTO/.GBO` 改名为 `.FCTS/.FCBS` 不会被生产系统接受。

## 本次导出

彩色 0.6 mm 文件的导出流程：

1. 完成白色阻焊、沉金和 0.6 mm 叠层设置。
2. 开启嘉立创 EDA 彩色丝印生产文件导出。
3. 检查正反面彩图与板框、芯片焊盘和天线位置。
4. 同时导出普通 Gerber、钻孔、BOM 和 CPL。
5. 执行 DRC。
6. 通过 EDA 原生菜单生成完整 ZIP。
7. 读回 ZIP，确认 FCTS/FCBS 是二进制原生数据，不是普通 Gerber。
8. 由生产稿人工检查彩印与焊盘避让。

## 订单工艺

```text
阻焊颜色：白色
表面处理：沉金
字符工艺：嘉立创 EDA 彩色丝印
板上标志：不加
生产稿：需要，手动确认
```

仅把 3D 预览切换到“彩色丝印”不会改变下单工艺。3D 显示和制造选项必须分别检查。

## 图纸边界

- 彩色封面是在 PCB 上直接印刷。
- 芯片不会因为彩印而自动被覆盖。
- 需要身份证式平整外观时，必须增加非金属印刷层和开窗垫层。
- 彩印、阻焊、沉金和最终保护层是不同工序。

## 改动后的重新导出

以下任何一项变化后，都要重新导出整套文件：

- 彩图位置或尺寸。
- 板框和 R3 圆角。
- 工艺边、邮票孔、Mark 或拼板。
- 芯片位置或封装。
- 板厚、阻焊、表面处理。
- 天线或焊盘。

只改普通 Gerber 而不同步 FCTS/FCBS，会造成彩色封面与电路错位。
