# 如何获取公众号文章阅读数和点赞数

用 2 个接口：微信公众号文章列表 → 微信公众号文章互动数据。下面的示例一共 11 次调用，合计 $0.22；失败的调用不收费。

拿到一个公众号最近每篇文章此刻的阅读、点赞、推荐、分享、收藏和评论数。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微信公众号文章列表

按公众号原始编号（`gh_` 开头）取最近一页文章。每条的 `url` 是文章的长链接，下一步就传它。（[微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.accounts.articles.list(id="gh_13c97ab93ce8")
print(result["data"]["items"])
```

### 第 2 步：微信公众号文章互动数据

每篇文章调一次互动数据接口，`url` 传它的长链接。`metrics.views` 是阅读数，`metrics.likes` 是点赞数，`ext.recommends` 是推荐数（以前叫“在看”）；`metrics.shares`、`metrics.favorites`、`metrics.comments` 分别是分享、收藏和评论数。（[微信公众号文章互动数据](../apis/wechat_mp/articles/metrics.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.articles.metrics(url="https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc")
print(result["data"]["item"])
```

## 示例花多少钱

取一页文章列表，再逐篇取这 10 篇文章的互动数据

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微信公众号文章列表](../apis/wechat_mp/accounts/articles/list.md) | 1 | $0.02 | $0.02 |
| [微信公众号文章互动数据](../apis/wechat_mp/articles/metrics.md) | 10 | $0.02 | $0.2 |
| 合计 | 11 |  | $0.22 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 互动数据接口只认带 `__biz`、`mid`、`idx`、`sn` 的长链接。文章列表给的就是这种链接；`/s/` 开头的短链接这里不收。
- 阅读数过了 10 万，微信只显示“10万+”。这时返回 100001，并在 `approximate` 里把 `metrics.views` 标成下限。
- 互动数据只有这些数，标题、发布时间、作者要从文章列表或文章详情里拿。每次调用取的是当时的数，想看变化就隔一段时间再调。
- 不写代码：在[公众号文章导出（免费）](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-answers)里输入号名，就能拿到最近 10 篇和每篇的阅读、点赞、推荐、分享、评论数，不用登录。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

可以这样说：

> 用 DataXAPI 取公众号 gh_13c97ab93ce8 最近 10 篇文章的阅读数和点赞数，按阅读数从高到低排。

## 接着看

- [公众号文章是头条还是次条，怎么用接口区分？](../answers/wechat-article-headline-position.md)
- [有没有能查公众号文章阅读数的接口？按链接取阅读、点赞、在看、分享](../answers/wechat-article-read-count-api.md)
- [公众号历史读完后，每天只取新文章怎么做：去重和算账](../answers/wechat-backfill-then-new-articles.md)
- [飞书多维表格怎么同步公众号文章数据](../answers/wechat-official-account-feishu-base.md)
- [不开年费，怎么让 AI 每周盯同行的公众号、小红书和抖音](../answers/track-competitors-with-ai-pay-per-lookup.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/wechat-article-reads-and-likes/
