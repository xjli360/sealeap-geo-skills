# 逐条主张与引用支持度 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **主张号／来源号／关系／缺失条件／覆盖结论**，没有对应证据的项目保留未知。

## G05 · Ragas 检索与证据评估

[vibrantlabsai/ragas @ 8c63f10d50](https://github.com/vibrantlabsai/ragas/tree/8c63f10d500c44efbf24fdb9e2920de2104c321c) · Apache-2.0

- 核对了检索前列相关性、参考材料覆盖和回答忠实度的区别。见[docs/concepts/metrics/available_metrics/context_precision.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/context_precision.md) · [docs/concepts/metrics/available_metrics/context_recall.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/context_recall.md) · [docs/concepts/metrics/available_metrics/faithfulness.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/faithfulness.md)。
- 对照人工确认的必需事实，拆开检索缺项与答案越界，再核主张对应片段。
- 没有引入评测模型、示例语料或第三方评估分数。
- 上游许可与声明见 [LICENSE](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
