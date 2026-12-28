# 怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格

一次最多往多维表格写 200 行。给 agent 装两个 Skill：DataXAPI 的负责读文章，每个号查一次 $0.02；飞书官方 CLI 的负责写入，用 lark-cli base +record-batch-create。不用搭服务器，也不用微信号和扫码。DataXAPI 有 10 个微信公众号接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 先装一次

1. 接上 DataXAPI：贴这句，“读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。”

2. 装公众号技能：“帮我从 https://dataxapi.com/skills/dataxapi-wechat-mp.zip 装上 DataXAPI 技能 dataxapi-wechat-mp。”

3. 装飞书 CLI 和它的 Skill，再登录：`npx @larksuite/cli@latest install`、`npx skills add larksuite/cli -y -g`、`lark-cli config init`、`lark-cli auth login --recommend`。

## 接下来对它说

“用 DataXAPI 列出这个公众号最近的文章，再用 lark-cli 把每篇的标题、链接、发布时间写进这个多维表格：<表格链接>。表里已有的链接跳过。”

它会用 `lark-cli base +url-resolve` 把链接解析成 `base_token` 和 `table_id`，再带 `--json '{"create_records":[{"标题":"…","链接":"…"}]}' --as user` 写入。字段名要和表格的列名一致。

飞书 CLI 自己的说明是：一批最多 200 条；同一张表要一批写完再写下一批，并行可能报 `1254291`；数据多可以放进文件，用 `--json @file.json`。

## 一个月多少钱

10 个号每天查一次是 300 次，每次 $0.02，一个月 $6，失败不收费。飞书 CLI 是开源的；agent 用的模型另算。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- 飞书 CLI（larksuite/cli）
- 飞书 CLI：多维表格 Skill

## 接着看

- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- [公众号文章是头条还是次条，怎么用接口区分？](wechat-article-headline-position.md)
- [公众号文章怎么自动存进 Obsidian](wechat-articles-to-obsidian.md)
- [公众号历史读完后，每天只取新文章怎么做：去重和算账](wechat-backfill-then-new-articles.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/skill-feishu-cli-write-base/
