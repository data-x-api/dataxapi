# SEO 工具月费太贵：外链、排名、流量能不能按次查

能，DataXAPI 按次查，没有月费。域名权重和自然流量每次 $0.0075，外链每次 $0.015（20 条），排名关键词每次 $0.065（最多 100 个），网站总流量每次 $0.002。查几次付几次。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用域名一次查 Ahrefs 数据：权重（DR）、每月自然流量、流量价值、外链数和引用域名数 | [`ahrefs.domains.metrics`](../apis/ahrefs/domains/metrics.md) | $0.0075 / 次 |
| 用域名列出 Ahrefs 收录的、指向它的外链：来源网页、目标网页、标题、锚文本和来源域名的权重 | [`ahrefs.domains.backlinks.list`](../apis/ahrefs/domains/backlinks/list.md) | $0.015 / 次 |
| 用域名查它在 Google（默认美国，可换国家和语言）有排名的关键词：名次、月搜索量、难度、估算流量和落地页等 | [`seo.domains.ranked_keywords.list`](../apis/seo/domains/ranked_keywords/list.md) | $0.065 / 次 |
| 输入一个词和国家，拿到 Ahrefs 的相关词和大家常问的问题，附搜索量区间和难度档次，一次最多 40 个 | [`ahrefs.keywords.related`](../apis/ahrefs/keywords/related.md) | $0.0055 / 次 |
| 查你输入的这一个词在 Ahrefs 的准确数字：难度分（0 到 100）、月搜索量、每次点击出价等 | [`ahrefs.keywords.metrics`](../apis/ahrefs/keywords/metrics.md) | $0.008 / 次 |
| 用域名一次查 Semrush 的网站总览：权威度、自然搜索和广告的流量与关键词数、流量价值、外链和引用域名数等 | [`semrush.domains.metrics`](../apis/semrush/domains/metrics.md) | $0.008 / 次 |
| 查一个词的 Semrush 数据：月搜索量、难度、每次点击出价、广告竞争度和搜索意图等 | [`semrush.keywords.metrics`](../apis/semrush/keywords/metrics.md) | $0.008 / 次 |
| 用域名查一个网站的月访问量和近三个月走势、访客国家分布、全球排名、跳出率、停留时间，以及搜索、社交、AI 等渠道各占多少 | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | $0.002 / 次 |
| 用域名查一个网站的访客画像：男女占比、六个年龄段的分布，以及访客还常去哪些网站、关注什么话题和分类 | [`similarweb.sites.audience.get`](../apis/similarweb/sites/audience/get.md) | $0.002 / 次 |
| 用域名找和它同类的网站，一次最多 20 个，按相似度从高到低排：域名、相似度、分类、在主要国家的排名、访问量级和简介 | [`similarweb.sites.related`](../apis/similarweb/sites/related.md) | $0.002 / 次 |
| 一次查最多 1,000 个词在美国 Google 的月搜索量，附逐月数据 | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | $0.162 / 次 |
| 一次查最多 100 个词在 Google 的准确数字：月搜索量、难度（0 到 100）、每次点击出价等 | [`seo.keywords.metrics.list`](../apis/seo/keywords/metrics/list.md) | $0.045 / 次 |

出错、超时不收费。这里列了 12 个，参数和返回字段点接口编号看。

## 常查的几件事，各要多少钱？

下面是不订阅任何套餐、查一次的价格：

| 想知道什么 | 接口 | 每次返回 | 每次 |
| --- | --- | --- | --- |
| 一个网站的权重和自然流量 | [`ahrefs.domains.metrics`](../apis/ahrefs/domains/metrics.md) | 权重、月自然流量、流量价值、外链数、引用域名数 | $0.0075 |
| 谁链接了它 | [`ahrefs.domains.backlinks.list`](../apis/ahrefs/domains/backlinks/list.md) | 20 条外链，带锚文本和来源权重 | $0.015 |
| 它靠哪些词拿流量 | [`seo.domains.ranked_keywords.list`](../apis/seo/domains/ranked_keywords/list.md) | 最多 100 个词，带名次、搜索量、难度 | $0.065 |
| 网站总流量和渠道占比 | [`similarweb.sites.metrics`](../apis/similarweb/sites/metrics.md) | 月访问量、全球排名、跳出率、各渠道占比 | $0.002 |
| 外链来自哪些网站 | [`seo.backlinks.list`](../apis/seo/backlinks/list.md) | 最多 100 个网站，每个一条外链 | $0.05 |
| 哪些页面有搜索流量 | [`seo.domains.pages.list`](../apis/seo/domains/pages/list.md) | 最多 100 个页面，带月流量估算和排名词数 | $0.045 |
| 一批词的搜索量和难度 | [`seo.keywords.metrics.list`](../apis/seo/keywords/metrics/list.md) | 最多 100 个词，带难度、出价、意图、12 个月走势 | $0.045 |
| 一个词能拓展哪些长尾词 | [`seo.keywords.suggestions.list`](../apis/seo/keywords/suggestions/list.md) | 最多 100 个词，搜索量高的在前 | $0.045 |
| 一批词的月搜索量 | [`google_search.keywords.volume.get`](../apis/google_search/keywords/volume/get.md) | 最多 1,000 个词，带逐月数据 | $0.162 |

## Ahrefs、Semrush、Similarweb 的数据，各从哪个接口拿？

不用分别订阅，同一把 Key 都能查。三家量的东西不同，挑一家回答一类问题，别把两家的分数放在一起比：

| 数据 | 最适合问什么 | 接口 | 每次 |
| --- | --- | --- | --- |
| [Ahrefs](../apis/ahrefs.md) | 这个词好不好做，要多少个网站链接我 | `ahrefs.keywords.metrics`、`ahrefs.domains.metrics`、`ahrefs.domains.backlinks.list`、`ahrefs.keywords.related` | $0.0055 到 $0.015 |
| [Semrush](../apis/semrush.md) | 这个竞品靠自然搜索还是靠广告，主要是哪些词 | `semrush.domains.metrics`、`semrush.keywords.metrics` | $0.008 |
| [Similarweb](../apis/similarweb.md) | 这个网站有多少人访问，从哪来，是什么人 | `similarweb.sites.metrics`、`similarweb.sites.audience.get`、`similarweb.sites.related` | $0.002 |

## 每月查 10 个、100 个、1,000 个网站，账单多少？

每个网站四项各查一次：总流量、权重和自然流量、20 条外链、最多 100 个排名词。只查其中一两项就只付那一两项。拿你现在的月费和最后一列比，就知道该不该按次。

| 每月网站数 | 总流量 | 权重和自然流量 | 外链（各 20 条） | 排名词（各 100 个） | 四项合计 |
| --- | --- | --- | --- | --- | --- |
| 10 个 | $0.02 | $0.075 | $0.15 | $0.65 | **$0.895** |
| 100 个 | $0.2 | $0.75 | $1.5 | $6.5 | **$8.95** |
| 1,000 个 | $2.00 | $7.5 | $15.00 | $65.00 | **$89.5** |

## 外链查回来是什么样？

每条有五样：来源页、指向的页、锚文本、来源页标题、来源域名的权重。例如 12 月 22 日查 etsy.com，前几条里有 inc.com 的一篇报道（权重 91），锚文本是 For sellers based in the United States，指向 Etsy 的费用页；还有 coursera.org 的一篇联盟营销文章（权重 91），指向 Etsy 的联盟页。每次返回 20 条，外链总数在 `ahrefs.domains.metrics` 里看。

## 接进 AI 里怎么用？

把 DataXAPI 的 MCP 接进 Claude、ChatGPT 或 Cursor，说一句：“查 example.com 和 example.org 的权重、自然流量和前 100 个排名词，找出对方有、我没有的词，按搜索量排序，花费不超过 $0.2。” 它会自己调上面这些接口，再把结果合成一张表。

## 查一个竞品，一般怎么查？

四步，合计 $0.0895：先看总流量和渠道，判断它靠不靠搜索；再看权重和自然流量；搜索占比高就拉前 100 个排名词，看哪些你也能做；最后看外链从哪来，挑能要到的。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Ahrefs 域名权重与自然流量，$0.0075 / 次
npx dataxapi call ahrefs.domains.metrics 'domain=example.org'

# Ahrefs 域名外链列表，$0.015 / 次
npx dataxapi call ahrefs.domains.backlinks.list 'domain=example.org'

# 网站排名关键词，$0.065 / 次
npx dataxapi call seo.domains.ranked_keywords.list 'domain=example.org'

# 网站排名关键词连取 5 页，花到上限就停，存成文件
npx dataxapi call seo.domains.ranked_keywords.list 'domain=example.org' --pages 5 --max-spend 0.325 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/ahrefs/domains/backlinks/list" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`ahrefs.domains.backlinks.list` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "c792bf88-e672-4852-83cb-29c005251b7f",
  "data": {
    "items": [
      {
        "source_url": "https://guides.example.org/websites",
        "target_url": "https://example.org/",
        "title": "How to document a website",
        "anchor": "example domain",
        "domain_rating": 94
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "ahrefs.domains.backlinks.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "source_domain": "capability",
      "links_from_domain": "capability",
      "source_rank": "capability",
      "page_rank": "capability",
      "dofollow": "capability",
      "link_type": "capability",
      "spam_score": "capability",
      "first_seen_at": "capability",
      "last_seen_at": "capability",
      "source_lang": "capability",
      "source_region": "capability"
    },
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [查网站流量用什么 API？总访问量和自然搜索流量的区别](website-traffic-api.md)
- [一个词在 Google 被搜多少次，在 AI 里被问多少次？](google-search-volume-vs-ai-prompt-volume.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/seo-data-api-pay-per-call/
