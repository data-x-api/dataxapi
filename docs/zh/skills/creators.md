# 找号与达人筛选：这个品类该找谁？

找号与达人筛选能在 12 个平台上跑：示例这一轮调 2 次，最多花 $0.004。

在选定的几个平台上各搜一页账号，排成一张带平台列的表：账号名、简介、粉丝数、发布数。每个平台是一次计费的调用。报价和粉丝画像只有星图和蒲公英有，不在这张表里。

**在抖音搜「博物馆」账号**

| 账号 | 粉丝 | 作品 |
| --- | --- | --- |
| 账号 1 | 5,566,247 | 488 |
| 账号 2 | 10,857,348 | 1,721 |
| 账号 3 | 7,468,443 | 161 |

真实返回，2026-10-12 录制，节选；账号、店铺和广告主的名字已隐去。 [抖音用户搜索](../apis/douyin/users/search.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill influencer-search：https://dataxapi.com/skills/influencer-search.zip

[下载技能包](https://dataxapi.com/skills/influencer-search.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.004 (最多这么多。失败的调用不收费)
- 调用次数：2 (用示例输入时)
- 硬上限：5 次调用, 任何一轮都不会开得比 $0.1 高

## 可以这样问

- 抖音和 TikTok 上，咖啡这个品类该找哪些号合作？
- 在小红书和 Instagram 上找护肤达人，带上粉丝数。
- 在 YouTube 上搜“home gym”相关的账号，给我一份初筛名单。

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run creators platforms=douyin,tiktok 'query=咖啡' --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [抖音用户搜索](../apis/douyin/users/search.md) `GET /v1/douyin/users/search` | 1 × $0.002 | $0.002 |
| [TikTok 用户搜索](../apis/tiktok/users/search.md) `GET /v1/tiktok/users/search` | 1 × $0.002 | $0.002 |

2 次调用 · 最多 $0.004. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run creators platforms=douyin,tiktok 'query=咖啡' --yes --max-spend 0.004 --out creators.csv
```

3. 把结果排成一张表：9 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 平台 | 账号名 | 名称 | 简介 | 粉丝数 | 发布数 |
| --- | --- | --- | --- | --- | --- |
| douyin | kafei_laozhou | 老周的咖啡日常 | 每天一杯手冲，器具测评 | 386200 | 512 |
| douyin | beanlab | 豆子实验室 | 烘焙师，讲产地和处理法 | 129800 | 274 |
| tiktok | trailbrew | Trail Brew | Coffee you can carry. | 218400 | 342 |

全部 9 列：`platform` (平台)、`account_id` (账号编号)、`username` (账号名)、`name` (名称)、`url` (链接)、`bio` (简介)、`verified` (是否认证)、`followers` (粉丝数)、`posts` (发布数)

## 真实跑一轮拿到了什么

2026-10-13 实跑一次：搜“coffee”，抖音、YouTube、TikTok 各一次调用。

- 抖音 27 个账号、YouTube 20 个、TikTok 30 个，排成 77 行。
- 77 行都有显示名和主页链接，75 行有粉丝数，57 行有作品数：先按粉丝数筛一遍。
- 48 行带用户名，16 行带简介，20 行标了是否认证。

## 想定期拿：用接口定时跑

不用每次都问 AI：把下面这个接口交给定时任务，每周一 9:00 一次，结果按日期存成文件。

[抖音用户搜索](../apis/douyin/users/search.md) `GET /v1/douyin/users/search` · $0.002

每周搜一次同一个词，和上周的名单按账号编号一比，多出来的就是这周第一页里新出现的账号，再看它们的粉丝数决定要不要细看。

```bash
# crontab -e 打开后先加一行 Key（只放在你自己的机器上）
DATAXAPI_API_KEY=<你的 Key>
# 每周一 9:00 一次，按时间存一份
0 9 * * 1 curl -sG "https://api.dataxapi.com/v1/douyin/users/search" --data-urlencode "query=咖啡" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/douyin-creators-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

按现在的价格每次 $0.002，失败不扣费。每周一 9:00 一次，30 天最多 5 次，按现价约 $0.01。

接口页上有完整的参数、一份真实返回（人名、正文换成了示例）和分页说明。

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platforms` | 平台，最多 5 个 | 要搜的平台，最多 5 个 | `douyin, tiktok` |
| `query` | 文本 | 品类或关键词 | `咖啡` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：抖音、YouTube、TikTok
- 调用：3
- 扣费：$0.0045
- 行数：77
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [达人筛选和评估](https://dataxapi.com/zh/solutions/creators/?ref=gh-answers)

它用到的 12 个接口：[抖音用户搜索](../apis/douyin/users/search.md) ($0.002)、[Instagram 用户搜索](../apis/instagram/users/search.md) ($0.004)、[快手用户搜索](../apis/kuaishou/users/search.md) ($0.02)、[TikTok 用户搜索](../apis/tiktok/users/search.md) ($0.002)、[微信公众号实时查找](../apis/wechat/accounts/search.md) ($0.02)、[微信视频号账号搜索](../apis/wechat_channels/users/search.md) ($0.06)、[微信公众号账号搜索](../apis/wechat_mp/accounts/search.md) ($0.05635 / 条)、[微博用户搜索](../apis/weibo/users/search.md) ($0.002)、[X 用户搜索](../apis/x/users/search.md) ($0.0004 / 条)、[小红书用户搜索](../apis/xiaohongshu/users/search.md) ($0.02)、[YouTube 频道搜索](../apis/youtube/channels/search.md) ($0.002)、[知乎用户搜索](../apis/zhihu/users/search.md) ($0.002)

能跑的平台：[抖音 API](../apis/douyin.md)、[Instagram API](../apis/instagram.md)、[快手 API](../apis/kuaishou.md)、[TikTok API](../apis/tiktok.md)、[微信搜一搜 API](../apis/wechat.md)、[微信视频号 API](../apis/wechat_channels.md)、[微信公众号 API](../apis/wechat_mp.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[YouTube API](../apis/youtube.md)、[知乎 API](../apis/zhihu.md)

---

按目录修订号 bcc5f20474afd972、价目版本 169生成。 [网页版](https://dataxapi.com/zh/skills/creators/?ref=gh-answers)
