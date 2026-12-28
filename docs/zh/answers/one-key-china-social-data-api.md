# 一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选

选聚合接口看四件事：平台全不全、返回格式是否统一、怎么计费、能不能接进 AI。DataXAPI 一把 Key 调小红书、抖音、公众号、视频号、搜一搜、B站、快手、微博、知乎和海外平台，共 500 多个接口，返回同一种格式，按次计费，可以接进 Claude、Cursor、ChatGPT。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排 | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 / 次 |
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么要一个 Key？

每个平台单独接，要分别申请、分别续费、分别处理字段名和报错，换一个平台就要重写一遍解析。一个 Key、一种格式，换平台只改路径里的一个词：作者都在 `author`，互动数都在 `metrics`，翻页都用 `page.next_cursor`。

## 怎么选：看这几项

下表是 DataXAPI 在每一项上的情况，可以拿去对照其他服务。

| 看什么 | 为什么要紧 | DataXAPI |
| --- | --- | --- |
| 国内平台全不全 | 公众号、视频号、搜一搜、蒲公英、星图最难找 | 都有：公众号 10 、视频号十几、小红书 30 多、抖音 50 多个接口 |
| 返回格式 | 格式统一，代码和 AI 都少出错 | 所有接口同一种外层和对象 |
| 计费 | 失败扣不扣钱、有没有月费 | 按次付费，没有订阅，失败不收费；试用金 $0.1，次数按接口单价算 |
| 能不能接 AI | 让 AI 自己找接口、自己调 | 远程 MCP，Claude、Cursor、ChatGPT 都能用；也有 Skills 和命令行 |
| 要不要平台账号 | 用自己的号会被限制 | 不要，只读公开数据 |

## 一个例子：同一件事查三个平台

查“防晒霜”：小红书搜 1 页 $0.02、抖音搜 1 页 $0.02、搜一搜 1 页 $0.02，共 3 次 $0.06，返回的都是同一种内容对象，可以直接拼成一张表。

## 拿来做正式项目之前，先核对什么？

三件事：一次调用给几条、数据是什么时候取的、你的用法能不能商用。

**算账看条数，别只看单价。** 同样按次收费，一次给的条数能差好几倍。下表是 2026 年 12 月 23 日各调一次的结果，最后一列按这次的条数算。

**稳不稳，自己能查。** 每次返回都带 `meta.fetched_at`，写着这条数据是什么时候取的；各接口现在能不能用，看[状态页](https://dataxapi.com/zh/status/?ref=gh-answers)。上线前拿你真正要用的 20 个账号，早晚各跑一次，看要用的字段齐不齐。

**能不能商用，看你拿来做什么。** DataXAPI 只读公开数据，不用你的平台账号。做内部分析、选题、舆情，你的号不受影响；要对外展示别人的原文、图片，或涉及个人信息，先按当地法律和平台规则确认。

想先看一次从搜索到结论的完整真跑、每一步花多少，看[微博这一页](weibo-data-apis.md)里的联名复盘。

| 取什么 | 一次回来 | 凑够 100 条 |
| --- | --- | --- |
| [小红书热门笔记榜](../apis/xiaohongshu/pgy/notes/trending.md) | 34 篇，$0.04 | 调 3 次，$0.12 |
| [抖音星图达人搜索](../apis/douyin/xingtu/creators/search.md) | 20 位，$0.004 | 调 5 次，$0.02 |
| [抖音关键词热门视频](../apis/douyin/index/videos/search.md) | 20 条，$0.002 | 调 5 次，$0.01 |
| [抖音商品搜索](../apis/douyin/shop/products/search.md) | 10 件，$0.025 | 调 10 次，$0.25 |
| [快手热卖榜](../apis/kuaishou/shop/products/trending.md) | 50 件，$0.002 | 调 2 次，$0.004 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 微信搜一搜综合搜索，$0.02 / 次
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](social-listening-api-china.md)
- [社媒数据接口给 AI 用要多少 token？每个接口逐个实测](social-media-api-token-benchmark.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/one-key-china-social-data-api/
