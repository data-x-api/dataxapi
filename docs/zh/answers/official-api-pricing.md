# 各平台官方 API 要多少钱？X、YouTube、Reddit、TikTok、Instagram、知乎、微博、公众号、小红书一张表

多数平台的官方 API 不按次收钱，难在门槛：要审核、只给自己或授权账号的数据、每天有上限。明码标价的主要是 X 和知乎：X 读一条别人的帖子 $0.005，1,000 条 $5；知乎每天有限时免费额度，用完后搜索 20 元／千次。只读公开内容、不想逐家申请，可以用 DataXAPI，X 帖子一页约 20 条 $0.002，知乎搜索一次 $0.002。

核对日期：2026-12-25，微信、小红书、抖音读于 2026-12-23，LinkedIn、Instagram、Telegram 读于 12 月上旬；都来自各平台自己的页面，出处在文末。

## 一张表看完

| 平台 | 官方收多少钱 | 主要的门槛和上限 |
|---|---|---|
| **X（推特）** | 先买额度，按读到的条数扣：别人的帖子 $0.005/条，用户 $0.010/个，读自己的数据 $0.001/条；同一条在同一个 UTC 日内一般只算一次；没有月费 | 每个账期最多读 300 万条帖子，再多签企业合同 |
| **YouTube** | 不收钱，按配额 | 每天 100 次搜索、100 次上传，其余接口共 10,000 单位；字幕只能下载你有权编辑的 |
| **Reddit** | 符合条件的免费，每分钟 100 次 | 商业使用要 Reddit 书面同意，费用另谈 |
| **TikTok** | 研究接口不标价 | 只给美国、欧洲、加拿大、巴西等地符合条件的研究者，非商业用途 |
| **Instagram** | Meta 文档没标价 | 要专业账号和过审的 Meta 应用；看别人的账号只有数字、没有评论内容；7 天最多查 30 个话题 |
| **Telegram** | Bot API 和 MTProto 免费；验证码服务 $0.01/条 | 机器人只收得到自己加入的频道 |
| **LinkedIn** | 自助开通的权限不收钱 | 自助开通的只能读登录者本人的姓名、头像、邮箱，和代他发帖、评论、点赞；读别人的资料、职位、公司主页要审核 |
| **知乎** | 每天有限时免费额度，按账号和服务分，以它的个人中心为准；用完后知乎搜索、问题回答 20 元／千次，全网搜索 5 元／千次 | 搜索一次最多 10 条、不能翻页；问题回答给的是摘要 |
| **微博** | 没查到公开的单价，超标准限额走商业接口 | 单个授权用户每天 100 次；评论只返回授权用户自己的 |
| **微信公众号** | 没查到按次收费 | 只管自己的公众号，读不了别人的文章 |
| **小红书** | 没查到按次收费 | 公开开放的只有登录信息；读笔记在内测，投放数据要品牌或服务商资质 |
| **抖音** | 没查到按次收费 | 用户授权后读他自己的数据；关键词搜视频要单独申请权限 |

抖音、小红书、微信各要什么资质，见[三家官方开放平台能拿到什么](official-open-platforms.md)。

## 同一件事，两边各多少钱

| 要做的事 | 走官方 | 用 DataXAPI |
|---|---|---|
| 读 X 上 1,000 条别人的帖子 | $5 | 约 50 次，$0.10 |
| 查 1,000 个 X 用户的资料 | $10 | $0.40 |
| YouTube 搜 300 次 | 至少 3 天，或申请加配额 | $0.30 |
| 下载 1,000 个别人的 YouTube 字幕 | 做不到 | $2 |
| 知乎搜 1,000 次，免费额度用完后 | 20 元，每次最多 10 条 | $2，每次最多 20 条，能翻页 |
| 搜小红书、抖音的公开内容 1,000 次 | 小红书没有这个接口，抖音要申请权限 | $20 |

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`x.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/x/posts/search.md) | 按关键词搜 X，一页约 20 条 | $0.002 |
| [`x.users.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/x/users/get.md) | X 用户资料，一次可查多个，按个计费 | $0.0004 |
| [`youtube.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/videos/search.md) | 按关键词搜 YouTube，一页约 20 个 | $0.001 |
| [`youtube.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/videos/transcript/get.md) | 一个视频的字幕 | $0.002 |
| [`zhihu.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/posts/search.md) | 按关键词搜知乎 | $0.002 |
| [`xiaohongshu.notes.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/notes/search.md) | 按关键词搜小红书 | $0.02 |

出错不收费，没有月费；全部接口和价格在[接口目录](../README.md)。

## 怎么选

- **自己的账号**：发内容、回评论、看后台数据，走官方。DataXAPI 只读公开内容。
- **别人的公开内容**：先看官方给不给，再看量。X 读得多、YouTube 搜得多、国内平台要看竞品，用数据接口。
- **做研究**：TikTok 和 Meta 都有给高校、非营利机构的通道，要申请。

## 直接跑

```bash
npx dataxapi login
npx dataxapi call x.posts.search 'query=weather forecast' --pages 5 --max-spend 0.01
npx dataxapi call zhihu.posts.search query=咖啡机推荐
```

## 出处

- X：[按量计价页](https://docs.x.com/x-api/getting-started/pricing)
- YouTube：[配额说明](https://developers.google.com/youtube/v3/determine_quota_cost)、[captions.download](https://developers.google.com/youtube/v3/docs/captions/download)
- Reddit：[Data API 说明](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki)、[Data API 条款](https://redditinc.com/policies/data-api-terms)
- TikTok：[Research API](https://developers.tiktok.com/products/research-api/)
- Instagram：[Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)、[话题搜索](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- Telegram：[Bots FAQ](https://core.telegram.org/bots/faq)、[Gateway](https://core.telegram.org/gateway)
- LinkedIn：[Getting Access to LinkedIn APIs](https://learn.microsoft.com/en-us/linkedin/shared/authentication/getting-access)
- 知乎：[服务价格](https://developer.zhihu.com/docs?key=billing_price)、[额度查询](https://developer.zhihu.com/docs?key=quota)
- 微博：[接口访问频次](https://open.weibo.com/wiki/%E6%8E%A5%E5%8F%A3%E8%AE%BF%E9%97%AE%E9%A2%91%E6%AC%A1%E6%9D%83%E9%99%90)、[comments/show](https://open.weibo.com/wiki/2/comments/show)
- 微信、小红书、抖音：见[三家官方开放平台能拿到什么](official-open-platforms.md)的出处

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [盯推特账号，官方 API 太贵怎么办](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/watch-x-accounts-official-api-too-expensive.md) · [LinkedIn API 价格](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/linkedin-api-pricing.md)

DataXAPI 团队
