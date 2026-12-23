# DataXAPI Python 示例 / Runnable examples

选一个目录，先预览费用，再加 `--yes` 执行。前两个示例使用 [DataXAPI Python SDK](https://pypi.org/project/dataxapi/)，应用评价那个只用标准库，都从环境变量读取 `DATAXAPI_API_KEY`。每个目录有自己的命令、结果和续取说明。

| 任务 / Task | 输入 / Input | 输出 / Output | 本例总上限 / Run cap |
|---|---|---|---|
| [比较 Amazon 和 eBay 标价 / Compare listings](marketplace-prices/) | 品牌和型号 / Product query and model | `listings.csv` | $0.0006 |
| [查 ChatGPT 引用 / Check ChatGPT citations](ai-answers/) | 一个问题 / One prompt | `answer.json`, `sources.csv` | $0.00216 |
| [导出应用评价 / Export app reviews](app-reviews/) | App Store 或 Google Play 链接 / An app link | `reviews.csv` | $0.015（5 页 / 5 pages） |

Open an example and run it from its own directory. Preview the total before adding `--yes`. Each guide includes the inputs, actual results, filtering rules and how to reuse saved data. [Create a key](https://dataxapi.com/console/keys/?ref=gh-dataxapi) · [Check prices](https://dataxapi.com/prices.json?ref=gh-dataxapi)
