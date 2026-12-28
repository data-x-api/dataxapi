# 百度搜索和 AI 回答 API

DataXAPI 取百度搜索页上的 AI 回答和它引用的网页，每次 $0.0075；也按关键词取百度搜索结果，带名次、标题、链接和摘要，每次 $0.0050。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度搜索结果](https://dataxapi.com/zh/apis/baidu/results/search.md) | 关键词 · `GET/POST /v1/baidu/results/search` | 带名次的搜索结果列表 | $0.0050/次 |
| [百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get.md) | 要查的关键词 · `GET /v1/baidu/keywords/index/get` | 一天的搜索指数 | $0.0650/次 |
| [百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get.md) | 问题 · `POST /v1/baidu/answers/get` | AI 回答与来源 | $0.0075/次 |

也叫：Baidu

## 百度的 3 个接口，各取什么

- [百度搜索结果](https://dataxapi.com/zh/apis/baidu/results/search.md)：按关键词取百度网页搜索第一页的结果：名次、标题、链接和摘要，一般 4 到 8 秒返回。
- [百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get.md)：查一个词在某一天的百度搜索指数：全国、某个省或某个市，电脑、手机或合计。一次给一个词、一天的一个数，不是一条曲线；要看走势，换日期多查几次。
- [百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get.md)：把问题交给百度 AI 搜索，取回回答全文和引用的网页，看百度用户搜这个问题时先读到什么。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get.md) | 问题 · `POST /v1/baidu/answers/get` | AI 回答与来源 | $0.0075/次 |

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get.md) | 要查的关键词 · `GET /v1/baidu/keywords/index/get` | 一天的搜索指数 | $0.0650/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度搜索结果](https://dataxapi.com/zh/apis/baidu/results/search.md) | 关键词 · `GET/POST /v1/baidu/results/search` | 带名次的搜索结果列表 | $0.0050/次 |

## DataXAPI 实测：百度 AI 搜索 79% 的回答引用了 CSDN

35 道中文买家问题查百度 AI 搜索，34 道给出了 AI 回答，每条中位引用 7 个网站。CSDN 出现在 27 条里，知乎专栏 12 条，百家号 8 条，公众号 5 条。百度会标明哪些来源用进了回答，这里只数用进去的。

它和同一家公司的文心，来源平均有 24% 相同；和 ChatGPT、豆包、Copilot 只有 2% 到 3%。做百度这一头的内容，不能拿 ChatGPT 的结果来推。

| 和百度 AI 搜索的来源平均重合 | 同样 35 道中文题 |
| --- | --- |
| 文心 | 24% |
| 千问 | 9% |
| DeepSeek App | 7% |
| 元宝 | 4% |
| ChatGPT | 3% |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和百度千帆的搜索接口有什么不同

百度千帆的“百度搜索”接口按问题搜全网，返回摘要和网址，每月免费 1,500 次，超过按量付费，适合给自己的 AI 应用接上搜索。它给的不是搜索页的样子：排第几、页面上那段 AI 回答写了什么，要从搜索页取。

| 你要什么 | 千帆的百度搜索接口 | 用 DataXAPI |
| --- | --- | --- |
| 搜索页上的 AI 回答和来源 | 没有 | `baidu.answers.get`，每次 $0.0075 |
| 一个词搜出来，哪些网页排在第几 | 返回网页摘要和网址 | `baidu.results.search`，每次 $0.0050 |

读取于 2026-12-22，来自平台自己的文档：[百度智能云：百度搜索接口](https://cloud.baidu.com/doc/qianfan/s/2mh4su4uy)

## 调用前要知道的

- **每页条数**：列表每页 10 条。每个列表只有一页，没有下一页可取。
- **给不了的字段**：3 个接口里有 1 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么查百度 AI 搜索有没有引用我的网站？

把客户会搜的词逐条传给 `baidu.answers.get`，在返回的 `sources` 里按你的域名筛，`usage` 是 `cited` 的才算用进回答。100 个词合计 $0.75。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到百度的哪些数据？

3 个接口：回答、关键词、results。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用百度 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/baidu/results/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 百度 API 怎么收费？

按次收费，没有订阅。一次 $0.0050 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [百度搜索结果有没有 API？官方接口和取排名的区别](https://dataxapi.com/zh/answers/baidu-search-results-api.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/baidu/)
