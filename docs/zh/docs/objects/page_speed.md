# Page speed and Lighthouse report（网页速度与 Lighthouse 体检）对象

Page speed and Lighthouse report（网页速度与 Lighthouse 体检）对象有 22 个字段，由网页的 1 个接口返回。每次调用 $0.0100。它是预览结构，之后可能调整。

给机器读：[page_speed schema](https://dataxapi.com/openapi.json#/components/schemas/page_speed)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `url` | 链接 | `compact` | 测的网址 |
| `final_url` | 链接 | `compact` | 网站跳转后的实际地址 |
| `device` | 文本 | `compact` | 按手机还是电脑测的：`mobile`、`desktop` |
| `performance_score` | 整数 | `compact` | 性能分，0 到 100 |
| `seo_score` | 整数 | `compact` | SEO 分，0 到 100 |
| `accessibility_score` | 整数 | `compact` | 无障碍分，0 到 100 |
| `best_practices_score` | 整数 | `compact` | 最佳实践分，0 到 100 |
| `lcp_ms` | 整数 | `compact` | 最大内容绘制（LCP）：主要内容多久显示出来，2500 以内算好，毫秒 |
| `cls` | 数字 | `compact` | 累积布局偏移（CLS）：页面跳动的程度，0.1 以内算好 |
| `tbt_ms` | 整数 | `compact` | 总阻塞时间（TBT）：页面卡住不响应多久，200 以内算好，毫秒 |
| `fcp_ms` | 整数 | `compact` | 首次内容绘制（FCP）：多久出现第一块内容，毫秒 |
| `speed_index_ms` | 整数 | `compact` | 速度指数（Speed Index）：内容铺满屏幕的快慢，毫秒 |
| `interactive_ms` | 整数 | `compact` | 可交互时间（TTI），毫秒 |
| `server_response_ms` | 整数 | `compact` | 服务器响应时间，毫秒 |
| `page_weight_bytes` | 整数 | `compact` | 整个网页要下载多少字节 |
| `failed_audits` | 对象列表 | `compact` | 没过的检查，全过为空列表 |
| `failed_audits[].audit` | 文本 | `compact` | 检查项的代号，和 Lighthouse 一致 |
| `failed_audits[].category` | 文本 | `compact` | 属于哪一类：`performance`、`seo`、`accessibility`、`best_practices` |
| `failed_audits[].problem` | 文本 | `compact` | 问题是什么，Lighthouse 的英文原话 |
| `failed_audits[].score` | 整数 | `compact` | 这一项的得分，0 到 100 |
| `failed_audits[].detail` | 文本 | `compact` | 具体数字，如能省多少流量；没有为 null |
| `lighthouse_version` | 文本 | `standard` | Lighthouse 版本 |
| `tested_at` | 时间 | `compact` | 测试时间 |

## 返回 Page speed and Lighthouse report（网页速度与 Lighthouse 体检）的接口

### 网页

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get.md) | `POST /v1/web/pages/speed/get` | 网页速度与 Lighthouse 体检 | $0.0100 / 次 |

## 示例

`web.pages.speed.get` 返回的一条，录制于 2026-12-26 13:48 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "url": "https://example.org/",
  "final_url": "https://example.org/",
  "device": "mobile",
  "performance_score": 88,
  "seo_score": 92,
  "accessibility_score": 76,
  "best_practices_score": 100,
  "lcp_ms": 3611,
  "cls": 0.027,
  "tbt_ms": 9,
  "fcp_ms": 2132,
  "speed_index_ms": 2132,
  "interactive_ms": 3611,
  "server_response_ms": 13,
  "page_weight_bytes": 543453,
  "failed_audits": [
    {
      "audit": "cache-insight",
      "category": "performance",
      "problem": "Use efficient cache lifetimes",
      "score": 0,
      "detail": "Est savings of 94 KiB"
    },
    {
      "audit": "font-display-insight",
      "category": "performance",
      "problem": "Font display",
      "score": 50,
      "detail": "Est savings of 20 ms"
    },
    // … 另有 15 条
  ],
  "lighthouse_version": "13.4.0",
  "tested_at": "2026-12-26T13:48:32.081Z"
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/web/pages/speed/get.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/page_speed/)
