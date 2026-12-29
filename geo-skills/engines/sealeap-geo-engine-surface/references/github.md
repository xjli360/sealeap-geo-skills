# 网页产品与 API 结果配对 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **任务／入口／实际检索／引文／产品差异／比较范围**，没有对应证据的项目保留未知。

## G11 · OneGlanse 的产品入口区分

[oneglanse/oneglanse @ fceb458c31](https://github.com/oneglanse/oneglanse/tree/fceb458c31e765f7ab1850151596bc0e80563956) · MIT

- 核对了网页产品观察与模型接口返回的条件差异。见[README.md](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/README.md)。
- 门户问答与 API 分组，保留产品差异和信息缺失。
- 只读设计说明，不采用网页自动采集、模拟登录或账户工具。
- 上游许可与声明见 [LICENSE](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/LICENSE)。

## G08 · OpenAI Python SDK 引用字段

[openai/openai-python @ bf69c6d0b4](https://github.com/openai/openai-python/tree/bf69c6d0b4cd2891da381c2caff3f16048f998b3) · Apache-2.0

- 核对了Responses 输出文本 URL 标注的码点区间、搜索调用与来源字段。见[src/openai/types/responses/response_output_text.py](https://github.com/openai/openai-python/blob/bf69c6d0b4cd2891da381c2caff3f16048f998b3/src/openai/types/responses/response_output_text.py) · [src/openai/types/responses/response_function_web_search.py](https://github.com/openai/openai-python/blob/bf69c6d0b4cd2891da381c2caff3f16048f998b3/src/openai/types/responses/response_function_web_search.py)。
- 只核公开字段含义，将调用候选、内联引用和实际支持关系分开。
- 不复制 SDK、请求示例或真实返回，不推断其他产品的字符计量单位。
- 上游许可与声明见 [LICENSE](https://github.com/openai/openai-python/blob/bf69c6d0b4cd2891da381c2caff3f16048f998b3/LICENSE)。

## G09 · Google Gen AI Python SDK 引用字段

[googleapis/python-genai @ 5a43de5253](https://github.com/googleapis/python-genai/tree/5a43de52539bab3b6538cc8fcfe3eb1ffe691923) · Apache-2.0

- 核对了Segment、GroundingSupport 和 GroundingMetadata 的分段、字节范围与来源索引。见[google/genai/types.py](https://github.com/googleapis/python-genai/blob/5a43de52539bab3b6538cc8fcfe3eb1ffe691923/google/genai/types.py)。
- 先按内容分段，再验字节边界和索引范围。位置有效后再人工核引用支持。
- 未使用用户文本或 Google 返回数据，未推定所有 SDK 版本使用相同字段。
- 上游许可与声明见 [LICENSE](https://github.com/googleapis/python-genai/blob/5a43de52539bab3b6538cc8fcfe3eb1ffe691923/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
