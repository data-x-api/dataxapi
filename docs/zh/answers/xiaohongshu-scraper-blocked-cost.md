# 小红书爬虫总被封，自己维护和按次调用各要花多少

30 个词每天各搜一页，一个月 $18：搜索一页 $0.02，不用你的账号、Cookie 和代理。自己维护的爬虫没有按次费，花的是账号、代理、服务器和每次被封后修它的工时。把这些一个月的钱加起来，除以单价，就是两边打平的调用次数。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按用户编号或主页链接取小红书账号资料：昵称、小红书号、简介、粉丝数、关注数、笔记数、是否认证等 | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两边各花什么

爬虫的花费大多不在账单上，所以容易被当成免费。

| 项目 | 自己维护 | 按次调用 |
| --- | --- | --- |
| 账号 | 你自己的，被封了要换 | 不用你的：一把 Key |
| 代理和服务器 | 你来买，你来运行 | 不用 |
| 修它的工时 | 你的，每次请求被拦或网站改版都要修 | 不用：返回报错，失败不收费 |
| 按次费 | 没有 | 搜索一页 $0.02 |
| 能拿到什么 | 你写代码取什么就有什么 | 接口给什么就是什么：比如小红书没有阅读数 |

## 算你自己的那个数

自己维护一个月 = 维护工时 × 每小时成本 + 账号 + 代理 + 服务器。再除以每次调用的价钱。

举个例子，数字是假设的，换成你自己的：一个月维护 10 小时，每小时 $30，就是 $300，还没算账号和代理。按搜索一页 $0.02，$300 是 15,000 页，约 300,000 篇笔记。

一个月调用比这个数少，按次调用花得少。如果任务有交付时间，把断一天的损失也算进去。

## 按次调用，一个月多少钱

搜索一页通常 20 篇，带互动数，所以多数活不用每篇再调一次。命令行：`dataxapi call xiaohongshu.notes.search query=咖啡 sort=latest --pages 5 --max-spend 0.1 --out notes.json`。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 10 个词，每天一页 | 300 × $0.02 | $6 |
| 30 个词，每天一页 | 900 × $0.02 | $18 |
| 300 篇笔记的第一页评论 | 300 × $0.02 | $6 |
| 100 篇笔记的完整正文 | 100 × $0.02 | $2 |

## 留着还是换

这几种情况留着自己的：只取一次、几百篇、做研究；要的东西接口不给；已经有人维护，而且很省事。这几种情况换：要定时跑，接在产品里，或者有人等着结果。

换之前要知道搜索不给什么：`text` 是结果卡片上的摘录，也没有阅读数和粉丝数。完整正文用 `xiaohongshu.notes.get`，粉丝数用 `xiaohongshu.users.get`，每次 $0.02。只读公开数据，不能发布。怎么让爬虫不被封，这一页不讲。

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

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-scraper-blocked-cost/
