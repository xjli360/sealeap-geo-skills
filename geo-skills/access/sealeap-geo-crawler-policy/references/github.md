# AI 抓取用途与站点策略 · 开源项目参考

核查于 2026-12-29。以下链接固定到本次阅读的提交。可离线使用本技能，无需安装上游、提供凭据或执行其脚本。对照时将记录中的字段映射到本任务的 **厂商／用途／标识／主机路径／现状／期望／复验**，没有对应证据的项目保留未知。

## G16 · Google robots.txt 规则解析

[google/robotstxt @ 22b355ff85](https://github.com/google/robotstxt/tree/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9) · Apache-2.0

- 核对了输入网址规范与解析器职责范围。见[README.md](https://github.com/google/robotstxt/blob/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/README.md)。
- 把规则文件、网址表示、解析结果及真实机器人访问分层确认。
- 不嵌入解析库，不能从离线规则推断其他厂商的访问实现。
- 上游许可与声明见 [LICENSE](https://github.com/google/robotstxt/blob/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/LICENSE)。

## 独立使用

此处只提供公开项目标识、核读位置、接口字段含义或独立撰写的方法说明。平台的现行规则和本次可用数据以[实际依据](evidence.md)为准。上游代码、示例、数据与服务各自适用其许可和条款，未随本包分发。包内 [MIT 许可](../LICENSE) 仅覆盖 SeaLeap 有权许可的原创内容。
