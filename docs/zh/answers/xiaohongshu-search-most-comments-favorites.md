# 小红书怎么搜最近一周评论最多、收藏最多的笔记？只看视频或图文

1 次调用一页 20 篇：xiaohongshu.notes.search 传关键词，sort=most_comments 按评论最多、sort=most_favorites 按收藏最多，published_within=week 只要最近一周，type=video 或 image 只要视频或图文，$0.02 一页。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 参数都有哪些值？

每篇带标题、正文摘录、作者、点赞、收藏、评论数和发布时间，`ext.is_sponsored` 标出报备的合作笔记。评论多常说明话题有争议或有人求链接，收藏多说明是干货，两个排序一起看选题更准。

| 参数 | 取值 |
| --- | --- |
| `sort` | `relevance` 综合（默认）、`latest` 最新、`popular` 最多点赞、`most_comments` 最多评论、`most_favorites` 最多收藏 |
| `published_within` | `day` 一天内、`week` 一周内、`half_year` 半年内；不写不限 |
| `type` | `video` 只要视频、`image` 只要图文；不写都要 |

## 取到之后呢？

要全文和发布 IP 属地用 `xiaohongshu.notes.get`；要看评论区在说什么，用 `xiaohongshu.notes.comments.list` 传 `sort=popular` 取点赞最多的评论。翻页把 `page.next_cursor` 作为 `cursor` 传回，每页单独计费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜小红书‘露营装备’最近一周的视频笔记，按评论最多和收藏最多各取前 20 篇，合并去重后总结大家在问什么”。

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

## 接着看

- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- [n8n 怎么接小红书数据](xiaohongshu-n8n.md)
- [小红书开放平台能拿到笔记和评论吗](xiaohongshu-open-platform-api.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-search-most-comments-favorites/
