# B站数据怎么采集？创作中心、开放平台、爬虫、数据接口怎么选

5 种办法：自己账号的数据在 B 站创作中心看；B 站开放平台只给授权的 UP 主自己的数据，权限里没有搜索；热门和单个视频可以在网页上手动看；别人的公开视频、评论和 UP 主，量大或要定期取，就自己写爬虫或用数据接口。用 DataXAPI，搜一页视频 $0.002，不用你的 B 站账号、Cookie 和 wbi 签名。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-11-20，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按 BV 号或链接取一个 B 站视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、标签、分区、IP 属地等 | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 / 次 |
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在视频的 BV 号取一页回复：正文、回复者、点赞数、回复的是哪一条、发布时间 | [`bilibili.comments.replies.list`](../apis/bilibili/comments/replies/list.md) | $0.002 / 次 |
| 按用户编号取 B 站用户资料：昵称、签名、头像、是否认证和认证说明、粉丝数、关注数、投稿视频数、累计获赞、账号等级等 | [`bilibili.users.get`](../apis/bilibili/users/get.md) | $0.002 / 次 |
| 按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间 | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 / 次 |
| 取一页 B 站综合热门视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、分区、IP 属地、推荐理由 | [`bilibili.videos.trending`](../apis/bilibili/videos/trending.md) | $0.002 / 次 |
| 取 B 站当前的热搜词榜，最多 50 个词，带名次、热度和榜单上显示的那句话 | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 5 种办法各能拿到什么？

按能拿到什么、要不要账号、花费、维护和风险比。价格按 DataXAPI 现行价目，失败不收费。

| 办法 | 能拿到什么 | 账号和登录 | 花费 | 维护 | 风险 |
| --- | --- | --- | --- | --- | --- |
| B 站创作中心 | 自己投稿的播放、互动和粉丝数据 | 用自己的账号登录 | 免费 | 不用维护 | 只能看自己的号 |
| B 站开放平台 | 授权用户自己的资料、视频、专栏、直播间等数据；权限列表里没有搜索 | 注册开发者、建应用、用户授权 | 见平台文档 | 跟着平台的权限调整 | 读不到别人的内容 |
| 网页上手动看 | 页面上看得到的标题、播放、点赞、评论，综合热门榜 | 浏览器打开就能看 | 免费，花的是人工 | 不用维护 | 量一大就记不过来 |
| 自己写爬虫 | 网页接口能返回的 | 网页接口要 wbi 签名，还要处理会话和出口 IP | 开发的人力，加代理 | 签名和接口一变就要修 | 频率稍高返回 -352，再高变成 HTTP 412 |
| 数据接口（DataXAPI） | 视频搜索、视频详情、评论和回复、UP 主和投稿、热门和热搜，同一种格式 | 一把 Key，不用你的平台账号 | 按次付费，一次 $0.002 | 不用你维护 | 不用你的账号，你的号不受影响 |

## 怎么选？

只复盘自己的号：创作中心。做给 UP 主登录使用的应用：开放平台。偶尔看几十个视频：网页上手动看。要批量、定期取别人的视频、评论和 UP 主，或者接进表格、BI 和 AI：用数据接口，不用养账号，也不用跟着签名和风控改代码。

## 用数据接口采什么、多少钱？

搜 3 页视频，再取前 30 个视频各 2 页评论，一共 63 次，合计 $0.126。100 个 UP 主每周查一次投稿，一个月约 400 次，$0.8。

| 想采什么 | 接口 | 价格 |
| --- | --- | --- |
| 按关键词搜视频，可按最新或播放最多排 | `bilibili.videos.search` | 一页 $0.002 |
| 一个视频的播放、点赞、投币、收藏、弹幕数 | `bilibili.videos.get` | 每个 $0.002 |
| 视频的评论和回复 | `bilibili.videos.comments.list`、`bilibili.comments.replies.list` | 一页 $0.002 |
| 按关键词找 UP 主，看粉丝数 | [`bilibili.users.search`](../apis/bilibili/users/search.md) | 一页约 20 个 $0.002 |
| UP 主资料和全部投稿 | `bilibili.users.get`、`bilibili.users.videos.list` | 投稿一页约 30 条 $0.002 |
| 视频弹幕（按分 P 取），带出现的时间 | [`bilibili.videos.danmaku.list`](../apis/bilibili/videos/danmaku/list.md) | $0.002 一次 |
| 综合热门和热搜 | `bilibili.videos.trending`、`bilibili.trends.list` | $0.002 一次 |

## B 站弹幕怎么取？

两次调用。先用 `bilibili.videos.get` 加 `view=full` 取视频（$0.002），返回的 `ext.cid` 是第一个分 P 的编号；再把它填进 `bilibili.videos.danmaku.list` 的 `cid`（$0.002），一次返回弹幕文字、出现在第几秒、发送时间、显示方式和颜色。取到的是平台此刻展示的弹幕：弹幕少的视频给全部，多的由平台按时长限量，视频越长给得越多。

## 按要做的事：一个月花多少、怎么少花

按 30 天算，价格按现行价目，失败不收费。把数字换成你自己的就行。

| 要做的事 | 怎么调 | 一个月 | 怎么少花 |
| --- | --- | --- | --- |
| 盯 20 个同行 UP 主的新投稿 | 每天各取投稿第 1 页（`bilibili.users.videos.list`，新的在前），600 次 | $1.2 | 碰到已经存过的视频就不再翻页；改成每周查一次，约 $0.16 |
| 跟一个关键词的新视频和评论 | 每天按最新搜 1 页，再给评论最多的 5 个视频各取 1 页评论：30 次搜索、150 次评论 | $0.36 | 搜索结果已经带播放和评论数，不用再逐个取详情；只给评论多的视频拉评论 |
| 看 B 站热搜 | 每小时取一次 `bilibili.trends.list`，720 次 | $1.44 | 隔几个小时看一眼就够的话，本站的[B站热搜榜](https://dataxapi.com/zh/tools/hot-search/bilibili/?ref=gh-answers)每 4 小时更新一次，免费看 |

## 一次真实调用长什么样？

`bilibili.videos.search` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。每个视频的编号在 `id`，播放、点赞、收藏、评论数在 `metrics`；下一页把 `page.next_cursor` 作为 `cursor` 传回去。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读，换成你自己的 Key 就能跑。

## B 站有官方 API 吗？

有。B 站开放平台给 UP 主和开发者管理授权用户自己的内容，权限列表里是授权用户自己的资料、视频、专栏、直播间、店铺等数据，没有搜索。要读别人的公开视频和评论，用数据接口。

## BV 号和 mid 是什么？

视频用 BV 号（BV1 开头共 12 位），也可以原样粘贴视频链接或 b23.tv 短链接；UP 主用用户编号 mid，就是空间链接 space.bilibili.com/ 后面的数字。

## 数据是实时的吗？

按编号、关键词、账号的调用都在调用时现取，每个返回带 `meta.fetched_at`，写着这份数据是什么时候取的。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的 B 站账号，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站视频搜索，$0.002 / 次
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# B站视频详情，$0.002 / 次
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# B站视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/bilibili/videos/search" \
  --data-urlencode "query=机械键盘" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`bilibili.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 【2026年9月键盘推荐】万字爆肝！开学季千元内性价比键盘自费实… | 超… | 15,676 | 1,537 | 1,490,952 | 2026-09-03 03:15 |
| 谁的机械键盘放我这里了！为电竞而生，雷蛇v3竞技版键盘开箱… | 侵… | 0 | 1 | 0 | 2026-10-11 23:42 |
| — | 让… | 1,651 | 565 | 98,212 | 2026-09-16 07:15 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-20。

- [B 站创作中心](https://member.bilibili.com/platform/home)
- [B 站开放平台：权限列表](https://member.bilibili.com/arcopen/user/config/scopetype)
- yutto issue 876：-352 和 412

## 接着看

- [B站 API 有哪些？视频、评论、UP 主数据怎么取](../answers/bilibili-data-apis.md)
- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](../answers/bilibili-mcp.md)
- [B 站评论怎么批量导出](../answers/export-bilibili-comments.md)
- [B 站视频评论怎么按最新时间取？](../answers/bilibili-comments-newest-first.md)
- [怎么让 AI 读知乎、B 站、微博](../answers/ai-read-zhihu-bilibili-weibo.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/how-to-collect-bilibili-data/
