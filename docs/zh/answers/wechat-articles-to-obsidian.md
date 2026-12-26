# 公众号文章怎么自动存进 Obsidian

1 篇 $0.02：用 wechat_mp.articles.get 取标题和正文，写成 .md 文件放进 vault 文件夹，Obsidian 自己就会刷新出来。10 个号每天查一次，一个月 60 篇新文章，共 $7.2。正文不带图片和小标题。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么不用插件

Obsidian 的帮助文档写着：笔记是 vault 里的 Markdown 纯文本文件，vault 就是本地文件系统上的一个文件夹，外部的改动它会自动刷新。所以任何能往这个文件夹写文件的脚本或 AI 客户端，都能加笔记。之后用 Obsidian Sync、iCloud、Dropbox、Git 这些同步时，它和别的笔记一样。

## 字段怎么放

`text` 是去掉排版的正文，所以文件里是 Markdown 文件中的纯文字，不是原样的文章：没有图片、小标题和加粗。开头留上原文链接，好回去看原文。

| 笔记里 | 接口返回 |
| --- | --- |
| 文件名和一级标题 | `title`，去掉文件名不能用的字符 |
| 开头的原文链接 | `url` |
| 日期和公众号 | `published_at`、`author.name` |
| 正文 | `text` |

## 每天自动跑

用 `wechat.accounts.search` 查一次每个号的原始编号。之后定时对每个号调 `wechat_mp.accounts.articles.list`，每页约 10 篇，用每条的 `id` 和存下的比对。每篇新文章把 `url` 传给 `wechat_mp.articles.get`，写成文件。可以用 cron 或 launchd 跑，机器要能访问 vault 文件夹。

或者跟接好 DataXAPI、能写文件的 AI 客户端说：“每天早上取这些号的新文章，每篇存成 Markdown 放进 ~/Notes/公众号，文件名用日期加标题，开头写原文链接。”别写进 `.obsidian` 文件夹，那里放的是 vault 的设置。

| 10 个号每天查一次，一个月 | 调用 | 合计 |
| --- | --- | --- |
| 查新文章 | 300 × $0.02 | $6 |
| 60 篇新文章的正文 | 60 × $0.02 | $1.2 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

# 微信公众号文章列表连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_mp.articles.get` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 周先旺，一审获刑14年… |
| 作者 | 人… |
| 发布时间 (UTC) | 2026-10-10 09:13 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次：[Claude、ChatGPT、Cursor、Codex、扣子、Dify 等各自怎么填](../integrations/README.md)。然后把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [Obsidian 帮助文档：How Obsidian stores data](https://help.obsidian.md/data-storage)

## 接着看

- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [扣子怎么接公众号数据](wechat-official-account-coze.md)
- [Dify 怎么接公众号数据（MCP）](wechat-official-account-dify.md)
- [n8n 怎么自动采集公众号文章](wechat-official-account-n8n.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-26 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-articles-to-obsidian/
