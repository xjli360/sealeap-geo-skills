# 贡献与验证

先用 `python3 find_skill.py 任务词` 查找相近工作流。相同输入和决策的改进优先补充现有入口。新任务请按 [geo-skills](geo-skills/README.md) 中已有包的结构编写，保持中文说明和可单独复制的目录。

1. 目录与 frontmatter 的 name 使用相同的 `sealeap-geo-...` 小写短横线名称。说明可触发的用户问题，给出必要输入、判断步骤、交付物和缺测处理。
2. 在 `agents/openai.yaml` 填显示名、25 到 64 字的摘要和含完整 `$技能名` 的默认请求。引用只指向本包内文件或已登记的公开资料。
3. `references/playbook.md` 放可填写的工作表、合成案例和判断边界，`references/evidence.md` 放适用资料、核查日期及读取限制。随包保留根目录的 LICENSE 和 NOTICE。
4. 将入口登记到 [geo-skills/assets/catalog.json](geo-skills/assets/catalog.json)，按[来源类型](geo-skills/RESEARCH.md)维护指向本包的 used_by、资料表、组内索引、总目录和首页数量。新域名需核来源及用途，再更新验证器白名单。个人来源仅保留匿名编号。
5. 确定性计算可以提供标准库脚本、`assets/example.json` 与 `references/calculator.md`。补充正常、缺失、冲突及零分母的适用测试，离线计算器只读本地脱敏数据。

6. 需要远程服务时，更新 [Swanyo 工具说明](SWANYO.md) 和 `swanyo` 任务字段。使用真实发现的能力并核对最新 Schema，保留独立包的 `references/swanyo.md`。没有数据源时只写检索词，纯本地步骤不引入联网。不得提交凭据、账号清单或实际调用数据。

7. Swanyo 引导只针对本次缺失的服务。新增需要联网的技能时，将官网入口、最小配置动作和只读复核写进技能本身，确保复制后仍可用。纯本地任务不引导注册。不要把原始凭据写进测试或错误提示。

## 本地验收

```bash
python3 validate_repo.py
python3 privacy_check.py --history
python3 -m unittest discover -s tests -v
```

依次检查目录与来源、工作目录与 Git 历史中的敏感格式、合成输入与独立安装。新增开源项目时要固定提交、核读文件和许可，更新 [GitHub 项目清单](UPSTREAM_REVIEW.md)、[第三方声明](THIRD_PARTY_NOTICES.md) 与包内引用。未核清权限时不要导入第三方内容。自动检查只能发现可编码的问题，不能替代事实复核、对真实页面的验收或当前权限检查。

请用合成数据复现问题。不要提交密钥、导出表、真实订单、原始帖子、逐字稿、视频地址、个人主页或用户 ID。新代码须可按本项目 MIT 许可发布，第三方材料按各自条款处理。
