# Instagram API 多少钱（2026）：官方接口收不收费，每 1,000 条帖子、评论、账号资料逐家对比

Meta 的文档没给 Instagram 官方接口标价，但读别人的账号每个应用用户每小时最多 200 次：Business Discovery 只查专业账号、只给数字，话题搜索 7 天内最多 30 个话题、要过审核。用 DataXAPI，一个账号的 1,000 条帖子约 $0.168，1,000 条评论约 $0.134，1,000 个账号资料 $1.1，不用 Meta 应用，也不用订阅。其他几家公开的价格，每 1,000 条帖子约 €0.60 到 $2.7，每 1,000 个账号资料 $1.3 到 $6.67，看套餐和额度用不用得满（2026-12-04 读取各家价格页）。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号名取一页 Instagram 用户发布的帖子，每页 12 条，可只要 Reels：文案、点赞评论播放数、发布时间等 | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 / 次 |
| 按帖子短码或链接取一页 Instagram 评论，每页约 15 条，最新在前：正文、评论者、点赞数、发布时间 | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 / 次 |
| 按账号名取 Instagram 用户资料：显示名、简介、粉丝数、关注数、是否认证、是否私密，主页上的网站和链接 | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 / 次 |
| 按话题名取一页带这个话题的 Instagram 帖子，每页约 15 条，新帖和较早的热帖都有：文案、作者编号、点赞评论数等 | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## Instagram 官方 API 收费吗？

Meta 的开发者文档没有写价格，代价在门槛和限额上。下表每一项都来自 Meta 自己的文档，2026-12-04 读取，链接在页尾。

官方 API 每一种用法要准备什么、能拿到自己账号的哪些数据，见[Instagram 数据怎么采集](how-to-collect-instagram-data.md)。

| 官方的口子 | 给什么 | 限额和门槛 |
| --- | --- | --- |
| Business Discovery | 按账号名查别的专业账号：粉丝数、帖子数，每条帖子的点赞、评论、播放数；年龄受限的账号不返回 | 只能查专业账号（商家或创作者），个人账号查不到；和话题搜索一起受平台限额：每小时 200 次 × 用户数 |
| 话题搜索（Hashtag Search） | 话题下的热门帖子，或 24 小时内发的最新帖子，每页最多 50 条 | 每个账号 7 天内最多查 30 个不同的话题；要过 App Review，开通 Instagram Public Content Access；热门帖子从 2027-02-16 起最多 200 条 |
| Meta 内容库（Meta Content Library） | Facebook、Instagram 的公开内容；Instagram 的个人账号只收认证过或粉丝 100 以上的 | 不收访问费和计算费；只给隶属合格学术机构（非营利）或以科学、公共利益研究为主的研究机构的人；审核约 2 到 3 周，之后 Meta 再处理 2 到 3 周 |

## 每 1,000 条帖子、评论、账号资料，各家多少钱？

表里每一家的价格都来自它自己的价格页或文档，2026-12-04 读取，链接在页尾。不排名次：每家每次返回多少条、按什么计费都不同，下一节说怎么比。“算不出”是对方页面没写每次返回几条，或没写一条评论算多少。

| 服务 | 怎么计费 | 每 1,000 条帖子 | 每 1,000 条评论 | 每 1,000 个账号资料 | 开始之前 |
| --- | --- | --- | --- | --- | --- |
| Apify：Instagram Scraper、Comments Scraper、Profile Scraper | 按结果计费，单价随 Apify 套餐档位降 | 免费套餐 $2.7，Starter $2.3，Scale $1.9，Business $1.5 | 免费套餐 $2.6，Starter $2.3，Scale $2.1，Business $1.9 | 免费套餐 $2.6，Starter $2.3，Scale $2.00，Business $1.6 | 免费套餐每月含 $5 用量，也能用 API |
| Bright Data：Instagram Scraper API | 按记录计费，失败的不收；页面没写一条记录含什么 | 每 1,000 条记录 $1.5；每月 $499 的套餐（含 384,000 条）超出部分 $1.3 | 同左 | 同左 | 每月 5,000 条免费额度，不用绑卡 |
| Data365 | 月度套餐按积分；一条帖子 1 积分，一个带资料的账号 9 积分 | €0.60，指每月 €300 套餐的 50 万积分全部用完时 | 算不出：“帖子加评论”5 积分，没写含几条评论 | €5.40，条件同左 | 每月 €300 起；14 天试用，不用绑卡 |
| SociaVault | 积分包，一次请求 1 积分，每积分 $0.002 到 $0.0048，看积分包大小 | 算不出：没写一页几条 | $0.32 到 $0.13：一次约 15 条，只有顶层评论 | $4.83 到 $1.99：一次一个 | 送 50 积分，积分不过期 |
| EnsembleData | 月度套餐，每天若干 units，当天不用就清零；帖子按返回条数收，账号资料一次 3 units | $2.22（每月 $100 的套餐）到 $0.93（每月 $1,400 的套餐），都指每天额度全部用完时 | $0.53 到 $0.22，条件同左，按它的帖子详情接口算，每条帖子最多带 50 条最新评论 | $6.67 到 $2.8，条件同左 | 每月 $100 起；免费档每天 50 units |
| DataXAPI | 按次计费：账号帖子每次 $0.002、12 条；评论每次 $0.002、约 15 条；账号资料每次 $0.0011、一个 | 约 $0.168 | 约 $0.134 | $1.1 | 注册送 $0.1；$10 起充，余额不过期 |

## 每千条的价格之外，还要看什么？

**计费单位**：Apify、Bright Data 按返回的条数收；SociaVault 和 DataXAPI 按请求次数收，每次几条由接口决定；Data365、EnsembleData 按积分或 units 收。比之前先折成同一件事：你要的 1,000 条帖子、评论或 1,000 个账号。

**账号资料**：一个账号在各家是一次请求或一条结果，所以每千个的价格就是单次价格乘 1,000，差距不会被每页条数摊薄。Apify 的 Profile Scraper 另有“关于这个账号”的附加项，每 1,000 个账号再收 $4.00 到 $7.00。

**月度套餐**：有订阅的几家，表里的每千条价是额度用满时的价；EnsembleData 的额度按天给、当天不用就清零，用不满每条就更贵，月费照付。

**官方接口的上限**：话题搜索 7 天 30 个话题、最新帖子只到 24 小时内，按话题长期跟踪很快就碰到上限；Business Discovery 只给数字，拿不到评论内容，也查不到个人账号。

DataXAPI 没有月费和档位，失败不收费，每次返回都写明这次扣了多少。

## DataXAPI 的 Instagram 接口每次、每千条多少钱？

读的都是公开账号的公开数据，一把 Key，不用 Meta 开发者应用，也不用你的 Instagram 账号；个人账号和专业账号一样能查。每千条按每次给多少条折算，条数来自各接口记录的真实返回。

全部 Instagram 接口的价格见[Instagram API 价格表](https://dataxapi.com/zh/pricing/instagram/?ref=gh-answers)。

| 想取什么 | 接口 | 每次 | 每 1,000 条 |
| --- | --- | --- | --- |
| 一个账号的帖子，12 条一次；`type=reel` 只要 Reels | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 | 84 次 $0.168 |
| 一条帖子的评论，约 15 条一次 | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 | 67 次 $0.134 |
| 一个话题下的帖子，约 15 条一次，不限每周查几个话题 | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 | 67 次 $0.134 |
| 一个账号的资料：简介、粉丝数、关注数、是否认证、主页上的链接 | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 | 1,000 个 $1.1 |
| 一条帖子或 Reel 的详情：文案、作者、点赞、评论、播放数 | [`instagram.posts.get`](../apis/instagram/posts/get.md) | $0.002 | 1,000 条 $2.00 |

## 一个账号资料给什么？

下面是一次录下的返回：传账号名（不带 @），给出显示名、简介、粉丝数、关注数、是否认证、是否私密，以及主页上留的网站和链接。和 Business Discovery 不同，个人账号也能查。

## 不写代码怎么取？

接上 DataXAPI 后直接说：“查这 200 个 Instagram 账号的资料，做成表格：账号、粉丝数、是否认证、主页链接，再给粉丝最多的 20 个各取最近 12 条帖子，算出平均点赞和评论”。

只要一张表、不接 AI 也行：用浏览器就能跑的导出页在英文站，[Instagram 账号资料导出](https://dataxapi.com/exports/instagram-profiles/)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Instagram 用户帖子，$0.002 / 次
npx dataxapi call instagram.users.posts.list 'username=nasa'

# Instagram 帖子评论，$0.002 / 次
npx dataxapi call instagram.posts.comments.list 'id=DeCPVhERA8e'

# Instagram 用户资料，$0.0011 / 次
npx dataxapi call instagram.users.get 'username=nasa'

# Instagram 用户帖子连取 5 页，花到上限就停，存成文件
npx dataxapi call instagram.users.posts.list 'username=nasa' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/instagram/users/get" \
  --data-urlencode "username=nasa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`instagram.users.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 名称 | N… |
| 粉丝 | 104,341,165 |
| 关注 | 90 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-04。

- [Meta 开发者文档：Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)
- [Meta 开发者文档：话题搜索](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- [Meta 开发者文档：话题的最新帖子](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-hashtag/recent-media)
- [Meta 开发者文档：频率限制](https://developers.facebook.com/docs/graph-api/overview/rate-limiting)
- [Meta 透明度中心：Meta 内容库](https://transparency.meta.com/researchtools/meta-content-library)
- [Meta 开发者文档：申请 Meta 内容库](https://developers.facebook.com/docs/content-library-and-api/get-access)
- Apify：Instagram Scraper
- Apify：Instagram Comment Scraper
- Apify：Instagram Profile Scraper
- Apify 价格页
- Bright Data：Instagram Scraper API
- Bright Data 价格页
- Data365 价格页
- SociaVault 价格页
- SociaVault：Instagram 评论接口文档
- EnsembleData 价格页
- EnsembleData 接口文档

## 接着看

- [Instagram 数据怎么采集？官方 API、Meta 内容库、爬虫、数据接口怎么选](how-to-collect-instagram-data.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- 教程：[导出一个 Instagram 账号的帖子，连评论一起](../guides/export-instagram-posts-and-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/instagram-api-pricing-per-1000-posts-comments-profiles/
