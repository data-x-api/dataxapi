# ChatGPT 网页版回答 API

DataXAPI 把你的问题发给网页版 ChatGPT，取回用户真正看到的回答全文、它引用的网页和它搜过的词，每次 $0.00216，1,000 条 $2.16。可选 151 个国家和地区。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get.md) | 问题 · `POST /v1/chatgpt/answers/get` | AI 回答与来源 | $0.00216/次 |
| [ChatGPT 手机网页版回答（完整档）](https://dataxapi.com/zh/apis/chatgpt/full/answers/get.md) | 问题 · `POST /v1/chatgpt/full/answers/get` | AI 回答与来源 | $0.0027/次 |

## ChatGPT 的 2 个接口，各取什么

- [ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get.md)：把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词。可选国家。
- [ChatGPT 手机网页版回答（完整档）](https://dataxapi.com/zh/apis/chatgpt/full/answers/get.md)：取手机上打开的网页版 ChatGPT 对一个问题的回答全文、引用网页和搜索词。可选国家、美国州、整屏截图。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get.md) | 问题 · `POST /v1/chatgpt/answers/get` | AI 回答与来源 | $0.00216/次 |

### 完整结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [ChatGPT 手机网页版回答（完整档）](https://dataxapi.com/zh/apis/chatgpt/full/answers/get.md) | 问题 · `POST /v1/chatgpt/full/answers/get` | AI 回答与来源 | $0.0027/次 |

## DataXAPI 实测：同一个问题问两遍，引用的网站平均只有 47% 重合

我们用 57 道“哪个数据接口好”之类的买家问题，每题问网页版 ChatGPT 两遍，拿回 114 条回答。每条都带引用，中位引用 4 个网站，平均搜 2 个词。同一题的两遍之间，引用的网站平均只有 47% 相同。

所以查“ChatGPT 有没有提到我”，只问一道题说明不了什么。要看比例就多出题：[按这次的数据算](https://dataxapi.com/zh/answers/how-much-ai-answers-change/)，100 道题各问 1 遍，误差约 ±8 个百分点，合计 $0.216；只盯一道题，就问 4 遍。

| ChatGPT 的 114 条回答里 | 回答数 |
| --- | --- |
| 引用了社区和代码站以外的网站，多是厂商官网和官方文档 | 113 条 |
| 引用了 GitHub、PyPI 等代码站 | 8 条 |
| 引用了 Reddit 等论坛 | 2 条 |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和 OpenAI 官方接口有什么不同

OpenAI 的 Responses API 加上联网搜索工具，也能返回带引用的回答。但那是模型按你写的指令和参数作答，适合做自己的产品；ChatGPT 网页有它自己的系统设定、搜索方式和版面，用户看到的是后者。要知道“客户问 ChatGPT 时看到了什么”，得取网页版的回答。

| 你要什么 | 官方模型接口 | 用 DataXAPI |
| --- | --- | --- |
| 用户在 ChatGPT 里看到的回答 | 返回的是模型在你设定下的回答 | `chatgpt.answers.get`，每次 $0.00216 |
| 手机网页版，带整屏截图 | 没有 | `chatgpt.full.answers.get`，每次 $0.0027，截图另加 $0.0006 |
| 从哪个国家问 | 可以传大致位置给搜索工具 | 151 个国家和地区任选；[四国实测](https://dataxapi.com/zh/answers/does-chatgpt-recommend-different-brands-by-country/)，首推品牌差很多 |

读取于 2026-12-22，来自平台自己的文档：[OpenAI：联网搜索工具](https://developers.openai.com/api/docs/guides/tools-web-search)

## 调用前要知道的

- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么批量拿 ChatGPT 网页版的回答和引用链接？

把问题逐条传给 `chatgpt.answers.get`，拿到任务号后取回结果：`text` 是回答全文，`sources` 是引用的网址和标题，`search_queries` 是它搜过的词。1,000 条合计 $2.16。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到 ChatGPT 的哪些数据？

2 个接口：回答、full。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 ChatGPT API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/chatgpt/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### ChatGPT API 怎么收费？

按次收费，没有订阅。一次 $0.00216 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么找出 AI 引用了哪些网页，再把原文读下来分析](https://dataxapi.com/zh/guides/read-the-pages-ai-assistants-cite.md)
- [怎么每周测一次：豆包、元宝、ChatGPT 有没有提到我的品牌](https://dataxapi.com/zh/guides/check-brand-in-ai-answers-weekly.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](https://dataxapi.com/zh/answers/which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](https://dataxapi.com/zh/answers/how-much-ai-answers-change.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](https://dataxapi.com/zh/answers/check-if-ai-recommends-your-brand.md)
- [换个国家问 ChatGPT，推荐的品牌会变吗？四国实测](https://dataxapi.com/zh/answers/does-chatgpt-recommend-different-brands-by-country.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](https://dataxapi.com/zh/answers/ai-answer-screenshot-api.md)
- [批量拿 ChatGPT 网页版回答和引用，每千条多少钱](https://dataxapi.com/zh/compare/chatgpt-answers-and-citations-apis.md)
- [GEO 监测花多少钱：订阅工具和按次接口，按每千条回答算](https://dataxapi.com/zh/compare/ai-visibility-tools-vs-api.md)
- [采集 AI 回答的接口怎么选：7 家的覆盖、地区和截图](https://dataxapi.com/zh/compare/ai-answer-data-apis.md)

## 开源工具（GitHub）

- [查品牌有没有被 AI 推荐](https://github.com/data-x-api/ai-answers-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/chatgpt/)
