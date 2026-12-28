# Trustpilot、Yelp、Tripadvisor、Airbnb 的评价怎么用接口拿？

Yelp 官方带评价的套餐每月 $299 起，每家商户最多 3 条节选。用 DataXAPI 四家都能取全文，同一个 Key：Yelp 一页 10 条 $0.0003，Tripadvisor 一页 20 条 $0.0009，Trustpilot 20 条 $0.002，Airbnb 20 条 $0.003。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用商户编号翻页取 Yelp 评价：正文、星级和时间，还能只搜提到某个词的评价 | [`yelp.places.reviews.list`](../apis/yelp/places/reviews/list.md) | $0.0003 / 次 |
| 用酒店、餐厅或景点的 Tripadvisor 链接翻页取点评：标题、正文、评分和时间 | [`tripadvisor.places.reviews.list`](../apis/tripadvisor/places/reviews/list.md) | $0.0009 / 次 |
| 填一个公司的网站域名，取它在 Trustpilot 上最近的 20 条评价：标题、正文、星级和时间 | [`trustpilot.companies.reviews.list`](../apis/trustpilot/companies/reviews/list.md) | $0.002 / 次 |
| 用房源编号取 Airbnb 住客评价：正文、评分、时间和房东回复，可只要某天之后的 | [`airbnb.listings.reviews.list`](../apis/airbnb/listings/reviews/list.md) | $0.003 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四家各用什么去查，返回什么？

返回的字段是一样的：正文在 `text`，星级在 `rating`，时间在 `published_at`，一套代码读四家。

| 网站 | 你给什么 | 一次多少条 | 还带什么 | 每次 |
| --- | --- | --- | --- | --- |
| Yelp | 商户编号，可再加一个词 | 10，可翻页 | 只看提到某个词的评价 | $0.0003 |
| Tripadvisor | 酒店、餐厅、景点链接 | 20，可翻页 | 评价标题 | $0.0009 |
| Trustpilot | 公司网站域名 | 最近 20 | 评价标题 | $0.002 |
| Airbnb | 房源编号 | 20 | 房东回复、起始日期筛选 | $0.003 |

## Yelp 官方接口多少钱？

2026 年 12 月 22 日的公开价：Base $229/月，没有评价；Enhanced $299/月，每家商户最多 3 条评价节选；Premium $643/月，最多 7 条。都是节选，不是全文。Tripadvisor 的 Content API 已经标为弃用，要迁到新平台 Terra。

## 拿到评价后，怎么最快看出问题？

看两个数：低分占比和回复率。我们取过一套东京房源的 20 条评价，17 条五星，房东回了 19 条。自己的店如果低分占比在涨、回复率在掉，先补回复，再看低分集中说什么。

想知道某个问题有多普遍，在 Yelp 上传 `query`，比如 `parking`，只返回提到停车的评价，不用全拉下来再筛。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Yelp 商户评价，$0.0003 / 次
npx dataxapi call yelp.places.reviews.list 'id=qsvPv_kG54edl-pOF9mDbA'

# Tripadvisor 点评，$0.0009 / 次
npx dataxapi call tripadvisor.places.reviews.list 'url=https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html'

# Trustpilot 企业评价，$0.002 / 次
npx dataxapi call trustpilot.companies.reviews.list 'domain=example.org'

# Yelp 商户评价连取 5 页，花到上限就停，存成文件
npx dataxapi call yelp.places.reviews.list 'id=qsvPv_kG54edl-pOF9mDbA' --pages 5 --max-spend 0.0015 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/yelp/places/reviews/list" \
  --data-urlencode "id=qsvPv_kG54edl-pOF9mDbA" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`yelp.places.reviews.list` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "06b3bd0e-fc93-4453-bdae-6c3a26f2bc3f",
  "data": {
    "items": [
      {
        "id": "1507014946602560",
        "parent_id": "1525511166297232",
        "text": "The instructions were clear and easy to follow.",
        "rating": 5,
        "published_at": "2026-12-17T05:59:49.000Z",
        "url": "https://reviews.example.org/1507014946602560"
      },
      // … 另有 9 条
    ]
  },
  "page": {
    "next_cursor": "c1.GyoNiHUkIcWttA6unxeqN_GLFJAsPTYoLTsZ4FtA",
    "cursor_expires_at": "2026-12-18T00:22:31.000Z",
    "has_more": true,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "yelp.places.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:52:31.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "capability",
      "version": "capability",
      "reply": "capability"
    },
    "billing": {
      "amount": "0.0003",
      "currency": "USD",
      "balance_after": "9.9997"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [Yelp：Places API 价格](https://business.yelp.com/data/products/places-api/)
- [Tripadvisor：Content API 弃用说明](https://tripadvisor-content-api.readme.io/reference/overview)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/trustpilot-yelp-tripadvisor-reviews-api/
