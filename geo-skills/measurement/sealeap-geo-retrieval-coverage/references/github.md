# 检索缺口与答案越界拆分 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **事实号／检索覆盖／答案覆盖／偏差位置／验证入口**，没有对应证据的项目保留未知。

## G05 · Ragas 检索与证据评估

[vibrantlabsai/ragas @ 8c63f10d50](https://github.com/vibrantlabsai/ragas/tree/8c63f10d500c44efbf24fdb9e2920de2104c321c) · Apache-2.0

- 核对了检索前列相关性、参考材料覆盖和回答忠实度的区别。见[docs/concepts/metrics/available_metrics/context_precision.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/context_precision.md) · [docs/concepts/metrics/available_metrics/context_recall.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/context_recall.md) · [docs/concepts/metrics/available_metrics/faithfulness.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/faithfulness.md)。
- 对照人工确认的必需事实，拆开检索缺项与答案越界，再核主张对应片段。
- 没有引入评测模型、示例语料或第三方评估分数。
- 上游许可与声明见 [LICENSE](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/LICENSE)。

## G06 · DeepEval 多轮对话评估

[confident-ai/deepeval @ faddf9fdd9](https://github.com/confident-ai/deepeval/tree/faddf9fdd909f3aa79c564ca24955739570ff8f1) · Apache-2.0

- 核对了跨轮事实保留和最终需求完成情况。见[docs/content/docs/(multi-turn)/metrics-knowledge-retention.mdx](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/docs/content/docs/%28multi-turn%29/metrics-knowledge-retention.mdx) · [docs/content/docs/(multi-turn)/metrics-conversation-completeness.mdx](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/docs/content/docs/%28multi-turn%29/metrics-conversation-completeness.mdx)。
- 记录约束新增、继承、替换和失效，分别验收对话记忆与用户任务完成。
- 不复用评审提示词或阈值，不把自动评分当客户满意度。
- 上游许可与声明见 [LICENSE.md](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/LICENSE.md)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
