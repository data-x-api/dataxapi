# 自己写爬虫还是用数据接口？花费、维护和封号风险怎么选

看量和人手：偶尔取一点、有人能长期维护，可以自己写爬虫；要定期、大量、跨平台取，或者接给 AI，用数据接口：爬虫要自己养账号、处理签名和风控、跟着平台改版修，数据接口带一把 Key 按次付费。用 DataXAPI，小红书搜一页笔记 $0.02，不用你的账号。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-11-20，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间 | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 / 次 |
| 按用户编号取一页该用户主页上的微博（原创和转发），新的在前：正文（长微博在这里是截短的）、点赞、评论、转发数、视频播放数等 | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两种做法差在哪？

按能拿到什么、要不要账号、花费、维护和风险比。

| 比较项 | 自己写爬虫 | 数据接口（DataXAPI） |
| --- | --- | --- |
| 能拿到什么 | 网页和 App 上看得到的，看你能维护到什么程度 | 接口页上列出的字段，每个接口都有一份录制的真实返回 |
| 账号和登录 | 多数要平台账号和 Cookie，量大还要代理 | 一把 Key，不用平台账号 |
| 花费 | 开发和维护的人力，加账号、代理 | 按次付费，每个接口页写着价格，失败不收费 |
| 维护 | 平台改签名、改接口就要修，每个平台一套解析 | 不用你维护；各平台同一种格式，换平台不用重写解析 |
| 风险 | 频率一高被限制，严重的封号 | 不用你的账号，你的号不受影响 |

## 各平台自己爬会遇到什么？

下表是开源项目的代码和问题反馈里写的，不是平台的公开说明；怎么绕过，这里不讲。

| 平台 | 要处理的 | 常见的拦截 | DataXAPI 的对应接口 |
| --- | --- | --- | --- |
| 小红书 | 请求头签名 `X-S`、`X-T`、`x-S-Common`，账号 Cookie | HTTP 461，代码 300011“检测到账号异常” | `xiaohongshu.notes.search`，一页 $0.02 |
| 抖音 | `a_bogus` 签名，`msToken`、`ttwid` 这类 Cookie 和参数 | 签名和参数不对就拿不到数据 | `douyin.videos.search`，一页 $0.02 |
| B 站 | wbi 签名，会话和出口 IP | -352，频率稍高变成 HTTP 412 | `bilibili.users.videos.list`，一页 $0.002 |
| 微博 | 移动端网页接口 `m.weibo.cn`，Cookie | `432 Client Error`，一般是被暂时限制 | `weibo.users.posts.list`，一页 $0.002 |
| 公众号 | 登录自己的公众号后台导出 | 开源导出工具 wechat-article-exporter 2026-07-30 起停止维护，说明是它依赖的微信接口已被关闭 | `wechat_mp.accounts.articles.list`，一页 $0.02 |

## 怎么选？

一次性取一点、团队里有人能长期维护、要的东西接口里没有：可以自己写。要定期取、量大、跨几个平台，或者要接进表格、BI 和 AI，又不想让自己的号担风险：用数据接口，先用免费试用对一遍字段再决定。

## 按量算一下

每天搜 10 个词、各 5 页小红书笔记，一个月 1,500 次，$30.00。100 个 B 站 UP 主每周查一次投稿，一个月约 400 次，$0.8。10 个词每天在微博各搜 5 页，一个月 $3.00。

## 一次真实调用长什么样？

`xiaohongshu.notes.search` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。每篇笔记的编号在 `id`，作者在 `author`，点赞、评论、分享、收藏在 `metrics`；下一页把 `page.next_cursor` 作为 `cursor` 传回去。爬虫里的搜索、翻页、解析，这里是一次调用。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读，换成你自己的 Key 就能跑。

## 用数据接口会封我的号吗？

不会用到你的号：调用只带 DataXAPI 的 Key，不用你的平台账号、Cookie 和代理。

## 原来的爬虫代码能换成接口吗？

大多一一对应：搜索、详情、评论、账号作品各是一个接口；翻页把 `page.next_cursor` 作为 `cursor` 传回去；作者都在 `author`，互动数都在 `metrics`，换平台不用重写解析。

## 数据是实时的吗？

按编号、关键词、账号的调用都在调用时现取，每个返回带 `meta.fetched_at`，写着这份数据是什么时候取的。

## 采集要注意什么？

只采公开的内容。手动复制、插件和爬虫都要登录你自己的平台账号，翻得快了、量大了容易被限制，严重的会封号；数据接口不用你的账号。能读到不等于能再发布，拿来做什么要符合法律和作者的权利，涉及个人信息的更要小心。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# B站用户投稿，$0.002 / 次
npx dataxapi call bilibili.users.videos.list 'id=8047632'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/notes/search" \
  --data-urlencode "query=咖啡" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-20。

- MediaCrawler：小红书客户端代码
- MediaCrawler issue 757：461 和 300011
- f2（开源项目）：抖音工具代码
- yutto issue 876：-352 和 412
- weibo-crawler issue 565：432 是什么
- wechat-article-exporter 的 README

## 接着看

- [DataXAPI 和阿里的 DataX 是一回事吗](../answers/dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](../answers/deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](../answers/doubao-social-media-data.md)
- [DataXAPI 可靠吗、靠谱吗？能自己核对的事实](../answers/is-dataxapi-reliable.md)
- [用数据接口会封我的小红书、抖音账号吗](../answers/will-data-api-get-my-account-banned.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/scraper-vs-data-api/
