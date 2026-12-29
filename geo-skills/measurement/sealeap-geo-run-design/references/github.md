# 重复采样与运行条件 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **条件组／题号／轮次／原尝试／结果状态／偏差**，没有对应证据的项目保留未知。

## G07 · Microsoft Prompt flow 版本对照

[microsoft/promptflow @ 33a68c9d3c](https://github.com/microsoft/promptflow/tree/33a68c9d3cf349d7fdfad1f41969af27543c0406) · MIT

- 核对了同一节点多个配置版本及其比较方法。见[docs/concepts/concept-variants.md](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/docs/concepts/concept-variants.md) · [docs/how-to-guides/tune-prompts-with-variants.md](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/docs/how-to-guides/tune-prompts-with-variants.md)。
- 固定样本与其他条件，保存版本差异、失败记录和可回退版本。
- 不运行云端实验，不要求付费账号或上传对话。
- 上游许可与声明见 [LICENSE](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/LICENSE)。

## G11 · OneGlanse 的产品入口区分

[oneglanse/oneglanse @ fceb458c31](https://github.com/oneglanse/oneglanse/tree/fceb458c31e765f7ab1850151596bc0e80563956) · MIT

- 核对了网页产品观察与模型接口返回的条件差异。见[README.md](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/README.md)。
- 门户问答与 API 分组，保留产品差异和信息缺失。
- 只读设计说明，不采用网页自动采集、模拟登录或账户工具。
- 上游许可与声明见 [LICENSE](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
