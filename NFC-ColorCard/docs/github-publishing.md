# GitHub 发布清单

## 上传前

- [ ] 搜索真实编号、电话、地址和密钥。
- [ ] 确认校徽和校园水彩图具有公开授权。
- [ ] 确认旧效果图已标注“非当前 1:1 生产预览”。
- [ ] 运行 `python scripts/verify_release.py`。
- [ ] 确认 FCTS/FCBS 是 EDA 原生导出文件。
- [ ] 确认 README 图片路径有效。
- [ ] 发布 Release 时附 SHA-256。

## 建议仓库信息

- 名称：`NFC-ColorCard`
- 描述：`80×50 mm dual-sided color NFC PCB card workflow with ST25DV04KC, native color fabrication files, SMT and lamination notes`
- Topics：`nfc`、`st25dv`、`pcb`、`easyeda`、`gerber`、`jlcpcb`、`color-silkscreen`
- License：MIT，示例图片单独说明

## Release 说明

应明确：

- 制造文件为通用版本，不是个性化成品。
- 未下单、未贴片、未压合。
- 未进行实物 NFC 读写与耐久验证。
- 彩色图案和校徽授权需由使用者自行确认。

## 不建议公开

- 带真实学号/工号的原始 Gerber。
- 收货地址、手机号、订单号。
- 学校门禁或写入密钥。
- 未授权的原始商业图片。
- 混有本机绝对路径的聊天导出。
