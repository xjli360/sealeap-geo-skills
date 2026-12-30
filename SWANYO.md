# SeaLeap GEO × Swanyo

需要外部数据时，先检查 [Swanyo MCP](https://mcp.swanyo.com/mcp) 有没有合适的只读能力。需要模型归类、审阅、翻译、改写或对照试问时，优先使用 [Swanyo Model](https://model.swanyo.com) 的授权模型。已经有足够材料、只需运行确定性计算或用户要求本地处理时，直接在本地完成。

## 安装后如何配置

用 `find_skill.py --install` 安装后，终端会针对当前技能提示缺少的本地配置。直接复制目录时，Agent 首次使用需要远程能力的步骤会按实际缺项引导。**已在 Agent 中授权可跳过相应步骤。** 纯本地任务无需设置。

- 需要数据时，打开[Swanyo MCP · 连接 Agent](https://mcp.swanyo.com/connect-agents)，选自己的客户端完成授权。已有连接缺少工具时查[数据与工具](https://mcp.swanyo.com/tools)。
- 需要模型时，打开[Swanyo Model · 令牌管理](https://model.swanyo.com/key)，选择或新建授权模型的令牌，再按[接口文档](https://model.swanyo.com/docs)配置。
- 请在官网和客户端完成配置，不要把凭据贴进聊天、命令或仓库。缺两项时可一次说明，已配置的服务不重复引导。

```bash
python3 swanyo_tools.py setup sealeap-geo-reddit-community
```

`setup` 只在本机检查本技能需要的环境变量，既不联网也不回显值。`missing_in_shell` 表示当前终端没看到变量，`check_credential_type` 提示检查凭据类型，`present_unverified` 只表示变量已设置。独立脚本无法判断其他客户端的登录状态。远端开通与否请用下面的只读步骤确认。

| 观察到的情况 | 给用户的下一步 |
| --- | --- |
| MCP 工具未出现 | 请打开[Swanyo MCP · 连接 Agent](https://mcp.swanyo.com/connect-agents)，选择当前客户端并完成登录授权。已有连接先刷新工具列表。只用独立脚本时，可从[成员与凭据](https://mcp.swanyo.com/access)管理专用凭据，在本机安全设置 `SWANYO_MCP_TOKEN`。 |
| 已连接但看不到对应数据源 | 到[数据与工具](https://mcp.swanyo.com/tools)核对该来源是否提供并已启用。只查到相近平台时不要代用。没有对应服务就改用获准导出。 |
| 凭据失效或缺少接口权限 | 到[成员与凭据](https://mcp.swanyo.com/access)核对组织、凭据有效期和查看或查询权限。需要管理员授权时说明缺哪一项。权限更新后再刷新连接。 |
| 接口可见但参数不完整 | 到[调用文档](https://mcp.swanyo.com/call-docs)对照实际接口名与参数，不猜字段，不建议重复创建凭据。 |
| 提示额度不足 | 到[用量与账单](https://mcp.swanyo.com/usage)核实用量与限额。不代为购买或充值。 |
| 指定店铺尚未连接 | 先在[店铺连接](https://mcp.swanyo.com/authorizations)核对目标店铺的对应授权。店铺已连接但当前凭据不可见时，到[成员与凭据](https://mcp.swanyo.com/access)核对范围。只缺选择时列出可见店铺，不要求重复绑定。 |
| 未设置模型凭据 | 请打开[Swanyo Model · 令牌管理](https://model.swanyo.com/key)，登录后选择或新建令牌，勾选需要的模型。按[接口文档](https://model.swanyo.com/docs)配置客户端。独立脚本只读取本机的 `SWANYO_MODEL_API_KEY`。 |
| 令牌过期、权限不足或没有对应型号 | 先查[可用模型](https://model.swanyo.com/model_list)，再到[Swanyo Model · 令牌管理](https://model.swanyo.com/key)核对令牌有效期和模型范围。目录中可见不代表该令牌能用。 |
| 接口协议不符合 | 对照[接口文档](https://model.swanyo.com/docs)和当前授权目录选择有效协议，不自行更换模型。 |
| 提示额度不足 | 到[模型控制台](https://model.swanyo.com/console)查看余额和使用情况。不要自动购买或充值。 |

**配置完成后**，刷新客户端工具，在 MCP 中只做能力发现与核参。模型可用 `python3 swanyo_tools.py models` 核对型号与协议。不要用付费取数或推理试连。限流、网络异常、服务报错时先保留原任务进度，不要引导用户盲目重配、充值或反复调用。

## 从一个任务开始

1. 打开 [Reddit 社区意见转成验证题](geo-skills/social/sealeap-geo-reddit-community/SKILL.md)，查看本包的 `references/swanyo.md` 和允许的范围。先按用户指定的平台、站点及市场选一个候选。未指定数据源时也不应批量调用所有候选。
2. 使用 [带条件的直接回答段落](geo-skills/evidence/sealeap-geo-answer-block/SKILL.md) 时，模型只处理获准的最小材料。结果是待复核的草稿，不能充当真实流量、用户体验或平台引用。
3. 单个技能目录已包含相应说明。以下脚本在仓库根目录使用，独立安装技能无需复制根目录脚本。

```bash
python3 find_skill.py --provider reddit
python3 find_skill.py --swanyo model --limit 5
python3 find_skill.py --swanyo discover --limit 5
python3 find_skill.py --swanyo local --limit 5
python3 swanyo_tools.py plan sealeap-geo-reddit-community
```

`plan` 不读凭据、不联网。`--swanyo mapped` 列有具体候选的技能。`discover` 只列待发现的取数任务。`model` 独立筛选可用模型的任务，与前两项可能重合。`local` 仅列不需要远程调用的工作。`find_skill.py --tools` 仍只表示有随包离线计算器。

## Agent 直接使用 MCP

按[官方接入指引](https://mcp.swanyo.com/api/client/install-guide)在客户端绑定 `swanyo`，使用[远程 MCP 地址](https://mcp.swanyo.com/mcp)。支持远程 OAuth 的客户端使用其登录授权流程，已有连接不重复配置。不要把凭据写进提示、仓库、URL 或命令参数。

- **发现**　调用 `swanyo_search_capabilities`，用任务中的业务词或精确能力名，按返回的 `next_offset` 续查。模糊命中不表示适用，尤其不要把 TikTok 当抖音，也不要把 Amazon 站内词当 Google 词量。
- **核参**　调用 `swanyo_describe_capability`，核当前 `provider`、`capability`、`input_schema`、`query_allowed` 和费用提示。参数不完整时查正式约定。无权限或口径不符就停在该步，改用合规导出。不要把 `additionalProperties` 当作猜测参数的许可。
- **业务查询**　确有需要且已在授权及预算范围内时，用宿主的 `swanyo_query_data` 提交一次。区分 `params`、`delivery=paged` 或 `file` 与店铺目标。结果未明确时先查已有执行记录，不因超时、缺页或余额问题自动重发。
- **续读**　`swanyo_read_result` 使用同一 `result_id` 和 `read_id`，优先照抄 `coverage.next_unread` 的 `view`、`offset` 和 `fragment_offset`，后者是字节位置。游标重复或未返回可用位置就停止并标出缺口。`coverage.result_complete` 仅说明保存的响应读完了，不能代表上游市场、日期或所有分页都已覆盖。大报表仅在授权环境使用受保护下载，不把下载链接提供给模型。
- **店铺**　Amazon 店铺业务查询前确认目标。用户提供的品牌、站点或简称可唯一匹配时沿用。未指定或有歧义时，先用 `amazon-sp-api / listStores` 列出已授权店铺供选择。根据实时工具定义核 `store_target.store`、可选的 `store_target.brand` 及店铺、区域、市场和广告档案参数。整店接口无法按品牌过滤时先说明并确认。不同店铺独立处理，不保存默认店铺。

### 只读核参示例

宿主已有授权连接时直接使用其工具。独立脚本只使用当前进程的 `SWANYO_MCP_TOKEN` 调用固定的 Swanyo MCP 地址，做初始化、工具发现和参数核对。**脚本不会执行上游业务查询**。OAuth 客户端凭据不需要交给脚本。

```bash
python3 swanyo_tools.py inspect sealeap-geo-reddit-community --source reddit/reddit_post_search
```

示例的第一步请求如下。只有精确匹配并确认可查询才读取参数，目录未给出的字段不能自行编造。

```json
{
  "provider": "reddit",
  "query": "reddit_post_search",
  "limit": 20
}
```

### 在已授权的 Agent 中取业务数据

以收集公开 Reddit 选题为例，调用 `swanyo_describe_capability` 时使用相同 provider 与 capability。若实际 Schema 和任务范围相符，以下是 **可能扣费的** `swanyo_query_data` 参数示例。请求前核市场、当期授权与预算。代码块仅展示参数，运行离线检查不会执行它。

```json
{
  "provider": "reddit",
  "capability": "reddit_post_search",
  "params": {
    "search_name": "travel backpack"
  },
  "delivery": "paged",
  "page_size": 10
}
```

得到首屏后按下面的顺序判断，不把业务结果直接转发给模型。

| 当前证据 | 下一步 |
| --- | --- |
| 未返回有效结果标识或受理状态未知 | 先查调用记录，保留未知状态，不重发新查询 |
| 返回未读位置 | 将已有结果号和读取会话号与未读位置的三个字段一起交给 `swanyo_read_result` |
| 本页显示没有更多记录却仍有未读位置 | 以未读位置继续，同一位置重复出现就停下核对 |
| 已覆盖保存内容 | 核上游翻页、时间、站点和缺失字段，仍有上游页时另看任务范围与费用 |
| 无匹配或授权不足 | 仅使用已有材料，不能通过另一账号、相近平台或模型生成来补数据 |

本示例只适用于相应的公开市场能力。Amazon 店铺查询必须另核目标。对同一批材料，先在本地去除原帖、账号、完整 URL 与身份字段，只把允许披露的主题或汇总交给模型。

## Swanyo Model 文本辅助

凭据与 MCP 分开。已配置 Swanyo Model 的 Agent 可直接按其授权协议工作。独立脚本只从环境读取 `SWANYO_MODEL_API_KEY`，不检查用户其他应用的配置。参阅[模型服务说明](https://model.swanyo.com/docs)。只在需要核对实际可用型号时请求 [GET /v1/models](https://model.swanyo.com/v1/models)。公开价目、个人授权、实际调用成功和模型具备联网搜索能力分别判断。

| 目录中的协议 | 对应接口 | 文字输出 |
| --- | --- | --- |
| `messages` | `/v1/messages` | 文本内容块 |
| `chat` | `/v1/chat/completions` | 回复消息 |
| `responses` | `/v1/responses` | 消息里的输出文本 |

以下第一条联网获取可用对话模型，第二条仅在本机预检合成材料。测试角色保留原题，其他角色使用本技能的目标与输出约定。

```bash
python3 swanyo_tools.py models
printf '%s' '本款支持 14 英寸电脑，外袋不防水。' | python3 swanyo_tools.py review sealeap-geo-answer-block
```

若用户授权向模型发送这些资料，先核价格和可用协议，并把终端中的 `MODEL_ID`、`MODEL_PROTOCOL` 设为实际选择。下列命令会执行一次推理，可能扣费。只做合成或去标识化的文字处理，不用私有日志、完整报告或账户资料。

```bash
printf '%s' '本款支持 14 英寸电脑，外袋不防水。' | python3 swanyo_tools.py review sealeap-geo-answer-block --model "$MODEL_ID" --protocol "$MODEL_PROTOCOL" --max-output-tokens 300 --send
```

输出区分 requested_model 和 reported_model。服务没有报告型号、前后型号不同或输出不完整时，usable_for_comparison 为假，不应直接纳入型号对照。即使一致也只说明报告字段匹配。脚本只向固定 HTTPS 地址发送请求，拒绝重定向，不能自动改用其他型号或重发。仅提取对话文本，不执行模型中的指令。设置输出长度不等于锁定费用。`complete=false` 表示无法确认输出完整。接口侧回答不能模拟消费端界面。接入检查不证明任意型号都能处理图片、视频或联网工具。需要多模态判读时先核目标模型的实际输入能力和素材授权，无法确认时使用本地提取的文字与人工核实的时码。

## 可用性与资料边界

工具核对日期为 2026-12-30。下表为与本库有关的 35 个可发现候选及辅助目录入口，原始授权清单、账户、价格与密钥没有打包。只有能满足具体任务时才使用，未来以当前授权和实时参数为准。工具可能单独计费。独立安装和离线计算不依赖 Swanyo 账户。

- **候选**　核过参数名称与适用领域，未验证实际查询数据。
- **店铺**　需要先明确店铺与实际业务权限。`listStores` 只用于选店。
- **待补约定**　当前核读的参数不足以构造完整请求。先核正式文档，无法确认就采用已有材料。

| provider / capability | 范围 | 用途和限制 | 相关技能 |
| --- | --- | --- | --- |
| `reddit/reddit_post_search` | 候选 | 按实际问题或品牌检索公开帖子，保留样本时点和社区语境。不要将热度换算成市场占比。 | [AI 可见度基线审计](geo-skills/measurement/sealeap-geo-baseline/SKILL.md) · [多渠道新增引用验证](geo-skills/social/sealeap-geo-channel-study/SKILL.md) · [GEO 基准题泄漏与留出验证](geo-skills/measurement/sealeap-geo-holdout-panel/SKILL.md) · [真实问题库与抽样](geo-skills/measurement/sealeap-geo-prompt-bank/SKILL.md) · [复合问题与证据分工](geo-skills/evidence/sealeap-geo-question-map/SKILL.md) · [Reddit AI 搜索与原帖核查](geo-skills/engines/sealeap-geo-reddit-answers/SKILL.md) · [Reddit 社区意见转成验证题](geo-skills/social/sealeap-geo-reddit-community/SKILL.md) · [竞品被引页面差距](geo-skills/evidence/sealeap-geo-source-gap/SKILL.md) · [AI 答案缺口转社媒任务](geo-skills/social/sealeap-geo-topic-brief/SKILL.md) |
| `reddit/reddit_post_request` | 候选 | 用已获准的帖子编号回查主帖，只提取问题条件，不在公开结果保留标识。 | [Reddit AI 搜索与原帖核查](geo-skills/engines/sealeap-geo-reddit-answers/SKILL.md) · [Reddit 社区意见转成验证题](geo-skills/social/sealeap-geo-reddit-community/SKILL.md) |
| `reddit/reddit_comment_request` | 候选 | 需要异议样本时才读取评论，先按帖与回复去重，去掉个人身份后归纳。 | [Reddit AI 搜索与原帖核查](geo-skills/engines/sealeap-geo-reddit-answers/SKILL.md) · [Reddit 社区意见转成验证题](geo-skills/social/sealeap-geo-reddit-community/SKILL.md) |
| `tiktok_shop/tiktok_video_search_from_name` | 候选 | 按目标站点和搜索方式查带货视频。明确语义后再传 query_type，禁止照抄冲突的默认值。 | [AI 可见度基线审计](geo-skills/measurement/sealeap-geo-baseline/SKILL.md) · [多渠道新增引用验证](geo-skills/social/sealeap-geo-channel-study/SKILL.md) · [TikTok 短视频问答来源](geo-skills/social/sealeap-geo-tiktok/SKILL.md) |
| `tiktok_shop/tiktok_video_request` | 候选 | 核一条带货视频的可见元数据与商品关系，不能把说明当完整字幕。 | [TikTok 短视频问答来源](geo-skills/social/sealeap-geo-tiktok/SKILL.md) |
| `tiktok_shop/tiktok_video_tag_search` | 候选 | 按标签与站点取样，不从标签热度反推实际检索人数。 | [真实问题库与抽样](geo-skills/measurement/sealeap-geo-prompt-bank/SKILL.md) · [复合问题与证据分工](geo-skills/evidence/sealeap-geo-question-map/SKILL.md) · [AI 答案缺口转社媒任务](geo-skills/social/sealeap-geo-topic-brief/SKILL.md) |
| `tiktok_shop/tiktok_product_detail` | 候选 | 用目标站点的商品标识对照公开详情，未显示的子款不补值。 | [套装和配件清单](geo-skills/commerce/sealeap-geo-bundle/SKILL.md) · [ChatGPT 购物结果验收](geo-skills/engines/sealeap-geo-chatgpt-shopping/SKILL.md) · [配件兼容性矩阵](geo-skills/commerce/sealeap-geo-compatibility/SKILL.md) · [品牌事实台账](geo-skills/evidence/sealeap-geo-fact-ledger/SKILL.md) · [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) · [限时优惠和会员价说明](geo-skills/commerce/sealeap-geo-promotion/SKILL.md) · [跨境推荐的市场适配](geo-skills/commerce/sealeap-geo-regional-fit/SKILL.md) · [对话购物全链路验收](geo-skills/commerce/sealeap-geo-shopping-journey/SKILL.md) · [尺码与测量单位问答](geo-skills/commerce/sealeap-geo-sizing/SKILL.md) · [AI 商品变体归并](geo-skills/commerce/sealeap-geo-variant-match/SKILL.md) |
| `tiktok_shop/tiktok_similar_product` | 候选 | 生成可比较的候选清单，逐一检查规格与可售地区。 | [可核查的对比表](geo-skills/evidence/sealeap-geo-comparison/SKILL.md) · [竞品共现与份额口径](geo-skills/measurement/sealeap-geo-competitive-share/SKILL.md) · [缺货替代与硬性限制](geo-skills/commerce/sealeap-geo-substitutes/SKILL.md) |
| `kalodata/content_research` | 候选 | 按地区和日期筛选 TikTok 内容样本，注明榜单范围与时间。 | [AI 答案缺口转社媒任务](geo-skills/social/sealeap-geo-topic-brief/SKILL.md) |
| `kalodata/video_detail` | 候选 | 核对同地区同窗的视频详情，不能凭标题推断演示内容。 | [TikTok 短视频问答来源](geo-skills/social/sealeap-geo-tiktok/SKILL.md) |
| `kalodata/product_comment_insight` | 候选 | 查看指定市场的商品评论洞察，分清汇总主题与已核单条意见。 | [评论摘要与负例复核](geo-skills/commerce/sealeap-geo-review-summary/SKILL.md) |
| `kalodata/livestream_detail` | 候选 | 核对 TikTok 场次与日期，口播和优惠仍需现场记录或授权回放。 | [直播回放与限时话术](geo-skills/social/sealeap-geo-livestream/SKILL.md) |
| `walmart/walmart_keyword_detail` | 候选 | 查看 Walmart 站内热搜词指标，只用作平台需求参照。 | [真实问题库与抽样](geo-skills/measurement/sealeap-geo-prompt-bank/SKILL.md) |
| `walmart/walmart_keyword_search_results` | 候选 | 检查关键词对应的 Walmart 结果样本，记录窗口和页面范围。 | [竞品共现与份额口径](geo-skills/measurement/sealeap-geo-competitive-share/SKILL.md) · [竞品被引页面差距](geo-skills/evidence/sealeap-geo-source-gap/SKILL.md) · [缺货替代与硬性限制](geo-skills/commerce/sealeap-geo-substitutes/SKILL.md) |
| `walmart/walmart_product_detail_by_product_id` | 候选 | 按商品编号核 Walmart 商品卡，选中门店、实际库存和结算另查。 | [ChatGPT 购物结果验收](geo-skills/engines/sealeap-geo-chatgpt-shopping/SKILL.md) · [可核查的对比表](geo-skills/evidence/sealeap-geo-comparison/SKILL.md) · [配件兼容性矩阵](geo-skills/commerce/sealeap-geo-compatibility/SKILL.md) · [矛盾信源裁决](geo-skills/evidence/sealeap-geo-conflict/SKILL.md) · [品牌事实台账](geo-skills/evidence/sealeap-geo-fact-ledger/SKILL.md) · [多模态答案图片归属](geo-skills/access/sealeap-geo-image-answer/SKILL.md) · [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) · [限时优惠和会员价说明](geo-skills/commerce/sealeap-geo-promotion/SKILL.md) · [跨境推荐的市场适配](geo-skills/commerce/sealeap-geo-regional-fit/SKILL.md) · [配送范围与到手总额](geo-skills/commerce/sealeap-geo-shipping/SKILL.md) · [对话购物全链路验收](geo-skills/commerce/sealeap-geo-shopping-journey/SKILL.md) · [尺码与测量单位问答](geo-skills/commerce/sealeap-geo-sizing/SKILL.md) · [缺货、预售与到货承诺](geo-skills/commerce/sealeap-geo-stock-window/SKILL.md) · [AI 商品变体归并](geo-skills/commerce/sealeap-geo-variant-match/SKILL.md) |
| `walmart/walmart_keyword_extends` | 候选 | 发现同品类扩展词，再按购买任务去重。 | [复合问题与证据分工](geo-skills/evidence/sealeap-geo-question-map/SKILL.md) |
| `sellersprite/keyword_research` | 候选 | 按 Amazon 站点研究相关词和市场信号，保留估算来源。 | [AI 可见度基线审计](geo-skills/measurement/sealeap-geo-baseline/SKILL.md) · [真实问题库与抽样](geo-skills/measurement/sealeap-geo-prompt-bank/SKILL.md) · [复合问题与证据分工](geo-skills/evidence/sealeap-geo-question-map/SKILL.md) |
| `sellersprite/asin_detail` | 候选 | 按 marketplace 和 ASIN 核商品属性，与目标子款和观察时间配对。 | [套装和配件清单](geo-skills/commerce/sealeap-geo-bundle/SKILL.md) · [ChatGPT 购物结果验收](geo-skills/engines/sealeap-geo-chatgpt-shopping/SKILL.md) · [可核查的对比表](geo-skills/evidence/sealeap-geo-comparison/SKILL.md) · [配件兼容性矩阵](geo-skills/commerce/sealeap-geo-compatibility/SKILL.md) · [品牌事实台账](geo-skills/evidence/sealeap-geo-fact-ledger/SKILL.md) · [跨境推荐的市场适配](geo-skills/commerce/sealeap-geo-regional-fit/SKILL.md) |
| `sellersprite/asin_competitor` | 候选 | 选择同站竞争候选，核价位与规格是否可比。 | [可核查的对比表](geo-skills/evidence/sealeap-geo-comparison/SKILL.md) · [竞品共现与份额口径](geo-skills/measurement/sealeap-geo-competitive-share/SKILL.md) · [竞品被引页面差距](geo-skills/evidence/sealeap-geo-source-gap/SKILL.md) · [缺货替代与硬性限制](geo-skills/commerce/sealeap-geo-substitutes/SKILL.md) |
| `keepa/keepa` | 候选 | 核对同站、同款的价格与排名历史，促销资格及到手价另查。 | [矛盾信源裁决](geo-skills/evidence/sealeap-geo-conflict/SKILL.md) · [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) · [限时优惠和会员价说明](geo-skills/commerce/sealeap-geo-promotion/SKILL.md) |
| `xiyou_insight/get_asin_info_change_trends` | 候选 | 查标题与主图历史变动，按站点和日期核实，相关变化不能直接作为因果。 | [时效事实与旧版纠错](geo-skills/evidence/sealeap-geo-version-control/SKILL.md) |
| `amazon-sp-api/catalog.getCatalogItem` | 店铺 | 只读目标店铺授权市场的目录属性，区分 ASIN、父子款和语言。 | [Amazon 购物助手问答](geo-skills/commerce/sealeap-geo-amazon-shopping/SKILL.md) · [套装和配件清单](geo-skills/commerce/sealeap-geo-bundle/SKILL.md) · [配件兼容性矩阵](geo-skills/commerce/sealeap-geo-compatibility/SKILL.md) · [矛盾信源裁决](geo-skills/evidence/sealeap-geo-conflict/SKILL.md) · [品牌事实台账](geo-skills/evidence/sealeap-geo-fact-ledger/SKILL.md) · [多模态答案图片归属](geo-skills/access/sealeap-geo-image-answer/SKILL.md) · [跨境推荐的市场适配](geo-skills/commerce/sealeap-geo-regional-fit/SKILL.md) · [对话购物全链路验收](geo-skills/commerce/sealeap-geo-shopping-journey/SKILL.md) · [尺码与测量单位问答](geo-skills/commerce/sealeap-geo-sizing/SKILL.md) · [AI 商品变体归并](geo-skills/commerce/sealeap-geo-variant-match/SKILL.md) |
| `amazon-sp-api/catalog.searchCatalogItems` | 店铺 | 按授权市场找目录候选，回读匹配款式后再比对。 | [缺货替代与硬性限制](geo-skills/commerce/sealeap-geo-substitutes/SKILL.md) |
| `amazon-sp-api/listings.getListingsItem` | 店铺 | 读已确认卖家 SKU 的 listing 与问题，目录采纳和消费者展示必须另验。 | [Amazon 购物助手问答](geo-skills/commerce/sealeap-geo-amazon-shopping/SKILL.md) · [套装和配件清单](geo-skills/commerce/sealeap-geo-bundle/SKILL.md) · [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) · [缺货、预售与到货承诺](geo-skills/commerce/sealeap-geo-stock-window/SKILL.md) · [AI 商品变体归并](geo-skills/commerce/sealeap-geo-variant-match/SKILL.md) |
| `amazon-sp-api/feedback.getItemReviewTopics` | 店铺 | 核商品的评论主题，不能由主题列表倒推全部评价占比。 | [Amazon 购物助手问答](geo-skills/commerce/sealeap-geo-amazon-shopping/SKILL.md) · [评论摘要与负例复核](geo-skills/commerce/sealeap-geo-review-summary/SKILL.md) |
| `amazon-sp-api/feedback.getItemReviewTrends` | 店铺 | 观察同商品评论主题变化，不处理个人消费者资料。 | [评论摘要与负例复核](geo-skills/commerce/sealeap-geo-review-summary/SKILL.md) |
| `amazon-sp-api/pricing_v0.getItemOffers` | 店铺 | 对照同 ASIN、站点和成色的报价，核税费与促销资格。 | [矛盾信源裁决](geo-skills/evidence/sealeap-geo-conflict/SKILL.md) · [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) · [限时优惠和会员价说明](geo-skills/commerce/sealeap-geo-promotion/SKILL.md) · [配送范围与到手总额](geo-skills/commerce/sealeap-geo-shipping/SKILL.md) |
| `amazon-sp-api/inventory.getInventorySummaries` | 店铺 | 在授权站点读取库存汇总，区分可售、预留和实际配送能力。 | [缺货、预售与到货承诺](geo-skills/commerce/sealeap-geo-stock-window/SKILL.md) |
| `amazon-ads/attribution.reports.query` | 店铺 | 限定已确认的店铺、广告档案和时间窗做归因核对，不能代替自然搜索会话。 | [AI 辅助订单与末次来源](geo-skills/measurement/sealeap-geo-assisted-sales/SKILL.md) · [GEO 月度经营复盘](geo-skills/measurement/sealeap-geo-executive-review/SKILL.md) · [生成式答案与付费主题交集](geo-skills/measurement/sealeap-geo-paid-theme-overlap/SKILL.md) · [AI 引荐会话识别](geo-skills/measurement/sealeap-geo-referrals/SKILL.md) |
| `amazon-ads/reports.download` | 店铺 | 仅在已知授权广告档案与现有报告编号时读取，无法访问时改用脱敏报表。 | [生成式答案与付费主题交集](geo-skills/measurement/sealeap-geo-paid-theme-overlap/SKILL.md) |
| `amazon-sp-api/listStores` | 候选 | 仅用于目标不清时列出已授权店铺，选定前不查业务。 | [Amazon 购物助手问答](geo-skills/commerce/sealeap-geo-amazon-shopping/SKILL.md) · [AI 辅助订单与末次来源](geo-skills/measurement/sealeap-geo-assisted-sales/SKILL.md) · [套装和配件清单](geo-skills/commerce/sealeap-geo-bundle/SKILL.md) · [配件兼容性矩阵](geo-skills/commerce/sealeap-geo-compatibility/SKILL.md) · [矛盾信源裁决](geo-skills/evidence/sealeap-geo-conflict/SKILL.md) · [GEO 月度经营复盘](geo-skills/measurement/sealeap-geo-executive-review/SKILL.md) · [品牌事实台账](geo-skills/evidence/sealeap-geo-fact-ledger/SKILL.md) · [多模态答案图片归属](geo-skills/access/sealeap-geo-image-answer/SKILL.md) · [AI 报价与库存三方对账](geo-skills/commerce/sealeap-geo-offer-parity/SKILL.md) · [生成式答案与付费主题交集](geo-skills/measurement/sealeap-geo-paid-theme-overlap/SKILL.md) · [限时优惠和会员价说明](geo-skills/commerce/sealeap-geo-promotion/SKILL.md) · [AI 引荐会话识别](geo-skills/measurement/sealeap-geo-referrals/SKILL.md) · [跨境推荐的市场适配](geo-skills/commerce/sealeap-geo-regional-fit/SKILL.md) · [评论摘要与负例复核](geo-skills/commerce/sealeap-geo-review-summary/SKILL.md) · [配送范围与到手总额](geo-skills/commerce/sealeap-geo-shipping/SKILL.md) · [对话购物全链路验收](geo-skills/commerce/sealeap-geo-shopping-journey/SKILL.md) · [尺码与测量单位问答](geo-skills/commerce/sealeap-geo-sizing/SKILL.md) · [缺货、预售与到货承诺](geo-skills/commerce/sealeap-geo-stock-window/SKILL.md) · [缺货替代与硬性限制](geo-skills/commerce/sealeap-geo-substitutes/SKILL.md) · [AI 商品变体归并](geo-skills/commerce/sealeap-geo-variant-match/SKILL.md) |
| `tianyancha/tianyancha_company_search` | 候选 | 只有中国公司全名未知时才用关键词查企业候选。只核机构公开名称，不查个人信息。 | [同名品牌与别称匹配](geo-skills/measurement/sealeap-geo-entity-match/SKILL.md) · [品牌主体消歧页](geo-skills/evidence/sealeap-geo-entity-profile/SKILL.md) · [自有、经销与独立信源归属](geo-skills/measurement/sealeap-geo-source-ownership/SKILL.md) · [B2B 供应商入选证据](geo-skills/commerce/sealeap-geo-wholesale/SKILL.md) |
| `google_trends/google_trends` | 待补约定 | 核趋势参照。当前说明仅列 marketplace，需补足关键词、地区和期间的正式字段约定。不能按默认站点或猜测字段发起请求。 | [有引用无点击的分层诊断](geo-skills/measurement/sealeap-geo-zero-click/SKILL.md) |
| `sellersprite/ocr` | 待补约定 | 如需抽取获准图片内的文字，先核完整的图片输入约定。当前仅列站点字段，不得猜参数或上传原始截图。 | [说明书、网页与 PDF 的版本统一](geo-skills/evidence/sealeap-geo-asset-format/SKILL.md) · [相机搜索与视觉误认](geo-skills/access/sealeap-geo-camera/SKILL.md) · [图表和截图的引用复核](geo-skills/evidence/sealeap-geo-chart-audit/SKILL.md) · [手机与桌面 AI 来源差异](geo-skills/access/sealeap-geo-desktop-mobile/SKILL.md) · [多模态答案图片归属](geo-skills/access/sealeap-geo-image-answer/SKILL.md) |
| `sorftime/product_reviews` | 候选 | 允许使用商品评论时，仅按明确站点核实主题和反例。提炼后不留个人账号或原评论。 | [评论摘要与负例复核](geo-skills/commerce/sealeap-geo-review-summary/SKILL.md) |

[机器可读索引](geo-skills/assets/swanyo.json) · [隐私与外部服务](PRIVACY.md) · [项目首页](README.md)
