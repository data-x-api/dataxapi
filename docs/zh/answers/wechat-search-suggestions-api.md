# 微信搜一搜联想词（下拉词）怎么批量取？

用 wechat.keywords.related：传 1 个词，返回搜一搜搜索框给的约 10 个联想词和名次，一次 $0.1。批量就是每个词调一次，让 AI 或脚本循环跑。DataXAPI 有 7 个微信搜一搜接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取微信搜一搜在搜索框里给的联想推荐词，按搜一搜列出的顺序排，一次约 10 个 | [`wechat.keywords.related`](../apis/wechat/keywords/related.md) | $0.1 / 次 |
| 按关键词取它最近 30 天的微信指数，一天一个数 | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.1 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |
| 按关键词取抖音搜索框里输入这个词时给的联想词（下拉补全），按抖音列出的顺序排，一次约 10 个 | [`douyin.keywords.related`](../apis/douyin/keywords/related.md) | $0.02 / 次 |
| 按关键词取小红书搜索框里输入这个词时给的联想词（下拉补全），按小红书列出的顺序排，一次约 10 个 | [`xiaohongshu.keywords.related`](../apis/xiaohongshu/keywords/related.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回什么？

每条一个联想词：`keyword` 是联想词，`related_to` 是你查的词，`rank` 是它在搜索框里排第几（从 1 起，不算你查的词本身）。只有词和名次，没有指数。

## 批量怎么取？

在 AI 里说：“把这 50 个词的微信搜一搜联想词都取出来，做成一张表：原词、联想词、名次。”它会每个词调一次。写脚本就是同样的循环，每个词一次调用。

想知道哪个词更热，再用 `wechat.index.keywords.history` 取它近 30 天的微信指数；想看这个词下有哪些文章，用 `wechat.posts.search`。

## 抖音、小红书的联想词呢？

也有，格式和微信一样：抖音搜索框的联想词用 `douyin.keywords.related`，小红书用 `xiaohongshu.keywords.related`，各一次 $0.02。平台工具里的相关词另有两个：`douyin.index.keywords.related` 是巨量算数的关联词，带相关度和指数；`xiaohongshu.pgy.keywords.related` 是蒲公英里用户搜这个词前后还会搜的词，带搜索指数和笔记数。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信搜一搜推荐词，$0.1 / 次
npx dataxapi call wechat.keywords.related 'keyword=咖啡'

# 微信指数，$0.1 / 次
npx dataxapi call wechat.index.keywords.history 'keyword=咖啡'

# 微信搜一搜综合搜索，$0.02 / 次
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# 微信搜一搜综合搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.posts.search 'query=咖啡店开业' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.posts.search` 在 2026-10-17 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| 大象鹭岛营地平谷近郊一站式露营好去处。露营装备可租赁，实现“拎包… | 平… | 1 | 2026-10-15 06:55 |
| 一处挑不出问题的露营地｜2026露营圆满收官… | 言… | — | 2026-10-16 10:25 |
| 京西宝藏山野营地｜门头沟39公里露营地，藏着北京最美秋日山野… | 门… | — | 2026-10-14 08:06 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [微信指数怎么查趋势，能批量取吗](wechat-index-keyword-trends.md)
- [抖音、小红书搜索框的联想词（下拉词）怎么用 API 批量取？](douyin-xiaohongshu-search-suggestions-api.md)
- [微信搜一搜怎么只搜公众号文章，不要视频号？](wechat-search-articles-only.md)
- [怎么让 AI 每周从公众号里收集一类信息（优惠活动、招聘、招标）？](wechat-weekly-keyword-collection.md)
- [如何查看某个行业的公众号爆款文章](wechat-official-account-hit-articles-by-industry.md)
- 教程：[如何用接口查微信搜一搜的结果](../guides/wechat-search-posts.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-search-suggestions-api/
