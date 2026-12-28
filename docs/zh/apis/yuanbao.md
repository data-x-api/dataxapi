# 腾讯元宝回答 API

DataXAPI 把你的问题发给腾讯元宝，取回回答全文和它引用的公众号文章、网页。手机 App 和网页版各有接口，每次 $0.02292，可开深度思考、可附整屏截图，网页版可选 31 个省级地区。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get.md) | 问题 · `POST /v1/yuanbao/answers/get` | AI 回答与来源 | $0.02292/次 |
| [元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get.md) | 问题 · `POST /v1/yuanbao/app/answers/get` | AI 回答与来源 | $0.02292/次 |

也叫：Yuanbao

## 元宝的 2 个接口，各取什么

- [元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get.md)：把问题发给网页版腾讯元宝，取回回答全文、引用的公众号文章和网页。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。
- [元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get.md)：把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get.md) | 问题 · `POST /v1/yuanbao/answers/get` | AI 回答与来源 | $0.02292/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get.md) | 问题 · `POST /v1/yuanbao/app/answers/get` | AI 回答与来源 | $0.02292/次 |

## DataXAPI 实测：7 家 AI 里，只有元宝引用了公众号

35 道中文买家问题问了 7 家 AI。元宝网页版有 7 条回答（20%）引用了公众号文章，其他 6 家一条都没有；另有 26% 引用了技术社区。想被元宝看到，公众号是值得先试的一条路。当天又加测了文心和百度 AI 搜索，分别有 29% 和 15% 的回答列了公众号。

| 中文题，占回答的比例 | 引用公众号 | 引用技术社区 | 引用代码站 |
| --- | --- | --- | --- |
| 元宝 | 20% | 26% | 9% |
| 千问 | 0 | 60% | 9% |
| DeepSeek App | 0 | 34% | 80% |
| 豆包 | 0 | 9% | 6% |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 元宝开放平台能不能取回答

不能。元宝开放平台是让商家把自己的服务做成 Skill 接进元宝，比如订票、点单、购物，要申请入驻。它不提供“某个问题元宝是怎么回答的”这类数据。

| 你要什么 | 元宝开放平台 | 用 DataXAPI |
| --- | --- | --- |
| 元宝 App 里的回答和引用 | 不提供 | `yuanbao.app.answers.get`，每次 $0.02292 |
| 网页版的回答，指定省份 | 不提供 | `yuanbao.answers.get`，每次 $0.02292 |
| 读它引用的公众号原文 | 不提供 | `wechat_mp.articles.get`，每次 $0.0200 |

读取于 2026-12-22，来自平台自己的文档：[元宝开放平台](https://open.yuanbao.tencent.com/)

## 调用前要知道的

- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 元宝的回答有没有接口可以抓取？

有。`yuanbao.app.answers.get` 取 App 里的回答，`yuanbao.answers.get` 取网页版的，每次 $0.02292，都返回正文和引用网址。引用里的公众号文章，可以接着用 `wechat_mp.articles.get` 读全文。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到元宝的哪些数据？

2 个接口：回答、app。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用元宝 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/yuanbao/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 元宝 API 怎么收费？

按次收费，没有订阅。2 个接口都是一次 $0.02292。拿到数据才扣费，失败不收。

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

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/yuanbao/)
