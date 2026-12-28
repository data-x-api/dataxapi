# 公众号历史文章怎么批量导出

微信官方接口只能读你自己运营的号，老教程里走公众号后台的办法在 2026 年 7 月后也大多失效了。现在要批量导出别人公众号的历史文章，用 DataXAPI 一把 Key 走完：按原始编号取文章列表，按链接取全文，需要的话再取阅读数和评论。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶 | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一把 Key，五步走完

用到哪步取哪步。

不写代码，想先看看：在[公众号文章导出（免费）](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-answers)里输入号名，免费导出最近 10 篇和每篇的阅读数，不用登录；要全部历史文章，登录后在同一页接着导。

| 步骤 | 接口 | 拿到什么 |
| --- | --- | --- |
| 1. 找到这个号 | `wechat.accounts.search` | 原始编号 |
| 2. 取文章列表 | `wechat_mp.accounts.articles.list` | 标题、摘要、链接、发布时间 |
| 3. 取全文 | `wechat_mp.articles.get` | 文章正文 |
| 4. 取互动数 | `wechat_mp.articles.metrics` | 阅读、点赞、分享 |
| 5. 取评论 | `wechat_mp.articles.comments.list` | 精选评论 |

## 整号导成 Markdown 和表格，用现成的脚本

我们开源的 [wechat-article-export](https://github.com/data-x-api/wechat-article-export) 把上面几步做成了一个脚本：写公众号名字就能跑，导出每篇的 Markdown 全文，和一份 Excel 能打开的 `index.csv`。不用扫码，不用公众号后台，有 Python 3.9 就行，不用装别的包。

**先数清楚再花钱。** 带 `--inventory` 只取目录，告诉你有多少篇、全部取完最多花多少；看过数再去掉它，正式跑。预算用完或中途停下，原样再跑一次就接着来，存好的正文不会重取。

2026 年 12 月 23 日我们拿一个公开的学术论坛号整号导了一遍：3 页目录、31 篇全文，一共 $0.68。

导完想接着收新文章，有更新就推到飞书群，看[监控几十个公众号怎么做](monitor-wechat-accounts-feishu.md)。

在终端里跑：

```bash
git clone https://github.com/data-x-api/wechat-article-export
cd wechat-article-export
cp .env.example .env   # 打开 .env，填上 Key

# 先数篇数和费用，只取目录
python3 export.py 公众号名字 --all --inventory --max-spend 1 --yes

# 再导全文，累计最多花 5 美元
python3 export.py 公众号名字 --all --max-spend 5 --yes
```

装了 uv 的不用下载代码，把 `python3 export.py` 换成 `uvx wechat-article-export`，后面照写，Key 放在当前文件夹的 `.env` 里。

## 目录有 39 行，为什么只看见 3 篇全文？

先在 DataXAPI 的 `data-x-api/wechat-article-export` 项目里，按上面的命令查目录。导出中断后，打开 `index.csv`，把有目录、已有非空正文、还没取、原链打不开分开数。留在原目录，用原来的账号和参数续跑。缺正文的先点原链核实，单独记下打不开的，不要把它们算成已存。

我们用 2026 年 11 月 27 日的接口返回核过一次。一个号取一页目录有 39 行，只选前 3 条链接取正文，按文章编号对上了 3 篇，另 36 篇没取。目录加三篇共 $0.08。三条链接在目录和详情里的写法都不同，直接比网址会错报 3 篇缺失。

## 导出 500 篇要花多少钱

按每页约 10 篇算，取 500 篇的列表约 50 次，每次 $0.02，约 $1。500 篇全文每次 $0.02，$10；互动数每次 $0.02，再 $10。全要约 $21，只要标题和链接约 $1。一页常常不止 10 篇，列表这部分可能更少。

## 真实读完一批号要花多少

按截至 2026-11-05 的真实调用统计，一个号翻了 20 页以上的共 27 次：平均每页约 20 篇。其中一半翻到 38 页以内，列表约 $0.76；最长的一次 449 页，$8.96。这只是列表的钱；全文每篇再加 $0.02，所以可以先看标题，再决定取哪些全文。

也可以一批一批读，这样告诉你的 AI：“把这几个公众号的历史文章依次读完，存成表格。开始前告诉我预计花多少，读完告诉我实际花了多少，我再给你下一批。”

## 要知道的

互动数只收长链接，文章列表给的就是长链接。取到的是此刻的数字，不是历史曲线。微信显示“10万+”的，返回 100001，并在 `approximate` 标为下限。

读的是公开内容，但能读到不等于有权再发布。怎么用要符合法律和原作者的权利。

## 导完一次以后：每次只取新增

每个号在本地记四样：上一轮读完时最新一篇的发布时间（`published_at`）、这个时间上的每篇文章的 `id`、已存好全文的文章 `id`、还没取到全文的新增文章（待取清单）。分辨文章用列表给的 `id`，它由长链接里的 `__biz`、`mid`、`idx` 拼成，所以同一次推送的头条和次条是两篇，同一篇带不同分享参数的链接只算一篇。取全文用列表给的 `url`，不用 `id`。

列表没有“从某篇之后”的参数，所以每轮都从第一页开始，从新到旧往下翻，下一页把 `page.next_cursor` 作为 `cursor` 传（一小时内有效）。新增是：比记下的时间晚的，加上和记下的时间相同但 `id` 没记过的；以前有意没取的旧文章不补。翻到第一页出现比记下的时间更早的文章，读完这一页就停；`page.has_more` 为 false 也停。同一次推送的几篇时间相同，所以看到第一篇旧的别急着停，把这一页读完。停对了，并且每篇新增都已存好或进了待取清单，才把记下的时间和 `id` 换成这一轮最新的。中途停下的（到了页数、到了额度、游标过期），或某页的 `warnings` 里有 `items_dropped` 的，保留原来的记录，下一轮从第一页重读，已存好全文的跳过，别把中间那段当成读过。

一轮的钱：列表页数 × $0.02（每次），加新文章篇数 × $0.02（每次，取全文），要互动数再加新文章篇数 × $0.02（每次）。新增 10 篇、第一页就满足上面停下的条件，列表加全文是 $0.22，再加互动数是 $0.42。每多翻一页列表加 $0.02，补取待取清单里的全文也按篇另算。第一轮没有记下的时间，按上面导出全部的算。

设上限：单次调用带请求头 `X-Max-Price`，可能超过这个价的调用不执行。整轮用 `POST /v1/runs` 开一轮额度：`max_amount` 写美元金额的字符串（如 `0.50`），`max_calls` 写次数，`task_id`、`task_revision` 是你自己起的两个标签，以字母或数字开头，比如 `wechat-archive` 和 `2026-12-18`。它返回 `data.run_id`，这一轮的每次调用把它放在请求头 `X-Run-Id` 里，超出额度的调用在扣费前就被拒。一轮默认一小时有效，`ttl_seconds` 最长可写一天。用 MCP 取全文时把 `view` 设为 `standard`，MCP 默认的视图会把长正文截短；返回说还有没读完的，用 `read_more` 读完再存。失败不扣费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号实时查找连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.accounts.search` 在 2026-11-02 录下的返回，数字和日期是真的，名称和文字是示意：

| 名称 | 原始编号 (id) | 原创文章数 |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [微信公众号官方文档](https://developers.weixin.qq.com/doc/subscription/guide/)
- wechat-article-exporter 的 README

## 接着看

- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [wechat-article-exporter 停了，还能用什么批量导出公众号文章](wechat-article-exporter-alternative.md)
- [导出一个公众号最近 30 篇文章和阅读数，要花多少钱、多久？一次实测的账单](wechat-export-30-articles-cost-test.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- [公众号、视频号 MCP：在 Claude、Cursor 里查微信数据](wechat-mcp.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-wechat-history-articles/
