# 公众号原始 ID（gh_ 开头）是什么？

原始 ID 是公众号固定的编号，gh_ 开头，形如 gh_0123456789ab（虚构）。它不是公众号名字；DataXAPI 的公众号接口用它作 id，文章的 author.id 就是它。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取资料：名称、IP 属地、原创文章数、关联的视频号、是否被封禁 | [`wechat_mp.accounts.get`](../apis/wechat_mp/accounts/get.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在哪里看到

微信官方开发文档里，公众号服务器收到的消息用 `ToUserName` 标明是哪个号，说明是“开发者微信号”，示例里的值就是 `gh_` 开头的。据第三方的接入教程，运营者在公众号后台“设置与开发 → 公众号设置 → 注册信息”里能看到它。

它不是公众号名字（不同的号可能重名），也不是公众号自己设的微信号；文章返回里的 `author.username` 是那个微信号。

## 哪些接口用它

`wechat_mp.accounts.get` 用它作 `id`，返回公众号名称、IP 属地、原创文章数和关联的视频号（`ext.channels_id`）。`wechat_mp.accounts.articles.list` 用它作 `id`，返回这个号的文章，从新到旧。

只知道名字时：先用 `wechat.posts.search` 搜，它不给账号编号，但给文章链接；再用 `wechat_mp.articles.get` 取这篇文章，返回的 `author.id` 就是原始编号。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号资料，$0.02 / 次
npx dataxapi call wechat_mp.accounts.get 'id=gh_13c97ab93ce8'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [微信开发文档：接收普通消息（ToUserName）](https://developers.weixin.qq.com/doc/subscription/guide/product/message/Receiving_standard_messages.html)
- [微信开发文档：群发结果推送](https://developers.weixin.qq.com/doc/subscription/guide/product/message/Batch_Sends.html)
- Chatalog 文档（第三方教程）：微信接入

## 接着看

- [怎么让 AI 每周从公众号里收集一类信息（优惠活动、招聘、招标）？](wechat-weekly-keyword-collection.md)
- [公众号文章能用 API 读取吗？](is-there-an-api-for-wechat-official-account-articles.md)
- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](skill-feishu-cli-write-base.md)
- [公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取](how-to-collect-wechat-official-account-data.md)
- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-original-id/
