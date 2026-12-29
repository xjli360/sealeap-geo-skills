# 竞品共现与份额口径 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **候选集合／覆盖率／与回答的配对数／份额／未归类**，没有对应证据的项目保留未知。

## G02 · Elmo 引用与品牌观察

[elmohq/elmo @ 42997d3b33](https://github.com/elmohq/elmo/tree/42997d3b338192f3d2ca101f13e74fdaa8438d8c) · MIT

- 核对了品牌在回答中的出现次数、引用渠道与相邻期间来源分布。见[README.md](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/README.md) · [apps/web/src/lib/visibility-stats.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/visibility-stats.ts) · [apps/web/src/lib/citation-channels.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/citation-channels.ts)。
- 先声明计数单位，再看哪些来源贡献了份额变化。回答中同时出现不代表链接支持品牌主张。
- 不复制仪表盘、示例数据和平台内部分数。
- 上游许可与声明见 [LICENSE.md](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/LICENSE.md)。

## G14 · SE Ranking 任务设计

[seranking/seo-skills @ a681ed5511](https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa) · MIT

- 核对了基线漂移、外部来源交集、问题簇份额与内容复测。见[skills/seo-drift/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-drift/SKILL.md) · [skills/seo-backlink-gap/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-backlink-gap/SKILL.md) · [skills/seo-ai-search-share-of-voice/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-ai-search-share-of-voice/SKILL.md) · [skills/ai-search-gaps-to-social-campaign/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/ai-search-gaps-to-social-campaign/SKILL.md)。
- 固定范围后对照变化，区分缺失和新增，保留不适合发布或联络的情形。
- 不需要上游账号，不复制扩展、示例报告或自动发布流程。
- 上游许可与声明见 [LICENSE](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
