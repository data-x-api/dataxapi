# TikTok 评论怎么导出 CSV

跑 dataxapi run comments platform=tiktok id=视频编号 pages=10 --out comments.csv。每页 50 条，最多取 500 条，写成 CSV：评论编号、正文、评论者、点赞、回复数、时间。每页 $0.002，共 $0.02。不用你的 TikTok 账号。DataXAPI 有 30 多个TikTok接口，一次 $0.001 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取一页 TikTok 评论，每页 50 条：正文、评论者和评论者账号的国家或地区、点赞数、回复数等 | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在的视频编号取一页回复，每页 20 条：正文、回复者、点赞数、发布时间、回复的是哪一条 | [`tiktok.comments.replies.list`](../apis/tiktok/comments/replies/list.md) | $0.002 / 次 |
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按账号名取一页 TikTok 用户发布的视频，每页 10 条：文案、互动数、发布时间、封面和播放地址，可按最新或最热排 | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 超过 500 条，或者很多条视频

一轮 Skill 最多 10 页。更多的话，`dataxapi call tiktok.videos.comments.list url=视频链接 --pages 20 --max-spend 0.04 --out comments.json` 约 1,000 条、$0.04，结果是 JSON，几行代码或者你的 AI 就能转成 CSV。跨境卖家做调研：20 条视频各 2 页，40 次调用，$0.08，约 2,000 条。

回复要另调 `tiktok.comments.replies.list`，20 条 $0.002。找视频用 `tiktok.videos.search` 或 `tiktok.users.videos.list`。要从表里挖痛点，让 AI 分类并写出现次数。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 视频评论，$0.002 / 次
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok 评论回复，$0.002 / 次
npx dataxapi call tiktok.comments.replies.list 'id=7666131725864813319' 'post_id=7665840565958872333'

# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok 视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`tiktok.videos.comments.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| Let's go to Andromeda lol.😅… | D… | 1,430 | 37 | 2026-10-08 14:20 |
| but sure lets say that space is… | l… | 297 | 13 | 2026-10-08 18:38 |
| Can’t believe this stuff is maki… | T… | 875 | 4 | 2026-10-08 13:28 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [ChatGPT 能读 TikTok 吗？](can-chatgpt-read-tiktok.md)
- [TikTok 数据 API 替代方案（2026）：每 1,000 条视频、评论多少钱，逐家对比](tiktok-data-api-alternatives-price-per-1000-videos.md)
- [TikTok 达人的粉丝数和视频数据怎么批量查？一批账号的粉丝、获赞、近期播放和互动率](tiktok-creators-followers-video-stats-bulk.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-tiktok-comments-csv/
