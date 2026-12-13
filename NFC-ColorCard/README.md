# NFC-ColorCard

> 一张 80 × 50 mm、双面彩色、可贴装 NFC 芯片的纪念卡，从原图、PCB 工程、天线、彩印制造文件到下单与平整封装的完整制作流程。

![校门彩色封面](input/artwork/front-gate.jpg)

本项目来自一次真实制作过程，目标不是普通印刷卡片，而是：

- FR-4 双层 PCB，成品板厚 0.6 mm。
- PCB 上集成 NFC 线圈和 ST25DV04K 芯片焊盘。
- 白色阻焊、沉金、嘉立创 EDA 彩色丝印。
- 双面校园水彩封面。
- 1×1 工艺边拼板，便于 SMT 贴装。
- 贴装后通过非金属印刷层、开窗垫层和胶层压合为平整卡片。

## 当前状态

| 项目 | 状态 |
|---|---|
| 80 × 50 mm 外形与 R3 圆角 | 已完成 |
| NFC 天线、芯片、过孔与网络 | 已完成 |
| 0.6 mm FR-4 叠层 | 已完成 |
| 双面彩色制造文件 FCTS/FCBS | 已由 EDA 原生导出 |
| 1×1 工艺边拼板 | 已完成 |
| EDA DRC | 126 项，0 问题 |
| BOM / CPL | 已完成 |
| 整卡厚度预算 | 名义 1.80 mm，上限 1.98 mm |
| 实物射频与最终封装 | 尚未验证 |
| 生产订单 | 未提交 |

> 彩色 PCB 文件只能得到已印双面图案的电路板。要得到身份证那样平整、芯片被覆盖的成品，还需要 SMT 贴装、非金属印刷层、开窗垫层、胶合与压平，并单独确认供应商和报价。

## 卡片结构

```mermaid
flowchart TB
  A[正面彩色 PET / 保护层 0.125-0.15 mm] --> B[胶层]
  B --> C[双层 FR-4 彩色 PCB 0.6-0.7 mm]
  C --> D[芯片开窗垫层 0.8-0.83 mm]
  D --> E[背面彩色 PET / 保护层 0.125-0.15 mm]
  C --> F[U2 ST25DV04KC NFC 芯片]
  C --> G[PCB 印制 NFC 天线]
```

详细预算见 [整卡结构与封装](docs/finishing.md)。

## 快速导航

| 文档 | 内容 |
|---|---|
| [设计素材](docs/design-assets.md) | 正面、背面和校徽素材，尺寸与版权说明 |
| [PCB 与天线](docs/pcb.md) | FR-4、NFC 线圈、芯片、DRC 和 Gerber |
| [彩色制造文件](docs/color-fabrication.md) | FCTS、FCBS、FCBO、FCBM 与彩色丝印 |
| [下单流程](docs/manufacturing.md) | 0.6 mm、白阻焊、沉金、1×1 工艺边、SMT |
| [整卡封装](docs/finishing.md) | 厚度预算、开窗、压合和最终 ≤2 mm |
| [验证记录](docs/validation.md) | 已完成与未验证项目 |
| [本地使用](docs/local-workflow.md) | 打开工程、替换编号、重新导出和验证 |
| [发布清单](docs/github-publishing.md) | 上传 GitHub 前的版权和隐私检查 |

## 已提供文件

```text
artifacts/color-0.6mm/
├─ PCB_color_0p6mm_generic.epro2
├─ Gerber_NFC_color_0p6mm_generic.zip
└─ SHA256SUMS.txt

manufacturing/
├─ BOM_NFC_UTF8_20261212.csv
├─ CPL_NFC_UTF8_20261212.csv
├─ 封装厚度预算_0p6mm.csv
└─ PCB_connection_check_0p6mm_20261212.json

input/artwork/
├─ back-building.png
├─ front-gate.jpg
└─ school-seal.png
```

公开版本已移除原个人编号文字，底丝印中的旧编号也已删除。需要个性化编号时，必须在 EDA 中重新添加并重新导出普通 Gerber、彩色制造文件和贴片坐标。

## 验证

本仓库的发布检查不依赖第三方 Python 包：

```powershell
python scripts/verify_release.py
```

它会检查：

- ZIP 内普通 Gerber、彩色 FCTS/FCBS 和钻孔文件是否齐全。
- 板框是否为 80 × 74 mm 拼板，单卡是否为 80 × 50 mm。
- 彩色文件不是由普通 Gerber 简单改名。
- 公开文件中是否残留真实个人编号。
- BOM/CPL 芯片位号与贴装坐标是否一致。

## 重要限制

- 新增彩图、更换板厚、改变封装都会影响 NFC 天线，必须实物测试。
- 0.6 mm 薄板能否稳定 SMT、贴装后能否去工艺边和单卡交货，需要工厂确认。
- 彩色丝印不是最终封装；芯片仍裸露，不能直接当作身份证式成品。
- 水彩图片、校徽与校名可能具有独立版权或商标限制，不在 MIT 许可范围内。

## License

项目原创代码和制作文档采用 [MIT License](LICENSE)。示例校园图片与校徽不包含在 MIT 授权中。
