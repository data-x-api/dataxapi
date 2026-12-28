# 文心回答 API

DataXAPI 把你的问题发给百度的文心，取回回答全文和它列的来源。网页版每次 $0.00252，要搜索词和推荐追问用完整档，每次 $0.0075；要选 31 个省级地区或附整屏截图，每次 $0.02292；手机 App 每次 $0.02652。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答与引用](https://dataxapi.com/zh/apis/ernie/answers/get.md) | 问题 · `POST /v1/ernie/answers/get` | AI 回答与来源 | $0.00252/次 |
| [文心 App 回答与引用](https://dataxapi.com/zh/apis/ernie/app/answers/get.md) | 问题 · `POST /v1/ernie/app/answers/get` | AI 回答与来源 | $0.02652/次 |
| [文心网页版回答（完整档）](https://dataxapi.com/zh/apis/ernie/full/answers/get.md) | 问题 · `POST /v1/ernie/full/answers/get` | AI 回答与来源 | $0.0075/次 |
| [文心网页版回答与截图](https://dataxapi.com/zh/apis/ernie/web/answers/get.md) | 问题 · `POST /v1/ernie/web/answers/get` | AI 回答与来源 | $0.02292/次 |

也叫：ERNIE、文心一言

## 文心的 4 个接口，各取什么

- [文心网页版回答与引用](https://dataxapi.com/zh/apis/ernie/answers/get.md)：把问题发给网页版文心，取回回答全文和引用的网页。
- [文心 App 回答与引用](https://dataxapi.com/zh/apis/ernie/app/answers/get.md)：把问题发给文心的手机 App 端，取回用户看到的回答全文和引用的网页。可选整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。
- [文心网页版回答（完整档）](https://dataxapi.com/zh/apis/ernie/full/answers/get.md)：取网页版文心的完整回答和全部引用，问题最长 1,000 个字符。
- [文心网页版回答与截图](https://dataxapi.com/zh/apis/ernie/web/answers/get.md)：查文心网页回答的来源和推荐追问，附带出现的商品、视频和咨询卡。可选31 个省级地区、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。

## 接口

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答与引用](https://dataxapi.com/zh/apis/ernie/answers/get.md) | 问题 · `POST /v1/ernie/answers/get` | AI 回答与来源 | $0.00252/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心 App 回答与引用](https://dataxapi.com/zh/apis/ernie/app/answers/get.md) | 问题 · `POST /v1/ernie/app/answers/get` | AI 回答与来源 | $0.02652/次 |

### 完整结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答（完整档）](https://dataxapi.com/zh/apis/ernie/full/answers/get.md) | 问题 · `POST /v1/ernie/full/answers/get` | AI 回答与来源 | $0.0075/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答与截图](https://dataxapi.com/zh/apis/ernie/web/answers/get.md) | 问题 · `POST /v1/ernie/web/answers/get` | AI 回答与来源 | $0.02292/次 |

## DataXAPI 实测：文心 35 条回答，条条都列了 CSDN

35 道中文买家问题问网页版文心，35 条回答都列了来源，每条中位 18 个网站，比同一批题里的千问（7 个）、元宝（6 个）、DeepSeek（5 个）都多。它写之前先拆成几个词去搜，中位 5 个。文心不标明哪些来源用进了正文，这里全部计入。

做中文内容的，CSDN、知乎专栏和百家号是值得先铺的三处；公众号也看，29% 的回答列了公众号文章。

| 35 条回答里，列了这个网站的 | 回答数 |
| --- | --- |
| CSDN | 35 条 |
| 知乎专栏 | 26 条 |
| 腾讯云开发者社区 | 19 条 |
| 百家号 | 12 条 |
| 阿里云开发者社区 | 11 条 |
| 公众号 | 10 条 |

录于 2026-12-22。价格和结果随时在变，再调一次就是当天的。

## 和百度千帆的接口有什么不同

百度千帆卖文心等模型的接口，也有“智能搜索生成”：传一个问题，返回带来源的回答，每天免费 100 次，超过按量付费。那份回答取决于你选的模型和写的指令，适合做自己的应用。用户在文心 App 和网页上看到的那份，要从 App 和网页取。

| 你要什么 | 官方模型接口 | 用 DataXAPI |
| --- | --- | --- |
| 网页版用户看到的回答 | 返回模型在你设定下的回答 | `ernie.answers.get`，每次 $0.00252 |
| 某个省的用户看到什么 | 没有 | `ernie.web.answers.get`，可选 31 个省级地区 |
| 手机 App 里的回答 | 没有 | `ernie.app.answers.get`，每次 $0.02652 |

读取于 2026-12-22，来自平台自己的文档：[百度智能云：智能搜索生成](https://cloud.baidu.com/doc/qianfan-api/s/Hmbu8m06u)

## 调用前要知道的

- **给不了的字段**：4 个接口里有 4 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 怎么知道文心引用了我的哪些文章？

把客户会问的问题逐条传给 `ernie.full.answers.get`，在返回的 `sources` 里按你的域名或文章链接筛一遍；`search_queries` 是它搜过的词，可以拿来补内容里缺的问法。100 道题合计 $0.75。

### 调用后多久能拿到回答？

先报价（免费），提交后立刻得到一个任务号，用它取回答。网页版和 App 要等对方联网搜完、写完，通常一到几分钟；走官方接口的几秒到十几秒。断线了用同一个任务号再取，不会重复收费。

### 通过 API 能拿到文心的哪些数据？

4 个接口：回答、app、full、web。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用文心 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `POST https://api.dataxapi.com/v1/ernie/answers/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 文心 API 怎么收费？

按次收费，没有订阅。一次 $0.00252 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](https://dataxapi.com/zh/answers/ai-answer-screenshot-api.md)

## 开源工具（GitHub）

- [查品牌有没有被 AI 推荐](https://github.com/data-x-api/ai-answers-api)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/ernie/)
