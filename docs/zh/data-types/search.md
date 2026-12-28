# 按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台

按一个词搜公开内容，带作者、互动数和发布时间：DataXAPI 有 15 个这样的接口，覆盖 15 个平台，一次 $0.001 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来监测品牌提及、找选题、盯竞品。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| B站 | [B站视频搜索](../apis/bilibili/videos/search.md) | `bilibili.videos.search` | $0.002 / 次 |
| 抖音 | [抖音视频搜索](../apis/douyin/videos/search.md) | `douyin.videos.search` | $0.02 / 次 |
| 快手 | [快手视频搜索](../apis/kuaishou/videos/search.md) | `kuaishou.videos.search` | $0.02 / 次 |
| LinkedIn | [LinkedIn 帖子搜索](../apis/linkedin/posts/search.md) | `linkedin.posts.search` | $0.002 / 次 |
| Threads | [Threads 帖子搜索](../apis/threads/posts/search.md) | `threads.posts.search` | $0.002 / 次 |
| TikTok | [TikTok 视频搜索](../apis/tiktok/videos/search.md) | `tiktok.videos.search` | $0.002 / 次 |
| 微博 | [微博实时搜索](../apis/weibo/posts/search.md) | `weibo.posts.search` | $0.002 / 次 |
| X（推特） | [X 帖子搜索](../apis/x/posts/search.md) | `x.posts.search` | $0.002 / 次 |
| 小红书 | [小红书笔记搜索](../apis/xiaohongshu/notes/search.md) | `xiaohongshu.notes.search` | $0.02 / 次 |
| YouTube | [YouTube 视频搜索](../apis/youtube/videos/search.md) | `youtube.videos.search` | $0.001 / 次 |
| 微信视频号 | [微信搜一搜视频号视频搜索](../apis/wechat_channels/videos/search.md) | `wechat_channels.videos.search` | $0.02 / 次 |
| 微信搜一搜 | [微信搜一搜综合搜索](../apis/wechat/posts/search.md) | `wechat.posts.search` | $0.02 / 次 |
| Reddit | [Reddit 帖子搜索](../apis/reddit/posts/search.md) | `reddit.posts.search` | $0.002 / 次 |
| 知乎 | [知乎内容搜索](../apis/zhihu/posts/search.md) | `zhihu.posts.search` | $0.002 / 次 |
| Pinterest | [Pinterest 图钉搜索](../apis/pinterest/pins/search.md) | `pinterest.pins.search` | $0.002 / 次 |

## 每个接口给什么

- **B站视频搜索**：按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长。
- **抖音视频搜索**：按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数。
- **快手视频搜索**：按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间、是视频还是图集，视频带时长。
- **LinkedIn 帖子搜索**：按搜索词找公开的 LinkedIn 帖子：正文、作者、发布时间、点赞（全部心情）数、评论数。
- **Threads 帖子搜索**：按搜索词找 Threads 帖子：正文、作者、发布时间、点赞、回复、转发。
- **TikTok 视频搜索**：按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间。
- **微博实时搜索**：按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题。
- **X 帖子搜索**：按搜索词找 X 帖子，可按热门或最新排。
- **小红书笔记搜索**：按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开。
- **YouTube 视频搜索**：按搜索词找 YouTube 视频，可按相关或播放数排、按发布时间筛：标题、频道、播放数、时长。
- **微信搜一搜视频号视频搜索**：按搜索词在微信搜一搜里取一页视频号视频，可按相关、最新或最热排、按发布时间筛：文案、发布账号的名称和头像、发布时间、点赞和收藏数、时长、封面。
- **微信搜一搜综合搜索**：按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频。
- **Reddit 帖子搜索**：按搜索词取一页 Reddit 帖子，可按相关、最新或最高分排，可限定发布时间。
- **知乎内容搜索**：按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排。
- **Pinterest 图钉搜索**：按搜索词找 Pinterest 图钉：标题、描述、图片、发布者、发布时间、指向的网页。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# B站视频搜索，$0.002 / 次
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`douyin.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
