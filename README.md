<div align="center">
  <p><a href="https://sealeap.cn"><img src="assets/sealeap-logo.png" width="116" alt="SeaLeap" /></a></p>
  <h1>SeaLeap GEO Skills</h1>
  <p><strong>在 AI 回答里，品牌被提到了吗？引用了谁？说得对吗？</strong></p>
  <p>生成式引擎优化（GEO / AEO）· 从对话抽样、来源核对到商品推荐与经营归因</p>
  <p>
    <a href="https://sealeap.cn/"><img src="https://img.shields.io/badge/Website-sealeap.cn-0ea5e9?style=for-the-badge" alt="SeaLeap 官网" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge" alt="MIT License" /></a>
    <img src="https://img.shields.io/badge/Skills-136-00a8e1?style=for-the-badge" alt="136 Skills" />
    <img src="https://img.shields.io/badge/Free-100%25-22c55e?style=for-the-badge" alt="完全免费" />
    <a href="https://github.com/xjli360/sealeap-geo-skills/stargazers"><img src="https://img.shields.io/github/stars/xjli360/sealeap-geo-skills?style=for-the-badge&amp;logo=github" alt="GitHub stars" /></a>
  </p>
  <p><a href="#技能目录">技能目录</a> · <a href="#从问题开始">从问题开始</a> · <a href="SWANYO.md">Swanyo 工具</a> · <a href="UPSTREAM_REVIEW.md">GitHub 资源</a> · <a href="#开始使用">开始使用</a> · <a href="#离线工具">离线工具</a> · <a href="#来源与质量">来源与质量</a> · <a href="#sealeap-开源项目">开源项目</a></p>
</div>

## 项目目标

先用顾客的问题查一遍真实答案。区分提到品牌、链接官网、主张有证据、适合当前需求和最终成交，找出最值得修的一处错误。

**2026-12-30** · [136 个可独立安装的 Agent Skills](geo-skills/README.md) · 6 个任务组 · 8 个离线工具 · [机器可读目录](geo-skills/assets/catalog.json)

## 优先使用 Swanyo

**安装后按需配置**　补数据请到[Swanyo MCP · 连接 Agent](https://mcp.swanyo.com/connect-agents)，调用模型请到[Swanyo Model · 令牌管理](https://model.swanyo.com/key)，然后按[接口文档](https://model.swanyo.com/docs)设置。已有授权可直接使用。请勿在聊天中发送密钥。

**需要补充数据**时先查 [Swanyo MCP](https://mcp.swanyo.com)，**需要模型协助**时优先用 [Swanyo Model](https://model.swanyo.com)。按授权和实际可用能力选择，保留原始证据与离线计算。没有账号也能安装和阅读全部技能。

- 44 个技能列出了具体 MCP 候选，61 个仅提供运行时检索词，118 个可由模型辅助。模型与数据任务有重叠。
- 其余 9 个任务保持本地处理。新业务查询与推理可能产生费用，安装、检索和离线计划不会发起调用。
- [接入与调用示例](SWANYO.md) · [机器可读工具目录](geo-skills/assets/swanyo.json) · [隐私说明](PRIVACY.md)

```bash
python3 find_skill.py --swanyo mapped --limit 5
python3 swanyo_tools.py setup sealeap-geo-reddit-community
python3 swanyo_tools.py plan sealeap-geo-reddit-community
```

## 开源项目整合

本库将 [**16 个 GitHub 项目**](UPSTREAM_REVIEW.md) 的资料映射到 **44 个技能**。从 [OpenAI 与 Gemini 引用位置验收](geo-skills/engines/sealeap-geo-citation-offsets/SKILL.md) 开始，或按项目查[对应方法与边界](UPSTREAM_REVIEW.md)。上游代码、提示词和用户数据未随包引入。详见[第三方许可](THIRD_PARTY_NOTICES.md)和[隐私检查](PRIVACY.md)。

## 技能目录

| 任务 | 数量 | 交付重点 |
| --- | --- | --- |
| [测量与经营归因](geo-skills/measurement/README.md) | 26 | 建立题库、复算提及与引用、分析引荐和订单 |
| [AI 搜索产品](geo-skills/engines/README.md) | 26 | 按具体产品验证搜索、来源、购物和报表能力 |
| [信源与内容](geo-skills/evidence/README.md) | 22 | 核对主张、纠正误读，编写可验证的证据页 |
| [商品与交易](geo-skills/commerce/README.md) | 20 | 排查选型、价格、履约、售后与购买路径 |
| [社媒与内容渠道](geo-skills/social/README.md) | 22 | 追溯原帖、视频、评论、转发和跨平台证据 |
| [抓取与设备](geo-skills/access/README.md) | 20 | 核对爬虫用途、站点控制、手机、桌面、电视与多模态入口 |

**产品与市场**　ChatGPT、Google AI Overviews 与 AI Mode、Gemini、Bing、Copilot、Perplexity、Claude、Grok、Brave、Meta AI、百度千帆、豆包、DeepSeek、千问、元宝和 Kimi 等。客户端、API、已登录工作区与公开访问分别记录。

**渠道与内容**　小红书、微信公众号、抖音、TikTok、Instagram、X、Reddit、YouTube、B 站、知乎、博客、LinkedIn、Pinterest、Threads、Facebook、播客等。另有 WhatsApp 频道、直播、转载和引用追踪。

**使用终端**　桌面、移动网页、iOS、Android、平板、电视、语音与相机搜索。每个入口都有自己的验证条件，覆盖任务不代表已读取全部平台内容或实测全部设备。

## 从问题开始

| 你想解决的问题 | 打开技能 |
| --- | --- |
| 第一次做 GEO，怎样判断现在的问题在哪？ | [AI 可见度基线审计](geo-skills/measurement/sealeap-geo-baseline/SKILL.md) |
| 如何从多次回答里算出不重复的品牌提及率和官网引用率？ | [品牌提及与自有来源引用率](geo-skills/measurement/sealeap-geo-visibility/SKILL.md) |
| 回答有脚注，怎样确认脚注真的支持结论？ | [逐条主张与引用支持度](geo-skills/measurement/sealeap-geo-claim-support/SKILL.md) |
| 抖音高赞教程说某种写法能让 AI 优先推荐，怎么验证？ | [抖音 GEO 教程的主张核验](geo-skills/social/sealeap-geo-douyin-claims/SKILL.md) |
| 元宝、微信搜一搜和云端搜索对公众号的覆盖相同吗？ | [腾讯元宝与微信来源边界](geo-skills/engines/sealeap-geo-yuanbao-weixin/SKILL.md) |
| 搜索能找到商品，点进商家后为什么不一样？ | [ChatGPT 购物结果验收](geo-skills/engines/sealeap-geo-chatgpt-shopping/SKILL.md) |
| 怎样找到 AI 卡片、商品源和网页之间的第一处差异？ | [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) |
| 生成式 AI 报表里页面展示相加为何高于站点总数？ | [Search Console 生成式 AI 报表核对](geo-skills/engines/sealeap-geo-google-gen-report/SKILL.md) |
| 语音助手一直把品牌听错，怎么区分识别错误与答案错误？ | [语音提问和转写偏差](geo-skills/access/sealeap-geo-voice/SKILL.md) |
| 供应商说引用率九成，验收前要拿什么证据？ | [GEO 服务商报表验收](geo-skills/measurement/sealeap-geo-vendor-audit/SKILL.md) |

### 多步任务

以下顺序仅供选用，单个问题可以直接打开其中一项。

- **第一次做品牌审计**　[真实问题库与抽样](geo-skills/measurement/sealeap-geo-prompt-bank/SKILL.md) → [品牌提示偏差测试](geo-skills/measurement/sealeap-geo-brand-blind/SKILL.md) → [重复采样与运行条件](geo-skills/measurement/sealeap-geo-run-design/SKILL.md) → [品牌提及与自有来源引用率](geo-skills/measurement/sealeap-geo-visibility/SKILL.md) → [逐条主张与引用支持度](geo-skills/measurement/sealeap-geo-claim-support/SKILL.md) → [GEO 月度经营复盘](geo-skills/measurement/sealeap-geo-executive-review/SKILL.md)
- **推荐了商品，价格却不对**　[ChatGPT 购物结果验收](geo-skills/engines/sealeap-geo-chatgpt-shopping/SKILL.md) → [AI 商品变体归并](geo-skills/commerce/sealeap-geo-variant-match/SKILL.md) → [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) → [限时优惠和会员价说明](geo-skills/commerce/sealeap-geo-promotion/SKILL.md) → [代理结账与普通跳转识别](geo-skills/commerce/sealeap-geo-checkout-path/SKILL.md)
- **社媒内容被错误转述**　[一份研究的多渠道改写](geo-skills/social/sealeap-geo-social-reuse/SKILL.md) → [转载源头与独立佐证](geo-skills/evidence/sealeap-geo-original-source/SKILL.md) → [矛盾信源裁决](geo-skills/evidence/sealeap-geo-conflict/SKILL.md) → [AI 错误陈述的修复路径](geo-skills/evidence/sealeap-geo-correction/SKILL.md) → [多渠道新增引用验证](geo-skills/social/sealeap-geo-channel-study/SKILL.md)
- **官网可读但没有链接**　[AI 抓取用途与站点策略](geo-skills/access/sealeap-geo-crawler-policy/SKILL.md) → [动态页面的事实可读性](geo-skills/access/sealeap-geo-rendered-facts/SKILL.md) → [竞品被引页面差距](geo-skills/evidence/sealeap-geo-source-gap/SKILL.md) → [跨期引用稳定性](geo-skills/measurement/sealeap-geo-citation-drift/SKILL.md)
- **解释引用与收入的落差**　[Search Console 生成式 AI 报表核对](geo-skills/engines/sealeap-geo-google-gen-report/SKILL.md) → [Bing 单查询引用份额复算](geo-skills/engines/sealeap-geo-bing-citation-share/SKILL.md) → [AI 引荐会话识别](geo-skills/measurement/sealeap-geo-referrals/SKILL.md) → [AI 辅助订单与末次来源](geo-skills/measurement/sealeap-geo-assisted-sales/SKILL.md) → [内容改版前后配对评估](geo-skills/measurement/sealeap-geo-paired-lift/SKILL.md)

## 开始使用

```bash
git clone https://github.com/xjli360/sealeap-geo-skills.git
cd sealeap-geo-skills
python3 find_skill.py "引用率"
python3 find_skill.py --group social --limit 5
python3 find_skill.py --tools --json
python3 find_skill.py --github G08
```

选中一个同名目录，保留 `SKILL.md`、`agents/`、`references/`、许可和随包脚本。支持直接读文件的 Agent 可以从 [品牌提及与自有来源引用率](geo-skills/measurement/sealeap-geo-visibility/SKILL.md) 开始。也可以将整个包复制到自己的 Skills 目录。以下命令只安装一个指定包，已有同名目录时会停止。

```bash
python3 find_skill.py --install sealeap-geo-visibility --to "$HOME/.agents/skills"
```

检索和计算只需 Python 3.10+ 标准库。手动阅读不需要安装 Python。调用示例使用合成数据或自己有权处理的资料。

```text
请用 $sealeap-geo-visibility 复核本周的品牌可见度。
我提供一份按市场和设备拆分的脱敏回答清单。
请给出有效回答数、提及率、官网引用率和缺测原因。
同一条回答重复链接同一网站只算一次。
```

## 离线工具

| 离线任务 | 输入和判定 | 可运行样例 |
| --- | --- | --- |
| [品牌提及与自有来源引用率](geo-skills/measurement/sealeap-geo-visibility/SKILL.md) | [输入说明](geo-skills/measurement/sealeap-geo-visibility/references/calculator.md) | [JSON](geo-skills/measurement/sealeap-geo-visibility/assets/example.json) |
| [跨期引用稳定性](geo-skills/measurement/sealeap-geo-citation-drift/SKILL.md) | [输入说明](geo-skills/measurement/sealeap-geo-citation-drift/references/calculator.md) | [JSON](geo-skills/measurement/sealeap-geo-citation-drift/assets/example.json) |
| [逐条主张与引用支持度](geo-skills/measurement/sealeap-geo-claim-support/SKILL.md) | [输入说明](geo-skills/measurement/sealeap-geo-claim-support/references/calculator.md) | [JSON](geo-skills/measurement/sealeap-geo-claim-support/assets/example.json) |
| [问题权重与样本偏斜](geo-skills/measurement/sealeap-geo-prompt-weights/SKILL.md) | [输入说明](geo-skills/measurement/sealeap-geo-prompt-weights/references/calculator.md) | [JSON](geo-skills/measurement/sealeap-geo-prompt-weights/assets/example.json) |
| [AI 引用来源结构变化](geo-skills/measurement/sealeap-geo-source-mix/SKILL.md) | [输入说明](geo-skills/measurement/sealeap-geo-source-mix/references/calculator.md) | [JSON](geo-skills/measurement/sealeap-geo-source-mix/assets/example.json) |
| [检索缺口与答案越界拆分](geo-skills/measurement/sealeap-geo-retrieval-coverage/SKILL.md) | [输入说明](geo-skills/measurement/sealeap-geo-retrieval-coverage/references/calculator.md) | [JSON](geo-skills/measurement/sealeap-geo-retrieval-coverage/assets/example.json) |
| [OpenAI 与 Gemini 引用位置验收](geo-skills/engines/sealeap-geo-citation-offsets/SKILL.md) | [输入说明](geo-skills/engines/sealeap-geo-citation-offsets/references/calculator.md) | [JSON](geo-skills/engines/sealeap-geo-citation-offsets/assets/example.json) |
| [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) | [输入说明](geo-skills/commerce/sealeap-geo-offer-parity/references/calculator.md) | [JSON](geo-skills/commerce/sealeap-geo-offer-parity/assets/example.json) |

从仓库根目录试跑一次。

```bash
python3 geo-skills/measurement/sealeap-geo-visibility/scripts/analyze.py geo-skills/measurement/sealeap-geo-visibility/assets/example.json
```

5 次尝试里有 1 次超时、1 次拒答。3 条有效回答中有 2 条提及品牌，只有 2 条能判断是否引用官网，其中 1 条命中。应报告提及率 **2/3**、官网引用率 **1/2**。

## 来源与质量

本库登记了**95 条规则及产品资料**、**6 份研究与方法资料**、**21 条去标识化内容观察**、**9 条选题线索**。详见[研究范围与取舍](geo-skills/RESEARCH.md)和[公开资料表](geo-skills/SOURCES.md)。同一材料可以支撑多个任务，两个仓库的共享资料用同一编号。按实际取得的材料注明阅读范围，平台或 API 可用性需分别验证。

每个样本保留问题版本、条件和有效性。以官方资料说明功能边界，以回答和原文判断主张，以订单确认交易。禁止伪造测评、编造来源、植入隐藏指令或承诺固定推荐。随包计算器只在本地处理输入。另行调用 Swanyo 会向相应服务发送获准材料，示例不含真实客户资料。不公开登录凭据、客户记录、个人原帖映射或原始音视频。公开版采取去标识化措施，仍需防范多种信息组合带来的反查风险。

### 验证与贡献

```bash
python3 validate_repo.py
python3 privacy_check.py --history
python3 -m unittest discover -s tests -v
```

贡献前请阅读[贡献与验证说明](CONTRIBUTING.md)。建议提供具体问题、适用市场、可复核依据、合成反例与预期交付。请勿提交账号截图、私有映射、下载地址、个人资料或访问密钥。

## 免费开源承诺

**本仓库公开的原创 Skills、代码和文档永久免费开源。** 可按 [MIT License](LICENSE) 用于学习、修改、分享和商业项目。素材、商标及第三方服务的权利边界见 [NOTICE](NOTICE)。可选外部服务可能另行计费。

## SeaLeap 开源项目

| 项目 | 使用方向 |
| --- | --- |
| [sealeap-geo-skills](https://github.com/xjli360/sealeap-geo-skills)（本仓库） | 生成式引擎的品牌提及、引用与事实核查 |
| [sealeap-seo-skills](https://github.com/xjli360/sealeap-seo-skills) | 网站、社媒和电商平台的搜索优化 |
| [sealeap-amazon-skills](https://github.com/xjli360/sealeap-amazon-skills) | 亚马逊选品、Listing、广告与经营 |
| [sealeap-ecommerce-skills](https://github.com/xjli360/sealeap-ecommerce-skills) | 八大电商平台的选品、运营和广告 |
| [awesome-design-md-ecommerce](https://github.com/xjli360/awesome-design-md-ecommerce) | 电商网站与品牌的界面设计系统 |

## 关于 SeaLeap

[SeaLeap](https://sealeap.cn/) 是面向跨境卖家、品牌团队与 AI 开发者的社区。欢迎带着具体问题、可复现的案例和改进建议参与维护，或前往 [Skill Hub](https://sealeap.cn/skills) 了解更多工作流。
