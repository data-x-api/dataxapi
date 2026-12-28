# Google AI 概览（AI Overviews）怎么用 API 抓取？

把搜索词发给 DataXAPI 的 google_search.ai_overviews.get，选好国家，取回概览全文和来源网址，每条 $0.00192，1,000 条 $1.92。没有出现概览的搜索词，status 会写明 no_answer，不用自己去结果页里判断。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页 | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 / 次 |
| 取 Google 美国搜索里 AI 概览展开后的全文和全部引用，问题最长 2,000 个字符 | [`google_search.full.ai_overviews.get`](../apis/google_search/full/ai_overviews/get.md) | $0.00564 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 从提交到拿到全文，四步

概览要等 Google 生成，所以按任务取：报价、提交、查进度、取结果。用 Python 或 TypeScript 的 SDK，一个 `jobs.run` 就做完前三步。一次任务可以放很多个搜索词。

## 返回里最该看哪几个字段？

就这几个，两档都一样：

| 字段 | 是什么 | 怎么用 |
| --- | --- | --- |
| `status` | `answered` 有概览，`no_answer` 没出现，`refused` 明确拒答 | 算“概览出现率”：`answered` 的条数 ÷ 总条数 |
| `text` | 概览全文，Markdown | 找你的品牌名和对手的名字 |
| `sources` | 概览列出的网页：`url`、`title` | 找你的域名；看哪些网站常出现 |
| `sources[].usage` | Google 不区分“用进回答”和“只是列出”，这里是 `unknown` | 报告里写“列为来源”，不要写“引用” |

## 普通档和完整档，差多少？20 题各问一遍

2026 年 12 月 22 日，10 个中文搜索词和 10 个英文搜索词，两档同一时间各查一遍，40 条全都出现了概览。这些都是“哪个好、怎么做”的问句，换成别的词，出现率会不一样，要用你自己的词测。

|  | 普通档 | 完整档 |
| --- | --- | --- |
| 每条 | $0.00192 | $0.00564 |
| 英文：正文字符数中位 | 2,902 | 2,695 |
| 英文：来源网站中位 | 9 | 7.5 |
| 中文：正文字符数中位 | 1,278 | 1,378 |
| 中文：来源网站中位 | 4 | 8 |
| 来源链到具体页面的比例，英文 | 23% | **91%** |
| 来源链到具体页面的比例，中文 | 34% | **86%** |
| 国家 | 49 个国家和地区 | 美国 |
| 搜索词最长 | 500 个字符 | 2,000 个字符 |

## 该选哪一档，问几遍？

想知道概览列了哪些网站、有没有提到你，用普通档。要知道列的是哪一页，用完整档：它的来源九成左右直接链到那一页，普通档多数只到网站首页；中文搜索想把来源列全、或者搜索词很长，也用完整档。同一个词两次取回的来源本来就会变：上面两档之间，来源网站平均只有 34%（英文）和 22%（中文）相同，所以重要的词每周问 3 遍，把来源合起来看。100 个词每周 3 遍，普通档一个月 $2.304。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google AI 概览（AI Overviews），$0.00192 / 次
npx dataxapi call google_search.ai_overviews.get 'prompt=What is the best CRM software for small businesses?'

# Google AI 概览（完整档），$0.00564 / 次
npx dataxapi call google_search.full.ai_overviews.get 'prompt=What is the best budget robot vacuum for pet hair?'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`google_search.ai_overviews.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | The "best" CRM for a small business depends on your budget, team size, and sales workflow, with top contenders including Zoho CRM, Bigin by Zoho… |
| 引用来源 | — |
| 返回的其他来源 | reddit.com · uschamber.com · zoho.com |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](which-websites-ai-assistants-cite.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/google-ai-overviews-api/
