# 抖音 GEO 教程的主张核验 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **主张／材料范围／规则或假设／对照设置／证据要求／采纳范围**，没有对应证据的项目保留未知。

## G01 · 生成式搜索基准

[GEO-optim/GEO @ c9e985f2bc](https://github.com/GEO-optim/GEO/tree/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888) · Apache-2.0

- 核对了研究问题、可见性度量和不同方法的实验位置。见[README.md](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/README.md)。
- 固定问题与对照，在采样前分开探索题和验收题，记录改动假设。
- 没有下载基准数据、复刻提示或沿用论文的效果幅度。
- 上游许可与声明见 [LICENSE](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/LICENSE)。

## G10 · 可选内容策略的对照

[geo-team-red/geo-optimizer @ fd99d4d933](https://github.com/geo-team-red/geo-optimizer/tree/fd99d4d9334d06906af1a1346aa60a0259119be8) · MIT

- 核对了可替换的优化策略与单次实验设置。见[README.md](https://github.com/geo-team-red/geo-optimizer/blob/fd99d4d9334d06906af1a1346aa60a0259119be8/README.md) · [API.md](https://github.com/geo-team-red/geo-optimizer/blob/fd99d4d9334d06906af1a1346aa60a0259119be8/API.md)。
- 将正文组织、来源补足和数值澄清作为不同候选，按变量分批测试。
- 不采用自动改写、不照搬策略内容或预设效果分。
- 上游许可与声明见 [LICENSE](https://github.com/geo-team-red/geo-optimizer/blob/fd99d4d9334d06906af1a1346aa60a0259119be8/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
