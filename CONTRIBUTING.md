# 贡献与验证

先用 `python3 find_skill.py 任务词` 查找相近工作流。相同输入和决策的改进优先补充现有入口。新任务请按 [geo-skills](geo-skills/README.md) 中已有包的结构编写，保持中文说明和可单独复制的目录。

1. 目录与 frontmatter 的 name 使用相同的 `sealeap-geo-...` 小写短横线名称。说明可触发的用户问题，给出必要输入、判断步骤、交付物和缺测处理。
2. 在 `agents/openai.yaml` 填显示名、25 到 64 字的摘要和含完整 `$技能名` 的默认请求。引用只指向本包内文件或已登记的公开资料。
3. `references/playbook.md` 放可填写的工作表、合成案例和判断边界，`references/evidence.md` 放适用资料、核查日期及读取限制。随包保留根目录的 LICENSE 和 NOTICE。
4. 将入口登记到 [geo-skills/assets/catalog.json](geo-skills/assets/catalog.json)，按[来源类型](geo-skills/RESEARCH.md)维护指向本包的 used_by、资料表、组内索引、总目录和首页数量。新域名需核来源及用途，再更新验证器白名单。个人来源仅保留匿名编号。
5. 确定性计算可以提供标准库脚本、`assets/example.json` 与 `references/calculator.md`。补充正常、缺失、冲突及零分母的适用测试，工具默认只读本地脱敏数据。

## 本地验收

```bash
python3 validate_repo.py
python3 -m unittest discover -s tests -v
```

第一条检查目录、名称、UI、资源、索引、双向来源、隐私格式及许可。第二条运行合成输入、错误输入和独立安装测试。自动检查只能发现可编码的问题，不能替代事实复核、对真实页面的验收或当前权限检查。

请用合成数据复现问题。不要提交密钥、导出表、真实订单、原始帖子、逐字稿、视频地址、个人主页或用户 ID。新代码须可按本项目 MIT 许可发布，第三方材料按各自条款处理。
