# Google Play API

DataXAPI 用包名翻页取任意 Google Play 应用的用户评价，一页 40 条，带开发者回复，每次 $0.0030；查评分、评价数、安装量和更新时间，每次 $0.0009。竞品也能查。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google Play 应用搜索](https://dataxapi.com/zh/apis/google_play/apps/search.md) | 关键词 + 国家或地区代码 · `GET /v1/google_play/apps/search` | 商店应用列表 | $0.0009/次 |
| [Google Play 应用评价](https://dataxapi.com/zh/apis/google_play/apps/reviews/list.md) | 编号 + 国家或地区代码 + 语言代码 · `GET /v1/google_play/apps/reviews/list` | 应用或商家评价列表 | $0.0030/次 |
| [Google Play 应用详情](https://dataxapi.com/zh/apis/google_play/apps/get.md) | 编号 + 国家或地区代码 · `GET /v1/google_play/apps/get` | 商店应用 | $0.0009/次 |

## Google Play 的 3 个接口，各取什么

- [Google Play 应用详情](https://dataxapi.com/zh/apis/google_play/apps/get.md)：用包名查 Google Play 应用的介绍、开发者、评分、评价数、安装量和更新时间，可指定国家。
- [Google Play 应用搜索](https://dataxapi.com/zh/apis/google_play/apps/search.md)：按关键词和国家搜 Google Play 应用，返回开发者、评分、价格、安装量和包名。
- [Google Play 应用评价](https://dataxapi.com/zh/apis/google_play/apps/reviews/list.md)：用包名翻页取 Google Play 用户评价：正文、星级、版本号、时间和开发者回复，一页 40 条，按国家和语言取。

## 接口

### 应用 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google Play 应用搜索](https://dataxapi.com/zh/apis/google_play/apps/search.md) | 关键词 + 国家或地区代码 · `GET /v1/google_play/apps/search` | 商店应用列表 | $0.0009/次 |
| [Google Play 应用详情](https://dataxapi.com/zh/apis/google_play/apps/get.md) | 编号 + 国家或地区代码 · `GET /v1/google_play/apps/get` | 商店应用 | $0.0009/次 |
| [Google Play 应用评价](https://dataxapi.com/zh/apis/google_play/apps/reviews/list.md) | 编号 + 国家或地区代码 + 语言代码 · `GET /v1/google_play/apps/reviews/list` | 应用或商家评价列表 | $0.0030/次 |

## 用 DataXAPI 实查：Spotify 的差评在抱怨什么

用 `google_play.apps.reviews.list` 取 Spotify 在美国的最新一页，40 条都是同一天写的：24 条五星，10 条一二星，整页有 8 条带开发者回复。10 条低分里，说得最多的是付费了还有广告，其次是随机播放总放那几首。对做音乐产品的人，这就是两句现成的卖点。

同一天 `google_play.apps.get` 返回：评分 4.35，评分人次 3,678 万，安装量 10 亿以上，12 月 15 日刚更新。

录于 2026-12-17。价格和结果随时在变，再调一次就是当天的。

## Google 官方接口能不能拿竞品的评价

不能，自己的也只有最近一周。Google Play 的回复评价 API 只返回自己应用在最近一周内新增或修改的评价，每小时最多读 200 次；更早的要去后台下载 CSV。

| 你要什么 | 官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 一周以前的评价 | 后台下载 CSV，只有自己的 | 每种语言最新 200 条，每页 $0.0030 |
| 竞品应用的评价 | 不能 | 能，填包名 |
| 竞品的安装量和更新时间 | 不提供 | `google_play.apps.get`，每次 $0.0009 |

读取于 2026-12-22，来自平台自己的文档：[Google：回复评价 API](https://developers.google.com/android-publisher/reply-to-reviews)

## 调用前要知道的

- **每页条数**：列表每页 20 到 40 条，各接口不同。2 个列表里有 1 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：3 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 包名在哪里找？

在 Google Play 网页链接里，`id=` 后面那段就是，比如 `com.spotify.music`。

### 通过 API 能拿到 Google Play 的哪些数据？

3 个接口：apps。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Google Play API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/google_play/apps/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Google Play API 怎么收费？

按次收费，没有订阅。一次 $0.0009 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么从应用商店评价里找出竞品的短板](https://dataxapi.com/zh/guides/find-complaints-in-app-reviews.md)
- [App Store、Google Play 评价怎么批量导出，竞品的也要](https://dataxapi.com/zh/answers/export-app-store-and-google-play-reviews.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-24 01:00 UTC。目录修订号 77ee6af28bb1a495。 [网页版](https://dataxapi.com/zh/apis/google_play/)
