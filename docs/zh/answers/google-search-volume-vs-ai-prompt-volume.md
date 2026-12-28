# 一个词在 Google 被搜多少次，在 AI 里被问多少次？

DataXAPI 两个数都能批量查。以 coffee grinder（咖啡磨豆机）为例，美国近 12 个月 Google 上平均每月搜 10.5 万次，在 AI 助手里估算每月被问 1.2 万次，约是 Google 的 12%。Google 月搜索量一次最多 1,000 个词，$0.162；AI 提问量估算同样一次最多 1,000 个词。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 一次查最多 1,000 个词在美国 Google 的月搜索量，附逐月数据 | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | $0.162 / 次 |
| 估算一批关键词每月在 AI 助手里被问多少次（美国），附逐月数据，一次最多 1,000 个词 | [`ai_search.keywords.volume.get`](../apis/ai_search/keywords/volume/get.md) | $0.018 / 次，另加 $0.00018 / 个词 |
| 查一个词在 Google 上的搜索热度走势（0 到 100），默认近 12 个月，可选近 1 小时到 2004 年至今等 | [`google_search.keywords.history`](../apis/google_search/keywords/history.md) | $0.004 / 次 |
| 输入一个词和国家，拿到 Ahrefs 的相关词和大家常问的问题，附搜索量区间和难度档次，一次最多 40 个 | [`ahrefs.keywords.related`](../apis/ahrefs/keywords/related.md) | $0.0055 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 逐月看，AI 的份额在涨吗？

`coffee grinder` 这个词没有直线上涨，而是在 7% 到 18% 之间摆动。Google 的搜索在 11、12 月接近翻倍（送礼季），AI 的提问没有跟着涨，所以旺季时 AI 占比反而最低。一种解释是：买之前做比较的人在问 AI，临时要买的人还在搜。

| 月份 | Google 搜索 | AI 提问（估算） | AI 相当于 Google 的 |
| --- | --- | --- | --- |
| 2025 年 12 月 | 165,000 | 14,690 | 9% |
| 2026 年 3 月 | 90,500 | 12,893 | 14% |
| 2026 年 6 月 | 74,000 | 8,708 | 12% |
| 2026 年 9 月 | 90,500 | 16,407 | 18% |
| 2026 年 11 月 | 165,000 | 12,077 | 7% |

## 两个数该怎么用？

把你的词表两边都查一遍，按“AI 占比”排序。占比高的词，优先写能被 AI 引用的内容：第一段给答案、带价格和数据；占比低、搜索量大的词，继续按传统搜索去做。

AI 提问量是模型估算出来的，各家 AI 都不公布真实数字，适合比较词和词之间的大小，不要当成精确的次数，也不是人数。

## Google 官方的关键词规划师接口不行吗？

可以，但它是 Google Ads API 的一部分，要有广告账户和开发者令牌，走申请流程。只想查一批词的搜索量，用按次的接口省掉这些步骤：1,000 个词一次 $0.162，带近 12 个月的逐月数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google 关键词月搜索量，$0.162 / 次
npx dataxapi call google_search.keywords.volume.get 'keywords=coffee grinder'

# AI 提问量估算，$0.018 / 次，另加 $0.00018 / 个词
npx dataxapi call ai_search.keywords.volume.get 'keywords=coffee grinder'

# Google 搜索热度趋势，$0.004 / 次
npx dataxapi call google_search.keywords.history 'keyword=tea' 'region=US'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl "https://api.dataxapi.com/v1/google_search/keywords/volume/get" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["coffee grinder"]}'
```

## 返回长什么样

`google_search.keywords.volume.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "19537122-daa8-4a82-ab8c-364e180649ff",
  "data": {
    "items": [
      {
        "keyword": "coffee grinder",
        "volume": 110000,
        "estimated": false,
        "monthly": [
          { "month": "2026-11", "volume": 165000 },
          { "month": "2026-10", "volume": 110000 },
          // … 另有 10 条
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.keywords.volume.get",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:09:39.913Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.162",
      "currency": "USD",
      "balance_after": "9.838"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [Google Ads API：历史指标](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

## 接着看

- [SEO 工具月费太贵：外链、排名、流量能不能按次查](seo-data-api-pay-per-call.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/google-search-volume-vs-ai-prompt-volume/
