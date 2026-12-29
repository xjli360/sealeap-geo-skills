# 真实问题库与抽样 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **题号／原意／约束／阶段／来源层／版本**，没有对应证据的项目保留未知。

## G01 · 生成式搜索基准

[GEO-optim/GEO @ c9e985f2bc](https://github.com/GEO-optim/GEO/tree/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888) · Apache-2.0

- 核对了研究问题、可见性度量和不同方法的实验位置。见[README.md](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/README.md)。
- 固定问题与对照，在采样前分开探索题和验收题，记录改动假设。
- 没有下载基准数据、复刻提示或沿用论文的效果幅度。
- 上游许可与声明见 [LICENSE](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/LICENSE)。

## G14 · SE Ranking 任务设计

[seranking/seo-skills @ a681ed5511](https://github.com/seranking/seo-skills/tree/a681ed55113e92449fc9328337c8e1ce13509cfa) · MIT

- 核对了基线漂移、外部来源交集、问题簇份额与内容复测。见[skills/seo-drift/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-drift/SKILL.md) · [skills/seo-backlink-gap/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-backlink-gap/SKILL.md) · [skills/seo-ai-search-share-of-voice/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/seo-ai-search-share-of-voice/SKILL.md) · [skills/ai-search-gaps-to-social-campaign/SKILL.md](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/skills/ai-search-gaps-to-social-campaign/SKILL.md)。
- 固定范围后对照变化，区分缺失和新增，保留不适合发布或联络的情形。
- 不需要上游账号，不复制扩展、示例报告或自动发布流程。
- 上游许可与声明见 [LICENSE](https://github.com/seranking/seo-skills/blob/a681ed55113e92449fc9328337c8e1ce13509cfa/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
