# Page SEO audit（网页 SEO 体检）对象

Page SEO audit（网页 SEO 体检）对象有 22 个字段，由网页的 1 个接口返回。每次调用 $0.0010。它是预览结构，之后可能调整。

给机器读：[page_audit schema](https://dataxapi.com/openapi.json#/components/schemas/page_audit)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `url` | 链接 | `compact` | 体检的网址 |
| `final_url` | 链接 | `compact` | 网站跳转后的实际地址 |
| `score` | 数字 | `compact` | SEO 总分，0 到 100 |
| `status_code` | 整数 | `compact` | 网页返回的状态码 |
| `title` | 文本 | `compact` | 网页标题 |
| `title_length` | 整数 | `compact` | 标题有多少个字符 |
| `description` | 文本 | `compact` | 网页描述（meta description），没写为 null |
| `description_length` | 整数 | `compact` | 描述有多少个字符 |
| `canonical` | 链接 | `compact` | 规范网址（canonical），没写为 null |
| `headings` | 对象列表 | `compact` | 各级标题 |
| `headings[].level` | 整数 | `compact` | 几级标题，1 到 6 |
| `headings[].texts` | 文本列表 | `compact` | 这一级的标题文字 |
| `words` | 整数 | `compact` | 正文有多少个词；中文没有空格，看 characters 更准 |
| `characters` | 整数 | `compact` | 正文有多少个字符 |
| `internal_links` | 整数 | `compact` | 站内链接数 |
| `external_links` | 整数 | `compact` | 站外链接数 |
| `images` | 整数 | `compact` | 图片数 |
| `size_bytes` | 整数 | `compact` | 网页 HTML 的大小，字节 |
| `load_ms` | 整数 | `compact` | 取回这份 HTML 用了多少毫秒 |
| `failed_checks` | 对象列表 | `compact` | 没过的检查，全过为空列表 |
| `failed_checks[].check` | 文本 | `compact` | 检查项的代号：`not_https`、`no_title`、`title_too_long`、`title_too_short`、`duplicate_title_tag`、`title_unrelated`、`no_description`、`description_unrelated`、`duplicate_meta_tags`、`no_h1`、`no_image_alt`、`no_image_title`、`no_favicon`、`too_little_text`、`too_much_text`、`low_text_share`、`high_text_share`、`hard_to_read`、`placeholder_text`、`slow_load`、`slow_server`、`render_blocking`、`not_compressed`、`page_too_small`、`page_too_large`、`over_3mb`、`no_doctype`、`no_charset`、`deprecated_tags`、`meta_refresh`、`links_to_http`、`uses_flash`、`uses_frames`、`url_not_friendly` |
| `failed_checks[].problem` | 文本 | `compact` | 问题是什么，英文 |
| `failed_checks[].problem_zh` | 文本 | `compact` | 问题是什么，中文 |
| `checked_at` | 时间 | `compact` | 体检时间 |

## 返回 Page SEO audit（网页 SEO 体检）的接口

### 网页

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get.md) | `GET /v1/web/pages/audit/get` | 网页 SEO 体检 | $0.0010 / 次 |

## 示例

`web.pages.audit.get` 返回的一条，录制于 2026-12-26 13:48 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "url": "https://example.org/",
  "final_url": "https://example.org/",
  "score": 98.17,
  "status_code": 200,
  "title": "Example Domain Guides",
  "title_length": 21,
  "description": "How to use example domains in documents and in tests",
  "description_length": 52,
  "canonical": null,
  "headings": [
    {
      "level": 1,
      "texts": [
        "Example domains",
        "When to use one",
        // … 另有 3 条
      ]
    },
    {
      "level": 2,
      "texts": [
        "Example domains",
        "When to use one",
        // … 另有 7 条
      ]
    }
  ],
  "words": 516,
  "characters": 3382,
  "internal_links": 66,
  "external_links": 66,
  "images": 1,
  "size_bytes": 51970,
  "load_ms": 25,
  "failed_checks": [
    {
      "check": "title_too_short",
      "problem": "The title is too short",
      "problem_zh": "标题太短"
    },
    {
      "check": "no_image_title",
      "problem": "Images without a title attribute",
      "problem_zh": "有图片没写 title 属性"
    },
    // … 另有 2 条
  ],
  "checked_at": "2026-12-26T13:48:30.000Z"
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/web/pages/audit/get.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/page_audit/)
