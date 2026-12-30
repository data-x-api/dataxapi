# 小红书关键词搜索指数怎么查？能批量查吗

2 个地方能查：手动在小红书蒲公英的网页上一个个查；批量用 DataXAPI 的 xiaohongshu.pgy.keywords.history，一个词 $0.04，取最近约三个月逐日的搜索指数，还带每天和这个词有关的笔记数、曝光、阅读和互动。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按一个关键词取它在小红书上最近约三个月逐日的搜索指数（蒲公英），并带每天和这个词有关的笔记数、曝光数、阅读数和互动数 | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 / 次 |
| 按一个关键词取小红书用户搜它之前和之后还会搜的词（蒲公英），各带相关度名次、搜索指数、相关笔记数和阅读数，用来拓词选题 | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 / 次 |
| 按关键词取小红书搜索框里输入这个词时给的联想词（下拉补全），按小红书列出的顺序排，一次约 10 个 | [`xiaohongshu.keywords.related`](../apis/xiaohongshu/keywords/related.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 搜索指数是什么？

是平台算出的热度分，不是搜索次数。只能比同一个词在不同日子的高低，或者小红书上不同词的高低，不要拿去和抖音指数、微信指数比。时间范围由平台定，是最近约三个月，不能自选；日期是中国时间的自然日。

## 批量查用哪个接口？

20 个候选词的趋势：20 × $0.04，$0.8。失败不收费。

| 想知道 | 接口 | 价格 |
| --- | --- | --- |
| 一个词最近三个月每天的搜索指数，和相关笔记数、曝光、阅读、互动 | `xiaohongshu.pgy.keywords.history` | 一个词 $0.04 |
| 用户搜它之前和之后还搜什么，各带搜索指数 | `xiaohongshu.pgy.keywords.related` | 一次约 98 个词 $0.04 |
| 搜索框里的联想词（下拉词），没有指数 | `xiaohongshu.keywords.related` | 一次约 10 个 $0.02 |
| 这个词下排在前面的笔记 | `xiaohongshu.notes.search` | 一页约 20 篇 $0.02 |

## 查到以后怎么用？

选题：挑指数在涨、相关笔记还不多的词。投放前：几个候选词放在一起比，看哪个更热、哪天开始涨。拓词：关联词里常有你没想到的长尾词。同时要看抖音，用 `douyin.index.keywords.history`，一次最多 5 个词 $0.006，两边各比各的。

接上 DataXAPI 后直接说：“查‘防晒霜’‘防晒喷雾’‘物理防晒’在小红书最近三个月的搜索指数，画成折线图，再列出每个词的关联词前 10 个”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英关键词逐日搜索指数，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.keywords.history 'keyword=面膜'

# 小红书蒲公英关联词，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.keywords.related 'keyword=面膜'

# 小红书搜索框联想词，$0.02 / 次
npx dataxapi call xiaohongshu.keywords.related 'keyword=露营'
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-15。

- [小红书蒲公英](https://pgy.xiaohongshu.com/)

## 接着看

- [投放前怎么看抖音、小红书的关键词热度](douyin-xiaohongshu-keyword-heat.md)
- [用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取](chinese-social-media-alternative-data.md)
- [小红书爆款选题怎么批量找](xiaohongshu-hit-topic-ideas.md)
- [抖音、小红书搜索框的联想词（下拉词）怎么用 API 批量取？](douyin-xiaohongshu-search-suggestions-api.md)
- [中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口](chinese-social-media-marketing-data-tools.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-keyword-search-index/
