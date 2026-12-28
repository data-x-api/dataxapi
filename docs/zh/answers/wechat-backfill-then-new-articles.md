# 公众号历史读完后，每天只取新文章怎么做：去重和算账

每个号每天通常调 1 次就够：文章列表按时间从新到旧，读第一页，碰到已经存过的文章就停。每次 $0.02，10 个号一天 $0.2；想要全文的新文章，每篇再加 $0.02。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 先读完历史

按截至 2026-11-05 的真实调用，统计一个号翻了 20 页以上的 27 次：一半在 38 页以内停下，列表约 $0.76，最长 449 页，$8.96。平均每页约 20 篇。

翻页用的游标 1 小时内有效。一个号要一次读完；停得太久，就从第一页重新开始这个号。

## 之后每天

| 步骤 | 怎么做 |
| --- | --- |
| 存下已有的 | 存每篇文章的 `id`。它由长链接里的 __biz、mid、idx 拼成，每次都一样 |
| 从头读 | 取第一页。整页都是新文章，才接着翻下一页 |
| 碰到旧的就停 | 列表从新到旧，后面的你都已经有了 |
| 只取要用的 | 全文用文章的 `url` 取，$0.02；阅读和点赞，$0.02 |

## 算一笔账

举个整数的例子：10 个号，每天共 10 篇新文章，每篇都取全文，就是 10 次列表加 10 次全文，一天 $0.4。换成你的数字算就行，每次调用都写明扣了多少。

一次真实运行的逐次账单：导出一个号最近 30 篇文章和阅读数，见[一次实测的账单](wechat-export-30-articles-cost-test.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.accounts.articles.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 文章链接（已脱敏） | 作者 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- [飞书多维表格怎么同步公众号文章数据](wechat-official-account-feishu-base.md)
- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](wechat-article-exporter-alternative.md)
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](wechat-export-30-articles-cost-test.md)
- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](skill-feishu-cli-write-base.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-backfill-then-new-articles/
