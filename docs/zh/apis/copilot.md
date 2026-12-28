# Copilot 回答 API

DataXAPI 把你的问题发给网页版微软 Copilot，取回用户看到的回答全文和它引用的网页，每次 $0.00498，1,000 条 $4.98。可选 242 个国家和地区。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get.md) | 问题 · `POST /v1/copilot/answers/get` | AI 回答与来源 | $0.00498/次 |

## Copilot 的 1 个接口，各取什么

- [微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get.md)：把问题发给网页版 Copilot，取回回答全文和引用的网页。可选国家。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get.md) | 问题 · `POST /v1/copilot/answers/get` | AI 回答与来源 | $0.00498/次 |

## DataXAPI 实测：Copilot 爱引用官方文档，来源和 ChatGPT 最接近

同样的 57 道买家问题各问一遍，57 条回答里 56 条带引用，每条中位引用 3 到 4 个网站。中文题里 80% 的回答引用了平台自己的官方文档，英文题里 50%；论坛和社区很少，中文题只有 9% 引用 CSDN 这类技术社区。想被 Copilot 引用，先把自己的产品页和文档写清楚。

| 和 Copilot 的来源平均重合 | 中文题 | 英文题 |
| --- | --- | --- |
| ChatGPT | 22% | 25% |
| Google AI 概览 | 11% | 8% |
| Perplexity | 9% | 7% |
| Gemini | 7% | 11% |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和微软的 Copilot 接口有什么不同

微软有 Microsoft 365 Copilot Chat API，还在预览，只给买了 Microsoft 365 Copilot 加购许可的用户用；它回答时会结合公司内部的文件和网页，是给企业做内部应用的。普通人打开 Copilot 网站看到的那份回答，要从网页版取。

| 你要什么 | 官方模型接口 | 用 DataXAPI |
| --- | --- | --- |
| 普通用户在 Copilot 网站看到的回答 | 返回结合公司文件的回答，要许可 | `copilot.answers.get`，每次 $0.00498 |
| 必应搜索里的 AI 回答 | 没有 | `bing.copilot_search.get`，每次 $0.00156 |

读取于 2026-12-22，来自平台自己的文档：[微软：Microsoft 365 Copilot Chat API 概述](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/ai-services/chat/overview)

## 调用前要知道的

- **给不了的字段**：1 个接口里有 1 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么查 Copilot 有没有推荐我的产品？

列 30 到 100 道客户会问、不带你名字的问题，逐条问 `copilot.answers.get`，在 `text` 里找品牌名，在 `sources` 里找自己的域名。100 道题合计 $0.498。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到 Copilot 的哪些数据？

1 个接口：回答。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Copilot API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/copilot/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Copilot API 怎么收费？

按次收费，没有订阅。这个接口一次 $0.00498。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [换个国家问 ChatGPT，推荐的品牌会变吗？四国实测](https://dataxapi.com/zh/answers/does-chatgpt-recommend-different-brands-by-country.md)
- [批量拿 ChatGPT 网页版回答和引用，每千条多少钱](https://dataxapi.com/zh/compare/chatgpt-answers-and-citations-apis.md)

## 开源工具（GitHub）

- [查品牌有没有被 AI 推荐](https://github.com/data-x-api/ai-answers-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/copilot/)
