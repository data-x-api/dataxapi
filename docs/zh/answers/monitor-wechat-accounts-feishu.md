# 监控几十个公众号，有更新推到飞书，怎么做

定时取每个号的一页文章列表，留下没见过的，发到飞书群的自定义机器人。50 个号每天查两次一周 $14（每次 $0.02），每天查一次 $7。不用微信号，也不用扫码。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四步

1. 建名单。用 `wechat.accounts.search` 查出每个号的原始编号，存进文件，只查一次：50 个号每次 $0.02，$1。

2. 建机器人。飞书群设置里，群机器人、添加机器人、自定义机器人，复制 webhook 地址。这个地址别公开，拿到的人都能往群里发。

3. 定时检查。对每个号调 `wechat_mp.accounts.articles.list`，用每条的 `id` 和存下的比对，新出现的就是更新。

4. 推送。向 webhook 发 POST，内容是 `{"msg_type":"text","content":{"text":"…"}}`。飞书限每个机器人每分钟 100 次、每秒 5 次，请求体不超过 20 KB，还建议避开整点和半点发送。

## 用 AI 客户端，还是写脚本

用自带定时任务、接好 DataXAPI 的 AI 客户端：把名单和 webhook 放进文件，让它做第 3、4 步，顺便总结每篇文章。不用写代码，还能总结，但模型的费用另算。用脚本加 cron 或别的定时工具：只花接口的钱，要写一屏左右的代码。两种都记得给这把 Key 设每日上限。

## 一周多少钱

每个号查一次是一次调用，$0.02。要全文的话每篇 $0.02：100 篇新文章再加 $2。失败不收费。

| 公众号 | 频率 | 一周调用 | 一周费用 |
| --- | --- | --- | --- |
| 30 个 | 每天 1 次 | 210 次 | $4.2 |
| 50 个 | 每天 1 次 | 350 次 | $7 |
| 50 个 | 每天 2 次 | 700 次 | $14 |

## 不想自己写，用现成的工具

我们开源的 [social-media-monitor](https://github.com/data-x-api/social-media-monitor) 把上面四步都做好了。把下面这段话发给电脑上的 AI 助手，Claude Code、Codex、WorkBuddy 都行，它会装好工具、写好名单；Key 和飞书机器人的地址由你自己填进 `.env`。第一次把每个号已有的文章记成起点，第二次起只报新发的，写成日报推到飞书、企业微信或钉钉。

![飞书群里的日报卡片，标题是“同行早报 12-24 08:47”。最上面一段写先看哪几条、一共新发 37 条；下面按小红书关键词、公众号关键词、盯着的作品分开列，每条带发布时间、标题和赞、评、藏、转，盯着的作品写明涨了多少](https://dataxapi.com/figures/monitor-report-zh.webp)

2026 年 12 月 24 日真跑一次，飞书群里收到的日报，截了上半张，去掉了普通用户的昵称。这次离上一次只隔 13 分钟，每天跑一次，写的就是“24 小时里”。

**先把上限调好。** 默认每次最多花 $0.5、每月最多花 $10，到了就停。50 个号每天查一次，一次 $1.00，30 天 $30.00，两个上限都要调高；第一次还要给每个号查一次编号，每个 $0.02，以后不用。

**每个号贴一篇它的文章链接，比写名字准。** 2026 年 12 月 24 日我们写“喜茶”，对上的是另一个同名的号，品牌自己的号叫“heytea喜茶”。只写名字又拿不准时，工具会列出候选，写明主体和简介，让你挑。最要紧的号，行尾加 `[重点]`：它的新文章排在最前面，发出满 24 小时后补一次阅读数，每篇 $0.02。

同一份名单里还能盯别的平台，写法和花费看[小红书博主和关键词怎么监控](xiaohongshu-creator-keyword-monitor.md)、[每天自动看抖音同行发了什么](douyin-competitor-monitor-daily.md)。

发给 AI 助手的话：

```text
把 https://github.com/data-x-api/social-media-monitor 下载到我的用户目录，
读它的 README，帮我写好 watchlist.txt：
公众号盯账号［每个号任意一篇文章的链接，一行一个］，
每次最多花改成 2.5，每月最多花改成 35。
写好先运行 python3 monitor.py plan，告诉我最多花多少；
我同意了再运行 python3 monitor.py run。
它要跑几分钟，被掐断就马上原样再跑一次，别加 --again。
跑完把日报里“这次认下的账号”念给我核对。
```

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

- [飞书：自定义机器人使用指南](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)

## 接着看

- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章怎么自动存进 Obsidian](wechat-articles-to-obsidian.md)
- [扣子怎么接公众号数据](wechat-official-account-coze.md)
- [Dify 怎么接公众号数据（MCP）](wechat-official-account-dify.md)
- [n8n 怎么自动采集公众号文章](wechat-official-account-n8n.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/monitor-wechat-accounts-feishu/
