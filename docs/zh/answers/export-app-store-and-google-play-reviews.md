# App Store、Google Play 评价怎么批量导出，竞品的也要

自己的应用可以用苹果和 Google 的官方接口，但 Google 的只给最近一周；竞品的官方接口都拿不到。用 DataXAPI 填应用编号或包名就能翻页取任意应用的评价：App Store 一页 30 条、Google Play 一页 40 条，每页 $0.003。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用应用编号和国家翻页取 App Store 用户评价：标题、正文、星级、版本号和时间，一页 30 条 | [`app_store.apps.reviews.list`](../apis/app_store/apps/reviews/list.md) | $0.003 / 次 |
| 用包名翻页取 Google Play 用户评价：正文、星级、版本号、时间和开发者回复，一页 40 条，按国家和语言取 | [`google_play.apps.reviews.list`](../apis/google_play/apps/reviews/list.md) | $0.003 / 次 |
| 按关键词和国家搜 App Store 应用，返回开发者、评分、评分人数、价格、版本和应用编号 | [`app_store.apps.search`](../apis/app_store/apps/search.md) | $0.0009 / 次 |
| 按关键词和国家搜 Google Play 应用，返回开发者、评分、价格、安装量和包名 | [`google_play.apps.search`](../apis/google_play/apps/search.md) | $0.0009 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 官方接口能拿到什么？

两家的官方接口都是给开发者回复自己用户用的：

|  | App Store Connect API | Google Play 回复评价 API | DataXAPI |
| --- | --- | --- | --- |
| 哪些应用 | 自己账号里的 | 自己账号里的 | 任意公开应用 |
| 多久的评价 | 列出全部评价 | 只有最近一周新增或修改的 | 从最新的往前，App Store 每个国家最多 500 条，Google Play 每种语言最多 200 条 |
| 限额 | 按密钥限流 | 读取每小时 200 次 | 按次付费 |
| 开发者回复 | 有 | 有 | Google Play 有 |

## 导出一个应用的评价要多少钱？

App Store 一页 30 条，一个国家取满 500 条是 17 页，合计 $0.051；Google Play 一页 40 条，一种语言最多翻 5 页、返回 200 条，合计 $0.015。App Store 换国家、Google Play 换语言，是另一批评价，可以分开取；Google Play 要同时写国家和语言。前后两页可能有重复，按编号去掉后会少一些：实测四个应用，200 条去重后剩 160 到 200 条。返回里有星级、正文和时间，大多还有版本号。

只要最近一批，贴链接就行：[应用评价导出](https://dataxapi.com/zh/tools/app-review-export/?ref=gh-answers)，每天免费 3 次，点一下只留一二星，能下载 CSV。

## 拿到评价先看什么？

先按版本号分组看一二星占比：某个版本突然升高，就是那次更新出了问题。再把一二星的正文交给 AI 归类，按“闪退、登录、付费、广告、缺功能”计数。看竞品时反过来：它的高频抱怨，就是你的卖点。

App Store 的评价按国家分开存，`region` 填 `us`、`jp`、`de` 这样的两位代码，一个国家取一次。Google Play 按语言分，换 `lang`；只换国家，拿到的多半还是同一批。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# App Store 应用评价，$0.003 / 次
npx dataxapi call app_store.apps.reviews.list 'id=310633997' 'region=us'

# Google Play 应用评价，$0.003 / 次
npx dataxapi call google_play.apps.reviews.list 'id=com.android.chrome' 'region=us' 'lang=en'

# App Store 应用搜索，$0.0009 / 次
npx dataxapi call app_store.apps.search 'query=coffee' 'region=us'

# App Store 应用评价连取 5 页，花到上限就停，存成文件
npx dataxapi call app_store.apps.reviews.list 'id=310633997' 'region=us' --pages 5 --max-spend 0.015 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/app_store/apps/reviews/list" \
  --data-urlencode "id=310633997" \
  --data-urlencode "region=us" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`app_store.apps.reviews.list` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "55bbcba7-1aff-4609-ace6-4d6aa2302e38",
  "data": {
    "items": [
      {
        "id": "1162216959062708",
        "parent_id": "1455806316598286",
        "text": "The instructions were clear and easy to follow.",
        "rating": 5,
        "title": "Easy to follow",
        "published_at": "2026-12-16T13:42:02.000Z",
        "version": "3.8.2"
      },
      // … 另有 29 条
    ]
  },
  "page": {
    "next_cursor": "c1.pKNQnVi_kjdIFBRPrzj7XthH9rsMCq2uOSfME9DX",
    "cursor_expires_at": "2026-12-18T00:39:12.000Z",
    "has_more": true,
    "returned": 30
  },
  "warnings": [],
  "meta": {
    "capability": "app_store.apps.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:12.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "reply": "capability", "url": "capability" },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [Google：回复评价 API](https://developers.google.com/android-publisher/reply-to-reviews)
- [苹果：列出一个应用的评价](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-apps-_id_-customerreviews)

## 接着看

- 教程：[App Store 和 Google Play 的用户评价怎么批量导出，按版本看差评](../guides/export-app-store-google-play-reviews.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-app-store-and-google-play-reviews/
