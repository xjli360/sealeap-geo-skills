# 有引用无点击的分层诊断 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **入口／可见链接／可比点击率／到站差额／排查方向**，没有对应证据的项目保留未知。

## G12 · CrawlSEO 报表来源

[crawlseo/crawlseo @ 7f06948973](https://github.com/crawlseo/crawlseo/tree/7f06948973c995cd59e330885d15be12fb500bee) · MIT

- 核对了站点范围、同步完成标识与生成式搜索的日期和页面层统计。见[README.md](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/README.md) · [lib/ai-search-metrics.ts](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/lib/ai-search-metrics.ts)。
- 先查同步与数据覆盖，再解释缺行。区分网页搜索、Discover 和分析会话。
- 不同步真实站点，不把未完成的提取当作实际零曝光。
- 上游许可与声明见 [LICENSE](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/LICENSE)。

## G15 · Ryze 自然与付费入口

[Ryze-AI-Adgent/open-seo-mcp-claude-skills @ 8a417253da](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/tree/8a417253da24e8378b609f71fd68411e42d7da7f) · MIT

- 核对了自然和付费词重叠、AI 引荐分析与同查询位置变化。见[skills/seo-vs-ads/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/seo-vs-ads/SKILL.md) · [skills/ai-visibility/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/ai-visibility/SKILL.md) · [skills/rank-tracking/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/rank-tracking/SKILL.md)。
- 以可比较的查询组为单位，查流量来源、口径和转化，单列无法映射的部分。
- 没有复用固定排名判断、广告调整指令、推广信息或服务接入。
- 上游许可与声明见 [LICENSE](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
