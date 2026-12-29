# 不同 GEO 工具的指标可比性 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **产品／原始指标／分母／缩放／可复算值／不可比因素**，没有对应证据的项目保留未知。

## G02 · Elmo 引用与品牌观察

[elmohq/elmo @ 42997d3b33](https://github.com/elmohq/elmo/tree/42997d3b338192f3d2ca101f13e74fdaa8438d8c) · MIT

- 核对了品牌在回答中的出现次数、引用渠道与相邻期间来源分布。见[README.md](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/README.md) · [apps/web/src/lib/visibility-stats.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/visibility-stats.ts) · [apps/web/src/lib/citation-channels.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/citation-channels.ts)。
- 先声明计数单位，再看哪些来源贡献了份额变化。回答中同时出现不代表链接支持品牌主张。
- 不复制仪表盘、示例数据和平台内部分数。
- 上游许可与声明见 [LICENSE.md](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/LICENSE.md)。

## G03 · Limelit Open 答案分母

[limelit-co/open @ f2eebc925f](https://github.com/limelit-co/open/tree/f2eebc925f11fbfabe4123f6052cb58b823ce155) · Apache-2.0

- 核对了缺失回答界面、指名问题和来源归属的处理。见[README.md](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/README.md) · [internal/metrics/metrics.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/metrics/metrics.go) · [internal/citations/citations.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/citations/citations.go)。
- 保留未触发与缺采的区别，按域、站点和编辑主体分别记录来源。
- 不运行上游采样器，不以域名归属替代独立性判断。
- 上游许可与声明见 [LICENSE](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/LICENSE) · [NOTICE](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/NOTICE)。

## G04 · Ansvisor 事实与投放对照

[ansvisor/ansvisor @ 559c583f67](https://github.com/ansvisor/ansvisor/tree/559c583f676bf84cd3e97d087829a2eb59016ad7) · MIT

- 核对了经营指标定义、付费主题交集与已核品牌事实。见[docs/api-reference/metrics.mdx](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/docs/api-reference/metrics.mdx) · [skills/paid-overlap/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/paid-overlap/SKILL.md) · [skills/facts/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/facts/SKILL.md)。
- 把模型观察同可核实的品牌事实和同币种成本分表，交集仅用于确定需要实验的对象。
- 不接入商户账号，不采用产品自定义的评分权重。
- 上游许可与声明见 [LICENSE](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
