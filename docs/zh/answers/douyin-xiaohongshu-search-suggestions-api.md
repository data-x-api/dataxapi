# 抖音、小红书搜索框的联想词（下拉词）怎么用 API 批量取？

抖音用 douyin.keywords.related，小红书用 xiaohongshu.keywords.related：传 1 个词，返回这个平台搜索框里输入它时给的约 10 个联想词和名次，各一次 $0.02；微信搜一搜用 wechat.keywords.related。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取抖音搜索框里输入这个词时给的联想词（下拉补全），按抖音列出的顺序排，一次约 10 个 | [`douyin.keywords.related`](../apis/douyin/keywords/related.md) | $0.02 / 次 |
| 按关键词取小红书搜索框里输入这个词时给的联想词（下拉补全），按小红书列出的顺序排，一次约 10 个 | [`xiaohongshu.keywords.related`](../apis/xiaohongshu/keywords/related.md) | $0.02 / 次 |
| 按关键词取微信搜一搜在搜索框里给的联想推荐词，按搜一搜列出的顺序排，一次约 10 个 | [`wechat.keywords.related`](../apis/wechat/keywords/related.md) | $0.1 / 次 |
| 按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次等 | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 / 次 |
| 按一个关键词取小红书用户搜它之前和之后还会搜的词（蒲公英），各带相关度名次、搜索指数、相关笔记数和阅读数，用来拓词选题 | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三个平台各用哪个接口

返回的格式三家一样：`keyword` 是联想词，`related_to` 是你查的词，`rank` 是它在搜索框里排第几（从 1 起，不算你查的词本身）。只有词和名次，没有指数。

| 平台 | 接口 | 价格 |
| --- | --- | --- |
| 抖音 | `douyin.keywords.related` | $0.02 |
| 小红书 | `xiaohongshu.keywords.related` | $0.02 |
| 微信搜一搜 | `wechat.keywords.related` | $0.1 |

## 联想词和“相关词”有什么不同？

联想词是用户在搜索框打字时平台补全的词，反映大家在搜什么。平台工具里的相关词是另一回事：`douyin.index.keywords.related` 是巨量算数的关联词，带相关度和指数；`xiaohongshu.pgy.keywords.related` 是蒲公英里用户搜这个词前后还会搜的词，带搜索指数。选题拓词两样都有用：先用联想词拓出词，再用指数比热度。

## 批量怎么取？

在 AI 里说：“把这 30 个词在抖音和小红书搜索框里的联想词都取出来，做成一张表：平台、原词、联想词、名次。”它会每个词每个平台调一次。写脚本就是同样的循环。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音搜索框联想词，$0.02 / 次
npx dataxapi call douyin.keywords.related 'keyword=露营'

# 小红书搜索框联想词，$0.02 / 次
npx dataxapi call xiaohongshu.keywords.related 'keyword=露营'

# 微信搜一搜推荐词，$0.1 / 次
npx dataxapi call wechat.keywords.related 'keyword=咖啡'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [微信搜一搜联想词（下拉词）怎么批量取？](wechat-search-suggestions-api.md)
- [小红书关键词搜索指数怎么查？能批量查吗](xiaohongshu-keyword-search-index.md)
- [投放前怎么看抖音、小红书的关键词热度](douyin-xiaohongshu-keyword-heat.md)
- [微信指数怎么查趋势，能批量取吗](wechat-index-keyword-trends.md)
- [抖音搜索指数等于搜索次数吗？](douyin-search-index-vs-search-count.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xiaohongshu-search-suggestions-api/
