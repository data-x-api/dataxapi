# Perplexity 回答 API

DataXAPI 取网页版 Perplexity 对一个问题的回答和它列出的每个来源，每次 $0.00384；或走官方 Sonar 接口几秒拿到回答，每次 $0.01104。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get.md) | 问题 · `POST /v1/perplexity/answers/get` | AI 回答与来源 | $0.00384/次 |
| [Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get.md) | 问题 · `POST /v1/perplexity/api/answers/get` | AI 回答与来源 | $0.01104/次 |

## Perplexity 的 2 个接口，各取什么

- [Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get.md)：把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址。可选国家、整屏截图。用登录账号采集，回答可能受账号习惯影响。
- [Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get.md)：用 Perplexity 官方 Sonar 接口联网回答一个问题，几秒内返回正文和来源，可以和网页版对照。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get.md) | 问题 · `POST /v1/perplexity/answers/get` | AI 回答与来源 | $0.00384/次 |

### 官方接口 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get.md) | 问题 · `POST /v1/perplexity/api/answers/get` | AI 回答与来源 | $0.01104/次 |

## DataXAPI 实测：Perplexity 比 ChatGPT 引用得多，两遍之间也更稳

同样的 57 道买家问题各问两遍，Perplexity 回了 108 条，每条中位引用 6 到 7 个网站，比 ChatGPT（4 个）多。同一题的两遍之间，引用网站平均 56% 重合，是我们问了两遍的三家里最高的。中文题里 55% 的回答引用了 CSDN、掘金、阿里云这类技术社区；英文题里 18% 引用了 Reddit 等论坛。

| 同一题问两遍（两遍都带来源的题） | 引用网站平均重合 | 两遍完全不同的题 |
| --- | --- | --- |
| Perplexity | 56% | 50 题里 1 题 |
| ChatGPT | 47% | 57 题里 2 题 |
| Gemini | 23% | 51 题里 15 题 |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和 Perplexity 官方接口有什么不同

Perplexity 官方提供 Sonar 等接口，按模型用量和搜索次数计费，适合把联网回答做进自己的产品。监测品牌时要看的是网站上给用户的那份回答，两者可以对照着取。

| 你要什么 | 官方模型接口 | 用 DataXAPI |
| --- | --- | --- |
| 网站上用户看到的回答 | Sonar 返回接口自己的回答 | `perplexity.answers.get`，每次 $0.00384 |
| 几秒内拿到回答 | Sonar，按量计费，要单独开户 | `perplexity.api.answers.get`，每次 $0.01104 |

读取于 2026-12-22，来自平台自己的文档：[Perplexity：接口价格](https://docs.perplexity.ai/docs/getting-started/pricing)

## 调用前要知道的

- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么知道 Perplexity 引用了我的哪些页面？

把你关心的问题各问 3 遍，在返回的 `sources` 里按自己的域名筛，出现的网址就是被引用的页面。Perplexity 上，一个网站这次被引用、下次还被引用的机会约 66%，问 3 遍就有 95% 的把握看到它。30 道题各问 3 遍，合计 $0.3456。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到 Perplexity 的哪些数据？

2 个接口：回答、api。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Perplexity API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/perplexity/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Perplexity API 怎么收费？

按次收费，没有订阅。一次 $0.00384 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](https://dataxapi.com/zh/answers/which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](https://dataxapi.com/zh/answers/how-much-ai-answers-change.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](https://dataxapi.com/zh/answers/check-if-ai-recommends-your-brand.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](https://dataxapi.com/zh/answers/ai-answer-screenshot-api.md)
- [批量拿 ChatGPT 网页版回答和引用，每千条多少钱](https://dataxapi.com/zh/compare/chatgpt-answers-and-citations-apis.md)
- [GEO 监测花多少钱：订阅工具和按次接口，按每千条回答算](https://dataxapi.com/zh/compare/ai-visibility-tools-vs-api.md)
- [采集 AI 回答的接口怎么选：7 家的覆盖、地区和截图](https://dataxapi.com/zh/compare/ai-answer-data-apis.md)

## 开源工具（GitHub）

- [查品牌有没有被 AI 推荐](https://github.com/data-x-api/ai-answers-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/perplexity/)
