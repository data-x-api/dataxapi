# TikTok 达人的粉丝数和视频数据怎么批量查？一批账号的粉丝、获赞、近期播放和互动率

把达人的账号名列成一张表，每个账号调一次 tiktok.users.get 取粉丝数、关注数、作品数和获赞数，再调一次 tiktok.users.videos.list 取一页视频（10 条）的播放、点赞、评论和分享；查 100 个达人，资料 $0.2、一页视频 $0.2，不用 TikTok 账号，也不用达人授权。TikTok 官方给品牌找达人的是 TikTok One：在网页里筛出达人，再逐个打开看详情，它的帮助页没有提到导出或 API（2026-12-03 读取）。DataXAPI 有 30 多个TikTok接口，一次 $0.001 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号名或编号取 TikTok 用户资料：显示名、简介、粉丝数、关注数、作品数、获赞数、是否认证 | [`tiktok.users.get`](../apis/tiktok/users/get.md) | $0.002 / 次 |
| 按账号名取一页 TikTok 用户发布的视频，每页 10 条：文案、互动数、发布时间、封面和播放地址，可按最新或最热排 | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 / 次 |
| 按关键词搜索 TikTok 账号，每页 30 个：账号名、显示名、粉丝数、关注数、作品数、获赞数 | [`tiktok.users.search`](../apis/tiktok/users/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能查到哪些数，用哪个接口？

读的都是公开账号和公开视频；账号资料和作品按账号名查，不限于加入了哪个平台计划的达人。

| 想知道 | 接口 | 每次 | 一次给什么 |
| --- | --- | --- | --- |
| 一个达人的体量 | [`tiktok.users.get`](../apis/tiktok/users/get.md) | $0.002 | 粉丝数、关注数、作品数、获赞数、是否认证、简介、注册时间 |
| 达人最近发得怎么样 | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 | 10 条视频，每条的播放、点赞、评论、分享、收藏、时长、发布时间、是否置顶；可按最新或最热排 |
| 还没有名单，先按关键词找达人 | [`tiktok.users.search`](../apis/tiktok/users/search.md) | $0.002 | 每页最多 30 个账号，每个带粉丝数、作品数和获赞数 |
| 某一条视频的最新数据（按视频编号或链接） | [`tiktok.videos.get`](../apis/tiktok/videos/get.md) | $0.002 | 播放、点赞、评论、分享、收藏数，作者，封面 |
| 达人的粉丝来自哪些国家 | [`tiktok.users.followers.list`](../apis/tiktok/users/followers/list.md) | $0.002 | 每页最多 50 个最新关注的粉丝，每个带账号登记的国家或地区 |

## 查一批达人要多少钱？

按次计费，没有月费。一个达人取一次资料、一页视频（10 条），就是两次调用；要看更多，视频多翻几页。失败不收费，成功的返回在 `meta.billing.amount` 里写明这次扣了多少。

| 达人数 | 只取资料 | 资料 + 1 页视频 | 资料 + 3 页视频 |
| --- | --- | --- | --- |
| 50 个 | $0.1 | $0.1 + $0.1 | $0.1 + $0.3 |
| 100 个 | $0.2 | $0.2 + $0.2 | $0.2 + $0.6 |
| 500 个 | $1.00 | $1.00 + $1.00 | $1.00 + $3.00 |

## 拿到数据后，怎么看一个达人值不值得合作？

粉丝数只说明以前积累了多少，下面几个数字更能看出达人现在的状态。按最新排翻页，凑够 10 到 30 条符合条件的视频再算。

**先去掉置顶的、别人的和图文帖**：按最新排时，置顶的排在最前面（`is_pinned` 为 true），往往是很久以前的爆款；列表里偶尔有别的账号发的（合拍等），按 `author.username` 只留达人本人的；图文帖的 `type` 不是 `video`，也不算进去。

**播放看中位数**：一条爆款能把平均播放拉高好几倍，中位数更接近一条普通视频能拿到的播放。

**互动率**：每条视频的（点赞 + 评论 + 分享）÷ 播放，再取中位数。

**播放和粉丝的比**：播放中位数 ÷ 粉丝数，用来在一批达人之间横向比。播放是视频的总播放，不只是粉丝在看；粉丝多、这个比很低的，值得多看一眼。

**更新频率**：凑出的 10 条视频最早和最晚的发布时间相隔几天。

要看粉丝来自哪些国家，取最新关注的几千个粉丝，按账号登记的国家或地区计数，看的是最近涨的粉丝，做法见[TikTok 账号的粉丝来自哪些国家](tiktok-follower-countries.md)。

## TikTok 官方有没有办法？

TikTok 给品牌找达人的地方是 TikTok One 里的 Creator Marketplace。按它的帮助页，品牌在达人列表上按国家或地区、粉丝数、受众的年龄性别、播放中位数和互动率加筛选，再逐个打开达人看粉丝增长、播放和受众分析，加进名单、邀请合作。

支持页写明，企业账号只能在网页版用 TikTok One；这些帮助页都没有提到导出、批量下载或 API。

TikTok 开发者平台的 Research API 要符合条件的研究者申请获批，用于非商业研究，FAQ 写明创作者、广告主和商业用户不在范围内；Display API 只能读授权了你应用的用户的主页和公开视频。

海外几个平台的数据接口放在一起比价格，见[海外社媒数据 API 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)；只看 TikTok 的，见[TikTok 数据 API 替代方案](tiktok-data-api-alternatives-price-per-1000-videos.md)。

## 一页视频给什么？

下面是一次录下的返回：取 `nasa` 最新的视频，一页 10 条，第一条是置顶视频（`is_pinned` 为 true）。每条有播放（`metrics.views`）、点赞、评论、分享、收藏和发布时间，作者带粉丝数；翻下一页把 `page.next_cursor` 作为 `cursor` 传回。

## 不写代码怎么查？

接上 DataXAPI 后直接说：“这 50 个 TikTok 账号（贴账号名），每个取资料，再按最新翻视频，去掉置顶的、别人发的和图文帖，凑够 10 条视频，做成表格：账号、粉丝数、获赞数、播放中位数、互动率中位数、这 10 条跨了几天，按播放中位数从高到低排”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 用户资料，$0.002 / 次
npx dataxapi call tiktok.users.get 'id=6767146744805213190'

# TikTok 用户作品，$0.002 / 次
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# TikTok 用户搜索，$0.002 / 次
npx dataxapi call tiktok.users.search 'query=nike'

# TikTok 用户作品连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.users.videos.list 'username=nasa' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/users/get" \
  --data-urlencode "id=6767146744805213190" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`tiktok.users.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 名称 | U… |
| 粉丝 | 605,660 |
| 作品 | 364 |
| 关注 | 92 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-03。

- [TikTok One：怎么找达人](https://ads.tiktok.com/resources/help/article/how-to-find-creators-who-work-with-tiktok-one)
- [TikTok 支持页：TikTok One 加入条件](https://support.tiktok.com/en/business-and-creator/tiktok-one/creator-marketing)
- [TikTok：Research API FAQ](https://developers.tiktok.com/doc/research-api-faq)
- [TikTok：Display API 概览](https://developers.tiktok.com/doc/display-api-overview)

## 接着看

- [ChatGPT 能读 TikTok 吗？](can-chatgpt-read-tiktok.md)
- [TikTok 评论怎么导出 CSV](export-tiktok-comments-csv.md)
- [TikTok 数据 API 替代方案（2026）：每 1,000 条视频、评论多少钱，逐家对比](tiktok-data-api-alternatives-price-per-1000-videos.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/tiktok-creators-followers-video-stats-bulk/
