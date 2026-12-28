# DeepSeek 回答 API

DataXAPI 取 DeepSeek App 里用户看到的回答和引用，每次 $0.02652，可开深度思考、可附整屏截图；网页版可选 31 个省级地区，每次 $0.02292；走官方接口联网回答，通常十秒内返回，每次 $0.00768。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get.md) | 问题 · `POST /v1/deepseek/answers/get` | AI 回答与来源 | $0.00768/次 |
| [DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get.md) | 问题 · `POST /v1/deepseek/app/answers/get` | AI 回答与来源 | $0.02652/次 |
| [DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get.md) | 问题 · `POST /v1/deepseek/web/answers/get` | AI 回答与来源 | $0.02292/次 |

也叫：深度求索

## DeepSeek 的 3 个接口，各取什么

- [DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get.md)：让 DeepSeek 联网回答一个问题，走官方接口，通常十秒内返回正文和来源，可按广州、成都检索。
- [DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get.md)：把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。
- [DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get.md)：取回网页版 DeepSeek 的回答、引用网页和摘要，有推理过程时一并返回。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get.md) | 问题 · `POST /v1/deepseek/answers/get` | AI 回答与来源 | $0.00768/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get.md) | 问题 · `POST /v1/deepseek/app/answers/get` | AI 回答与来源 | $0.02652/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get.md) | 问题 · `POST /v1/deepseek/web/answers/get` | AI 回答与来源 | $0.02292/次 |

## DataXAPI 实测：App 引用的网站，约四成没出现在接口的回答里

同样 35 道中文问题，分别问 DeepSeek App 和官方接口。两边写得差不多长（中位 1,270 字和 1,285 字），但 App 引用的网站里，平均约四成没有出现在接口的回答里；两边合起来算，重合 51%，其中 2 题完全不同。要看用户在 App 里看到什么，接口的回答代替不了。

DeepSeek 找资料也和别家不一样：App 有 80% 的回答引用了 GitHub、PyPI 这类代码站，ChatGPT 只有 7%。做开发者产品的，值得先把代码库和安装包页面的说明写好。

| 35 道同样的题 | DeepSeek App | 官方接口联网 |
| --- | --- | --- |
| 回答字数中位 | 1,270 | 1,285 |
| 引用网站中位 | 5 个 | 4 个 |
| 引用代码站的回答 | 28 条 | 29 条 |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和 DeepSeek 开放平台有什么不同

DeepSeek 开放平台卖的是模型：你传对话内容，它按用量计费返回模型的回答，用来做自己的产品。App 里那条回答经过它自己的联网搜索和设定，开放平台不提供。

| 你要什么 | 官方模型接口 | 用 DataXAPI |
| --- | --- | --- |
| App 里用户看到的回答 | 不提供 | `deepseek.app.answers.get`，每次 $0.02652 |
| 某个省的用户看到什么 | 不提供 | `deepseek.web.answers.get`，可选 31 个省级地区，每次 $0.02292 |
| 十秒内的联网回答和来源 | 自己接搜索、自己拼来源 | `deepseek.answers.get`，每次 $0.00768 |

读取于 2026-12-22，来自平台自己的文档：[DeepSeek：接口文档](https://api-docs.deepseek.com/)

## 调用前要知道的

- **给不了的字段**：3 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### DeepSeek App 里的回答和接口返回的为什么不一样？

两边的联网搜索和设定不同。我们用 35 道题对比，两边引用的网站合起来，平均只有 51% 重合。要看用户在 App 里看到什么，用 `deepseek.app.answers.get`，每次 $0.02652。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到 DeepSeek 的哪些数据？

3 个接口：回答、app、web。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 DeepSeek API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/deepseek/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### DeepSeek API 怎么收费？

按次收费，没有订阅。一次 $0.00768 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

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

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/deepseek/)
