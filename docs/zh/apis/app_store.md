# App Store API

DataXAPI 用应用编号翻页取任意 App Store 应用的用户评价，一页 30 条，每次 $0.0030；按关键词搜应用、查评分和版本，每次 $0.0009。竞品的应用也能查，不用苹果开发者账号。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [App Store 应用搜索](https://dataxapi.com/zh/apis/app_store/apps/search.md) | 关键词 + 国家或地区代码 · `GET /v1/app_store/apps/search` | 商店应用列表 | $0.0009/次 |
| [App Store 应用评价](https://dataxapi.com/zh/apis/app_store/apps/reviews/list.md) | 编号 + 国家或地区代码 · `GET /v1/app_store/apps/reviews/list` | 应用或商家评价列表 | $0.0030/次 |
| [App Store 应用详情](https://dataxapi.com/zh/apis/app_store/apps/get.md) | 编号 + 国家或地区代码 · `GET /v1/app_store/apps/get` | 商店应用 | $0.0009/次 |

## App Store 的 3 个接口，各取什么

- [App Store 应用详情](https://dataxapi.com/zh/apis/app_store/apps/get.md)：用应用编号查 App Store（美国）应用的介绍、开发者、评分、价格、当前版本和更新时间。
- [App Store 应用搜索](https://dataxapi.com/zh/apis/app_store/apps/search.md)：按关键词和国家搜 App Store 应用，返回开发者、评分、评分人数、价格、版本和应用编号。
- [App Store 应用评价](https://dataxapi.com/zh/apis/app_store/apps/reviews/list.md)：用应用编号和国家翻页取 App Store 用户评价：标题、正文、星级、版本号和时间，一页 30 条。

## 接口

### 应用 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [App Store 应用搜索](https://dataxapi.com/zh/apis/app_store/apps/search.md) | 关键词 + 国家或地区代码 · `GET /v1/app_store/apps/search` | 商店应用列表 | $0.0009/次 |
| [App Store 应用详情](https://dataxapi.com/zh/apis/app_store/apps/get.md) | 编号 + 国家或地区代码 · `GET /v1/app_store/apps/get` | 商店应用 | $0.0009/次 |
| [App Store 应用评价](https://dataxapi.com/zh/apis/app_store/apps/reviews/list.md) | 编号 + 国家或地区代码 · `GET /v1/app_store/apps/reviews/list` | 应用或商家评价列表 | $0.0030/次 |

## 用 DataXAPI 实查：Facebook 一天之内的 30 条评价，好坏各半

用 `app_store.apps.reviews.list` 取 Facebook 在美国商店的最新一页，30 条全是同一天写的：14 条五星、12 条一星，中间几乎没人。平均分会告诉你“3 星多”，分布才告诉你有一批人正在生气。一星里反复出现的是账号被误封、看不到好友动态、不想要 AI。

| 星级 | 条数 |
| --- | --- |
| 5 星 | 14 |
| 3 星 | 2 |
| 2 星 | 2 |
| 1 星 | 12 |

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## 苹果官方接口能不能拿竞品的评价

不能。App Store Connect API 列出的是你自己账号下应用的评价，给开发者回复用户用的，要用自己账号的密钥调用。

| 你要什么 | 官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 自己应用的评价 | 能，要开发者账号 | 能，每页 $0.0030 |
| 竞品应用的评价 | 不能 | 能，每页 $0.0030 |
| 按关键词搜应用 | App Store Connect 不提供，苹果另有公开的搜索接口 | `app_store.apps.search`，每次 $0.0009 |

读取于 2026-12-22，来自平台自己的文档：[苹果：列出一个应用的全部评价](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-apps-_id_-customerreviews)

## 调用前要知道的

- **每页条数**：列表每页 18 到 30 条，各接口不同。2 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：3 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 应用编号在哪里找？

在 App Store 网页链接里，`id` 后面那串数字就是，比如 apps.apple.com 的链接结尾 `id284882215`。也可以用 `app_store.apps.search` 按名字搜，结果里带编号。

### 导出一个应用的评价要多少钱？

一页 30 条，一个国家最多取最新 500 条，17 页合计 $0.0510。

### 通过 API 能拿到 App Store 的哪些数据？

3 个接口：apps。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 App Store API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/app_store/apps/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### App Store API 怎么收费？

按次收费，没有订阅。一次 $0.0009 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么从应用商店评价里找出竞品的短板](https://dataxapi.com/zh/guides/find-complaints-in-app-reviews.md)
- [App Store、Google Play 评价怎么批量导出，竞品的也要](https://dataxapi.com/zh/answers/export-app-store-and-google-play-reviews.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-24 01:00 UTC。目录修订号 77ee6af28bb1a495。 [网页版](https://dataxapi.com/zh/apis/app_store/)
