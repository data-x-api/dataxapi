# 社媒数据接口常见问题：按平台说清能取什么、不能取什么

DataXAPI 的 500 多个接口只读各平台公开可见的数据，不登录你的账号，不能发帖、点赞、评论，也不读私信和后台数据。下面按平台列出能取什么、不能取什么，以及大家最常问的计费、账号和合规问题。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |
| 按 BV 号或链接取一个 B 站视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、标签、分区、IP 属地等 | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 / 次 |
| 按作品编号或链接取一条快手视频：文案、作者、播放数、互动数、发布时间 | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 / 次 |
| 按微博编号取一条微博：全文（长微博也是全文）、作者、点赞、评论、转发、阅读数（视频微博是播放数）、图片、话题、IP 属地 | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 / 次 |
| 按回答编号或链接取一条知乎回答：所属问题、正文、作者、发布时间 | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每个平台能取什么、不能取什么？

“不能取”的是平台不公开或只给本人看的数据。

| 平台 | 能取 | 不能取 |
| --- | --- | --- |
| 小红书 | 笔记、评论和回复、用户、话题、热点、商城商品和评价、蒲公英博主和关键词指数 | 笔记浏览量（平台不公开） |
| 抖音 | 视频、评论和回复、用户和作品、热榜、视频播放量、巨量算数、星图达人 | 账号后台的粉丝明细和收入 |
| 公众号 | 文章全文、文章列表、阅读点赞等互动数、精选评论和回复、账号资料和主体 | 没有被精选的留言 |
| 视频号 | 作品、评论和回复、账号和合集、直播回放、搜一搜视频 | 播放量 |
| B站 | 视频、评论和回复、UP 主和投稿、热门、热搜 | 弹幕全文 |
| 快手 | 视频、评论和回复、用户和作品、热榜 | 直播间数据 |
| 微博 | 微博全文、评论和回复、点赞用户、用户和粉丝、热搜 | 仅粉丝可见的微博 |
| 知乎 | 回答和文章、问题、评论和回复、专栏、想法、用户和粉丝、热榜 | 付费内容全文 |

## 怎么收费？

按次付费，没有订阅，每个接口有自己的标价，失败不扣费。注册送 $0.1 试用金，不用绑卡；之后 $10 起充，支付宝、银行卡都能付。

## 要不要平台账号或 Cookie？

不要。你只拿一把 DataXAPI 的 Key，不登录任何平台，不用 Cookie，也不用养设备，所以也不会连累你的账号。

## 数据是实时的吗？

是。每次调用都当场去平台取，返回里的 `meta.fetched_at` 写明取到的时间；热榜是每隔几分钟刷新一次的快照。

## 用这些数据合规吗？

只读公开可见的数据。拿到以后怎么用要自己把握：涉及个人信息的，按《个人信息保护法》处理；不要拿来骚扰用户、搬运内容或做平台禁止的事。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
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

## 接着看

- [社媒数据接口给 AI 用要多少 token？每个接口逐个实测](social-media-api-token-benchmark.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- [DataXAPI 可靠吗、靠谱吗？能自己核对的事实](is-dataxapi-reliable.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/social-media-data-api-faq/
