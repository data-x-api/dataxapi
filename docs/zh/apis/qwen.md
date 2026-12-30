# 千问回答 API

DataXAPI 把你的问题发给千问，取回回答全文和引用的网页。网页版每次 $0.0075，还会给出它搜过的词；要选 31 个省级地区、开深度思考或附整屏截图，每次 $0.02292；手机 App 每次 $0.02292。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get.md) | 问题 · `POST /v1/qwen/answers/get` | AI 回答与来源 | $0.0075/次 |
| [千问购物问答与商品卡](https://dataxapi.com/zh/apis/qwen/shopping/get.md) | 问题 · `POST /v1/qwen/shopping/get` | 导购回答 | $0.0600/次 |
| [千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get.md) | 问题 · `POST /v1/qwen/app/answers/get` | AI 回答与来源 | $0.02292/次 |
| [千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get.md) | 问题 · `POST /v1/qwen/web/answers/get` | AI 回答与来源 | $0.02292/次 |

也叫：Qwen、通义千问

## 千问的 4 个接口，各取什么

- [千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get.md)：把问题发给网页版千问，取回回答全文、引用网页和搜索词。
- [千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get.md)：把问题发给千问的手机 App 端，取回用户看到的回答全文和引用的网页。可选整屏截图或仅提到品牌时截图。用登录账号采集，回答可能受账号习惯影响。
- [千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get.md)：查看指定省份的千问网页回答、检索词和引用来源。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。
- [千问购物问答与商品卡](https://dataxapi.com/zh/apis/qwen/shopping/get.md)：按问题取千问完整导购回答和实际推荐的商品卡，含商品编号、店名、标价、销量展示值和原始顺位。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get.md) | 问题 · `POST /v1/qwen/answers/get` | AI 回答与来源 | $0.0075/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get.md) | 问题 · `POST /v1/qwen/app/answers/get` | AI 回答与来源 | $0.02292/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get.md) | 问题 · `POST /v1/qwen/web/answers/get` | AI 回答与来源 | $0.02292/次 |

### Shopping (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问购物问答与商品卡](https://dataxapi.com/zh/apis/qwen/shopping/get.md) | 问题 · `POST /v1/qwen/shopping/get` | 导购回答 | $0.0600/次 |

## DataXAPI 实测：千问每题都列来源，六成列到技术社区

35 道中文买家问题，千问网页版每一条都列了来源，中位 7 个网站，最多的一条列了 18 个。60% 的回答列了 CSDN、阿里云开发者社区、知乎这类站，54% 列了论坛或问答站。千问不标明哪些来源真正用进了正文，这里全部计入。它和其他 AI 的来源很少重合：和 ChatGPT 平均只有 4%。

| 和千问的来源重合 | 平均重合 |
| --- | --- |
| DeepSeek App | 7% |
| Perplexity | 6% |
| 元宝 | 7% |
| 豆包 | 6% |
| ChatGPT | 4% |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和阿里云百炼的千问接口有什么不同

阿里云百炼提供千问模型的接口，设置 `enable_search` 就能联网，适合做自己的应用，回答取决于你选的模型和搜索策略。千问 App 和网站给用户看的那份回答，它不提供。

| 你要什么 | 官方模型接口 | 用 DataXAPI |
| --- | --- | --- |
| 网站上的回答、引用和搜索词 | 返回模型接口的回答 | `qwen.answers.get`，每次 $0.0075 |
| 某个省的用户看到什么，或要截图 | 没有 | `qwen.web.answers.get`，每次 $0.02292，截图另加 $0.02292 |
| App 里的回答 | 没有 | `qwen.app.answers.get`，每次 $0.02292 |

读取于 2026-12-22，来自平台自己的文档：[阿里云百炼：联网搜索](https://help.aliyun.com/zh/model-studio/web-search)

## 调用前要知道的

- **给不了的字段**：4 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么查千问有没有提到我的品牌？

列 30 到 100 道客户会问的问题，不要带自己的名字，逐条问 `qwen.answers.get`，在 `text` 里找品牌名、在 `sources` 里找自己的域名。每周用同一套题，100 道题合计 $0.75。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到千问的哪些数据？

4 个接口：回答、app、web、shopping。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用千问 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/qwen/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 千问 API 怎么收费？

按次收费，没有订阅。一次 $0.0075 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](https://dataxapi.com/zh/answers/which-websites-ai-assistants-cite.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](https://dataxapi.com/zh/answers/track-your-brand-in-chinese-ai-assistants.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](https://dataxapi.com/zh/answers/ai-answer-screenshot-api.md)
- [从广东和四川问豆包，推荐的店一样吗？10 题实测](https://dataxapi.com/zh/answers/does-doubao-answer-differ-by-province.md)
- [采集 AI 回答的接口怎么选：7 家的覆盖、地区和截图](https://dataxapi.com/zh/compare/ai-answer-data-apis.md)

## 开源工具（GitHub）

- [查品牌有没有被 AI 推荐](https://github.com/data-x-api/ai-answers-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/qwen/)
