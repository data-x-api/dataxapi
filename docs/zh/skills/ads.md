# 广告素材拆解：对手在投什么？

广告素材拆解能在 3 个平台上跑：示例这一轮调 2 次，最多花 $0.004。

在选定的几个广告库里各搜这个品牌或关键词的广告，排成一张带平台列的表：广告主、标题、文案、形式、投放起止时间、链接。每个广告库每页是一次计费的调用。

**在 Meta 广告库搜一个 AI 助手的名字**

| 广告标题 | 形式 | 首次投放 | 最近投放 |
| --- | --- | --- | --- |
| Enroll for free | 图片 | 2026-08-26 | 2026-10-12 |
| …40CM FHD 144Hz Gaming Laptop… | 图片 | 2026-10-07 | 2026-10-12 |
| …2-in-1, Intel Core Ultra 7 258V… | 图片 | 2026-10-07 | 2026-10-12 |

真实返回，2026-10-12 录制，节选；账号、店铺和广告主的名字已隐去。 [Meta 广告库搜索](../apis/meta/ads/search.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill ad-library-research：https://dataxapi.com/skills/ad-library-research.zip

[下载技能包](https://dataxapi.com/skills/ad-library-research.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.004 (最多这么多。失败的调用不收费)
- 调用次数：2 (用示例输入时)
- 硬上限：9 次调用, 任何一轮都不会开得比 $0.05 高

## 可以这样问

- 现在 Meta 和 TikTok 上，“running shoes”都有哪些广告在投？
- 把这个竞品品牌在 Meta 广告库里的广告给我，投得最久的排前面。
- 在 LinkedIn 广告库里搜我们这个品类，把素材按形式归类。

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run ads platforms=meta,tiktok 'query=running shoes' pages=1 --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [Meta 广告库搜索](../apis/meta/ads/search.md) `GET /v1/meta/ads/search` | 1 × $0.002 | $0.002 |
| [TikTok 广告库搜索](../apis/tiktok/ads/search.md) `GET /v1/tiktok/ads/search` | 1 × $0.002 | $0.002 |

2 次调用 · 最多 $0.004. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run ads platforms=meta,tiktok 'query=running shoes' pages=1 --yes --max-spend 0.004 --out ads.csv
```

3. 把结果排成一张表：9 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 平台 | 广告主 | 标题 | 形式 | 最早投放 | 最近投放 |
| --- | --- | --- | --- | --- | --- |
| meta | 轻行跑鞋 | 又轻了 40 克 | video | 2026-09-02T00:00:00Z | 2026-10-12T00:00:00Z |
| meta | 北径跑步 | 日常训练鞋，重新设计 | image | 2026-09-28T00:00:00Z | 2026-10-12T00:00:00Z |
| tiktok | 轻行跑鞋 | 绕远路跑回家 | video | 2026-10-01T00:00:00Z | 2026-10-11T00:00:00Z |

全部 9 列：`platform` (平台)、`ad_id` (广告编号)、`advertiser` (广告主)、`title` (标题)、`text` (文案)、`format` (形式)、`first_shown_at` (最早投放)、`last_shown_at` (最近投放)、`url` (链接)

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platforms` | 平台，最多 3 个 | 要搜的广告库，最多 3 个 | `meta, tiktok` |
| `query` | 文本 | 品牌名或关键词 | `running shoes` |
| `pages` | 整数 | 每个广告库最多取几页，每页是一次计费的调用。1 到 3。默认：1 | `1` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：Meta 广告库、LinkedIn、TikTok
- 调用：3
- 扣费：$0.0045
- 行数：65
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [广告素材情报](https://dataxapi.com/zh/solutions/ads/?ref=gh-answers)

它用到的 3 个接口：[LinkedIn 广告库搜索](../apis/linkedin/ads/search.md) ($0.002)、[Meta 广告库搜索](../apis/meta/ads/search.md) ($0.002)、[TikTok 广告库搜索](../apis/tiktok/ads/search.md) ($0.002)

能跑的平台：[LinkedIn API](../apis/linkedin.md)、[Meta 广告库 API](../apis/meta.md)、[TikTok API](../apis/tiktok.md)

---

按目录修订号 2ab257e9aaf88344、价目版本 161生成。 [网页版](https://dataxapi.com/zh/skills/ads/?ref=gh-answers)
