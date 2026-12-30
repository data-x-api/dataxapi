# 怎么用关键词查爆款内容排行？抖音、小红书按点赞排，视频号按最热排（API）

1 次搜索取一页：抖音 douyin.videos.search 加 sort=popular 按最多点赞排（$0.02），小红书 xiaohongshu.notes.search 能按最多点赞、最多评论、最多收藏排（$0.02），视频号 wechat_channels.videos.search 能按最热排（$0.02），都能只看一天、一周或半年内发布的。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页视频号视频，可按相关、最新或最热排、按发布时间筛：文案、发布账号的名称和头像、发布时间等 | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 / 次 |
| 取蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，看整榜或只看和某个词有关的，近 3等 | [`xiaohongshu.pgy.notes.trending`](../apis/xiaohongshu/pgy/notes/trending.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 参数怎么填？

抖音的 `popular` 加 `day`（一天内最多点赞）平台不直接给：这时按默认排序取一天内的一页，再只在这一页里按点赞从高到低重排，不是全平台一天内的点赞排名；`popular` 加 `week` 或 `half_year` 是平台自己的最多点赞排序。“最热 + 时间范围”对有些词会一直取不到，这时去掉 `published_within`，或者把排序换成 `relevance`。

想要带阅读数的榜，小红书蒲公英内容广场 `xiaohongshu.pgy.notes.trending` 按词看近 3、7、14、30 天的热门笔记，每条有阅读、点赞、收藏、评论和博主粉丝数，$0.04 一页。

| 接口 | 排序 `sort` | 时间 `published_within` |
| --- | --- | --- |
| `douyin.videos.search` | `popular` 最多点赞，`latest` 最新 | `day`、`week`、`half_year` |
| `xiaohongshu.notes.search` | `popular` 最多点赞，`most_comments` 最多评论，`most_favorites` 最多收藏 | `day`、`week`、`half_year`；`type` 可只要 `video` 或 `image` |
| `wechat_channels.videos.search` | `popular` 最热，`latest` 最新 | `day`、`week`、`half_year` |

## 只要粉丝少却火了的：一行命令出榜

按点赞排，前面多半是大号，照着做也难火。想看小号做出来的，用我们开源的 [viral-video-finder](https://github.com/data-x-api/viral-video-finder)：给一个词，它去小红书、抖音找，按“赞是粉丝的几倍”排，看不出和这个词有关的单独放在最后，存成 CSV，另有一份能直接交给 AI 的 `.md`。

先报价，输入 y 才开始：

```bash
uvx viral-video-finder 露营
```

2026 年 12 月 26 日真跑“露营”：看了 93 条，11 条切题的粉丝不到 1 万、点赞不少于粉丝数，花了 $0.162，从头跑完 13 秒。只有注册送的 $0.1 也能跑，会先取一部分：同一天试过，看了 48 条，切题的 8 条，花了 $0.082。排第一的作者 1,765 个粉丝，那条 525,019 个赞。小红书按笔记全文找词，另有 14 条标题里看不出和露营有关，单独放在最后；加 `--strict` 只留标题、文案或话题里写着这个词的。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜‘便携咖啡机’，抖音和小红书各取最近一周点赞最多的 20 条，合成一张表，按点赞排”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 微信搜一搜视频号视频搜索，$0.02 / 次
npx dataxapi call wechat_channels.videos.search 'query=露营装备推荐'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`douyin.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- [DataXAPI 可靠吗、靠谱吗？能自己核对的事实](is-dataxapi-reliable.md)
- [用数据接口会封我的小红书、抖音账号吗](will-data-api-get-my-account-banned.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/keyword-viral-content-ranking-api/
