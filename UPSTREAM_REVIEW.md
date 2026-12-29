# GitHub 开源参考与操作入口

**16 个开源项目 · 44 个关联技能**　[2026-12-29 资料索引](geo-skills/assets/github-sources.json) · [上游授权与声明](THIRD_PARTY_NOTICES.md) · [数据与隐私](PRIVACY.md)

先从问题进入技能。每个相关包的 `references/github.md` 都附上原项目、固定版本、核读范围与未采用的做法。来源编号在两个 SeaLeap 库之间共用。按编号查找时，例如 `python3 find_skill.py --github G01`，也可以输入完整的仓库名。

## 取舍原则

- 以有公开许可文件的组织仓库为候选。核对版本树、根许可、声明文件和相关文件所在目录。浏览到项目不等于采纳，核对过一个文件也不代表审查了全库。
- 主要参考公开工作方法、报告字段和工程限制。各项中文流程、校验、选项和合成样例独立编写，不内置上游代码、数据集、提示词或实际用户账号。
- 星数仅是 2026-12-29 的仓库级观察，不能解释为人员数量、授权或效果。低于 100 星的工具发布方说明只作辅助核读。不能把上游分数写成平台算法或把技术指标写成业务回报。
- 只审阅公开文件。没有启用这些项目的采集器、账号、托管平台、外部评估模型或自动发布功能。正式使用任何第三方服务前，另核账号、数据范围、费用与所在地要求。

## 从任务定位项目

| 项目与提交 | 核读方向 | 技能 |
| --- | --- | --- |
| G01 · [GEO-optim/GEO @ c9e985f2bc](https://github.com/GEO-optim/GEO/tree/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888) | 生成式搜索基准 | [AI 可见度基线审计](geo-skills/measurement/sealeap-geo-baseline/SKILL.md) · [抖音 GEO 教程的主张核验](geo-skills/social/sealeap-geo-douyin-claims/SKILL.md) · [GEO 基准题泄漏与留出验证](geo-skills/measurement/sealeap-geo-holdout-panel/SKILL.md) · [内容改版前后配对评估](geo-skills/measurement/sealeap-geo-paired-lift/SKILL.md) · [真实问题库与抽样](geo-skills/measurement/sealeap-geo-prompt-bank/SKILL.md) · [AI 内容策略的单变量验收](geo-skills/evidence/sealeap-geo-strategy-review/SKILL.md) |
| G02 · [elmohq/elmo @ 42997d3b33](https://github.com/elmohq/elmo/tree/42997d3b338192f3d2ca101f13e74fdaa8438d8c) | Elmo 引用与品牌观察 | [中文助手信源类型横向抽样](geo-skills/engines/sealeap-geo-china-source-panel/SKILL.md) · [引用域名与来源集中度](geo-skills/measurement/sealeap-geo-citation-domains/SKILL.md) · [跨期引用稳定性](geo-skills/measurement/sealeap-geo-citation-drift/SKILL.md) · [竞品共现与份额口径](geo-skills/measurement/sealeap-geo-competitive-share/SKILL.md) · [不同 GEO 工具的指标可比性](geo-skills/measurement/sealeap-geo-score-reconcile/SKILL.md) · [AI 引用来源结构变化](geo-skills/measurement/sealeap-geo-source-mix/SKILL.md) · [品牌提及与自有来源引用率](geo-skills/measurement/sealeap-geo-visibility/SKILL.md) |
| G03 · [limelit-co/open @ f2eebc925f](https://github.com/limelit-co/open/tree/f2eebc925f11fbfabe4123f6052cb58b823ce155) | Limelit Open 答案分母 | [AI 引用突降排查](geo-skills/measurement/sealeap-geo-anomaly/SKILL.md) · [AI 可见度基线审计](geo-skills/measurement/sealeap-geo-baseline/SKILL.md) · [品牌提示偏差测试](geo-skills/measurement/sealeap-geo-brand-blind/SKILL.md) · [引用域名与来源集中度](geo-skills/measurement/sealeap-geo-citation-domains/SKILL.md) · [同名品牌与别称匹配](geo-skills/measurement/sealeap-geo-entity-match/SKILL.md) · [不同 GEO 工具的指标可比性](geo-skills/measurement/sealeap-geo-score-reconcile/SKILL.md) · [AI 引用来源结构变化](geo-skills/measurement/sealeap-geo-source-mix/SKILL.md) · [自有、经销与独立信源归属](geo-skills/measurement/sealeap-geo-source-ownership/SKILL.md) · [品牌提及与自有来源引用率](geo-skills/measurement/sealeap-geo-visibility/SKILL.md) |
| G04 · [ansvisor/ansvisor @ 559c583f67](https://github.com/ansvisor/ansvisor/tree/559c583f676bf84cd3e97d087829a2eb59016ad7) | Ansvisor 事实与投放对照 | [商业 GEO 稿件真实性审查](geo-skills/evidence/sealeap-geo-editorial-safety/SKILL.md) · [品牌事实台账](geo-skills/evidence/sealeap-geo-fact-ledger/SKILL.md) · [多轮对话约束保留与冲突](geo-skills/evidence/sealeap-geo-multi-turn-constraints/SKILL.md) · [生成式答案与付费主题交集](geo-skills/measurement/sealeap-geo-paid-theme-overlap/SKILL.md) · [答案型内容发布前复核](geo-skills/evidence/sealeap-geo-publish-check/SKILL.md) · [不同 GEO 工具的指标可比性](geo-skills/measurement/sealeap-geo-score-reconcile/SKILL.md) · [AI 答案缺口转社媒任务](geo-skills/social/sealeap-geo-topic-brief/SKILL.md) · [GEO 服务商报表验收](geo-skills/measurement/sealeap-geo-vendor-audit/SKILL.md) |
| G05 · [vibrantlabsai/ragas @ 8c63f10d50](https://github.com/vibrantlabsai/ragas/tree/8c63f10d500c44efbf24fdb9e2920de2104c321c) | Ragas 检索与证据评估 | [逐条主张与引用支持度](geo-skills/measurement/sealeap-geo-claim-support/SKILL.md) · [矛盾信源裁决](geo-skills/evidence/sealeap-geo-conflict/SKILL.md) · [检索缺口与答案越界拆分](geo-skills/measurement/sealeap-geo-retrieval-coverage/SKILL.md) |
| G06 · [confident-ai/deepeval @ faddf9fdd9](https://github.com/confident-ai/deepeval/tree/faddf9fdd909f3aa79c564ca24955739570ff8f1) | DeepEval 多轮对话评估 | [Google AI Mode 追问路径](geo-skills/engines/sealeap-geo-google-ai-mode/SKILL.md) · [多轮对话约束保留与冲突](geo-skills/evidence/sealeap-geo-multi-turn-constraints/SKILL.md) · [检索缺口与答案越界拆分](geo-skills/measurement/sealeap-geo-retrieval-coverage/SKILL.md) |
| G07 · [microsoft/promptflow @ 33a68c9d3c](https://github.com/microsoft/promptflow/tree/33a68c9d3cf349d7fdfad1f41969af27543c0406) | Microsoft Prompt flow 版本对照 | [GEO 基准题泄漏与留出验证](geo-skills/measurement/sealeap-geo-holdout-panel/SKILL.md) · [内容改版前后配对评估](geo-skills/measurement/sealeap-geo-paired-lift/SKILL.md) · [重复采样与运行条件](geo-skills/measurement/sealeap-geo-run-design/SKILL.md) · [AI 内容策略的单变量验收](geo-skills/evidence/sealeap-geo-strategy-review/SKILL.md) · [提示版本回归与结论失稳](geo-skills/measurement/sealeap-geo-variant-regression/SKILL.md) |
| G08 · [openai/openai-python @ bf69c6d0b4](https://github.com/openai/openai-python/tree/bf69c6d0b4cd2891da381c2caff3f16048f998b3) | OpenAI Python SDK 引用字段 | [ChatGPT 联网答案溯源](geo-skills/engines/sealeap-geo-chatgpt-search/SKILL.md) · [OpenAI 与 Gemini 引用位置验收](geo-skills/engines/sealeap-geo-citation-offsets/SKILL.md) · [网页产品与 API 结果配对](geo-skills/engines/sealeap-geo-engine-surface/SKILL.md) |
| G09 · [googleapis/python-genai @ 5a43de5253](https://github.com/googleapis/python-genai/tree/5a43de52539bab3b6538cc8fcfe3eb1ffe691923) | Google Gen AI Python SDK 引用字段 | [OpenAI 与 Gemini 引用位置验收](geo-skills/engines/sealeap-geo-citation-offsets/SKILL.md) · [网页产品与 API 结果配对](geo-skills/engines/sealeap-geo-engine-surface/SKILL.md) · [Gemini 相关链接与私人来源](geo-skills/engines/sealeap-geo-gemini-sources/SKILL.md) |
| G10 · [geo-team-red/geo-optimizer @ fd99d4d933](https://github.com/geo-team-red/geo-optimizer/tree/fd99d4d9334d06906af1a1346aa60a0259119be8) | 可选内容策略的对照 | [抖音 GEO 教程的主张核验](geo-skills/social/sealeap-geo-douyin-claims/SKILL.md) · [答案型内容发布前复核](geo-skills/evidence/sealeap-geo-publish-check/SKILL.md) · [AI 内容策略的单变量验收](geo-skills/evidence/sealeap-geo-strategy-review/SKILL.md) · [提示版本回归与结论失稳](geo-skills/measurement/sealeap-geo-variant-regression/SKILL.md) |
| G11 · [oneglanse/oneglanse @ fceb458c31](https://github.com/oneglanse/oneglanse/tree/fceb458c31e765f7ab1850151596bc0e80563956) | OneGlanse 的产品入口区分 | [ChatGPT 联网答案溯源](geo-skills/engines/sealeap-geo-chatgpt-search/SKILL.md) · [中文助手信源类型横向抽样](geo-skills/engines/sealeap-geo-china-source-panel/SKILL.md) · [网页产品与 API 结果配对](geo-skills/engines/sealeap-geo-engine-surface/SKILL.md) · [Gemini 相关链接与私人来源](geo-skills/engines/sealeap-geo-gemini-sources/SKILL.md) · [重复采样与运行条件](geo-skills/measurement/sealeap-geo-run-design/SKILL.md) · [GEO 服务商报表验收](geo-skills/measurement/sealeap-geo-vendor-audit/SKILL.md) |
| G12 · [crawlseo/crawlseo @ 7f06948973](https://github.com/crawlseo/crawlseo/tree/7f06948973c995cd59e330885d15be12fb500bee) | CrawlSEO 报表来源 | [AI 引用突降排查](geo-skills/measurement/sealeap-geo-anomaly/SKILL.md) · [Search Console 生成式 AI 报表核对](geo-skills/engines/sealeap-geo-google-gen-report/SKILL.md) · [有引用无点击的分层诊断](geo-skills/measurement/sealeap-geo-zero-click/SKILL.md) |
| G13 · [everyinfra/seo-skills @ 4bd8646cce](https://github.com/everyinfra/seo-skills/tree/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e) | EveryInfra 多语言内容观察 | [中文助手信源类型横向抽样](geo-skills/engines/sealeap-geo-china-source-panel/SKILL.md) · [DeepSeek 联网检索与读链](geo-skills/engines/sealeap-geo-deepseek-web/SKILL.md) · [豆包与火山方舟检索核查](geo-skills/engines/sealeap-geo-doubao-web/SKILL.md) · [腾讯元宝与微信来源边界](geo-skills/engines/sealeap-geo-yuanbao-weixin/SKILL.md) |
| G14 · [seranking/seo-skills @ a681ed5511](https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa) | SE Ranking 任务设计 | [多渠道新增引用验证](geo-skills/social/sealeap-geo-channel-study/SKILL.md) · [竞品共现与份额口径](geo-skills/measurement/sealeap-geo-competitive-share/SKILL.md) · [真实问题库与抽样](geo-skills/measurement/sealeap-geo-prompt-bank/SKILL.md) · [一份研究的多渠道改写](geo-skills/social/sealeap-geo-social-reuse/SKILL.md) · [竞品被引页面差距](geo-skills/evidence/sealeap-geo-source-gap/SKILL.md) · [AI 答案缺口转社媒任务](geo-skills/social/sealeap-geo-topic-brief/SKILL.md) |
| G15 · [Ryze-AI-Adgent/open-seo-mcp-claude-skills @ 8a417253da](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/tree/8a417253da24e8378b609f71fd68411e42d7da7f) | Ryze 自然与付费入口 | [生成式答案与付费主题交集](geo-skills/measurement/sealeap-geo-paid-theme-overlap/SKILL.md) · [AI 引荐会话识别](geo-skills/measurement/sealeap-geo-referrals/SKILL.md) · [有引用无点击的分层诊断](geo-skills/measurement/sealeap-geo-zero-click/SKILL.md) |
| G16 · [google/robotstxt @ 22b355ff85](https://github.com/google/robotstxt/tree/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9) | Google robots.txt 规则解析 | [AI 抓取用途与站点策略](geo-skills/access/sealeap-geo-crawler-policy/SKILL.md) |

## 方法与限制

### G01 · GEO-optim/GEO

固定问题与对照，在采样前分开探索题和验收题，记录改动假设。没有下载基准数据、复刻提示或沿用论文的效果幅度。

- 核对了研究问题、可见性度量和不同方法的实验位置。
- 文件定位见 [README.md](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/README.md)。

### G02 · elmohq/elmo

先声明计数单位，再看哪些来源贡献了份额变化。回答中同时出现不代表链接支持品牌主张。不复制仪表盘、示例数据和平台内部分数。

- 核对了品牌在回答中的出现次数、引用渠道与相邻期间来源分布。
- 文件定位见 [README.md](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/README.md) · [apps/web/src/lib/visibility-stats.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/visibility-stats.ts) · [apps/web/src/lib/citation-channels.ts](https://github.com/elmohq/elmo/blob/42997d3b338192f3d2ca101f13e74fdaa8438d8c/apps/web/src/lib/citation-channels.ts)。

### G03 · limelit-co/open

保留未触发与缺采的区别，按域、站点和编辑主体分别记录来源。不运行上游采样器，不以域名归属替代独立性判断。

- 核对了缺失回答界面、指名问题和来源归属的处理。
- 文件定位见 [README.md](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/README.md) · [internal/metrics/metrics.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/metrics/metrics.go) · [internal/citations/citations.go](https://github.com/limelit-co/open/blob/f2eebc925f11fbfabe4123f6052cb58b823ce155/internal/citations/citations.go)。

### G04 · ansvisor/ansvisor

把模型观察同可核实的品牌事实和同币种成本分表，交集仅用于确定需要实验的对象。不接入商户账号，不采用产品自定义的评分权重。

- 核对了经营指标定义、付费主题交集与已核品牌事实。
- 文件定位见 [docs/api-reference/metrics.mdx](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/docs/api-reference/metrics.mdx) · [skills/paid-overlap/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/paid-overlap/SKILL.md) · [skills/facts/SKILL.md](https://github.com/ansvisor/ansvisor/blob/559c583f676bf84cd3e97d087829a2eb59016ad7/skills/facts/SKILL.md)。

### G05 · vibrantlabsai/ragas

对照人工确认的必需事实，拆开检索缺项与答案越界，再核主张对应片段。没有引入评测模型、示例语料或第三方评估分数。

- 核对了检索前列相关性、参考材料覆盖和回答忠实度的区别。
- 文件定位见 [docs/concepts/metrics/available_metrics/context_precision.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/context_precision.md) · [docs/concepts/metrics/available_metrics/context_recall.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/context_recall.md) · [docs/concepts/metrics/available_metrics/faithfulness.md](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/faithfulness.md)。

### G06 · confident-ai/deepeval

记录约束新增、继承、替换和失效，分别验收对话记忆与用户任务完成。不复用评审提示词或阈值，不把自动评分当客户满意度。

- 核对了跨轮事实保留和最终需求完成情况。
- 文件定位见 [docs/content/docs/(multi-turn)/metrics-knowledge-retention.mdx](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/docs/content/docs/%28multi-turn%29/metrics-knowledge-retention.mdx) · [docs/content/docs/(multi-turn)/metrics-conversation-completeness.mdx](https://github.com/confident-ai/deepeval/blob/faddf9fdd909f3aa79c564ca24955739570ff8f1/docs/content/docs/%28multi-turn%29/metrics-conversation-completeness.mdx)。

### G07 · microsoft/promptflow

固定样本与其他条件，保存版本差异、失败记录和可回退版本。不运行云端实验，不要求付费账号或上传对话。

- 核对了同一节点多个配置版本及其比较方法。
- 文件定位见 [docs/concepts/concept-variants.md](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/docs/concepts/concept-variants.md) · [docs/how-to-guides/tune-prompts-with-variants.md](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/docs/how-to-guides/tune-prompts-with-variants.md)。

### G08 · openai/openai-python

只核公开字段含义，将调用候选、内联引用和实际支持关系分开。不复制 SDK、请求示例或真实返回，不推断其他产品的字符计量单位。

- 核对了Responses 输出文本 URL 标注的码点区间、搜索调用与来源字段。
- 文件定位见 [src/openai/types/responses/response_output_text.py](https://github.com/openai/openai-python/blob/bf69c6d0b4cd2891da381c2caff3f16048f998b3/src/openai/types/responses/response_output_text.py) · [src/openai/types/responses/response_function_web_search.py](https://github.com/openai/openai-python/blob/bf69c6d0b4cd2891da381c2caff3f16048f998b3/src/openai/types/responses/response_function_web_search.py)。

### G09 · googleapis/python-genai

先按内容分段，再验字节边界和索引范围。位置有效后再人工核引用支持。未使用用户文本或 Google 返回数据，未推定所有 SDK 版本使用相同字段。

- 核对了Segment、GroundingSupport 和 GroundingMetadata 的分段、字节范围与来源索引。
- 文件定位见 [google/genai/types.py](https://github.com/googleapis/python-genai/blob/5a43de52539bab3b6538cc8fcfe3eb1ffe691923/google/genai/types.py)。

### G10 · geo-team-red/geo-optimizer

将正文组织、来源补足和数值澄清作为不同候选，按变量分批测试。不采用自动改写、不照搬策略内容或预设效果分。

- 核对了可替换的优化策略与单次实验设置。
- 文件定位见 [README.md](https://github.com/geo-team-red/geo-optimizer/blob/fd99d4d9334d06906af1a1346aa60a0259119be8/README.md) · [API.md](https://github.com/geo-team-red/geo-optimizer/blob/fd99d4d9334d06906af1a1346aa60a0259119be8/API.md)。

### G11 · oneglanse/oneglanse

门户问答与 API 分组，保留产品差异和信息缺失。只读设计说明，不采用网页自动采集、模拟登录或账户工具。

- 核对了网页产品观察与模型接口返回的条件差异。
- 文件定位见 [README.md](https://github.com/oneglanse/oneglanse/blob/fceb458c31e765f7ab1850151596bc0e80563956/README.md)。

### G12 · crawlseo/crawlseo

先查同步与数据覆盖，再解释缺行。区分网页搜索、Discover 和分析会话。不同步真实站点，不把未完成的提取当作实际零曝光。

- 核对了站点范围、同步完成标识与生成式搜索的日期和页面层统计。
- 文件定位见 [README.md](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/README.md) · [lib/ai-search-metrics.ts](https://github.com/crawlseo/crawlseo/blob/7f06948973c995cd59e330885d15be12fb500bee/lib/ai-search-metrics.ts)。

### G13 · everyinfra/seo-skills

市场和终端各自留样，保留时点与数据范围，按当地语言复查语义。未使用项目数据集、排名、复算结果、原文、截图或其引用的第三方素材。

- 核对了中文生成式检索问题、日语市场差异与新闻内容的审阅维度。
- 文件定位见 [skills/seo-suite/references/content/chinese-ai-search-guide.md](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/skills/seo-suite/references/content/chinese-ai-search-guide.md) · [skills/seo-suite/references/markets/ja.md](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/skills/seo-suite/references/markets/ja.md) · [skills/seo-suite/references/content/discover-news-seo.md](https://github.com/everyinfra/seo-skills/blob/4bd8646ccef21e8f7c782635a8d47c9015c3bc0e/skills/seo-suite/references/content/discover-news-seo.md)。

### G14 · seranking/seo-skills

固定范围后对照变化，区分缺失和新增，保留不适合发布或联络的情形。不需要上游账号，不复制扩展、示例报告或自动发布流程。

- 核对了基线漂移、外部来源交集、问题簇份额与内容复测。
- 文件定位见 [skills/seo-drift/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-drift/SKILL.md) · [skills/seo-backlink-gap/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-backlink-gap/SKILL.md) · [skills/seo-ai-search-share-of-voice/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-ai-search-share-of-voice/SKILL.md) · [skills/ai-search-gaps-to-social-campaign/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/ai-search-gaps-to-social-campaign/SKILL.md)。

### G15 · Ryze-AI-Adgent/open-seo-mcp-claude-skills

以可比较的查询组为单位，查流量来源、口径和转化，单列无法映射的部分。没有复用固定排名判断、广告调整指令、推广信息或服务接入。

- 核对了自然和付费词重叠、AI 引荐分析与同查询位置变化。
- 文件定位见 [skills/seo-vs-ads/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/seo-vs-ads/SKILL.md) · [skills/ai-visibility/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/ai-visibility/SKILL.md) · [skills/rank-tracking/SKILL.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills/blob/8a417253da24e8378b609f71fd68411e42d7da7f/skills/rank-tracking/SKILL.md)。

### G16 · google/robotstxt

把规则文件、网址表示、解析结果及真实机器人访问分层确认。不嵌入解析库，不能从离线规则推断其他厂商的访问实现。

- 核对了输入网址规范与解析器职责范围。
- 文件定位见 [README.md](https://github.com/google/robotstxt/blob/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/README.md)。
