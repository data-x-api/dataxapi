# wewe-rss 失效了怎么办

先看 wewe-rss 里账号的状态：显示“失效”就是微信读书登录掉了，要重新扫码。但它的仓库已在 2026 年 5 月 11 日归档，不会再修。不想继续维护，就改用数据接口读同样的号：不用微信读书账号，不用扫码，每个号查一次 $0.02。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 通常坏在哪

按它的 README 和 issue，常见的有三处。

| 看到什么 | 是什么 | 怎么办 |
| --- | --- | --- |
| 账号显示“失效” | 微信读书登录失效。issue 458 里不少用户反馈经常发生 | 重新扫码登录 |
| 账号显示“今日小黑屋” | README 说是账号被封控 | 等一天恢复，之后少加、慢加 |
| 订阅不上、一直不更新 | 部分请求要经 `PLATFORM_URL` 转发，默认是 `weread.111965.xyz`。我们在文末日期打开它时返回 502，只查了这一次 | 先从你的服务器访问这个地址看看 |

## 照着做：换成不用扫码的脚本

我们开源的 [wechat-rss](https://github.com/data-x-api/wechat-rss) 给一份公众号名单，就给每个号生成一个 RSS 文件，再加一份能一次导入阅读器的 `feeds.opml`。不用微信读书账号，不用 Docker，也不用数据库，有 Python 3.9 就能跑。

2026 年 12 月 24 日真跑一次，名单写“36氪”和“晚点LatePost”：半分钟生成两个订阅源，共 51 篇文章，扣 $0.08。其中一半是第一次按名字查编号的钱，之后每个号每次只花 $0.02。

想让新文章直接推到飞书群，照[公众号转 RSS、更新推到飞书](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-to-rss-and-feishu.md)这篇做，完整脚本和定时的写法都在里面。

在终端里跑：

```bash
git clone https://github.com/data-x-api/wechat-rss
cd wechat-rss

# 名单：每行一个公众号名字
printf '36氪\n晚点LatePost\n' > feeds.txt

export DATAXAPI_API_KEY=你的Key
python3 wechat_rss.py feeds.txt --out docs
```

## 换掉它要多少钱

wewe-rss 本身免费，花的是服务器和维护的功夫。用 DataXAPI，30 个号每天查一次是 30 × 30 = 900 次，每次 $0.02，一个月 $18；像 wewe-rss 默认那样每天查两次是 $36。

每页取标题、链接、摘要、时间，照旧写成 RSS，阅读器不用换。它的全文输出对应 `wechat_mp.articles.get`，每篇 $0.02。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- wewe-rss 的 README
- wewe-rss issue 458：读书账号经常失效
- wewe-rss issue 463：还有更新吗

## 接着看

- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章怎么自动存进 Obsidian](wechat-articles-to-obsidian.md)
- [扣子怎么接公众号数据](wechat-official-account-coze.md)
- [Dify 怎么接公众号数据（MCP）](wechat-official-account-dify.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wewe-rss-not-working/
