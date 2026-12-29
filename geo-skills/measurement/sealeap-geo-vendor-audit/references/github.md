# GEO 服务商报表验收 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **约定指标／复算结果／抽查证据／争议／验收建议**，没有对应证据的项目保留未知。

## G04 · Ansvisor 事实与投放对照

[ansvisor/ansvisor @ 559c583f67](https://github.com/ansvisor/ansvisor/tree/559c583f676bf84cd3e97d087829a2eb59016ad7) · MIT

- 核对了经营指标定义、付费主题交集与已核品牌事实。见[docs/api-reference/metrics.mdx](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/docs/api-reference/metrics.mdx) · [skills/paid-overlap/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/paid-overlap/SKILL.md) · [skills/facts/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/facts/SKILL.md)。
- 把模型观察同可核实的品牌事实和同币种成本分表，交集仅用于确定需要实验的对象。
- 不接入商户账号，不采用产品自定义的评分权重。
- 上游许可与声明见 [LICENSE](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/LICENSE)。

## G11 · OneGlanse 的产品入口区分

[oneglanse/oneglanse @ fceb458c31](https://github.com/oneglanse/oneglanse/tree/fceb458c31e765f7ab1850151596bc0e80563956) · MIT

- 核对了网页产品观察与模型接口返回的条件差异。见[README.md](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/README.md)。
- 门户问答与 API 分组，保留产品差异和信息缺失。
- 只读设计说明，不采用网页自动采集、模拟登录或账户工具。
- 上游许可与声明见 [LICENSE](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
