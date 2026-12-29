# 品牌提及与自有来源引用率 · 离线工具

在本技能目录运行。使用 Python 3.10 或以上版本的标准库，不联网，不改输入文件。

```bash
python3 scripts/analyze.py assets/example.json
```

每个 runs 元素代表一次计划内尝试。id 全文件唯一，question 为题号，同题多次有效尝试分别计数。只保留原方案预先约定的尝试，临时补跑请单设 wave。按 engine、market、device、wave 和 bank 分组，入口版本和会话条件不同请拆分 engine 或 wave。

status 取 ok、timeout、refusal 或 error。仅 ok 可以填 mention（主体确实被提及）和 owned（来源面板有经确认的自有站点链接）。用 true、false 或 null 表示是、否和不可判定，脚本不从自由文本猜测品牌归属。both 的分母限定两项都能判断。即使一项明确为否，另一项未知仍排除该行的联合观察。

示例有五次尝试、三次有效回答。提及率为 2/3，自有站引用率与共同命中率均为 1/2。这里按回答数计权，无法代替等题权重、真实查询热度或平台报告。


使用自己的数据时，将[合成样例](../assets/example.json)复制到工作目录，保留字段名与类型。将命令末尾替换为该副本的路径。输入为 UTF-8 JSON，结果写标准输出，无法通过校验时退出码为 2。比率用小数表示，零分母输出 null。
