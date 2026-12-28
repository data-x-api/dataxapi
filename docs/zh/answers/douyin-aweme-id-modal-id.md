# 抖音 aweme_id、modal_id 是什么？v.douyin.com 短链接怎么用？

aweme_id 是抖音作品的编号，一长串数字。modal_id 是在信息流、搜索页或主页上弹出视频时，网址里带的同一个编号。v.douyin.com 是 App 的短链接。DataXAPI 的视频接口收编号（id），也收这几种链接（url）。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 分别是什么

作品自己的页面是 `https://www.douyin.com/video/<aweme_id>`，图文是 `/note/<aweme_id>`。据公开的开源项目说明，这个编号是 19 位数字，要当文本处理，因为它超出了 JavaScript 能精确表示的整数范围。虚构的例子：`1234567890123456789`。

网页版在信息流、搜索页或某个主页上弹出一条视频时，地址栏还是原来那一页，后面加上 `?modal_id=<aweme_id>`。公开的开源项目这样说明，DataXAPI 也实录到了。

App 分享出来的是一段口令，里面有 `https://v.douyin.com/<短码>/`。短码不是编号，要打开一次才知道它跳到哪条视频或哪个主页。

## DataXAPI 收什么

`douyin.videos.get`、`douyin.videos.comments.list`、`douyin.videos.metrics` 用 `id` 收编号。`url` 原样收：`/video/` 或 `/note/` 链接、带 `modal_id` 的链接、手机上打开分享时的页面（m.douyin.com 或 iesdouyin.com）、v.douyin.com 短链接，或含其中一种的整段分享口令。

v.douyin.com 短链接由我们打开一次，看它跳到哪条视频。一个链接里同时指向两条不同的作品（作品页上又弹出了另一条），这种不收。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频详情，$0.002 / 次
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音视频播放量，$0.002 / 次
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# 抖音视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.videos.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 女孩平移灯光扫过模型，那些身影也似“活”了过来……网友：不知不觉… |
| 作者 | 央… |
| 赞 | 171,024 |
| 评论 | 111 |
| 分享 | 6,934 |
| 发布时间 (UTC) | 2026-10-10 07:37 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- Douyin_TikTok_Download_API（开源项目）：常见问题和术语表
- MediaCrawler（开源项目）：抖音链接写法

## 接着看

- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音视频的完播率和播放量怎么查？（星图视频报告 API）](douyin-video-completion-rate.md)
- [抖音博主所有视频数据怎么导出](export-douyin-creator-videos.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-aweme-id-modal-id/
