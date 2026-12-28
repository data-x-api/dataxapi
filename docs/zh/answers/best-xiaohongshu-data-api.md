# 小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选

小红书开放平台目前只开放用户基本信息，读笔记的权限还写着规划中。所以要公开笔记和评论只有两条路：自己爬，或者用第三方接口。DataXAPI 有 30 个小红书接口，一把 Key 就能调，不用你的账号和 Cookie。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三条路

官方部分按文末日期核对过它自己的文档。

| 办法 | 能拿什么 | 要准备什么 |
| --- | --- | --- |
| 官方开放平台 | 授权用户的昵称、头像等 | 应用、审核、用户授权 |
| 自己爬 | 看你能维护到什么程度 | 账号、签名、代理，坏了要修 |
| 第三方接口 | 笔记、评论、博主 | 一把 Key，按次付费 |

## 选第三方接口看什么

看四件事：除了搜索，够不够用（评论、博主、蒲公英）；怎么计费，付钱前能不能看到价格；要不要你的账号；能不能接进你的 AI。

DataXAPI 的小红书接口覆盖笔记搜索和详情、评论和回复、用户和他的笔记、蒲公英博主和关键词。价格全部公开，每次返回都写明扣了多少。

## 第三方小红书接口里，哪几家能取评论和蒲公英？

笔记搜索、评论、蒲公英三样，DataXAPI 都列了，其中蒲公英 14 个接口，是 2026-11-20 读过的 7 家里最多的。红狐的蒲公英标着下线，笔记搜索标 T+1；SocialCrawl、SocQ、极媒数据没列蒲公英。

DataXAPI 是我们做的。抖音、小红书、微信 8 家的完整对照见[中国社媒数据 API 哪家好](../compare/best-chinese-social-media-data-apis.md)。

| 服务 | 笔记搜索 | 评论 | 蒲公英博主 | 数据多新（对方的说法） |
| --- | --- | --- | --- | --- |
| **DataXAPI** | 有 | 有，含回复 | 14 个接口 | 调用时去取；`meta.fetched_at` |
| Qovia | 有 | 有，含回复 | 12 个接口 | 没写 |
| SocQ | 有 | 有，含回复 | 没列出 | 没写 |
| 红狐 RedFox | 有 | 一级评论，分两步取 | 标着下线 | 标 T+1 |
| SocialCrawl | 有 | 有 | 没列出 | 共享缓存：搜索约 2 分钟 |
| 极媒数据（Xmedi） | 有 | 有，含回复 | 没列出 | 每次返回带 `meta.observed_at` 和 `meta.basis`，写明是本次现取还是复用 |
| Apify 商店 | 第三方 Actor | 第三方 Actor | 第三方 Actor | 看各个 Actor |

## 后来加的：笔记的文件

两个接口给笔记的无水印文件：`xiaohongshu.notes.media.get` 给图文笔记每张图的最大尺寸和实况图视频，`xiaohongshu.videos.media.get` 给视频笔记的各档清晰度和字幕文件。它们不在上面数的那些接口里。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [小红书开放平台：授权范围](https://openaccount.xiaohongshu.com/docs/scope)
- [小红书开放平台：API 参考](https://openaccount.xiaohongshu.com/docs/api-reference)
- Qovia 接口定义（2026-11-20 读）
- SocQ 的 llms.txt（2026-12-08 读）
- 红狐小红书接口文档（2026-11-20 读）
- SocialCrawl 小红书接口（2026-11-20 读）
- 极媒数据小红书接口目录（2026-12-08 读）
- Apify 商店搜索（2026-11-20 读）

## 接着看

- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](xiaohongshu-mcp-without-login.md)
- [小红书数据怎么导出？](export-xiaohongshu-data.md)
- [小红书数据怎么采集？官方后台、插件、爬虫、数据接口怎么选](how-to-collect-xiaohongshu-data.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/best-xiaohongshu-data-api/
