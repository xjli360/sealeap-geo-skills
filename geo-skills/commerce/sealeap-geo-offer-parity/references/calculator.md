# AI 报价与库存三方对账 · 离线工具

在本技能目录运行。使用 Python 3.10 或以上版本的标准库，不联网，不改输入文件。

```bash
python3 scripts/analyze.py assets/example.json
```

每个 comparisons 对象用唯一 id 标记同一次对账。feed、page、card 分别代表商品源、页面、AI 卡片，整项无法观察时用 null。sku、variant、market、seller、currency、basis、window 均为可比较条件。variant 必须指向已核的唯一选项组合，如 blue-42，不分款的商品可填 single。若只能辨识到父款，请填 null。basis 编码税费、人群、数量、运费和实际促销条件，window 是人工核实的同一有效时间窗。条件不明填 null，不能用同一个“未知”字符串强行通过。

price_minor 用相应币种的非负最小单位整数，例如 49.90 EUR 填 4990。currency 填大写三字母代码，脚本不查询币种表或汇率。stock 使用 in_stock、out_of_stock、preorder、backorder，价格或库存不可读用 null。

脚本逐对比较，差额取后者减前者。示例 a 的源与网页一致，卡片低 1000 欧分。b 的会员口径和公开口径不可比，卡片缺失。即使结果一致也只适用于所列时点。


原始报告和计算结果只在获授权的本地环境处理。除明确说明的汇总字段外，输出可能包含输入提供的业务标识或地址，不要将实际结果直接提交到公开仓库。使用自己的数据时，将[合成样例](../assets/example.json)复制到工作目录，保留字段名与类型。将命令末尾替换为该副本的路径。输入为 UTF-8 JSON，结果写标准输出，无法通过校验时退出码为 2。比率用小数表示，零分母输出 null。
