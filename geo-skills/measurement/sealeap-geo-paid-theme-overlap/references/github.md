# 生成式答案与付费主题交集 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **需求簇／映射可信度／支出／自然证据／实验设计／停测条件**，没有对应证据的项目保留未知。

## G04 · Ansvisor 事实与投放对照

[ansvisor/ansvisor @ 559c583f67](https://github.com/ansvisor/ansvisor/tree/559c583f676bf84cd3e97d087829a2eb59016ad7) · MIT

- 核对了经营指标定义、付费主题交集与已核品牌事实。见[docs/api-reference/metrics.mdx](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/docs/api-reference/metrics.mdx) · [skills/paid-overlap/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/paid-overlap/SKILL.md) · [skills/facts/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/facts/SKILL.md)。
- 把模型观察同可核实的品牌事实和同币种成本分表，交集仅用于确定需要实验的对象。
- 不接入商户账号，不采用产品自定义的评分权重。
- 上游许可与声明见 [LICENSE](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/LICENSE)。

## G15 · Ryze 自然与付费入口

[Ryze-AI-Adgent/open-seo-mcp-claude-skills @ 8a417253da](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/tree/8a417253da24e8378b609f71fd68411e42d7da7f) · MIT

- 核对了自然和付费词重叠、AI 引荐分析与同查询位置变化。见[skills/seo-vs-ads/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/seo-vs-ads/SKILL.md) · [skills/ai-visibility/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/ai-visibility/SKILL.md) · [skills/rank-tracking/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/rank-tracking/SKILL.md)。
- 以可比较的查询组为单位，查流量来源、口径和转化，单列无法映射的部分。
- 没有复用固定排名判断、广告调整指令、推广信息或服务接入。
- 上游许可与声明见 [LICENSE](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
