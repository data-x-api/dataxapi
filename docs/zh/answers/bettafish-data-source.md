# BettaFish 没有数据怎么办：怎么接小红书、抖音的公开数据

BettaFish 的 Insight Agent 查的是它自己的数据库，这个库要靠自带的 MindSpider 爬虫填，每个平台第一次都要扫码登录。不想为它养账号，可以用数据接口把公开的笔记、视频和评论写进同样的表：用 DataXAPI 一个话题约 $0.92，不用你的账号。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 它要什么

它的 README 写明数据爬取要单独跑：在 `MindSpider` 里 `python main.py --deep-sentiment --platforms xhs dy wb`。内容进 `xhs_note`、`xhs_note_comment`、`douyin_aweme`、`douyin_aweme_comment` 这些表，数据库默认 PostgreSQL，也支持 MySQL。它要的大模型 Key 还是要配，数据替代不了。MindSpider 的 README 还写了仅供学习和参考、禁止商业用途。

## 字段怎么对应

先写几条试试。`xhs_note.time` 和 `douyin_aweme.create_time` 在它的查询代码里按毫秒时间戳比较。`topic_id`、`crawling_task_id` 可以留空。小红书搜索给的是摘录，全文用 `xiaohongshu.notes.get`，每篇 $0.02。

| DataXAPI 返回 | `xhs_note` | `douyin_aweme` |
| --- | --- | --- |
| `id` | `note_id` | `aweme_id` |
| `title`、`text` | `title`、`desc` | `title`、`desc` |
| `published_at` | `time` | `create_time` |
| `author.id`、`author.name` | `user_id`、`nickname` | `user_id`、`nickname` |
| `metrics.likes`、`.favorites` | `liked_count`、`collected_count` | `liked_count`、`collected_count` |
| `metrics.comments`、`.shares` | `comment_count`、`share_count` | `comment_count`、`share_count` |
| `url` | `note_url` | `aweme_url` |
| 搜索词 | `source_keyword` | `source_keyword` |

## 评论，和一个话题多少钱

评论的 `id`、`post_id`、`text`、`published_at`、`metrics.likes`、`metrics.comments`、`parent_id`，对应 `comment_id`、`note_id` 或 `aweme_id`、`content`、`create_time`、`like_count`、`sub_comment_count`、`parent_comment_id`。

一个话题。小红书：搜一次 $0.02，20 篇笔记各 2 页评论，每页 $0.02，$0.82。抖音：搜一次 $0.02，8 条视频各 5 页评论，每页 $0.002，$0.1。共 $0.92，约 1,200 条评论。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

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

- BettaFish 的 README
- MindSpider 的 README
- BettaFish 的表结构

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

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/bettafish-data-source/
