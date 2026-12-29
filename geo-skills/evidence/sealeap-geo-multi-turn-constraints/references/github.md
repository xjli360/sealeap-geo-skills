# 多轮对话约束保留与冲突 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **轮次／生效条件／撤销项／答案对象／违背项／改问**，没有对应证据的项目保留未知。

## G06 · DeepEval 多轮对话评估

[confident-ai/deepeval @ faddf9fdd9](https://github.com/confident-ai/deepeval/tree/faddf9fdd909f3aa79c564ca24955739570ff8f1) · Apache-2.0

- 核对了跨轮事实保留和最终需求完成情况。见[docs/content/docs/(multi-turn)/metrics-knowledge-retention.mdx](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/docs/content/docs/%28multi-turn%29/metrics-knowledge-retention.mdx) · [docs/content/docs/(multi-turn)/metrics-conversation-completeness.mdx](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/docs/content/docs/%28multi-turn%29/metrics-conversation-completeness.mdx)。
- 记录约束新增、继承、替换和失效，分别验收对话记忆与用户任务完成。
- 不复用评审提示词或阈值，不把自动评分当客户满意度。
- 上游许可与声明见 [LICENSE.md](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/LICENSE.md)。

## G04 · Ansvisor 事实与投放对照

[ansvisor/ansvisor @ 559c583f67](https://github.com/ansvisor/ansvisor/tree/559c583f676bf84cd3e97d087829a2eb59016ad7) · MIT

- 核对了经营指标定义、付费主题交集与已核品牌事实。见[docs/api-reference/metrics.mdx](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/docs/api-reference/metrics.mdx) · [skills/paid-overlap/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/paid-overlap/SKILL.md) · [skills/facts/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/facts/SKILL.md)。
- 把模型观察同可核实的品牌事实和同币种成本分表，交集仅用于确定需要实验的对象。
- 不接入商户账号，不采用产品自定义的评分权重。
- 上游许可与声明见 [LICENSE](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
