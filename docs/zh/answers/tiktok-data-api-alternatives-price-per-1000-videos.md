# TikTok 数据 API 替代方案（2026）：每 1,000 条视频、评论多少钱，逐家对比

TikTok 自己的 Research API 只给非商业的研究机构，创作者、广告主和商业用户都不能申请。用 DataXAPI，按关键词搜视频每次 $0.002、30 条，1,000 条约 $0.068；视频评论每次 50 条，1,000 条 $0.04，不用订阅，也不用 TikTok 账号。其他几家公开的价格，1,000 条视频从约 $0.05 到 $3.7，看套餐和月度额度用不用得满（2026-12-03 读取各家价格页）。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按视频编号或链接取一页 TikTok 评论，每页 50 条：正文、评论者和评论者账号的国家或地区、点赞数、回复数等 | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 / 次 |
| 按账号名取一页 TikTok 用户发布的视频，每页 10 条：文案、互动数、发布时间、封面和播放地址，可按最新或最热排 | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 / 次 |
| 按话题名取一页带这个话题的 TikTok 视频，每页约 20 条：文案、作者、互动数、封面和播放地址 | [`tiktok.hashtags.videos.list`](../apis/tiktok/hashtags/videos/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能用 TikTok 自己的 API 吗？

TikTok 开发者平台上和读数据有关的有三套，都要申请，页面上都没写价格。

| 接口 | 给什么 | 谁能用 |
| --- | --- | --- |
| Research API | 公开的视频、评论、账号；每天 1,000 次请求、最多 100,000 条，视频和评论每次最多 100 条 | 美国、欧洲经济区、英国、加拿大、瑞士的学术机构，欧盟的非营利或独立研究机构等，要独立于商业利益；FAQ 写明创作者、广告主和商业用户不能申请 |
| Display API | 授权你的创作者自己的主页和视频，用来在你的产品里展示 | 开发者应用，经用户授权；不是读别人公开数据的接口 |
| Commercial Content API | 广告和广告主数据，目前只有欧盟国家的 | 申请，经审批 |

## 每 1,000 条视频、评论，各家多少钱？

表里每一家的价格都来自它自己的价格页或文档，2026-12-03 读取，链接在页尾。不排名次：每家每次返回多少条、按什么计费都不同，下一节说怎么比。“算不出”是对方页面没写每次返回几条。

| 服务 | 怎么计费 | 每 1,000 条视频 | 每 1,000 条评论 | 开始之前 |
| --- | --- | --- | --- | --- |
| Apify：TikTok Scraper、TikTok Comments Scraper | 按结果计费，单价随 Apify 套餐档位降；每次启动另收 $0.001 | 免费套餐 $3.7，Starter $3.00，Scale $2.3，Business $1.7 | 免费套餐 $1.25，Starter $1.00，Scale $0.75，Business $0.5 | 免费套餐每月含 $5 用量，也能用 API |
| Bright Data：TikTok Scraper API | 按成功返回的记录计费，一条视频或一条评论算一条 | $1.5；每月 $499 的套餐（含 384,000 条）合 $1.3 | $1.5；套餐 $1.3 | 每月 5,000 条免费额度，不用绑卡 |
| Data365 | 月度套餐按积分；一条帖子 1 积分，一次搜索 7 积分 | €0.60，指每月 €300 套餐的 50 万积分全部用完时 | 算不出：“帖子加评论”5 积分，没写含几条评论 | 每月 €300 起；14 天试用 |
| SociaVault | 积分包，一次请求 1 积分，每次 $0.002 到 $0.0048，看积分包大小 | 算不出 | 算不出 | 送 50 积分，积分不过期 |
| EnsembleData | 月度套餐，每天若干 units，当天不用就清零；关键词搜索一次 1 unit、最多 20 条，评论一次 1 unit、30 条 | $0.11（每月 $100 的套餐）到 $0.05（每月 $1,400 的套餐），都指每天额度全部用完时 | $0.07 到 $0.03，条件同左 | 每月 $100 起；免费档每天 50 units |
| DataXAPI | 按次计费：搜视频每次 $0.002、30 条；评论每次 $0.002、50 条 | 约 $0.068 | $0.04 | 注册送 $0.1；$10 起充，余额不过期 |

## 每千条的价格之外，还要看什么？

**计费单位**：Apify、Bright Data 按返回的条数收；SociaVault、EnsembleData 和 DataXAPI 按请求次数收，每次几条由接口决定；Data365 按积分收。比之前先折成同一件事：你要的 1,000 条视频或评论。

**月度套餐**：有订阅的几家，表里的每千条价是额度用满时的价；EnsembleData 的额度按天给、当天不用就清零，用不满每条就更贵，月费照付。

**套餐档位**：Apify 商店页写的“起价”是高档套餐的单价，免费套餐的单价要高一倍多。

DataXAPI 没有月费和档位，失败不收费，每次返回都写明这次扣了多少。

## DataXAPI 的 TikTok 接口每次、每千条多少钱？

读的都是公开数据，一把 Key，不用你的 TikTok 账号。每千条按每次给多少条折算，条数来自各接口记录的真实返回。

全部 TikTok 接口的价格见[TikTok API 价格表](https://dataxapi.com/zh/pricing/tiktok/?ref=gh-answers)。

| 想取什么 | 接口 | 每次 | 每 1,000 条 |
| --- | --- | --- | --- |
| 按关键词搜视频，30 条一次 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 | 34 次 $0.068 |
| 一个话题标签下的视频，约 20 条一次 | [`tiktok.hashtags.videos.list`](../apis/tiktok/hashtags/videos/list.md) | $0.002 | 50 次 $0.1 |
| 一个账号发的视频，10 条一次 | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 | 100 次 $0.2 |
| 一条视频的评论，50 条一次，带评论人的国家或地区 | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 | 20 次 $0.04 |
| 一条评论下的回复，约 20 条一次 | [`tiktok.comments.replies.list`](../apis/tiktok/comments/replies/list.md) | $0.002 | 50 次 $0.1 |
| 一个账号的粉丝，约 50 个一次 | [`tiktok.users.followers.list`](../apis/tiktok/users/followers/list.md) | $0.002 | 20 次 $0.04 |
| 一条视频的详情：播放、点赞、评论、分享、收藏数 | [`tiktok.videos.get`](../apis/tiktok/videos/get.md) | $0.002 | 1,000 条 $2.00 |
| 一个账号的资料：简介、粉丝数、关注数、视频数 | [`tiktok.users.get`](../apis/tiktok/users/get.md) | $0.002 | 1,000 个 $2.00 |

## 一次搜索给什么？

下面是一次录下的返回：搜 `james webb telescope`，给了 30 条视频和翻下一页用的 `next_cursor`。每条有 ID、链接、描述、发布时间，作者的账号名、显示名和粉丝数，播放、点赞、评论、分享和收藏数。

要按话题批量取评论、用 Python 一页页翻，见[如何用 Python 批量获取 TikTok 评论](../guides/tiktok-comments-python.md)。

X、TikTok、Instagram、YouTube、Reddit 五个平台放在一起比，见[海外社媒数据 API 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)。

## 不写代码怎么取？

接上 DataXAPI 后直接说：“在 TikTok 搜 `protein coffee`，取 300 条视频，做成表格：时间、账号、描述、播放、点赞、评论、链接，再给播放最高的 10 条各取 100 条评论”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok 视频评论，$0.002 / 次
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok 用户作品，$0.002 / 次
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# TikTok 视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/videos/search" \
  --data-urlencode "query=space station" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`tiktok.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| What if the stars you're watchin… | C… | 353 | 11 | 19 | 7,561 | 2026-10-11 23:17 |
| Into the Eye of a Dying Star 🌌 J… | C… | 1,511 | 30 | 33 | 36,055 | 2026-09-29 16:12 |
| Zooming Into a Young Star’s Cosm… | C… | 3,202 | 54 | 95 | 70,498 | 2026-09-14 14:23 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-03。

- [TikTok：Research API](https://developers.tiktok.com/products/research-api/)
- [TikTok：Research API FAQ](https://developers.tiktok.com/doc/research-api-faq)
- [TikTok：Display API 概览](https://developers.tiktok.com/doc/display-api-overview)
- [TikTok：Commercial Content API](https://developers.tiktok.com/products/commercial-content-api/)
- Apify：TikTok Scraper
- Apify：TikTok Comments Scraper
- Apify 价格页
- Bright Data：TikTok Scraper API
- Data365 价格页
- SociaVault 价格页
- EnsembleData 价格页
- EnsembleData 接口文档

## 接着看

- [ChatGPT 能读 TikTok 吗？](can-chatgpt-read-tiktok.md)
- [TikTok 评论怎么导出 CSV](export-tiktok-comments-csv.md)
- [TikTok 达人的粉丝数和视频数据怎么批量查？一批账号的粉丝、获赞、近期播放和互动率](tiktok-creators-followers-video-stats-bulk.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/tiktok-data-api-alternatives-price-per-1000-videos/
