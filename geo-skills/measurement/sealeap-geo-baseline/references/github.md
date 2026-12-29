# AI 可见度基线审计 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **阶段／问题编号／提及／引用／错项／优先动作**，没有对应证据的项目保留未知。

## G01 · 生成式搜索基准

[GEO-optim/GEO @ c9e985f2bc](https://github.com/GEO-optim/GEO/tree/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888) · Apache-2.0

- 核对了研究问题、可见性度量和不同方法的实验位置。见[README.md](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/README.md)。
- 固定问题与对照，在采样前分开探索题和验收题，记录改动假设。
- 没有下载基准数据、复刻提示或沿用论文的效果幅度。
- 上游许可与声明见 [LICENSE](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/LICENSE)。

## G03 · Limelit Open 答案分母

[limelit-co/open @ f2eebc925f](https://github.com/limelit-co/open/tree/f2eebc925f11fbfabe4123f6052cb58b823ce155) · Apache-2.0

- 核对了缺失回答界面、指名问题和来源归属的处理。见[README.md](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/README.md) · [internal/metrics/metrics.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/metrics/metrics.go) · [internal/citations/citations.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/citations/citations.go)。
- 保留未触发与缺采的区别，按域、站点和编辑主体分别记录来源。
- 不运行上游采样器，不以域名归属替代独立性判断。
- 上游许可与声明见 [LICENSE](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/LICENSE) · [NOTICE](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/NOTICE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
