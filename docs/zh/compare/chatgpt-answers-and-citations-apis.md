# 批量拿 ChatGPT 网页版回答和引用，每千条多少钱

取用户在 ChatGPT 网页上看到的回答，每千条公开价低的约 $1.5，高的 $13。DataXAPI 是 $2.16，按条付、没有月费，返回正文、引用网址和它搜过的词；同一个 Key 还能取豆包、元宝、DeepSeek 的手机 App 等40 多个 AI 入口的回答。DataXAPI 这里用到的接口一次 $0.00192 起，失败不收费；别家的情况核对于 2026-12-22，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题发给网页版 Gemini，取回回答全文和它引用的网页 | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址 | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 / 次，带截图加 $0.0006 |
| 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页 | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 / 次 |
| 把问题交给 Google 的 AI Mode，取回回答全文和它引用的网页 | [`google_search.ai_mode.get`](../apis/google_search/ai_mode/get.md) | $0.00372 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Copilot，取回回答全文和引用的网页 | [`copilot.answers.get`](../apis/copilot/answers/get.md) | $0.00498 / 次 |
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给网页版小红书点点，取回回答全文和它引用的小红书笔记 | [`xiaohongshu.diandian.get`](../apis/xiaohongshu/diandian/get.md) | $0.12684 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每千条多少钱，起付多少？

价格读于 2026 年 12 月 22 日各家自己的页面。按点数卖的，用它写明的“每条 ChatGPT 回答几点”换算。

| 服务 | 每千条 | 起付 | 怎么算的 |
| --- | --- | --- | --- |
| **DataXAPI** | $2.16 | 没有月费 | 每条 $0.00216，没拿到回答不收费 |
| Oxylabs | $1.5 起 | $15/月 | 价格页的“LLM scrapers”一档，1 万条以内 |
| cloro | $4.00；$100/月那档 $2.00 | $30/月（37,500 点），每月送 500 点 | 每条 5 点；每千点 $0.8，$100/月那档 $0.4 |
| API for GEO | $13 | 按用量 | 它自己文章里写的价格 |

## 和 OpenAI 的接口是一回事吗？

不是。OpenAI 的 Responses API 加上联网搜索工具也会返回带引用的回答，那是模型在你的设定下作答，适合做自己的产品。网页版 ChatGPT 有它自己的设定、搜索和版面。要知道客户看到了什么，取网页版的。

除了 ChatGPT，还能问哪些 AI、哪些能选国家和省份、哪些能截图，看[入口总表](../answers/which-ai-assistants-have-an-answers-api.md)。

## 预算怎么估？

按题数估。100 道题各问 1 遍，误差比 50 道题各问 10 遍还小，条数只要五分之一。100 道题每周一次，一个月 400 条，合计 $0.864。

误差怎么算出来的，看[同一个问题问两遍的实测](../answers/how-much-ai-answers-change.md)，有表，也能下载数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Gemini 网页版回答与引用，$0.0027 / 次，带截图加 $0.0006
npx dataxapi call gemini.answers.get 'prompt=What are the best noise cancelling headphones under $200?'

# Perplexity 网页版回答与引用，$0.00384 / 次，带截图加 $0.0006
npx dataxapi call perplexity.answers.get 'prompt=What is the best CRM software for small businesses?'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`chatgpt.answers.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | The best running shoes for flat feet are generally stability running shoes with a wide, supportive base, comfortable cushioning, and enough room… |
| 引用来源 | runnersworld.com · runrepeat.com · fleetfeet.com |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- Oxylabs 价格页
- cloro 价格页
- API for GEO：GEO 工具价格文章
- OpenAI：联网搜索工具

## 接着看

- [怎么用程序检查我的产品有没有被 AI 推荐？](../answers/check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](../answers/which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](../answers/how-much-ai-answers-change.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](../answers/which-ai-assistants-have-an-answers-api.md)
- [换个国家问 ChatGPT，推荐的品牌会变吗？四国实测](../answers/does-chatgpt-recommend-different-brands-by-country.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/chatgpt-answers-and-citations-apis/
