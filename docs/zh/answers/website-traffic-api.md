# 查网站流量用什么 API？总访问量和自然搜索流量的区别

DataXAPI 查一个网站的总访问量和渠道占比，每个域名 $0.002，1,000 个 $2.00；查它从 Google 自然搜索拿多少流量、有多少外链，每个 $0.0075。这是两个不同的数，接口分别是 similarweb.sites.metrics 和 ahrefs.domains.metrics，都是估算。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用域名查一个网站的月访问量和近三个月走势、访客国家分布、全球排名、跳出率、停留时间，以及搜索、社交、AI 等渠道各占多少 | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | $0.002 / 次 |
| 用域名找和它同类的网站，一次最多 20 个，按相似度从高到低排：域名、相似度、分类、在主要国家的排名、访问量级和简介 | [`similarweb.sites.related`](../apis/similarweb/sites/related.md) | $0.002 / 次 |
| 用域名查一个网站的访客画像：男女占比、六个年龄段的分布，以及访客还常去哪些网站、关注什么话题和分类 | [`similarweb.sites.audience.get`](../apis/similarweb/sites/audience/get.md) | $0.002 / 次 |
| 用域名一次查 Ahrefs 数据：权重（DR）、每月自然流量、流量价值、外链数和引用域名数 | [`ahrefs.domains.metrics`](../apis/ahrefs/domains/metrics.md) | $0.0075 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 同一个网站查两次：etsy.com 的两个数差多少？

2026 年 12 月 22 日查的。左边是全站访问，数据月份是 2026 年 11 月；右边只估 Google 自然搜索带来的访问。

|  | 全站流量 `similarweb.sites.metrics` | 搜索流量 `ahrefs.domains.metrics` |
| --- | --- | --- |
| 月访问 | 5.336 亿 | 4,645 万 |
| 渠道占比 | 直接访问 32%，自然搜索 24%，付费搜索 20%，外链跳转 4% | — |
| 互动 | 每次访问 6.0 页，停留 290 秒，跳出率 39% | — |
| 权威度 | 全球排名第 52 | 域名权重 94，外链 7.66 亿条，来自 58.4 万个域名 |
| 每次 | $0.002 | $0.0075 |

## 为什么两边的“自然搜索”对不上？

按左边算，自然搜索约 1.3 亿次；右边是 4,645 万次。两家的算法和范围不同：前者估所有搜索引擎带来的访问，后者估 Google 自然结果带来的访问。所以不要把两个来源的数放在一条线上比，选定一个，拿它比较不同网站、比较不同月份。

## 批量查一份竞品名单，怎么省？

先用全站流量把名单过一遍，1,000 个域名 $2.00；只对自然搜索占比高的那些再查搜索流量和排名词。看近期走势，一次调用里的 `visits_history` 就有近三个月；要更长的趋势就每月查一次，`snapshot` 会写明数据是哪个月的。小网站的估算误差大，几千以下的月访问只当量级看。

名单还不全，用 `similarweb.sites.related` 传一个域名，拿到最多 20 个同类网站，每次 $0.002。结果里的访问量只够比大小，要准数再拿域名查全站流量。要按读者给媒体或竞品分档，用 `similarweb.sites.audience.get` 查访客的男女占比、年龄段和兴趣，每个域名 $0.002：先提交，再按返回的编号取，通常 40 到 60 秒，少数网站要一分半左右。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Similarweb 网站流量估算，$0.002 / 次
npx dataxapi call similarweb.sites.metrics 'domain=example.org'

# Similarweb 相似网站，$0.002 / 次
npx dataxapi call similarweb.sites.related 'domain=example.org'

# Similarweb 网站访客画像，$0.002 / 次
npx dataxapi call similarweb.sites.audience.get 'domain=example.org'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/similarweb/sites/metrics" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`similarweb.sites.metrics` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "08701e37-5cce-4f02-921f-610e79cefc27",
  "data": {
    "item": {
      "domain": "example.org",
      "snapshot": "2026-11-01T00:00:00.000Z",
      "monthly_visits": 10411768,
      "direct_share": 0.3288004864966133,
      "organic_search_share": 0.503302666580568,
      "paid_search_share": 0.00007051531352093819,
      "referral_share": 0.059661099206978235,
      "global_rank": 5762,
      "bounce_rate": 0.45444815795485766,
      "pages_per_visit": 2.7881309558618184,
      "visit_seconds": 137.6975695044914,
      "visits_history": [
        { "month": "2026-09", "visits": 10535583 },
        { "month": "2026-10", "visits": 11209673 },
        // … 另有 1 条
      ],
      "top_countries": [
        {
          "country": "United States",
          "code": "US",
          "share": 0.16783162465651272
        },
        {
          "country": "United Kingdom",
          "code": "GB",
          "share": 0.11427232019343711
        },
        // … 另有 3 条
      ],
      "country_code": "US",
      "country_rank": 7517,
      "category": "computers_electronics_and_technology/programming_and_developer_software",
      "category_rank": 173,
      "organic_social_share": 0.036365666667312585,
      "paid_social_share": 0.00011363208118959846,
      "display_ads_share": 0.0005215106524874367,
      "email_share": 0.003335523818985849,
      "affiliate_share": 0.000004606046345425813,
      "gen_ai_share": 0.06782429313599832,
      "top_keywords": [
        { "keyword": "example domain", "volume": 1706850, "cpc_usd": 1.08 },
        { "keyword": "example org", "volume": 487880, "cpc_usd": 1.54 },
        // … 另有 3 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "similarweb.sites.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:35.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [SEO 工具月费太贵：外链、排名、流量能不能按次查](seo-data-api-pay-per-call.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/website-traffic-api/
