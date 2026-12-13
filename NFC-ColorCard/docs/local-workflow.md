# 本地工作流

## 环境

- 嘉立创 EDA 专业版，建议使用与导出文件兼容的 V4.1.128 或更新稳定版。
- Python 3.10+，仓库验证脚本仅使用标准库。
- 可查看 ZIP 的解压工具。

## 打开工程

打开：

```text
artifacts/color-0.6mm/PCB_color_0p6mm_generic.epro2
```

检查：

- 板框 80 × 50 mm，R3。
- 1×1 拼板 80 × 74 mm。
- FR-4，2 层，0.6 mm。
- 白色阻焊和沉金设置。
- U2 型号、方向与网络。
- 25 段 0.6 mm 天线。
- 两张彩图未镜像或错位。

## 替换编号

公开工程已删除原编号文字。如制作个性卡：

1. 在 EDA 中重新添加编号文字。
2. 不使用图片外挂文字覆盖普通 Gerber。
3. 确保编号不接触焊盘、天线、Mark 或板边。
4. 运行 DRC。
5. 重新导出全部普通和彩色制造文件。
6. 重新导出 BOM/CPL。
7. 重新做生产稿检查。

## 验证公开文件

```powershell
python scripts/verify_release.py
```

## 重新打包

```powershell
python scripts/build_release.py
```

生成的发布包放在 `dist/`，该目录默认不提交 Git。
