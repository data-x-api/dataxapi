# Instagram 数据怎么采集？官方 API、Meta 内容库、爬虫、数据接口怎么选

5 种办法，看你要谁的数据、要多少：自己的专业账号（商家或创作者）用 Instagram 官方 API；做学术研究可以申请 Meta 内容库；别人的公开帖子、评论、用户和 Reels，几十条以内手动看，量大、要定期取，就自己写爬虫或用数据接口。用 DataXAPI，一个账号的帖子一页 12 条 $0.002，一页约 15 条评论 $0.002，不用你的 Instagram 账号。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号名取一页 Instagram 用户发布的帖子，每页 12 条，可只要 Reels：文案、点赞评论播放数、发布时间等 | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 / 次 |
| 按帖子短码或链接取一页 Instagram 评论，每页约 15 条，最新在前：正文、评论者、点赞数、发布时间 | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在的帖子短码取一页回复：正文、回复者、发布时间 | [`instagram.comments.replies.list`](../apis/instagram/comments/replies/list.md) | $0.002 / 次 |
| 按帖子短码或链接取一条 Instagram 帖子或 Reel：文案、作者、点赞评论播放数、图片和视频地址 | [`instagram.posts.get`](../apis/instagram/posts/get.md) | $0.002 / 次 |
| 按账号名取 Instagram 用户资料：显示名、简介、粉丝数、关注数、是否认证、是否私密，主页上的网站和链接 | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 / 次 |
| 按关键词搜索 Instagram 账号，一次约 50 个，不翻页：账号名、显示名、头像、是否认证、是否私密 | [`instagram.users.search`](../apis/instagram/users/search.md) | $0.004 / 次 |
| 按话题名取一页带这个话题的 Instagram 帖子，每页约 15 条，新帖和较早的热帖都有：文案、作者编号、点赞评论数等 | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 5 种办法各能拿到什么？

| 办法 | 能拿到什么 | 要准备什么 | 适合 |
| --- | --- | --- | --- |
| Instagram 官方 API（Instagram Platform） | 授权账号自己的帖子、Reels、快拍、评论和数据洞察；别的专业账号只有粉丝数、帖子数和每条的点赞、评论、播放数 | 专业账号、Meta 开发者应用；服务别人的账号要高级权限、应用审核和商家验证 | 管理自己的号、做给商家用的工具 |
| Meta 内容库（Meta Content Library） | Facebook、Instagram 等的公开内容 | 隶属以研究为主的非营利机构，申请、审核 | 学术研究 |
| 手动复制、浏览器插件 | 页面上看得到的文案、点赞、评论 | 登录自己的账号，一条条翻 | 几十条以内 |
| 自己写爬虫 | 看你能维护到什么程度 | 账号、代理，登录墙和限流，平台一改就要修 | 有开发、量大 |
| 数据接口（DataXAPI） | 公开账号的资料、帖子、Reels、评论和回复，话题下的帖子，同一种格式 | 一把 Key，按次付费 | 量大、定期取、接给 AI |

## Instagram 官方 API 能取什么、不能取什么？

能取：授权给你的专业账号（商家或创作者）自己的帖子、Reels 和快拍，自己帖子下的评论（还能回复、隐藏、删除），数据洞察，以及别人 @ 它的帖子。官方文档写明，一项权限只能取授权的那个用户自己产生的数据；服务不属于你的账号，要高级权限，过应用审核和商家验证。用官方 API 的账号必须是专业账号。

别人的账号只有两个口子。Business Discovery 按账号名查别的专业账号：粉丝数、帖子数，和每条帖子的点赞、评论、播放数，只有数，没有评论内容，年龄受限的账号不返回。话题搜索要过应用审核、开通 Instagram Public Content Access，一个账号滚动 7 天内最多查 30 个不同的话题，用 Instagram 登录接入的应用不支持。个人账号的资料和帖子，两个口子都不给。

Meta 内容库给 Facebook、Instagram 等的公开内容，但只给隶属非营利、以研究为核心的机构的研究人员，申请经审核才开通。依据：Meta 开发者文档的[Instagram Platform 概览](https://developers.facebook.com/docs/instagram-platform/overview)、[Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)、[话题搜索](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)，以及 Meta 透明度中心的[Meta 内容库](https://transparency.meta.com/researchtools/meta-content-library)，2026-12-02 核对。

## 帖子、评论、用户和 Reels 用接口怎么取、多少钱？

按次计费，每千条按每次能给多少条折算。失败不收费，每次返回都写明扣了多少。不用 Meta 开发者应用，也不用你的 Instagram 账号。

这里和其他几家每 1,000 条帖子、评论、账号资料多少钱，官方接口的限额，见[Instagram API 多少钱：每 1,000 条帖子、评论、账号资料逐家对比](instagram-api-pricing-per-1000-posts-comments-profiles.md)。

| 想取什么 | 接口 | 每次 | 每 1,000 条 |
| --- | --- | --- | --- |
| 一个账号的帖子，一页 12 条，`type=reel` 只要 Reels | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 | 约 84 页 $0.168 |
| 一条帖子的评论，一页约 15 条，新的在前 | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 | 约 67 页 $0.134 |
| 一条评论下的回复，一页约 15 条 | [`instagram.comments.replies.list`](../apis/instagram/comments/replies/list.md) | $0.002 | 约 67 页 $0.134 |
| 一条帖子或 Reel：文案、作者、点赞、评论、播放数、图片和视频地址 | [`instagram.posts.get`](../apis/instagram/posts/get.md) | $0.002 | 1,000 条 $2.00 |
| 用户资料：简介、粉丝数、关注数、是否认证，主页上的链接 | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 | 1,000 个 $1.1 |
| 按关键词找账号，一次约 50 个 | [`instagram.users.search`](../apis/instagram/users/search.md) | $0.004 | 20 次 $0.08 |
| 按关键词搜 Reels，一次约 10 条 | [`instagram.reels.search`](../apis/instagram/reels/search.md) | $0.002 | 100 次 $0.2 |
| 一个话题下的帖子，一页约 15 条 | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 | 约 67 页 $0.134 |

## 取一个账号的帖子：请求和返回

传账号名（不带 @），一页 12 条，带文案、点赞、评论、播放数、发布时间、图片和视频地址，翻页把返回里的 `page.next_cursor` 作为 `cursor` 传回。下面的代码可以直接运行，Key 从环境变量读。

## 取一条帖子的评论：请求和返回

传帖子短码（链接里 /p/ 或 /reel/ 后面那一段）或帖子链接，每条评论带正文、评论者、点赞数和发布时间；评论下的回复用 `instagram.comments.replies.list` 再取。

## 不写代码怎么取？

接上 DataXAPI 后直接说：“取 @nasa 最近 50 条 Reels，做成表格：文案、发布时间、点赞、评论、播放，再把评论最多的 3 条的评论各取一页”。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的 Instagram 账号，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Instagram 用户帖子，$0.002 / 次
npx dataxapi call instagram.users.posts.list 'username=nasa'

# Instagram 帖子评论，$0.002 / 次
npx dataxapi call instagram.posts.comments.list 'id=DeCPVhERA8e'

# Instagram 评论回复，$0.002 / 次
npx dataxapi call instagram.comments.replies.list 'id=17968670751170878' 'post_id=DeCPVhERA8e'

# Instagram 用户帖子连取 5 页，花到上限就停，存成文件
npx dataxapi call instagram.users.posts.list 'username=nasa' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/instagram/users/posts/list" \
  --data-urlencode "username=nasa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`instagram.users.posts.list` 在 2026-11-01 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| A polio-free world for every chi… | U… | 2,630 | 65 | 70,166 | 2026-10-24 04:02 |
| Statement by Regional Director f… | U… | 7,342 | 171 | — | 2026-10-22 16:41 |
| It’s back-to-school season and O… | U… | 1,569 | 1,006 | — | 2026-09-15 13:01 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-02。

- [Meta 开发者文档：Instagram Platform 概览](https://developers.facebook.com/docs/instagram-platform/overview)
- [Meta 开发者文档：Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)
- [Meta 开发者文档：话题搜索](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- [Meta 透明度中心：Meta 内容库](https://transparency.meta.com/researchtools/meta-content-library)

## 接着看

- [Instagram API 多少钱（2026）：官方接口收不收费，每 1,000 条帖子、评论、账号资料逐家对比](instagram-api-pricing-per-1000-posts-comments-profiles.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- 教程：[导出一个 Instagram 账号的帖子，连评论一起](../guides/export-instagram-posts-and-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/how-to-collect-instagram-data/
