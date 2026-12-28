# 有没有能查公众号文章阅读数的接口？按链接取阅读、点赞、在看、分享

1 次调用一篇：wechat_mp.articles.metrics 按文章长链接取这篇此刻的阅读、点赞、在看、分享、收藏、评论数，每篇 $0.02；别人的号也能查，不用登录。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回哪些数？

阅读过 10 万的文章页面上显示“10万+”，这时返回 100001，标成下限，不是准确数。关掉评论的文章，评论数为空，不是 0。

| 字段 | 是什么 |
| --- | --- |
| `metrics.views` | 阅读数 |
| `metrics.likes` | 点赞数 |
| `ext.recommends` | 在看数 |
| `metrics.shares` | 分享数 |
| `metrics.favorites` | 收藏数 |
| `metrics.comments` | 评论数 |

## 微信官方接口能查吗？

只能查你自己的号。公众号的数据统计接口，比如发表内容每日阅读 `/datacube/getarticleread`、发表内容详细数据 `/datacube/getarticletotaldetail`，用你自己号的 access_token 在服务器上调用，只开放给企业主体已认证的公众号和服务号，个人号和未认证的号调不了。`getarticleread` 一次只查一天，最晚到昨天，官方建议次日 8 点后再取；它按文章给阅读人数和来源（公众号消息、聊天会话、朋友圈、搜一搜等）。官方没有读别人号文章阅读数的接口。

要查任意公众号的文章，用上面的 `wechat_mp.articles.metrics`：不用登录，不用认证，也不用等到第二天。依据：微信开发者文档的[数据统计接口介绍](https://developers.weixin.qq.com/doc/subscription/guide/product/analysis_data/analysis_data.html)和[获取发表内容每日阅读数据](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.md)，2026-12-02 核对。

## 长链接从哪来？

只收带 `__biz`、`mid`、`idx`、`sn` 的长链接，`/s/` 短链接不行。`wechat_mp.accounts.articles.list` 取到的文章列表给的就是长链接（$0.02 一页），一个号最近 10 篇的阅读数是 1 次列表加 10 次互动数据。

## 正文和阅读数能一次取吗？

能，用 `wechat_mp.articles.full.get`，每篇 $0.04，填同样的长链接。返回标题、正文、发布时间和公众号，以及此刻的阅读、点赞、分享、收藏和评论数；加 `view=full` 还有在看数。只要数字时，用上面的 `wechat_mp.articles.metrics` 就够了，在看数同样要加 `view=full`。

做简报只需要正文和原链，见[公众号选稿周报](../apis/wechat_mp/articles/get.md)。先选稿再读，不查阅读数。

参数、真实返回和价格见[公众号文章正文加互动数接口](../apis/wechat_mp/articles/full/get.md)。

一个号最近 30 篇逐篇取一遍阅读数要花多少、要多久，见[一次实测的账单](wechat-export-30-articles-cost-test.md)。

不写代码，只查一篇：登录后用[公众号文章阅读数查询](https://dataxapi.com/zh/tools/wechat-article-reads/?ref=gh-answers)。

不写代码，要一个号最近 10 篇各自的阅读数：在[公众号文章导出（免费）](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-answers)里输入号名，不用登录。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“列出这个公众号最近 10 篇文章，每篇的阅读、点赞、在看，按阅读从高到低排”。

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
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](wechat-export-30-articles-cost-test.md)
- [公众号粉丝数能查到吗？怎么拿到估计的活跃粉丝、头条平均阅读和发文频率](wechat-official-account-follower-count.md)
- [公众号历史文章怎么批量导出](export-wechat-history-articles.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-article-read-count-api/
