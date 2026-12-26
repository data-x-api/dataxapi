# 热点与选题：现在什么在涨？

热点与选题能在 8 个平台上跑：示例这一轮调 3 次，最多花 $0.006。

取选定平台各自的热榜（默认的那个榜），排成一张带平台列的表：名次、热点词、热度。每个平台是一次计费的调用。

**抖音热搜榜**

| 名次 | 热点 | 热度 |
| --- | --- | --- |
| 1 | 郑钦文首进中网女单决赛 | 11,445,741 |
| 2 | WTT中国大满贯国乒女双夺冠 | 11,256,820 |
| 4 | 全抖音都在追Vibe知识大赏 | 10,890,794 |

真实返回，2026-10-10 录制，节选；账号、店铺和广告主的名字已隐去。 [抖音热榜](../apis/douyin/trends/list.md)

对你的 AI 说：

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。帮我装上 DataXAPI 的 Skill trending-topics：https://dataxapi.com/skills/trending-topics.zip

[下载技能包](https://dataxapi.com/skills/trending-topics.zip) · 一个 .zip，里面是一份 SKILL.md。它靠 `dataxapi` 命令行来跑。

- 示例这一轮：$0.006 (最多这么多。失败的调用不收费)
- 调用次数：3 (用示例输入时)
- 硬上限：8 次调用, 任何一轮都不会开得比 $0.06 高

## 可以这样问

- 现在抖音、微博、B站上什么在涨？
- 把 X 和 Reddit 今天的热点给我，再给一个户外品牌出三个选题。
- 现在有哪些话题同时上了好几个平台的热榜？

## 它会做什么

一共四步。只有第二步调接口，所以只有第二步花钱。

1. 先看计划：不花钱，也不用 Key：这一轮最多调几次、最多花多少。

```bash
dataxapi run trends platforms=douyin,weibo,bilibili --plan
```

2. 按这个上限去跑：每一行是示例这一轮里的一个接口，按它的标价算。

|  |  |  |
| --- | --- | --- |
| [抖音热榜](../apis/douyin/trends/list.md) `GET /v1/douyin/trends/list` | 1 × $0.002 | $0.002 |
| [微博热搜榜](../apis/weibo/trends/list.md) `GET /v1/weibo/trends/list` | 1 × $0.002 | $0.002 |
| [B站热搜榜](../apis/bilibili/trends/list.md) `GET /v1/bilibili/trends/list` | 1 × $0.002 | $0.002 |

3 次调用 · 最多 $0.006. 失败的调用不扣费。花费到了上限，这一轮就停，不会多花。

```bash
dataxapi run trends platforms=douyin,weibo,bilibili --yes --max-spend 0.006 --out trends.csv
```

3. 把结果排成一张表：4 列，各平台相同；某个平台给不了的列是空的。这一步不调接口，不花钱。

4. 你的 AI 读这张表，再回答你：表里的数据说明什么，由你的 AI 来讲。回答的最后写明数据来源和取数时间。

## 你会拿到什么

一张示例表：列和真实结果一样，名字和数字只作演示。

| 平台 | 名次 | 热点 | 热度 |
| --- | --- | --- | --- |
| douyin | 1 | 秋天的第一场露营 | 11872340 |
| weibo | 1 | 返程高峰 | 2384112 |
| bilibili | 1 | 十月新番开播 | 894021 |

全部 4 列：`platform` (平台)、`rank` (名次)、`name` (热点)、`heat` (热度)

## 真实跑一轮拿到了什么

2026-10-13 实跑一次：抖音、微博、B站、知乎各取一次默认热榜。

- 抖音 51 条、微博 50 条、B站 50 条、知乎 30 条，排成 181 行。
- 181 行都有热点词和热度，180 行有名次：抖音榜上那 1 条置顶不排名次。
- 四个平台的热度各按自己的口径算，跨平台比较时先看名次。

## 想定期拿：用接口定时跑

不用每次都问 AI：把下面这个接口交给定时任务，每小时整点一次，结果按日期存成文件。

[微博热搜榜](../apis/weibo/trends/list.md) `GET /v1/weibo/trends/list` · $0.002

微博热搜每次约 50 条、最多 51 条；每小时存一份，就能记下一个词第一次和最后一次出现在快照里的时间、一共出现了几次；两次快照之间的变化看不到。

```bash
# crontab -e 打开后先加一行 Key（只放在你自己的机器上）
DATAXAPI_API_KEY=<你的 Key>
# 每小时整点一次，按时间存一份
0 * * * * curl -sG "https://api.dataxapi.com/v1/weibo/trends/list" --data-urlencode "board=hot_search" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/weibo-hot-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

按现在的价格每次 $0.002，失败不扣费。每小时整点一次，30 天最多 720 次，按现价约 $1.44。

接口页上有完整的参数、一份真实返回（人名、正文换成了示例）和分页说明。

## 它需要你给什么

|  |  |  | 示例 |
| --- | --- | --- | --- |
| `platforms` | 平台，最多 8 个 | 要看的平台，最多 8 个 | `douyin, weibo, bilibili` |

## 最近一次实跑

- 日期：2026-10-13
- 平台：抖音、微博、B站、知乎
- 调用：4
- 扣费：$0.006
- 行数：181
- 数据：平台实时数据

## 相关

它是这件事的现成 Skill： [热点和选题](https://dataxapi.com/zh/solutions/trends/?ref=gh-answers)

这件事的其他 Skills：[爆款拆解](viral.md)、[视频转文字](transcripts.md)、[博主视频转文字](creator-transcripts.md)

它用到的 8 个接口：[B站热搜榜](../apis/bilibili/trends/list.md) ($0.002)、[抖音热榜](../apis/douyin/trends/list.md) ($0.002)、[快手热榜](../apis/kuaishou/trends/list.md) ($0.002)、[Reddit 趋势搜索词](../apis/reddit/trends/list.md) ($0.002)、[微博热搜榜](../apis/weibo/trends/list.md) ($0.002)、[X 趋势榜](../apis/x/trends/list.md) ($0.009)、[小红书热点](../apis/xiaohongshu/trends/list.md) ($0.02)、[知乎热榜](../apis/zhihu/trends/list.md) ($0.002)

能跑的平台：[B站 API](../apis/bilibili.md)、[抖音 API](../apis/douyin.md)、[快手 API](../apis/kuaishou.md)、[Reddit API](../apis/reddit.md)、[微博 API](../apis/weibo.md)、[X（推特）API](../apis/x.md)、[小红书 API](../apis/xiaohongshu.md)、[知乎 API](../apis/zhihu.md)

---

按目录修订号 bcc5f20474afd972、价目版本 169生成。 [网页版](https://dataxapi.com/zh/skills/trends/?ref=gh-answers)
