# 热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数

取平台此刻的热榜，或一个词每天的热度：DataXAPI 有 26 个这样的接口，覆盖 10 个平台，一次 $0.002 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来做跨平台热点表、选题、看一个词是涨是跌。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| 抖音 | [抖音巨量算数品牌指数趋势](../apis/douyin/index/brands/history.md) | `douyin.index.brands.history` | $0.002 / 次 |
| 抖音 | [抖音巨量算数品牌指数对比](../apis/douyin/index/brands/metrics.md) | `douyin.index.brands.metrics` | $0.002 / 次 |
| 抖音 | [抖音巨量算数达人热门视频](../apis/douyin/index/creators/videos/list.md) | `douyin.index.creators.videos.list` | $0.002 / 次 |
| 抖音 | [抖音巨量算数达人粉丝画像](../apis/douyin/index/creators/audience/get.md) | `douyin.index.creators.audience.get` | $0.002 / 次 |
| 抖音 | [抖音巨量算数达人核心指标](../apis/douyin/index/creators/metrics.md) | `douyin.index.creators.metrics` | $0.002 / 次 |
| 抖音 | [抖音巨量算数关键词人群画像](../apis/douyin/index/keywords/audience/get.md) | `douyin.index.keywords.audience.get` | $0.002 / 次 |
| 抖音 | [抖音巨量算数关键词热度趋势](../apis/douyin/index/keywords/history.md) | `douyin.index.keywords.history` | $0.006 / 次 |
| 抖音 | [抖音巨量算数关联词](../apis/douyin/index/keywords/related.md) | `douyin.index.keywords.related` | $0.002 / 次 |
| 抖音 | [抖音巨量算数实时热点](../apis/douyin/index/trends/list.md) | `douyin.index.trends.list` | $0.002 / 次 |
| 抖音 | [抖音巨量算数关键词热门视频](../apis/douyin/index/videos/search.md) | `douyin.index.videos.search` | $0.002 / 次 |
| 抖音 | [抖音热榜](../apis/douyin/trends/list.md) | `douyin.trends.list` | $0.002 / 次 |
| 抖音 | [抖音视频榜](../apis/douyin/videos/trending.md) | `douyin.videos.trending` | $0.002 / 次 |
| 小红书 | [小红书蒲公英关键词逐日搜索指数](../apis/xiaohongshu/pgy/keywords/history.md) | `xiaohongshu.pgy.keywords.history` | $0.04 / 次 |
| 小红书 | [小红书蒲公英关联词](../apis/xiaohongshu/pgy/keywords/related.md) | `xiaohongshu.pgy.keywords.related` | $0.04 / 次 |
| 小红书 | [小红书热点](../apis/xiaohongshu/trends/list.md) | `xiaohongshu.trends.list` | $0.02 / 次 |
| 小红书 | [小红书蒲公英关键词大盘](../apis/xiaohongshu/pgy/keywords/metrics.md) | `xiaohongshu.pgy.keywords.metrics` | $0.045 / 次 |
| B站 | [B站热搜榜](../apis/bilibili/trends/list.md) | `bilibili.trends.list` | $0.002 / 次 |
| B站 | [B站综合热门](../apis/bilibili/videos/trending.md) | `bilibili.videos.trending` | $0.002 / 次 |
| Reddit | [Reddit 热门帖子](../apis/reddit/posts/trending.md) | `reddit.posts.trending` | $0.002 / 次 |
| Reddit | [Reddit 趋势搜索词](../apis/reddit/trends/list.md) | `reddit.trends.list` | $0.002 / 次 |
| 快手 | [快手热榜](../apis/kuaishou/trends/list.md) | `kuaishou.trends.list` | $0.002 / 次 |
| 微博 | [微博热搜榜](../apis/weibo/trends/list.md) | `weibo.trends.list` | $0.002 / 次 |
| X（推特） | [X 趋势榜](../apis/x/trends/list.md) | `x.trends.list` | $0.009 / 次 |
| 微信公众号 | [微信公众号低粉爆文榜](../apis/wechat_mp/articles/trending.md) | `wechat_mp.articles.trending` | $0.06 / 次 |
| 微信搜一搜 | [微信指数](../apis/wechat/index/keywords/history.md) | `wechat.index.keywords.history` | $0.1 / 次 |
| 知乎 | [知乎热榜](../apis/zhihu/trends/list.md) | `zhihu.trends.list` | $0.002 / 次 |

## 每个接口给什么

- **B站热搜榜**：取 B 站当前的热搜词榜，最多 50 个词，带名次、热度和榜单上显示的那句话。
- **B站综合热门**：取一页 B 站综合热门视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、分区、IP 属地、推荐理由。
- **抖音巨量算数品牌指数趋势**：按品牌名和起止日期，取这个品牌在抖音上逐日的搜索指数、内容指数和传播指数（巨量算数）。
- **抖音巨量算数品牌指数对比**：按品牌名和起止日期，取这个品牌在抖音上搜索指数、内容指数、传播指数的日均值（巨量算数），并带同行业全部品牌和前 3、5、10、15、30 名品牌的均值作参照。
- **抖音巨量算数达人热门视频**：按抖音账号的数字编号和起止日期（最多 30 天），取巨量算数给的这个账号的热门视频，最多 20 条，按点赞数从高到低：文案、链接、发布日期、各项互动数和带来的新增粉丝数。
- **抖音巨量算数达人粉丝画像**：按抖音账号的数字编号取巨量算数给的粉丝画像：性别、年龄、省份、城市、城市等级、手机品牌、兴趣各段的占比。
- **抖音巨量算数达人核心指标**：按抖音账号的数字编号取巨量算数给的达人核心指标：最近一周和最近一个月平均每天新增的点赞、分享、评论数和平台口径的涨粉数，以及各自和上一个周期相比的变化比例。
- **抖音巨量算数关键词人群画像**：按关键词和起止日期，取抖音上关注这个词的人群画像（巨量算数）：按年龄、性别、省份、城市、城市等级、兴趣各分一组，每组带占比和 TGI。
- **抖音巨量算数关键词热度趋势**：按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数（巨量算数，也就是抖音指数），带本期、上期和去年同期的日均值。
- **抖音巨量算数关联词**：按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次、搜索指数和综合指数。
- **抖音巨量算数实时热点**：取巨量算数的实时热点榜或飙升热点榜，各约 30 条：名次、热点名称、热点指数、相关视频数、播放数和分类。
- **抖音巨量算数关键词热门视频**：按关键词取巨量算数给出的约 20 条高指数视频：文案、链接、作者昵称、点赞数、视频指数和分类。
- **抖音热榜**：取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度。
- **抖音视频榜**：取抖音最近一天的视频榜：低粉爆款、高点赞率、高完播率或高涨粉率，带播放数、点赞数、作者粉丝数。
- **快手热榜**：取快手热榜：50 个热点词连同平台置顶的条目，带名次和热度。
- **微博热搜榜**：取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等）。
- **X 趋势榜**：取 X 当前的趋势榜前 30 条，带名次。
- **小红书蒲公英关键词逐日搜索指数**：按一个关键词取它在小红书上最近约三个月逐日的搜索指数（蒲公英），并带每天和这个词有关的笔记数、曝光数、阅读数和互动数。
- **小红书蒲公英关联词**：按一个关键词取小红书用户搜它之前和之后还会搜的词（蒲公英），各带相关度名次、搜索指数、相关笔记数和阅读数，用来拓词选题。
- **小红书热点**：取小红书创作灵感里的热点话题：名称和平台给的热度值。
- **微信公众号低粉爆文榜**：按天取公众号低粉爆文榜：近 3、7 或 30 天发的文章里，阅读数远超本号平时水平的，按爆文分排好，带阅读、点赞、推荐、分享、评论数和高出平时的倍数。
- **微信指数**：按关键词取它最近 30 天的微信指数，一天一个数。
- **Reddit 热门帖子**：取一页 Reddit 全站热门帖子（Popular）：标题、正文、作者、所在社区、得分、评论数。
- **Reddit 趋势搜索词**：取 Reddit 当天的趋势搜索词，按平台给出的先后排名次。
- **知乎热榜**：取知乎热榜：上榜的问题、名次、热度（约数）、回答数、关注数、提问时间、摘要和配图。
- **小红书蒲公英关键词大盘**：查一个词的搜索指数、搜索人数、笔记数、总曝光与阅读，30 天环比直接读百分数，标签描述合作博主的内容类目和人设。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# 小红书蒲公英关键词大盘，$0.045 / 次
npx dataxapi call xiaohongshu.pgy.keywords.metrics 'keyword=防晒霜'

# B站综合热门，$0.002 / 次
npx dataxapi call bilibili.videos.trending

# B站综合热门连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.videos.trending --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`bilibili.videos.trending` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| 跟着AI教学能否实现薯条自… | 蚊… | 42,209 | 586 | 1,059 | 536,856 | 2026-10-12 03:00 |
| 【A2O】A2O LITE 'NEON' Official Vi… | A… | 31,751 | 5,340 | 8,816 | 344,011 | 2026-10-12 12:30 |
| deepseek 翻唱《人是猫》真完整版，大肥鱼觉得人和猫一样可… | 星… | 81,122 | 1,741 | 5,204 | 539,071 | 2026-10-11 14:17 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-30 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
