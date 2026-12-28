# 公众号背后是哪家公司？主体名称、认证、注册日期怎么查

1 次调用：wechat_mp.accounts.owner.get 传公众号原始编号，$0.1，返回主体名称、类型（企业、政府、媒体、个人等）、统一社会信用代码等登记证照号码、国家或地区、认证状态和日期，以及公众号的注册日期。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取它的主体（背后的公司、机构或个人）：名称、类型、登记证照号码、国家或地区、认证状态、种类和日期等 | [`wechat_mp.accounts.owner.get`](../apis/wechat_mp/accounts/owner/get.md) | $0.1 / 次 |
| 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像等 | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 只要主体名称呢？

按名字搜公众号的两个接口都带主体名称 `ext.owner_name`：`wechat.accounts.search` 一次 $0.02，搜一次就能看到同名的几个号各属于谁。要登记号码、认证日期、注册日期，再用 `wechat_mp.accounts.owner.get`。

## 返回哪些字段？

| 字段 | 是什么 |
| --- | --- |
| `name`、`type` | 主体名称；类型：company、government、media、individual、other |
| `registration_id` | 登记的证照号码（统一社会信用代码、营业执照号或组织机构代码）；平台没给时为 null |
| `country` | 主体所在的国家或地区 |
| `verification`、`verification_type`、`verified_at` | 认证状态（已认证、未认证、过期）、认证种类、认证日期 |
| `account_created_at` | 公众号的注册日期 |
| `authorized_services` | 公众号授权过的第三方服务商（公司名） |

## 一批号怎么查？

一个号一次调用。手里是名字的，先用 `wechat.accounts.search` 换成原始编号；手里是文章链接的，文章详情 `wechat_mp.articles.get` 的 `author.id` 就是原始编号。100 个号就是 100 次 `wechat_mp.accounts.owner.get`，每次 $0.1，失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 30 个公众号（贴名字），查出各自的主体公司、认证状态和注册日期，标出同一家公司的号”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信公众号主体信息，$0.1 / 次
npx dataxapi call wechat_mp.accounts.owner.get 'id=gh_3707d9541c3f'

# 微信公众号实时查找，$0.02 / 次
npx dataxapi call wechat.accounts.search 'query=36氪'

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

## 接着看

- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章怎么自动存进 Obsidian](wechat-articles-to-obsidian.md)
- [扣子怎么接公众号数据](wechat-official-account-coze.md)
- [Dify 怎么接公众号数据（MCP）](wechat-official-account-dify.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-official-account-owner/
