# 导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单

2026 年 12 月 2 日实测：用 DataXAPI 导出「36氪」最近 30 篇文章的标题、链接和阅读、点赞、分享数，共 32 次调用，实扣 $0.64，一次调一个，共用 3 分 15 秒。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么跑的

三步，每步一个接口。没有扫码，没有 Cookie，也不用自己有公众号。

| 步骤 | 接口 | 调了几次 | 拿到什么 |
| --- | --- | --- | --- |
| 1. 按名字找到这个号 | `wechat.accounts.search` | 1 | 这个号的编号，下一步要用 |
| 2. 取文章列表 | `wechat_mp.accounts.articles.list` | 1 | 一页就给了 41 篇，取最新 30 篇 |
| 3. 每篇取阅读、点赞、分享 | `wechat_mp.articles.metrics` | 30 | 阅读、点赞、分享、收藏、评论数 |

## 账单

只要标题和链接，就只有前两步：$0.04。还要每篇全文，就再给每篇调一次 `wechat_mp.articles.get`，每次 $0.02。失败不扣费，每次调用的返回里都写着这次扣了多少。

| 接口 | 次数 | 单价 | 实扣 |
| --- | --- | --- | --- |
| `wechat.accounts.search` | 1 | $0.02 | $0.02 |
| `wechat_mp.accounts.articles.list` | 1 | $0.02 | $0.02 |
| `wechat_mp.articles.metrics` | 30 | $0.02 | $0.6 |
| **合计** | **32** |  | **$0.64** |

## 要多久

一次调一个，从第一次调用到最后一次返回共 3 分 15 秒。单篇取阅读数中位 5.5 秒，最快 3.5 秒，最慢 9.7 秒。

## 拿到的数据

最新一篇读到的数如下。取的是读的那一刻的数，不是历史曲线：这篇是发出约 24 分钟后读的，阅读数之后还会涨。要看涨势，就隔一段时间再读一次。

不写代码，只想查一篇：登录后在[公众号文章阅读数查询](https://dataxapi.com/zh/tools/wechat-article-reads/?ref=gh-answers)里贴文章长链接。

不写代码，要一个号最近 10 篇和每篇的阅读数：在[公众号文章导出（免费）](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-answers)里输入号名，不用登录。

| 文章 | 发出（北京） | 阅读 | 点赞 | 分享 | 收藏 | 评论 |
| --- | --- | --- | --- | --- | --- | --- |
| 字节剪映系换帅：支颖出任负责人，张楠卸任丨36氪独家 | 2026-12-02 16:47 | 14631 | 22 | 380 | 24 | 7 |

## 全部调用记录

合计 32 次，实扣 $0.64，和账户运行前后的余额差一致。请求号是每次返回里 `request_id` 的前 8 位。

| 时刻（北京） | 接口 | 返回条数 | 实扣 | 耗时（秒） | 请求号 |
| --- | --- | --- | --- | --- | --- |
| 17:10:51 | `accounts.search` | 6 | $0.02 | 10.7 | `8138065d` |
| 17:11:04 | `accounts.articles.list` | 41 | $0.02 | 7.6 | `4336956a` |
| 17:11:11 | `articles.metrics` | 1 | $0.02 | 5.2 | `d47f38ab` |
| 17:11:16 | `articles.metrics` | 1 | $0.02 | 9.0 | `37fb66af` |
| 17:11:25 | `articles.metrics` | 1 | $0.02 | 3.5 | `cdd9dcdb` |
| 17:11:29 | `articles.metrics` | 1 | $0.02 | 4.2 | `c8962465` |
| 17:11:33 | `articles.metrics` | 1 | $0.02 | 4.4 | `a27f7560` |
| 17:11:37 | `articles.metrics` | 1 | $0.02 | 4.8 | `7f3cdf1a` |
| 17:11:42 | `articles.metrics` | 1 | $0.02 | 5.0 | `890d93ff` |
| 17:11:47 | `articles.metrics` | 1 | $0.02 | 5.8 | `d9ab0f8a` |
| 17:11:53 | `articles.metrics` | 1 | $0.02 | 8.7 | `78923413` |
| 17:12:02 | `articles.metrics` | 1 | $0.02 | 4.5 | `88262922` |
| 17:12:06 | `articles.metrics` | 1 | $0.02 | 6.7 | `4dcc245c` |
| 17:12:13 | `articles.metrics` | 1 | $0.02 | 6.5 | `84e5938d` |
| 17:12:19 | `articles.metrics` | 1 | $0.02 | 7.3 | `bbb72f2a` |
| 17:12:27 | `articles.metrics` | 1 | $0.02 | 6.3 | `ba4308f0` |
| 17:12:33 | `articles.metrics` | 1 | $0.02 | 4.3 | `eea2755c` |
| 17:12:37 | `articles.metrics` | 1 | $0.02 | 7.0 | `8cda3990` |
| 17:12:44 | `articles.metrics` | 1 | $0.02 | 5.4 | `f00336e3` |
| 17:12:50 | `articles.metrics` | 1 | $0.02 | 6.1 | `55f42e22` |
| 17:12:56 | `articles.metrics` | 1 | $0.02 | 4.6 | `4115acec` |
| 17:13:00 | `articles.metrics` | 1 | $0.02 | 5.5 | `a48bd4bd` |
| 17:13:06 | `articles.metrics` | 1 | $0.02 | 9.7 | `4b2ea7ce` |
| 17:13:16 | `articles.metrics` | 1 | $0.02 | 5.5 | `970b72e7` |
| 17:13:21 | `articles.metrics` | 1 | $0.02 | 5.6 | `5f63a4e4` |
| 17:13:27 | `articles.metrics` | 1 | $0.02 | 6.2 | `d54b1266` |
| 17:13:33 | `articles.metrics` | 1 | $0.02 | 4.5 | `ee924ed9` |
| 17:13:37 | `articles.metrics` | 1 | $0.02 | 7.4 | `9e8fdcc9` |
| 17:13:45 | `articles.metrics` | 1 | $0.02 | 7.2 | `42ca0528` |
| 17:13:52 | `articles.metrics` | 1 | $0.02 | 4.0 | `6f35cf8d` |
| 17:13:56 | `articles.metrics` | 1 | $0.02 | 4.0 | `e232dcdf` |
| 17:14:00 | `articles.metrics` | 1 | $0.02 | 6.4 | `5aaf77f9` |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/wechat_mp/articles/metrics" \
  --data-urlencode "url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`wechat_mp.articles.metrics` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 赞 | 2,235 |
| 评论 | 6 |
| 分享 | 9,041 |
| 收藏 | 97 |
| 推荐（原在看，full） | 605 |
| 阅读 | ≥ 100,001 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](wechat-article-exporter-alternative.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-export-30-articles-cost-test/
