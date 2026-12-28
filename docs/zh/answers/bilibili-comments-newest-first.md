# B 站视频评论怎么按最新时间取？

1 个参数：bilibili.videos.comments.list 传 BV 号和 sort=latest，从最新的评论往前翻，每页 $0.002；默认 popular 是按热门排。两种排法每页都约 20 条。DataXAPI 有十几个B站接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在视频的 BV 号取一页回复：正文、回复者、点赞数、回复的是哪一条、发布时间 | [`bilibili.comments.replies.list`](../apis/bilibili/comments/replies/list.md) | $0.002 / 次 |
| 按 BV 号或链接取一个 B 站视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、标签、分区、IP 属地等 | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 翻页会不会重复？

不会。实测按最新排时，第二页的评论都比第一页旧，也不和第一页重复。翻页把上一页返回的 `page.next_cursor` 原样传回来。每条有正文、评论者和他的等级 `ext.author_level`、点赞数、回复数和发布时间。

## 什么时候用最新、什么时候用热门？

盯新视频的反馈、做定时监测用 `latest`，每次取到上次看过的那条为止；看大家最认同的观点用 `popular`。楼中楼的回复用 `bilibili.comments.replies.list`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取这个 B 站视频（贴 BV 号）最新的 50 条评论，归纳大家在吐槽什么”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# B站评论回复，$0.002 / 次
npx dataxapi call bilibili.comments.replies.list 'id=316663705296' 'post_id=BV1iWtR6pEFP'

# B站视频详情，$0.002 / 次
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# B站视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`bilibili.videos.comments.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 贵公司财务真是一个充满挑战性的岗位… | 碎… | 730 | 16 | 2026-10-09 09:14 |
| tim,和lks一起出一期互相锐评对方的图一乐！这个点子怎么样？… | 头… | 231 | 4 | 2026-10-09 10:13 |
| 强烈建议Tim去搞个自动炒菜机，上次关注这个行业已经是五六年前了… | 怪… | 692 | 60 | 2026-10-09 09:19 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [B 站评论怎么批量导出](export-bilibili-comments.md)
- [B站 API 有哪些？视频、评论、UP 主数据怎么取](bilibili-data-apis.md)
- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](bilibili-mcp.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [社媒数据接口常见问题：按平台说清能取什么、不能取什么](social-media-data-api-faq.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/bilibili-comments-newest-first/
