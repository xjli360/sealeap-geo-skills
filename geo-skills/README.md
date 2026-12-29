# SeaLeap GEO Skills · 全部 136 个任务

按任务打开入口。需要离线复算时先看输入说明。单独安装请复制完整同名目录。

[项目首页](../README.md) · [Swanyo 工具](../SWANYO.md) · [机器目录](assets/catalog.json) · [证据说明](RESEARCH.md) · [资料表](SOURCES.md) · [GitHub 项目](../UPSTREAM_REVIEW.md)

[测量与经营归因 (26)](#measurement) · [AI 搜索产品 (26)](#engines) · [信源与内容 (22)](#evidence) · [商品与交易 (20)](#commerce) · [社媒与内容渠道 (22)](#social) · [抓取与设备 (20)](#access)

<a id="measurement"></a>

## 测量与经营归因

| 技能 | 典型需求 | 交付字段 |
| --- | --- | --- |
| [AI 可见度基线审计](measurement/sealeap-geo-baseline/SKILL.md) | 第一次做 GEO，怎样判断现在的问题在哪？ | 阶段、问题编号、提及、引用 |
| [真实问题库与抽样](measurement/sealeap-geo-prompt-bank/SKILL.md) | 怎样把客服、站内搜索和社区讨论变成可重复的测试题？ | 题号、原意、约束、阶段 |
| [品牌提示偏差测试](measurement/sealeap-geo-brand-blind/SKILL.md) | 问句已经写了品牌，回答提到它能算自然发现吗？ | 题对、提示位置、自主新增、复述 |
| [重复采样与运行条件](measurement/sealeap-geo-run-design/SKILL.md) | 同一句话每次答案不同，如何设计复测？ | 条件组、题号、轮次、原尝试 |
| [品牌提及与自有来源引用率](measurement/sealeap-geo-visibility/SKILL.md) · [计算](measurement/sealeap-geo-visibility/references/calculator.md) | 如何从多次回答里算出不重复的品牌提及率和官网引用率？ | 条件组、总尝试、有效回答、提及率 |
| [同名品牌与别称匹配](measurement/sealeap-geo-entity-match/SKILL.md) | 品牌名也是常用词，如何剔除误报？ | 文本片段、候选主体、支持特征、排除特征 |
| [推荐、否定与中性提及](measurement/sealeap-geo-recommendation/SKILL.md) | AI 点名了我们，究竟是建议购买还是提醒避开？ | 对象、原意、立场、限制条件 |
| [竞品共现与份额口径](measurement/sealeap-geo-competitive-share/SKILL.md) | 一条回答提到多家，怎样算竞品份额？ | 候选集合、覆盖率、与回答的配对数、份额 |
| [引用域名与来源集中度](measurement/sealeap-geo-citation-domains/SKILL.md) | 引用数很多，究竟有多少独立信息来源？ | 回答、目标网址、域名、发布主体 |
| [跨期引用稳定性](measurement/sealeap-geo-citation-drift/SKILL.md) · [计算](measurement/sealeap-geo-citation-drift/references/calculator.md) | 引用换了链接，是来源丢失还是页面迁移？ | 题号、保留、新增、消失 |
| [逐条主张与引用支持度](measurement/sealeap-geo-claim-support/SKILL.md) · [计算](measurement/sealeap-geo-claim-support/references/calculator.md) | 回答有脚注，怎样确认脚注真的支持结论？ | 主张号、来源号、关系、缺失条件 |
| [自有、经销与独立信源归属](measurement/sealeap-geo-source-ownership/SKILL.md) | 品牌出现了，引用的是谁的页面？ | 网址、托管平台、发布主体、控制权 |
| [AI 引荐会话识别](measurement/sealeap-geo-referrals/SKILL.md) | 分析后台怎样识别真正从 AI 链接进入的会话？ | 会话来源、识别依据、落地页、冲突 |
| [AI 辅助订单与末次来源](measurement/sealeap-geo-assisted-sales/SKILL.md) | AI 参与了决策，订单后来经邮件成交怎么记？ | 订单、前序渠道、末次渠道、净收入 |
| [问题权重与样本偏斜](measurement/sealeap-geo-prompt-weights/SKILL.md) · [计算](measurement/sealeap-geo-prompt-weights/references/calculator.md) | 品牌题跑得多，怎么防止总分被抬高？ | 意图、权重来源、可观察数、分层率 |
| [内容改版前后配对评估](measurement/sealeap-geo-paired-lift/SKILL.md) | 换了证据页后引用变多，能归功于改版吗？ | 组别、前值、后值、差值 |
| [有引用无点击的分层诊断](measurement/sealeap-geo-zero-click/SKILL.md) | 曝光提高、流量没涨，应先查哪一步？ | 入口、可见链接、可比点击率、到站差额 |
| [GEO 服务商报表验收](measurement/sealeap-geo-vendor-audit/SKILL.md) | 供应商说引用率九成，验收前要拿什么证据？ | 约定指标、复算结果、抽查证据、争议 |
| [AI 引用突降排查](measurement/sealeap-geo-anomaly/SKILL.md) | 昨天还被引用，今天全没了，如何定位？ | 异常时段、对照、域名、来源可读性 |
| [GEO 月度经营复盘](measurement/sealeap-geo-executive-review/SKILL.md) | 怎样把引擎观察、站内访问和经营结果放进一页月报？ | 层级、本期与基期、样本量、可信范围 |
| [GEO 基准题泄漏与留出验证](measurement/sealeap-geo-holdout-panel/SKILL.md) | 反复用同一批问题改内容，提升到底能不能泛化？ | 题簇、来源、用途、重复关系 |
| [AI 引用来源结构变化](measurement/sealeap-geo-source-mix/SKILL.md) · [计算](measurement/sealeap-geo-source-mix/references/calculator.md) | 两期引用次数相同，为什么独立来源明显变少？ | 来源组、前后计数、份额差、总变动 |
| [提示版本回归与结论失稳](measurement/sealeap-geo-variant-regression/SKILL.md) | 改了提示模板后得分更高，怎么排除换模型和失败重跑的干扰？ | 题号、模板差异、运行条件、配对结果 |
| [检索缺口与答案越界拆分](measurement/sealeap-geo-retrieval-coverage/SKILL.md) · [计算](measurement/sealeap-geo-retrieval-coverage/references/calculator.md) | AI 漏掉一项关键条件，是没有检索到还是答复时丢掉了？ | 事实号、检索覆盖、答案覆盖、偏差位置 |
| [生成式答案与付费主题交集](measurement/sealeap-geo-paid-theme-overlap/SKILL.md) | 同类问题已有 AI 推荐，还需要为对应广告词付费吗？ | 需求簇、映射可信度、支出、自然证据 |
| [不同 GEO 工具的指标可比性](measurement/sealeap-geo-score-reconcile/SKILL.md) | 两份报告都叫可见度，一个 80 一个 35，该相信谁？ | 产品、原始指标、分母、缩放 |

<a id="engines"></a>

## AI 搜索产品

| 技能 | 典型需求 | 交付字段 |
| --- | --- | --- |
| [ChatGPT 联网答案溯源](engines/sealeap-geo-chatgpt-search/SKILL.md) | ChatGPT 搜索里有品牌却找不到我们的网站，引用了什么？ | 题号、联网证据、主张、脚注目标 |
| [ChatGPT 位置与个性化对照](engines/sealeap-geo-chatgpt-context/SKILL.md) | 同一问题在我的账号和访客窗口为什么推荐不同品牌？ | 条件对、固定项、变化项、新增候选 |
| [ChatGPT 购物结果验收](engines/sealeap-geo-chatgpt-shopping/SKILL.md) | 搜索能找到商品，点进商家后为什么不一样？ | 商品卡、商家、卡片选项、落地选项 |
| [Google AI Overviews 出现与引用](engines/sealeap-geo-google-ai-overviews/SKILL.md) | 有些查询没有 AI 摘要，算丢失引用吗？ | 查询、触发、链接位置、自有引用 |
| [Google AI Mode 追问路径](engines/sealeap-geo-google-ai-mode/SKILL.md) | 从宽泛搜索到追问，官网在哪一轮进入 AI Mode？ | 会话、轮次、继承条件、新增来源 |
| [Search Console 生成式 AI 报表核对](engines/sealeap-geo-google-gen-report/SKILL.md) | 生成式 AI 报表里页面展示相加为何高于站点总数？ | 属性、报告、筛选、聚合层 |
| [Gemini 相关链接与私人来源](engines/sealeap-geo-gemini-sources/SKILL.md) | Gemini 答复带链接，哪些可作为公开引用？ | 来源位置、来源类型、对应句、外部可核性 |
| [Bing AI Performance 引用诊断](engines/sealeap-geo-bing-ai-performance/SKILL.md) | Bing 站长工具的引用数能换算成 Copilot 用户数吗？ | 站点、窗口、覆盖产品、引用量 |
| [Bing 单查询引用份额复算](engines/sealeap-geo-bing-citation-share/SKILL.md) | 两个检索词的 Citation Share 可以直接取平均吗？ | 检索用语、本站引用、全部引用、原生份额 |
| [Microsoft Copilot 工作与网页来源](engines/sealeap-geo-copilot-boundary/SKILL.md) | Copilot 能答出内部资料，外部客户也能搜到吗？ | 产品、模式、来源类别、对外证据 |
| [Perplexity 多来源核对](engines/sealeap-geo-perplexity-sources/SKILL.md) | Perplexity 列了六条来源，为何结论仍可能有误？ | 主张、编号、目标页、同源组 |
| [Claude 联网与指定网址对照](engines/sealeap-geo-claude-search/SKILL.md) | 给 Claude 链接能读到，为什么自然提问未引用？ | 提示模式、工具事件、读取状态、自然命中 |
| [Grok 对公开 X 帖和网页的使用](engines/sealeap-geo-grok-x/SKILL.md) | Grok 回答引用了旧帖，怎样追到原始说明？ | 时间、来源类型、首发链、更正版本 |
| [Brave 问答与传统结果对照](engines/sealeap-geo-brave-answers/SKILL.md) | Brave 结果页有我们，为什么 Ask Brave 没有？ | 查询、普通结果、对话来源、新增事实 |
| [DeepSeek 联网检索与读链](engines/sealeap-geo-deepseek-web/SKILL.md) | DeepSeek 能读取商品网址，能证明它主动搜索到了吗？ | 入口、思考设置、工具声明、搜索事件 |
| [豆包与火山方舟检索核查](engines/sealeap-geo-doubao-web/SKILL.md) | 豆包客户端与方舟的搜索答案可以合成一份排名吗？ | 产品、工具、检索次数、载体 |
| [腾讯元宝与微信来源边界](engines/sealeap-geo-yuanbao-weixin/SKILL.md) | 元宝、微信搜一搜和云端搜索对公众号的覆盖相同吗？ | 产品、入口、文章卡、正文可见 |
| [千问联网配置与返回核验](engines/sealeap-geo-qwen-search/SKILL.md) | 千问已经打开搜索，为什么没有可用的引用记录？ | 协议、启用参数、执行证据、结果字段 |
| [Kimi 搜索接口与深度研究对账](engines/sealeap-geo-kimi-search/SKILL.md) | Kimi 的检索列表和报告参考文献数不一样怎么办？ | 模式、查询条件、候选数、引用数 |
| [Reddit AI 搜索与原帖核查](engines/sealeap-geo-reddit-answers/SKILL.md) | Reddit 生成的总结代表社区共识吗？ | 摘要观点、原帖或回复、条件、反例 |
| [百度千帆检索候选与答案](engines/sealeap-geo-baidu-search/SKILL.md) | 千帆 API 第一条结果就是品牌官网，能算 AI 推荐吗？ | 入口、候选位置、摘要事实、实际引用 |
| [Meta AI 跨应用与眼镜问答](engines/sealeap-geo-meta-ai/SKILL.md) | Meta AI 语音结果和网页版差别很大，怎样做可复核的对比？ | 设备、模式、上下文、语音内容 |
| [Bing 网页与 AI 检索资格](engines/sealeap-geo-bing-source/SKILL.md) | 网页已被 Bing 收录，为什么生成式回答还是不引用？ | 网址、发现与索引、对应事实、引文证据 |
| [OpenAI 与 Gemini 引用位置验收](engines/sealeap-geo-citation-offsets/SKILL.md) · [计算](engines/sealeap-geo-citation-offsets/references/calculator.md) | 中文回答里插入 emoji 后，为什么脚注落到了错误的句子？ | 记录序号、计量单位、所在段、码点范围 |
| [网页产品与 API 结果配对](engines/sealeap-geo-engine-surface/SKILL.md) | 为什么同一个模型在网页端引用官网，API 却不给出处？ | 任务、入口、实际检索、引文 |
| [中文助手信源类型横向抽样](engines/sealeap-geo-china-source-panel/SKILL.md) | 有人说某个国产助手只看短视频，如何验证这个说法？ | 助手入口、问题层、可读范围、主来源组 |

<a id="evidence"></a>

## 信源与内容

| 技能 | 典型需求 | 交付字段 |
| --- | --- | --- |
| [品牌事实台账](evidence/sealeap-geo-fact-ledger/SKILL.md) | 怎样整理一套可以对照 AI 回答的品牌事实？ | 事实编号、主体、谓词、取值 |
| [品牌主体消歧页](evidence/sealeap-geo-entity-profile/SKILL.md) | AI 总把公司、商标和系列当成同一个主体，官网要改哪里？ | 实体、别名、关系类型、公开凭证 |
| [带条件的直接回答段落](evidence/sealeap-geo-answer-block/SKILL.md) | 如何把一篇长文改成读者能直接核实的短答案？ | 问句、直接结论、前提、例外 |
| [术语定义与反例](evidence/sealeap-geo-definition/SKILL.md) | 同一个行业术语被 AI 用错，如何写清边界？ | 术语、语境、判据、反例 |
| [可核查的对比表](evidence/sealeap-geo-comparison/SKILL.md) | 怎样避免 AI 把竞品的参数错安到我们产品上？ | 型号、指标、原值与单位、条件 |
| [原创测量与方法说明](evidence/sealeap-geo-method-note/SKILL.md) | 有一组实测数字，怎样发布才能让他人复查？ | 研究问题、抽样、条件、分母 |
| [百分比与单位校核](evidence/sealeap-geo-numbers/SKILL.md) | 回答引用报告中的增长率，怎样查分母和换算？ | 指标、两期计数、单位、绝对差 |
| [时效事实与旧版纠错](evidence/sealeap-geo-version-control/SKILL.md) | AI 仍在引用过期政策，应该先改哪些页面？ | 版本、生效范围、旧引用、现行依据 |
| [矛盾信源裁决](evidence/sealeap-geo-conflict/SKILL.md) | 官网、经销商和测评说法冲突，该保留哪个结论？ | 冲突点、可比性、证据职责、采信范围 |
| [转载源头与独立佐证](evidence/sealeap-geo-original-source/SKILL.md) | 多篇报道都说同一件事，是否足以证明真实性？ | 页面、上游、关系、独有增量 |
| [案例证据与结果边界](evidence/sealeap-geo-case-study/SKILL.md) | 客户案例怎样写才不会被概括成普遍效果？ | 场景、动作、基线、现值 |
| [作者、测试者与利益披露](evidence/sealeap-geo-author-proof/SKILL.md) | 评测页如何表明谁实际测试过、谁提供了样品？ | 角色、贡献、公开证据、商业关系 |
| [商业 GEO 稿件真实性审查](evidence/sealeap-geo-editorial-safety/SKILL.md) | 投放前怎样识别假榜单、伪专家和虚构引用？ | 声明、风险、证据、处置 |
| [AI 错误陈述的修复路径](evidence/sealeap-geo-correction/SKILL.md) | AI 说我们已经停业，怎样准备更正材料？ | 错误句意、路径、正确依据、草稿 |
| [竞品被引页面差距](evidence/sealeap-geo-source-gap/SKILL.md) | 为什么同一个问题总引用竞品的页面？ | 子问题、竞品证据类型、自有缺口、可补材料 |
| [复合问题与证据分工](evidence/sealeap-geo-question-map/SKILL.md) | 如何覆盖购买决策里的隐含追问，又避免批量造页？ | 问题、必要条件、证据位置、整合方式 |
| [跨语言事实一致性](evidence/sealeap-geo-bilingual-claims/SKILL.md) | 英语版的技术承诺被中文 AI 翻译得更强怎么办？ | 事实号、原文约束、译文约束、市场差异 |
| [图表和截图的引用复核](evidence/sealeap-geo-chart-audit/SKILL.md) | AI 从图表读出一个数字，怎样检查有无误读？ | 系列、时间、轴与单位、原值或区间 |
| [说明书、网页与 PDF 的版本统一](evidence/sealeap-geo-asset-format/SKILL.md) | 为什么 AI 引用的是多年前的 PDF，而非新网页？ | 文件、版本、页码、对应网页 |
| [答案型内容发布前复核](evidence/sealeap-geo-publish-check/SKILL.md) | 一篇 GEO 草稿能否交给编辑发布？ | 位置、读者任务、事实依据、缺口 |
| [多轮对话约束保留与冲突](evidence/sealeap-geo-multi-turn-constraints/SKILL.md) | 追问后推荐的商品突然不符合最初的限制，漏掉了哪一轮？ | 轮次、生效条件、撤销项、答案对象 |
| [AI 内容策略的单变量验收](evidence/sealeap-geo-strategy-review/SKILL.md) | 不同 GEO 插件各给几条优化建议，哪些值得上线？ | 改动、检验假设、同题基线、风险 |

<a id="commerce"></a>

## 商品与交易

| 技能 | 典型需求 | 交付字段 |
| --- | --- | --- |
| [对话购物全链路验收](commerce/sealeap-geo-shopping-journey/SKILL.md) | AI 推荐我们的产品后，消费者真的能买到对应款吗？ | 阶段、推荐对象、商家、选项 |
| [Shopify AI 渠道准入与目录](commerce/sealeap-geo-shopify-channel/SKILL.md) | 网页能打开，店里的商品为何没进入 AI 销售渠道？ | 商店、市场、渠道资格、商品资格 |
| [Amazon 购物助手问答](commerce/sealeap-geo-amazon-shopping/SKILL.md) | Amazon 购物助手把变体和评论混在一起，卖家先查哪里？ | 站点与子款、入口、问题、冲突属性 |
| [AI 商品变体归并](commerce/sealeap-geo-variant-match/SKILL.md) | AI 把不同颜色、容量或代际合成一个报价怎么办？ | 商品组、用户条件、候选子款、映射依据 |
| [AI 报价与库存三方对账](commerce/sealeap-geo-offer-parity/SKILL.md) · [计算](commerce/sealeap-geo-offer-parity/references/calculator.md) | 怎样找到 AI 卡片、商品源和网页之间的第一处差异？ | 身份键、源值、页面、卡片 |
| [限时优惠和会员价说明](commerce/sealeap-geo-promotion/SKILL.md) | AI 把新人优惠报成所有人都能享受的价格怎么办？ | 人群、门槛、时窗、基价 |
| [缺货、预售与到货承诺](commerce/sealeap-geo-stock-window/SKILL.md) | AI 说现在有货，但官网其实在接受预订，怎么更正？ | 款式、地区、库存状态、接单状态 |
| [配送范围与到手总额](commerce/sealeap-geo-shipping/SKILL.md) | AI 回答包邮，为什么结算前仍需付运费？ | 邮区层级、门槛基数、服务档、已知合计 |
| [退换货问答条件](commerce/sealeap-geo-returns/SKILL.md) | 怎样让 AI 在回答退货期时保留例外？ | 渠道、起算点、期限、状态条件 |
| [配件兼容性矩阵](commerce/sealeap-geo-compatibility/SKILL.md) | 接口形状一致是否就能推荐为兼容配件？ | 设备、配件、连接、协议 |
| [套装和配件清单](commerce/sealeap-geo-bundle/SKILL.md) | 用户以为包装里包括展示图里的所有东西，如何排查？ | 套装、组件、数量、随箱状态 |
| [尺码与测量单位问答](commerce/sealeap-geo-sizing/SKILL.md) | AI 推荐的尺码不合适，如何把人体尺寸和成品尺寸分开？ | 测量对象、量法、原数、换算值 |
| [缺货替代与硬性限制](commerce/sealeap-geo-substitutes/SKILL.md) | 助手推荐了替代品，怎样检查有没有漏掉必须条件？ | 候选、硬条件缺口、偏好得失、库存 |
| [评论摘要与负例复核](commerce/sealeap-geo-review-summary/SKILL.md) | AI 总结“大家都认为静音”，能用在商品页吗？ | 属性、样本框、正反例、未提及 |
| [B2B 供应商入选证据](commerce/sealeap-geo-wholesale/SKILL.md) | 海外客户让 AI 找工厂时，哪些能力要有公开依据？ | 采购要求、主体角色、证据类型、能力范围 |
| [检测与资质陈述核查](commerce/sealeap-geo-certification/SKILL.md) | AI 把某个部件的测试报告当成整机认证怎么办？ | 文件类型、覆盖对象、期限、可支持句 |
| [地图问答与多门店消歧](commerce/sealeap-geo-store-location/SKILL.md) | AI 推荐了附近门店，却报出另一家店的营业时间怎么办？ | 门店、地区、日期、助手说法 |
| [代理结账与普通跳转识别](commerce/sealeap-geo-checkout-path/SKILL.md) | 进入聊天内购买入口就等于已启用代理结账吗？ | 入口、路径类型、最后可验步骤、卖家 |
| [非公开商品分发复核](commerce/sealeap-geo-catalog-exclusion/SKILL.md) | 只在网页隐藏批发价，AI 还会展示吗？ | 字段、权限要求、分发路径、外显证据 |
| [跨境推荐的市场适配](commerce/sealeap-geo-regional-fit/SKILL.md) | AI 把美国销售版本推荐给欧洲买家，怎样判断是否适用？ | 购买国、推荐版本、本地版本、差异项 |

<a id="social"></a>

## 社媒与内容渠道

| 技能 | 典型需求 | 交付字段 |
| --- | --- | --- |
| [小红书体验笔记的证据链](social/sealeap-geo-xiaohongshu/SKILL.md) | 小红书笔记里的体验结论被 AI 当成产品通用性能，怎样说明？ | 笔记位置、体验条件、客观事实、主观判断 |
| [微信公众号原文与转载核验](social/sealeap-geo-wechat-article/SKILL.md) | 回答声称来自公众号，只找到转载文章怎么办？ | 文章标识、原文可见性、转载关系、差异 |
| [抖音口播、字幕与地点卡](social/sealeap-geo-douyin/SKILL.md) | 豆包提到了短视频里的门店活动，怎样核实来源？ | 时码、话术、字幕、门店与套餐 |
| [TikTok 短视频问答来源](social/sealeap-geo-tiktok/SKILL.md) | TikTok 里的操作步骤被助手引用时漏了关键条件，怎样修？ | 视频位置、原始条件、被省略步骤、链接范围 |
| [Instagram 图组与 Reels 引用](social/sealeap-geo-instagram/SKILL.md) | 如何判断 AI 看到的是 Instagram 封面、正文还是转贴？ | 载体、页序或时码、限定语、可达范围 |
| [X 讨论串更正追踪](social/sealeap-geo-x-thread/SKILL.md) | AI 引用了传播很广的第一条推文，后面的更正如何核查？ | 帖子位置、时点、声明状态、更正指向 |
| [Reddit 社区意见转成验证题](social/sealeap-geo-reddit-community/SKILL.md) | 能从 Reddit 的吐槽提炼出可信的 AI 问题库吗？ | 版块范围、症状、条件、相反意见 |
| [YouTube 章节与时间戳引用](social/sealeap-geo-youtube/SKILL.md) | AI 给了一个 YouTube 链接，如何查到支持结论的具体画面？ | 章节、起止时间、核读方式、直接证据 |
| [B 站分集教程与版本](social/sealeap-geo-bilibili/SKILL.md) | AI 引用一套多集教程时怎样定位正确的软件版本？ | 分集、版本、步骤、时码 |
| [知乎多回答与资历核对](social/sealeap-geo-zhihu/SKILL.md) | 同一问题下高赞回答互相矛盾，怎样供 AI 核查？ | 回答编号、适用条件、资历依据、证据族 |
| [独立博客原始资料页](social/sealeap-geo-blog/SKILL.md) | 一篇博客被大量摘要转载，怎样让读者找到原始证据？ | 主张、原始材料、章节定位、版本 |
| [LinkedIn 文章与品牌声明](social/sealeap-geo-linkedin/SKILL.md) | AI 把员工观点写成公司正式承诺，怎样追溯？ | 主体角色、内容类型、引用对象、承诺边界 |
| [Pinterest 图片与商品出处](social/sealeap-geo-pinterest/SKILL.md) | 搜索答案出现了我们的图片，为什么链接指向别的商家？ | 图像版本、Pin 对象、出站页、商品身份 |
| [Threads 话题与跨平台副本](social/sealeap-geo-threads/SKILL.md) | 同一话题在 Threads 和 Instagram 都出现，如何避免重复计证？ | 发布处、展示处、版本、回复增量 |
| [Facebook 公开讨论与群组边界](social/sealeap-geo-facebook/SKILL.md) | 品牌在群组反复被提到，可以算作公开 AI 信号吗？ | 范围、内容类型、公开性、事实依据 |
| [播客观点与节目说明](social/sealeap-geo-podcast/SKILL.md) | AI 将嘉宾口头预测当成已经发生的事实怎么办？ | 单集、角色、时码、语气 |
| [WhatsApp 频道转发的公开边界](social/sealeap-geo-whatsapp/SKILL.md) | 被截取转发的频道消息能作为 AI 引用的原始依据吗？ | 内容类型、可见范围、原始更新、转述缺口 |
| [直播回放与限时话术](social/sealeap-geo-livestream/SKILL.md) | 直播里的限量承诺为什么会变成 AI 的长期报价？ | 场次、时码、限量门槛、有效窗口 |
| [一份研究的多渠道改写](social/sealeap-geo-social-reuse/SKILL.md) | 同一研究要发公众号、短视频和博客，怎样防止结果失真？ | 事实号、渠道、必须同现信息、稿件 |
| [多渠道新增引用验证](social/sealeap-geo-channel-study/SKILL.md) | 怎样判断新增引用与哪一批社媒内容有关？ | 版本、时点、可达、实际引链 |
| [抖音 GEO 教程的主张核验](social/sealeap-geo-douyin-claims/SKILL.md) | 抖音高赞教程说某种写法能让 AI 优先推荐，怎么验证？ | 主张、材料范围、规则或假设、对照设置 |
| [AI 答案缺口转社媒任务](social/sealeap-geo-topic-brief/SKILL.md) | 竞品频繁出现在问答里，怎么决定该做短视频、长文还是暂缓？ | 主题、未决条件、载体、证据 |

<a id="access"></a>

## 抓取与设备

| 技能 | 典型需求 | 交付字段 |
| --- | --- | --- |
| [AI 抓取用途与站点策略](access/sealeap-geo-crawler-policy/SKILL.md) | 希望允许搜索引用又限制训练，应如何核对各家设置？ | 厂商、用途、标识、主机路径 |
| [Google 生成式内容控制拆解](access/sealeap-geo-google-controls/SKILL.md) | 想限制某段数据进入 Google 的 AI 摘要，还要保留网页搜索怎么办？ | 目标、层级、控制候选、影响面 |
| [AI 机器人访问日志判读](access/sealeap-geo-bot-log/SKILL.md) | 服务器有很多 AI 爬虫访问，代表我们被引用了吗？ | 用途、可信状态、请求数、独立页 |
| [AI 读取失败定位](access/sealeap-geo-fetch-failure/SKILL.md) | 普通浏览器能打开，为什么助手给出页面不可访问？ | 入口、请求证据、首个异常、影响路径 |
| [动态页面的事实可读性](access/sealeap-geo-rendered-facts/SKILL.md) | 价格和规格靠脚本加载，AI 读到旧值怎么办？ | 字段、原始响应、渲染后、交互条件 |
| [片段截断与例外丢失](access/sealeap-geo-preview/SKILL.md) | 网页被引用时只剩结论，关键限制条件怎么保住？ | 主张、被截断边界、邻近条件、预览限制 |
| [可见正文与结构化事实一致性](access/sealeap-geo-structured-parity/SKILL.md) | 架构化标记正确，为什么 AI 仍会读错商品或企业？ | 实体、属性、可见值、标记值 |
| [llms.txt 提案评估](access/sealeap-geo-llms-evaluation/SKILL.md) | 供应商要求新增 llms.txt 才能进入 AI 搜索，值得做吗？ | 目标厂商、支持证据、公开范围、维护成本 |
| [旧页面、镜像和缓存排查](access/sealeap-geo-stale-source/SKILL.md) | 页面已更新，回答还在引用旧版本，怎么定位？ | 目标页、版本、最后确认时间、旧值位置 |
| [撤下错误或敏感来源](access/sealeap-geo-withdrawal/SKILL.md) | 敏感说明已下线，如何复核 AI 回答还会不会显示？ | 位置、责任方、访问现状、移除回执 |
| [手机与桌面 AI 来源差异](access/sealeap-geo-desktop-mobile/SKILL.md) | 电脑有来源列表，手机端却找不到链接，如何判定？ | 回答是否同一、设备、显示位置、可展开 |
| [平板分屏与来源侧栏](access/sealeap-geo-tablet/SKILL.md) | 平板分屏时脚注不见了，怎样确认引用还在？ | 方向、窗口、脚注、目标段 |
| [语音提问和转写偏差](access/sealeap-geo-voice/SKILL.md) | 语音助手一直把品牌听错，怎么区分识别错误与答案错误？ | 原意、转写、文本对照、播报 |
| [相机搜索与视觉误认](access/sealeap-geo-camera/SKILL.md) | 拍图问 AI 总认错相似款，怎样做对照？ | 图像版本、可见特征、提示、候选 |
| [电视端视频答案与跨屏承接](access/sealeap-geo-tv/SKILL.md) | 电视上看到推荐视频，扫码后是否还是同一款？ | 电视画面、时码、入口、手机目标 |
| [iPhone 引用跳转验收](access/sealeap-geo-ios-links/SKILL.md) | AI 给的链接在 iPhone 上打开 App 后只到首页怎么办？ | 域名、路径、安装状态、实际接收端 |
| [Android 引用与 App Links](access/sealeap-geo-android-links/SKILL.md) | 安卓用户点同一脚注，有时进 App 有时开浏览器，怎样定位？ | 主机、验证状态、默认选择、实际处理端 |
| [Siri、Spotlight 与设备内内容](access/sealeap-geo-device-assistant/SKILL.md) | 系统助手找到一份文档，这算品牌在公网被 AI 找到吗？ | 入口、实体来源、访问条件、公开对应页 |
| [应用内浏览器的引用落地](access/sealeap-geo-embedded-browser/SKILL.md) | 在 AI App 里点开资料提示登录，系统浏览器却能读，如何核？ | 应用、浏览器、登录前提、目标锚点 |
| [多模态答案图片归属](access/sealeap-geo-image-answer/SKILL.md) | AI 生成的商品答案配了我们的图，却把来源给了别人，怎么算？ | 配图、事实对象、图片来源、文字脚注 |
