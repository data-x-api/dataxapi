# 小红书笔记的热评怎么取？评论按点赞排、带 IP 属地

1 次调用一页：xiaohongshu.notes.comments.list 传笔记编号或链接，sort=popular 让点赞最多的评论排前面，$0.02 一页，每条带正文、评论者、点赞数、回复数、时间，完整档另有评论者的 IP 属地。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按评论编号和它所在的笔记编号取一页回复：正文、回复者、点赞数、发布时间、回复的是哪一条 | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么填？

`id` 是笔记链接 explore/ 后面那 24 位；只有链接或分享文案时填到 `url`，xhslink.com 短链接也行。`sort` 默认 `latest`（从新到旧），热评用 `popular`。IP 属地在 `ext.ip_location`，要加 `view=full`，给的是省份的英文写法（App 里显示中文）。

热评下面的回复，用 `xiaohongshu.comments.replies.list` 传评论 `id` 和笔记编号 `post_id` 取，一页 $0.02。

## 20 篇笔记的热评要多少次？

每篇取第一页热评（约 10 条，最多 20 条）就是 20 次调用，每次 $0.02；要全部评论就一直翻页，每页单独计费。失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 20 篇小红书笔记（贴链接），每篇取点赞最多的 20 条评论，按省份数一数评论者来自哪里，再总结大家最在意的三件事”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书评论回复，$0.02 / 次
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记评论连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.comments.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| “胜利属于最坚韧的… | 茵… | 0 | 0 | 2026-10-11 13:28 |
| 今天我看了… | 王… | 0 | 0 | 2026-10-11 13:26 |
| 麻烦给郑钦文定制一双合脚的鞋，大家都要抵制你啦… | 大… | 0 | 0 | 2026-10-08 02:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么低成本发现小红书上关于自己品牌的负面](spot-xiaohongshu-brand-complaints.md)
- [小红书笔记评论怎么批量导出，分析用户痛点](export-xiaohongshu-comments-pain-points.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-top-comments/
