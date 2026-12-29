# 中文助手信源类型横向抽样 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **助手入口／问题层／可读范围／主来源组／事实支持／局限**，没有对应证据的项目保留未知。

## G13 · EveryInfra 多语言内容观察

[everyinfra/seo-skills @ 4bd8646cce](https://github.com/everyinfra/seo-skills/tree/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e) · Apache-2.0

- 核对了中文生成式检索问题、日语市场差异与新闻内容的审阅维度。见[skills/seo-suite/references/content/chinese-ai-search-guide.md](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/skills/seo-suite/references/content/chinese-ai-search-guide.md) · [skills/seo-suite/references/markets/ja.md](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/skills/seo-suite/references/markets/ja.md) · [skills/seo-suite/references/content/discover-news-seo.md](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/skills/seo-suite/references/content/discover-news-seo.md)。
- 市场和终端各自留样，保留时点与数据范围，按当地语言复查语义。
- 未使用项目数据集、排名、复算结果、原文、截图或其引用的第三方素材。
- 上游许可与声明见 [LICENSE](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/LICENSE) · [NOTICE](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/NOTICE)。

## G02 · Elmo 引用与品牌观察

[elmohq/elmo @ 42997d3b33](https://github.com/elmohq/elmo/tree/42997d3b338192f3d2ca101f13e74fdaa8438d8c) · MIT

- 核对了品牌在回答中的出现次数、引用渠道与相邻期间来源分布。见[README.md](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/README.md) · [apps/web/src/lib/visibility-stats.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/visibility-stats.ts) · [apps/web/src/lib/citation-channels.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/citation-channels.ts)。
- 先声明计数单位，再看哪些来源贡献了份额变化。回答中同时出现不代表链接支持品牌主张。
- 不复制仪表盘、示例数据和平台内部分数。
- 上游许可与声明见 [LICENSE.md](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/LICENSE.md)。

## G11 · OneGlanse 的产品入口区分

[oneglanse/oneglanse @ fceb458c31](https://github.com/oneglanse/oneglanse/tree/fceb458c31e765f7ab1850151596bc0e80563956) · MIT

- 核对了网页产品观察与模型接口返回的条件差异。见[README.md](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/README.md)。
- 门户问答与 API 分组，保留产品差异和信息缺失。
- 只读设计说明，不采用网页自动采集、模拟登录或账户工具。
- 上游许可与声明见 [LICENSE](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
