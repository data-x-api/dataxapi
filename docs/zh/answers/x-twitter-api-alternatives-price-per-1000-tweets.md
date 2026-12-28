# 推特（X）API 替代方案（2026）：每 1,000 条推文多少钱，逐家对比

X 官方 API 读 1,000 条推文 $5（每条 $0.005）。用 DataXAPI，搜帖子或取一个账号最新的帖子每次 $0.002、约 20 条，1,000 条约 $0.1，不用订阅，也不用 X 开发者账号。其他几家公开的价格在 $0.1 到 $1.5 之间，有的要先买月度套餐（2026-12-03 读取各家价格页）。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找 X 帖子，可按热门或最新排 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 / 次 |
| 按账号名取一页该 X 用户主页上的帖子，从最新的开始 | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 / 次 |
| 按帖子编号取一页这条 X 帖子下面的回复，按平台的相关度排 | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 / 次 |
| 按账号名取一页提及该 X 用户的帖子，从最新的开始 | [`x.users.mentions.list`](../apis/x/users/mentions/list.md) | $0.0003 / 条 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每 1,000 条推文，各家多少钱？

表里每一家的价格都来自它自己的价格页或文档，2026-12-03 读取，链接在页尾。不排名次：每家每次返回多少条、按什么计费都不同，下一节说怎么比。

| 服务 | 怎么计费 | 每 1,000 条推文 | 开始之前 |
| --- | --- | --- | --- |
| X 官方 API（按量付费） | 读一条帖子 $0.005；每个账期最多读 300 万条，再多要转企业版 | $5.00 | 先买额度；第一次绑定付款卡送 $20 额度 |
| Apify：Tweet Scraper V2 | 按结果计费；每次查询至少要返回 50 条 | $0.4 起 | 用 API 调要先买 Apify 付费套餐 |
| Bright Data：X/Twitter Scraper API | 按成功返回的记录计费 | $1.5；每月 $499 的套餐（含 384,000 条）超出部分 $1.3 | 每月 5,000 免费额度，不累积 |
| Data365 | 月度套餐按积分；它的指南写一条帖子 1 积分 | €0.60，指每月 €300 套餐的 50 万积分全部用完时 | 每月 €300 起；14 天试用 |
| SociaVault | 积分包，一次请求 1 积分，每次最多 20 条 | $0.1 到 $0.24，看积分包大小（$29 买 6,000 到 $399 买 200,000） | 送 50 积分 |
| SocialData | 每返回一条推文或一个账号资料 $0.0002 | $0.2 | 先充值余额 |
| EnsembleData | 月度套餐，每天若干 units；取一个账号的推文一次 4 units | 没法折算：页面没写每次返回几条 | 每月 $100 起（每天 1,500 units）；免费档每天 50 units |
| DataXAPI | 按次计费：搜帖子、取一个账号最新的帖子每次 $0.002，约 20 条 | 约 $0.1 | 注册送 $0.1；$10 起充，余额不过期 |

## 真翻下一页，按不重复的帖子算，每百条多少钱？

2026 年 12 月 24 日用 DataXAPI 的 `x.posts.search` 搜 `openai`，按热门排。第一页有 20 条。把返回的 `page.next_cursor` 原样填到下一次请求的 `cursor`，搜索词和排序都不变。第二页又有 20 条，按帖子 `id` 对照，20 条都是新的。

两页按现价共 $0.004，除以 40 条不同的帖子再乘 100，折合每百条 $0.01。这是两页的折算价。自己跑时每翻一页只累计没见过的编号，费用用实际账单。没有下一页、没增加新编号或到了预算上限就停。

## 每千条的价格之外，还要看什么？

**计费单位**：X 官方、SocialData 按返回的条数收；SociaVault、EnsembleData 和 DataXAPI 的这两个接口按请求次数收，每次几条由接口决定；Bright Data 按记录收；Data365 按积分收。比之前先折成同一件事：你要的 1,000 条帖子。

**月度套餐**：有订阅的几家，表里的每千条价是额度用满时的价，用不满就更贵；不管用没用，月费照付。

**起步门槛**：有的要先买平台套餐才能用 API，有的每次查询有最少条数，X 官方每月有读取上限。

DataXAPI 没有月费，失败不收费，每次返回都写明这次扣了多少。

## 我们自己搜推文，实际每千条花多少？

页面上的每千条价按每页取满 20 条算，真用起来会高一点：长尾词搜不满一页，也按一次收。2026 年 11 月 27 日到 12 月 23 日，我们自己搜了 1,426 次，用了 900 多个不同的搜索词，拿回 24,711 条推文，合计 $2.852，平均每次 17 条，折合每 1,000 条约 $0.12。

省钱的办法是把条件写进搜索词，一次就要对的：`min_faves:100` 滤掉没人看的，`since:` 限定日期，`lang:zh` 限定语言，`from:账号名 -filter:replies` 只看一个账号的原创帖。这些写法和更多实测数，见[X 帖子搜索 API](../apis/x/posts/search.md)。

## DataXAPI 的 X 接口每次、每千条多少钱？

读的都是公开数据，一把 Key，不用你的 X 账号。按次计的接口，每千条按每次给多少条折算；按条计的，就是单价乘 1,000。

全部 X 接口的价格见[X API 价格表](https://dataxapi.com/zh/pricing/x/?ref=gh-answers)。

| 想取什么 | 接口 | 每次 | 每 1,000 条 |
| --- | --- | --- | --- |
| 按关键词或 X 的搜索语法（如 `from:账号名`、`since:`）搜帖子，约 20 条一次 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 | 50 次 $0.1 |
| 一个账号最新发的帖子，约 20 条一次 | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 | 50 次 $0.1 |
| 一条帖子下面的回复，约 35 条一次 | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 | 29 次 $0.058 |
| 提到一个账号的帖子，按条计 | [`x.users.mentions.list`](../apis/x/users/mentions/list.md) | $0.0003 | $0.3 |
| 引用一条帖子的帖子，按条计 | [`x.posts.quotes.list`](../apis/x/posts/quotes/list.md) | $0.0003 | $0.3 |
| 一条帖子，按 ID 或链接 | [`x.posts.get`](../apis/x/posts/get.md) | $0.0003 | $0.3 |
| 一个账号的粉丝，按个计 | [`x.users.followers.list`](../apis/x/users/followers/list.md) | $0.0001 | $0.1 |
| 一个账号的资料：简介、粉丝数、关注数、发帖数 | [`x.users.get`](../apis/x/users/get.md) | $0.0004 | $0.4 |

## 一次搜索给什么？

下面是一次录下的返回：搜 `weather forecast`，给了 20 条帖子和翻下一页用的 `next_cursor`。每条有 ID、链接、正文、语言、发布时间，作者的账号名、显示名、认证和粉丝数，点赞、回复、转发、收藏和浏览数，以及图片、话题标签和提到的账号。

原来用的推特接口停服了，旧代码怎么换，见[接口对照、可直接替换的代码和字段名](https://dataxapi.com/zh/answers/twitterapi-io-alternative/?ref=gh-answers)。

要盯一批账号、提及和关键词，一个月算下来多少钱，见[盯推特账号，X 官方 API 太贵怎么办](watch-x-accounts-official-api-too-expensive.md)。

X、TikTok、Instagram、YouTube、Reddit 五个平台放在一起比，见[海外社媒数据 API 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)。

## 不写代码怎么取？

接上 DataXAPI 后直接说：“在 X 上搜最近一周提到 `your brand` 的帖子，取 1,000 条，做成表格：时间、账号、正文、点赞、浏览、链接，再按浏览数排一下”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# X 帖子搜索，$0.002 / 次
npx dataxapi call x.posts.search 'query=weather forecast'

# X 用户帖子列表，$0.002 / 次
npx dataxapi call x.users.posts.list 'username=NASA'

# X 帖子回复列表，$0.002 / 次
npx dataxapi call x.posts.replies.list 'id=2108198226532708497'

# X 帖子搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call x.posts.search 'query=weather forecast' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/x/posts/search" \
  --data-urlencode "query=weather forecast" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`x.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| Our Earth Atmosphere 🌐🌏 50 websi… | T… | 238 | 37 | 8,357 | 2026-10-12 00:44 |
| There is a… | 🆅… | 74 | 7 | 1,041 | 2026-10-05 14:02 |
| Today’s weather forecast … Extre… | 🏛… | 24,819 | 819 | 1,645,722 | 2026-03-18 19:03 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-03。

- [X：X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing)
- Apify：Tweet Scraper V2
- Bright Data：X/Twitter Scraper API
- Data365 价格页
- Data365：Twitter API limitations and pricing
- SociaVault 价格页
- SociaVault 文档：User Tweets All
- SocialData 文档：Pricing
- EnsembleData 价格页

## 接着看

- [盯推特账号，X 官方 API 太贵怎么办](watch-x-accounts-official-api-too-expensive.md)
- [怎么只取一个 X（推特）账号自己发的帖子，不要转推？](x-own-posts-without-retweets.md)
- [怎么查某个国家的 X 热搜？](how-to-get-x-trends-for-a-country.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/x-twitter-api-alternatives-price-per-1000-tweets/
