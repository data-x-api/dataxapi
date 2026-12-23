# 抖音、小红书、微信的官方开放平台各能拿到什么、拿不到什么、要什么资质

官方开放平台给的主要是**你自己的，或授权给你的账号的数据**，加上登录、发布、下单这类操作：自己的号、授权客户的号、广告计划、店铺订单，走官方接口。要看**没授权给你的账号**，比如搜竞品的笔记和视频、看别人的公众号文章，按三家现在公开的文档，普通应用没有直接开放（抖音的视频搜索可以单独申请）。这部分可以用 DataXAPI：搜一页抖音或小红书 $0.02，读一个公众号的一页文章 $0.02，不用资质。

核对日期：2026-12-23，依据是各平台自己的文档，出处在文末。

## 一张表看完

| 平台 | 普通开发者能拿到 | 要资质或单独申请 | 普通应用没有直接开放 |
|---|---|---|---|
| **抖音** 开放平台 | 抖音登录、用户授权 | 授权用户的粉丝画像、粉丝来源等，多数权限默认关闭，要在控制台申请；按关键词搜视频要“抖音视频垂搜（对外）”权限，获批后能用 | 没授权给你的账号的作品清单和后台数据 |
| **小红书** 开放平台 | 只有 `basic_info`：授权用户的昵称、头像、性别、地区 | 读笔记、发笔记、粉丝列表、话题笔记都在内测，只给获批的应用 | 按关键词搜笔记、看别人的笔记和数据 |
| **小红书** 商业开放平台（聚光、蒲公英） | — | 聚光：品牌、代理商或服务商，完成资质认证和首次充值；蒲公英：创建应用的品牌账号要近一年在蒲公英累计消耗 500 万元；技术服务商另有注册流程 | 没和你合作的博主的投放数据 |
| **小红书** 电商开放平台 | — | 店铺授权后：订单、商品、库存等，给 ERP、打单这类工具，或店铺自己的系统 | 别家店铺的数据 |
| **微信** 公众号 | 自己号的菜单、消息等基础接口 | 数据统计：认证后，自己号的。留言管理：要这个号有留言功能权限。发布：2025 年 7 月起不再给个人主体和未认证的号 | 别人公众号的文章和数据，公开文档里没看到这类接口 |
| **微信** 视频号 | — | 视频号小店、本地生活商家的订单和商品接口 | 我们查到的文档里没有读别人视频号作品的接口 |

## 抖音：先看你的用户肯不肯授权

- **谁能开发**：注册用户都能选“自研开发者”，要审核；给别的商家做工具的选“系统服务商”。
- **能拿到**：用户点了授权之后，他自己的粉丝来源、粉丝喜好、粉丝画像。这些权限默认关闭，要在控制台申请。
- **搜索**：官方有“抖音视频搜索”接口，传关键词、发布时间，返回视频；它要“抖音视频垂搜（对外）”权限，普通应用默认没有，要单独申请。
- **达人报价**：在星图，不在开放平台。星图后台没做资质认证时只能看 5 位达人；要批量查见[批量查达人报价](../guides/creator-rates-xingtu-pgy.md)。

## 小红书：有三个开放平台，别申请错

1. **开放平台**（`openaccount.xiaohongshu.com`）：做“用小红书登录”。2026 年 12 月 14 日更新的权限页上，已开放的只有 `basic_info`，读笔记是内测。
2. **商业开放平台**（`ad-market.xiaohongshu.com`）：给投放的品牌、代理商和服务商。聚光接口能管广告计划和报表；蒲公英接口有博主报价、投后数据、订单，品牌账号创建应用要近一年消耗 500 万元，技术服务商另有注册流程。
3. **电商开放平台**（`open.xiaohongshu.com`）：给店铺和做 ERP 的服务商，店铺授权后管订单和商品。

## 微信：只管你自己的号

- **数据统计接口**：认证的公众号都能用，取自己号的用户和图文数据，每天 8 点后查前一天的。
- **发布接口**：2025 年 7 月起，个人主体、企业未认证、不支持认证的账号没有调用权限。
- **留言管理接口**：管自己文章下的留言，公众号要先有留言功能权限，和认证是两件事。
- **读别人的公众号**：公开文档里没看到这类接口。订阅一批公众号的更新，见[公众号转 RSS、推飞书](../guides/wechat-to-rss-and-feishu.md)。

## 哪些事 DataXAPI 能做，哪些只在官方那边

| 你要做的事 | 在哪里 |
|---|---|
| 网站或 App 里放“抖音登录”“微信登录”“小红书登录” | 官方开放平台，DataXAPI 没有 |
| 自动发文章、发视频，回自己号下面的留言 | 官方接口。DataXAPI 只读公开数据，不能发布 |
| 看自己号的后台数据：粉丝来源、完播、阅读来源 | 官方接口或后台导出，DataXAPI 没有 |
| 投广告、管计划和报表 | 巨量引擎、小红书聚光的官方接口，DataXAPI 没有 |
| 店铺订单、库存 | 各家电商开放平台，DataXAPI 没有 |
| 搜竞品的笔记和视频，看一个词下面大家在发什么 | DataXAPI，一页 $0.02 |
| 盯一批不是自己的公众号、抖音号、小红书号 | DataXAPI，一个号一页 $0.002~$0.02 |
| 一次看好几个平台，或接给 AI 助手 | DataXAPI，一把 Key |

两种可以一起用：自己的号走官方，别人的公开内容走 DataXAPI。

## 跑一遍：官方要单独申请的关键词搜索

在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-answer-official)建一把 Key（新账户免费试用最多 333 次、共 $0.10，不用绑卡），然后：

```bash
export DATAXAPI_API_KEY=你的Key
curl -s -G "https://api.dataxapi.com/v1/douyin/videos/search" \
  --data-urlencode "query=便携咖啡机" \
  -d sort=popular -d published_within=half_year \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "X-Max-Price: 0.02" -H "X-Source: gh-answer-official"
```

返回（2026-12-23，一页 7 条，截了第 1 条的主要字段；价格在 `meta.billing`）：

```json
{
  "code": "ok",
  "data": {
    "items": [
      {
        "id": "7657544834965639561",
        "url": "https://www.douyin.com/video/7657544834965639561",
        "type": "video",
        "title": "199元的非增压便携咖啡机 灵兽Model Q无广测评",
        "published_at": "2026-07-01T13:04:53.000Z",
        "metrics": { "likes": 6877, "comments": 377, "shares": 307, "favorites": 601 }
      }
    ]
  },
  "page": { "has_more": true, "returned": 7 },
  "meta": { "capability": "douyin.videos.search", "billing": { "amount": "0.02", "currency": "USD" } }
}
```

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`douyin.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/search.md) | 按词搜抖音视频 | $0.02 |
| [`douyin.users.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/users/videos/list.md) | 一个抖音号的作品，一页 | $0.002 |
| [`xiaohongshu.notes.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/notes/search.md) | 按词搜小红书笔记 | $0.02 |
| [`xiaohongshu.users.notes.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/users/notes/list.md) | 一个小红书号的笔记，一页 | $0.02 |
| [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md) | 一个公众号的文章，一页 | $0.02 |

按真实用量算：每周搜 10 个词，抖音、小红书各一页，再看 20 个竞品公众号，一周 10 × 2 × $0.02 + 20 × $0.02 = $0.80，一个月（4 周）$3.20。

## 出处

2026-12-23 读取：

- 抖音：[用户类型和权限说明](https://developer.open-douyin.com/docs/resource/zh-CN/developer/introduction/type-and-permission)、[抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)
- 小红书：[授权范围](https://openaccount.xiaohongshu.com/docs/scope)（2026-12-14 更新）、[API 目录](https://openaccount.xiaohongshu.com/docs/api-reference)、[商业开放平台文档](https://ad-market.xiaohongshu.com/docs-center)、[电商开放平台](https://open.xiaohongshu.com/)
- 星图：[新客户入驻必读手册](https://www.xingtu.cn/help-center/demander/109046)（2026-12-11 更新）
- 微信：[发布能力](https://developers.weixin.qq.com/doc/subscription/guide/product/publish.html)、[数据统计](https://developers.weixin.qq.com/doc/subscription/guide/product/analysis_data/analysis_data.html)、[留言管理](https://developers.weixin.qq.com/doc/subscription/guide/product/comments.html)、[视频号文档](https://developers.weixin.qq.com/doc/channels/)

更多：[按任务找教程](../guides/README.md) · [蝉妈妈、千瓜这些工具有没有 API](chanmama-qiangua-newrank-feigua-huitun-api.md) · [快手、B 站、微博的开放平台对照](https://dataxapi.com/zh/compare/official-open-platform-vs-data-api/?ref=gh-answer-official)

DataXAPI 团队
