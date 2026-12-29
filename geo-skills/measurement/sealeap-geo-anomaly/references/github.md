# AI 引用突降排查 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **异常时段／对照／域名／来源可读性／最早差异／恢复条件**，没有对应证据的项目保留未知。

## G12 · CrawlSEO 报表来源

[crawlseo/crawlseo @ 7f06948973](https://github.com/crawlseo/crawlseo/tree/7f06948973c995cd59e330885d15be12fb500bee) · MIT

- 核对了站点范围、同步完成标识与生成式搜索的日期和页面层统计。见[README.md](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/README.md) · [lib/ai-search-metrics.ts](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/lib/ai-search-metrics.ts)。
- 先查同步与数据覆盖，再解释缺行。区分网页搜索、Discover 和分析会话。
- 不同步真实站点，不把未完成的提取当作实际零曝光。
- 上游许可与声明见 [LICENSE](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/LICENSE)。

## G03 · Limelit Open 答案分母

[limelit-co/open @ f2eebc925f](https://github.com/limelit-co/open/tree/f2eebc925f11fbfabe4123f6052cb58b823ce155) · Apache-2.0

- 核对了缺失回答界面、指名问题和来源归属的处理。见[README.md](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/README.md) · [internal/metrics/metrics.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/metrics/metrics.go) · [internal/citations/citations.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/citations/citations.go)。
- 保留未触发与缺采的区别，按域、站点和编辑主体分别记录来源。
- 不运行上游采样器，不以域名归属替代独立性判断。
- 上游许可与声明见 [LICENSE](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/LICENSE) · [NOTICE](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/NOTICE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
