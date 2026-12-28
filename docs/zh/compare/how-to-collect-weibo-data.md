# 微博数据怎么采集？开放平台、商业数据 API、爬虫、数据接口怎么选

5 种办法：微博开放平台的普通接口围绕授权用户，评论接口只返回授权用户的评论；关键词搜索在商业数据 API 里，面向企业接入者、部分收费；热搜和单条微博可以在网页上手动看；量大或要定期搜公开微博、取评论和账号，就自己写爬虫或用数据接口。用 DataXAPI，搜一页微博 $0.002，不用你的微博账号和 Cookie。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-11-20，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按微博编号取一条微博：全文（长微博也是全文）、作者、点赞、评论、转发、阅读数（视频微博是播放数）、图片、话题、IP 属地 | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |
| 按评论编号取一页回复：正文、回复者、点赞数、回复的是哪一条、发布时间、IP 属地 | [`weibo.comments.replies.list`](../apis/weibo/comments/replies/list.md) | $0.002 / 次 |
| 按微博编号取最近给这条微博点赞的账号，一次约 50 个：昵称、简介、头像、是否认证和认证类型、粉丝数、关注数、微博数等 | [`weibo.posts.likers.list`](../apis/weibo/posts/likers/list.md) | $0.002 / 次 |
| 按用户编号取微博用户资料：昵称、简介、头像、是否认证和认证说明、粉丝数、关注数、微博数，主页上的转评赞总数、获赞总数等 | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 / 次 |
| 按用户编号取一页该用户主页上的微博（原创和转发），新的在前：正文（长微博在这里是截短的）、点赞、评论、转发数、视频播放数等 | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 / 次 |
| 按用户编号取一页关注该微博用户的账号，每页 20 个：昵称、简介、头像、是否认证和认证类型、粉丝数、关注数、微博数等 | [`weibo.users.followers.list`](../apis/weibo/users/followers/list.md) | $0.002 / 次 |
| 取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等） | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 5 种办法各能拿到什么？

按能拿到什么、要不要账号、花费、维护和风险比。价格按 DataXAPI 现行价目，失败不收费。

| 办法 | 能拿到什么 | 账号和登录 | 花费 | 维护 | 风险 |
| --- | --- | --- | --- | --- | --- |
| 微博开放平台（普通接口） | 授权用户发的微博；`comments/show` 只返回授权用户的评论 | 建应用、用户授权；未通过审核的应用只能授权 15 个测试账号 | 见平台文档 | 跟着平台的接口调整 | 超过频次限制，应用和 IP 可能被判为机器人 |
| 微博商业数据 API | 关键词搜索、历史数据检索、一条微博的全部评论 | 企业接入者 | 部分收费 | 跟着平台的接口调整 | 要走企业接入流程 |
| 网页上手动看 | 热搜榜、单条微博和评论 | 浏览器打开就能看 | 免费，花的是人工 | 不用维护 | 量一大就记不过来 |
| 自己写爬虫 | 移动端网页接口（`m.weibo.cn`）能返回的 | Cookie，量大还要代理 | 开发的人力，加账号和代理 | 风控一变就要修 | 常见 `432 Client Error`，一般是被暂时限制 |
| 数据接口（DataXAPI） | 关键词搜索、全文和阅读数、评论和回复、点赞的人、账号和微博、粉丝、热搜榜，同一种格式 | 一把 Key，不用你的平台账号 | 按次付费，一次 $0.002 | 不用你维护 | 不用你的账号，你的号不受影响 |

## 怎么选？

做给微博用户登录使用的应用：开放平台。企业要的数据量很大、愿意走接入流程：可以问商业数据 API。偶尔看几十条：网页上手动看。要按关键词定时搜、取评论做舆情，或者接进表格、BI 和 AI：用数据接口，一把 Key 当天就能调，不用养账号和 Cookie。

## 拿到微博数据后能分析什么？

看自己账号的表现，先看微博官方数据中心。想知道同一款手机哪种内容更容易被转发，可以用 Excel 比较。下面从 `weibo.users.posts.list` 选了同一品牌账号的三条微博，时间是北京时间，原帖链接已遮去一部分。

开售帖的转发最多。它在 20:01 发出，取到的第一页 20 条评论里，8 条发在当晚 23 点前，5 条谈价格，3 条提到防窥。要找转发高峰和带动传播的账号，单看累计数还不够。

把原帖 `id` 传给 `weibo.posts.reposts.list` 和 `weibo.posts.comments.list`。用转发时间按小时做数据透视表，再看高峰时段哪些账号参与转发，评论去掉昵称后交给 AI，按主题计数，每类附评论编号，方便回查。

| 内容 | 发布时间（2026） | 赞 | 评 | 转 | 原帖 |
| --- | --- | --- | --- | --- | --- |
| 开售 | 09-23 20:01 | 452 | 235 | 63 | weibo.com/…/Rjt… |
| 电池 | 10-11 14:00 | 111 | 5 | 3 | weibo.com/…/Rma… |
| 振动马达 | 10-12 14:05 | 118 | 22 | 1 | weibo.com/…/Rmj… |

## 用数据接口采什么、多少钱？

10 个品牌词每天各搜 5 页，一个月 1,500 次，$3.00；再取其中 200 条各 1 页评论，加 $0.4。热搜榜每小时取一次，一个月 $1.44。

| 想采什么 | 接口 | 价格 |
| --- | --- | --- |
| 按关键词搜微博，新发的在前 | `weibo.posts.search` | 一页约 10 条 $0.002 |
| 按关键词搜某一段时间的微博，2018 年以来都可以查 | [`weibo.posts.timerange.search`](../apis/weibo/posts/timerange/search.md) | 一页约 10 条 $0.03 |
| 一条微博全文和阅读数 | `weibo.posts.get` | 每条 $0.002 |
| 评论、回复、点赞的人 | `weibo.posts.comments.list`、`weibo.comments.replies.list`、`weibo.posts.likers.list` | 评论一页约 20 条 $0.002 |
| 谁转发了、转发时说了什么 | [`weibo.posts.reposts.list`](../apis/weibo/posts/reposts/list.md) | 一页最多 20 条 $0.002 |
| 按关键词找话题，看阅读量和讨论量（讨论量加 `view=full`） | [`weibo.topics.search`](../apis/weibo/topics/search.md) | 一页约 20 个 $0.002 |
| 账号资料、全部微博、粉丝 | `weibo.users.get`、`weibo.users.posts.list`、`weibo.users.followers.list` | 微博一页约 20 条 $0.002 |
| 热搜榜，50 个词带名次和热度 | `weibo.trends.list` | $0.002 一次 |

## 按要做的事：一个月花多少、怎么少花

按 30 天算，价格按现行价目，失败不收费。把数字换成你自己的就行。

| 要做的事 | 怎么调 | 一个月 | 怎么少花 |
| --- | --- | --- | --- |
| 品牌词舆情 | 10 个词每天各搜 2 页（`weibo.posts.search`，新发的在前），600 次 | $1.2 | 新发的在前，搜到昨天已经存过的那条就停，多数词 1 到 2 页就够；只给评论多的微博拉评论 |
| 盯 20 个账号的新微博 | 每天各取主页第 1 页（`weibo.users.posts.list`，新的在前），600 次 | $1.2 | 跳过置顶的那条，碰到已经存过的就不再翻页 |
| 看热搜 | 每小时取一次 `weibo.trends.list`，720 次 | $1.44 | 隔几个小时看一眼就够的话，本站的[微博热搜榜](https://dataxapi.com/zh/tools/hot-search/weibo/?ref=gh-answers)每 4 小时更新一次，免费看 |

## 一次真实调用长什么样？

`weibo.posts.search` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。每条微博的编号在 `id`，作者和粉丝数在 `author`，点赞、评论、转发在 `metrics`；下一页把 `page.next_cursor` 作为 `cursor` 传回去。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读，换成你自己的 Key 就能跑。

## 微博有官方 API 吗？

有两类。普通接口围绕授权用户，`comments/show` 写明只返回授权用户的评论，未通过审核的应用只能授权 15 个测试账号；开放接口满足不了需求时，可以联系商业开放平台买付费接口。商业数据 API 写的是给做数据分析、舆情监控这类服务的企业接入者，部分收费。

## 能取到微博的阅读数和长微博全文吗？

能，用 `weibo.posts.get`：按编号或链接取一条，长微博也是全文，`metrics.views` 是阅读数，原创视频微博是播放数。电脑版、手机版链接都能原样填进 `url`。

## 数据是实时的吗？

按编号、关键词、账号的调用都在调用时现取，每个返回带 `meta.fetched_at`，写着这份数据是什么时候取的。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的微博账号，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博实时搜索，$0.002 / 次
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# 微博详情，$0.002 / 次
npx dataxapi call weibo.posts.get 'id=5352571897120856'

# 微博评论，$0.002 / 次
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# 微博实时搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/weibo/posts/search" \
  --data-urlencode "query=新能源汽车" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`weibo.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-20。

- [微博开放平台：comments/show](https://open.weibo.com/wiki/2/comments/show)
- [微博开放平台：接口访问频次权限](https://open.weibo.com/wiki/%E6%8E%A5%E5%8F%A3%E8%AE%BF%E9%97%AE%E9%A2%91%E6%AC%A1%E6%9D%83%E9%99%90)
- [微博开放平台：商业数据 API](https://open.weibo.com/wiki/%E5%95%86%E4%B8%9A%E6%95%B0%E6%8D%AEAPI)
- weibo-crawler issue 565：432 是什么

## 接着看

- [微博数据接口哪里有？帖子、评论、热搜怎么取](../answers/weibo-data-apis.md)
- [微博 MCP：在 Claude、Cursor 里查微博和热搜](../answers/weibo-mcp.md)
- [微博爬虫被封之后怎么办](../answers/weibo-scraper-blocked.md)
- [微博视频的播放量怎么用 API 取？](../answers/weibo-video-play-count.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](../answers/chinese-social-media-brand-monitoring.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/how-to-collect-weibo-data/
