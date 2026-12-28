# 豆包回答 API

DataXAPI 把你的问题发给豆包，取回用户看到的回答全文、引用的网页和它搜过的词。手机 App 和网页版每次都是 $0.02292，可开深度思考、可附整屏截图，网页版可选 31 个省级地区；未登录的网页版每次 $0.0075，适合大批量看趋势。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get.md) | 问题 · `POST /v1/doubao/answers/get` | AI 回答与来源 | $0.0075/次 |
| [豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get.md) | 问题 · `POST /v1/doubao/web/answers/get` | AI 回答与来源 | $0.02292/次 |
| [豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get.md) | 问题 · `POST /v1/doubao/app/answers/get` | AI 回答与来源 | $0.02292/次 |

也叫：Doubao

## 豆包的 3 个接口，各取什么

- [豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get.md)：取没登录时网页版豆包给出的回答和引用网页，价格是登录版的三分之一左右，适合大批量看趋势。
- [豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get.md)：把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。
- [豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get.md)：把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get.md) | 问题 · `POST /v1/doubao/answers/get` | AI 回答与来源 | $0.0075/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get.md) | 问题 · `POST /v1/doubao/web/answers/get` | AI 回答与来源 | $0.02292/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get.md) | 问题 · `POST /v1/doubao/app/answers/get` | AI 回答与来源 | $0.02292/次 |

## DataXAPI 实测：豆包 App 和网页版，引用的网站平均只有 23% 重合

同样的问题分别问豆包 App 和网页版，两边都带引用的 8 题里，引用的网站平均只有 23% 相同，2 题一个都不重合；App 的回答更长，中位 1,542 字，网页版 1,418 字。题数不多，但方向很明确：客户在手机上用豆包的，要取 App 的回答。

豆包写答案前会拆成几个词去搜，34 条网页版回答里中位搜 5 个。`search_queries` 把这些词原样给你，可以拿来补内容里缺的问法。

| 同样的问题 | 引用网站平均重合 | 回答字数中位（App / 网页） |
| --- | --- | --- |
| 豆包 App 对网页版，8 题 | 23% | 1,542 / 1,418 |
| 元宝 App 对网页版，10 题 | 24% | 1,810 / 2,086 |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和火山方舟的豆包大模型接口有什么不同

火山方舟提供豆包大模型的接口，也有联网内容插件，回答来自你选的模型和你写的提示词，用来做自己的应用。它返回的不是豆包 App 里用户看到的那条回答。监测品牌、查引用来源，要取的是 App 和网页版。

| 你要什么 | 官方模型接口 | 用 DataXAPI |
| --- | --- | --- |
| 豆包 App 里的回答 | 返回模型接口的回答 | `doubao.app.answers.get`，每次 $0.02292 |
| 某个省的用户看到什么 | 没有 | `doubao.web.answers.get`，可选 31 个省级地区，每次 $0.02292 |
| 给客户看的截图 | 没有 | App 或网页版加 `screenshot=true`，每张另加 $0.02292，[怎么设](https://dataxapi.com/zh/answers/ai-answer-screenshot-api/) |
| 大批量看趋势 | 按模型用量计费 | `doubao.answers.get`，每次 $0.0075 |

读取于 2026-12-22，来自平台自己的文档：火山方舟文档：联网内容插件

## 调用前要知道的

- **给不了的字段**：3 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么批量采集豆包的回答和引用来源？

把问题逐条传给 `doubao.app.answers.get`（App）或 `doubao.web.answers.get`（网页版），按任务号取回：`text` 是回答，`sources` 是引用的网址，`search_queries` 是它搜的词。100 道题 App 和网页版各问一遍，合计 $4.584。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到豆包的哪些数据？

3 个接口：回答、web、app。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用豆包 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/doubao/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 豆包 API 怎么收费？

按次收费，没有订阅。一次 $0.0075 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么每周测一次：豆包、元宝、ChatGPT 有没有提到我的品牌](https://dataxapi.com/zh/guides/check-brand-in-ai-answers-weekly.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](https://dataxapi.com/zh/answers/which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](https://dataxapi.com/zh/answers/how-much-ai-answers-change.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](https://dataxapi.com/zh/answers/check-if-ai-recommends-your-brand.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](https://dataxapi.com/zh/answers/track-your-brand-in-chinese-ai-assistants.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](https://dataxapi.com/zh/answers/ai-answer-screenshot-api.md)
- [从广东和四川问豆包，推荐的店一样吗？10 题实测](https://dataxapi.com/zh/answers/does-doubao-answer-differ-by-province.md)
- [批量拿 ChatGPT 网页版回答和引用，每千条多少钱](https://dataxapi.com/zh/compare/chatgpt-answers-and-citations-apis.md)
- [GEO 监测花多少钱：订阅工具和按次接口，按每千条回答算](https://dataxapi.com/zh/compare/ai-visibility-tools-vs-api.md)
- [采集 AI 回答的接口怎么选：7 家的覆盖、地区和截图](https://dataxapi.com/zh/compare/ai-answer-data-apis.md)

## 开源工具（GitHub）

- [查品牌有没有被 AI 推荐](https://github.com/data-x-api/ai-answers-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/doubao/)
