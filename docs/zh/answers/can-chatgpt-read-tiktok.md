# ChatGPT 能读 TikTok 吗？

接上 DataXAPI 就能：在 ChatGPT 里把 DataXAPI 的 MCP 服务添加成连接器，它就能搜 TikTok、读视频的数据和字幕、翻评论。DataXAPI 有 30 多个TikTok接口，一次 $0.001 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按视频编号或链接取一页 TikTok 评论，每页 50 条：正文、评论者和评论者账号的国家或地区、点赞数、回复数等 | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 / 次 |
| 按视频编号或链接取 TikTok 视频里说的话：全文和带时间的分段，可用 lang 指定字幕语言 | [`tiktok.videos.transcript.get`](../apis/tiktok/videos/transcript/get.md) | $0.002 / 次 |
| 按账号名取一页 TikTok 用户发布的视频，每页 10 条：文案、互动数、发布时间、封面和播放地址，可按最新或最热排 | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么接到 ChatGPT

在 ChatGPT 里打开设置 → 应用与连接器（Apps & Connectors），在高级设置里打开开发者模式，再创建连接器：填 DataXAPI 的 MCP 地址，认证方式选 OAuth。ChatGPT 会带你到 DataXAPI 登录，你选它用哪把 Key、花费上限多少，然后同意。整个过程不用在 ChatGPT 里填 Key。

## 其他 AI 客户端

Claude 用同一个地址添加成自定义连接器。Claude Code、Cursor、Codex 用 `dataxapi setup` 一条命令写好配置；n8n 和 Cherry Studio 手动填地址和 Key。

## 接上以后能做什么

这个 MCP 服务有五个工具：找接口、看接口说明、调用、读长返回里被截掉的部分、查账户。直接用大白话问，比如“取这条 TikTok 视频下的评论，总结大家的槽点”，AI 会自己挑接口去调。

每次调用和平时一样从余额里扣，读的也只是公开数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok 视频评论，$0.002 / 次
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok 视频字幕，$0.002 / 次
npx dataxapi call tiktok.videos.transcript.get 'id=7665840565958872333'

# TikTok 视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out 结果.json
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

## 接着看

- [TikTok 评论怎么导出 CSV](export-tiktok-comments-csv.md)
- [TikTok 数据 API 替代方案（2026）：每 1,000 条视频、评论多少钱，逐家对比](tiktok-data-api-alternatives-price-per-1000-videos.md)
- [TikTok 达人的粉丝数和视频数据怎么批量查？一批账号的粉丝、获赞、近期播放和互动率](tiktok-creators-followers-video-stats-bulk.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- 教程：[小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案](../guides/video-to-text-xiaohongshu-bilibili-douyin.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/can-chatgpt-read-tiktok/
