# GEO 监测花多少钱：订阅工具和按次接口，按每千条回答算

按每千条 AI 回答算，订阅工具的入门档约 $8 起，贵的 $21；最便宜的 $2.2，要买每月 $399 的档并把 18 万条用满。用 DataXAPI 按条取，ChatGPT 每千条 $2.16，Google AI 概览 $1.92，没有月费，问多少付多少；豆包、元宝的手机 App 也能取，每千条 $22.92。DataXAPI 这里用到的接口一次 $0.00192 起，失败不收费；别家的情况核对于 2026-12-22，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址 | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 / 次，带截图加 $0.0006 |
| 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页 | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 / 次 |
| 把问题发给网页版 Gemini，取回回答全文和它引用的网页 | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |

出错、超时不收费。参数和返回字段点接口编号看。

## 同样一套监测，各要多少钱？

先把每家的套餐换算成“一个月给你多少条 AI 回答”，再用月费 × 1,000 ÷ 回答条数。价格读于 2026 年 12 月 22 日，按每天跑一次、用满额度算。

| 方案 | 月费 | 额度 | 每千条回答 | 自带什么 |
| --- | --- | --- | --- | --- |
| SE Visible Basic | $89 | 75 题，每天，约 11,250 条 | 约 $8 | 5 家 AI、图表、不限席位 |
| SE Visible Agency | $399 | 1,000 题，约 180,000 条 | 约 $2.2，要用满 | 同上，多一家 Claude |
| OtterlyAI Lite | $29 | 20 题 × 3 家 AI，每天 | 约 $16 | 图表、情感、引用来源 |
| OtterlyAI Standard | $189 | 160 题 × 3 家 AI，每天 | 约 $13 | 同上，加接口额度 |
| Peec AI Starter | $95 | 50 题 × 3 家 AI，每天 | 约 $21 | 图表、竞品对比、不限席位 |
| Profound | 找销售报价 | 企业定制 | 不公开 | 企业功能 |
| **DataXAPI** | 没有月费 | 用多少算多少 | ChatGPT $2.16，Perplexity $3.84，AI 概览 $1.92，豆包 App $22.92 | 回答全文和引用原始数据 |

## 都是按次的接口，先要付多少？

只比同一件事：现在问 ChatGPT 网页版一个你自己出的问题，拿回答和来源。查别人存好的历史回答是另一种服务，不放在这张表里。价格读于 2026 年 12 月 22 日。

| 接口 | 第一次要付 | 100 条用掉 | 1,000 条用掉 | 怎么计费 |
| --- | --- | --- | --- | --- |
| **DataXAPI** | 先用 $0.1 免费额度，之后最低充 $10 | $0.216 | $2.16 | 按条，没有月费 |
| Oxylabs | $15 | $15（月费） | $15（月费） | $15/月起，$1.5/千条 |
| cloro | 每月送 500 点，之后 $30 | 送的点数刚好够 | $30（月费） | $30/月含 37,500 点，每条 5 点 |

## 什么情况用接口更合适？

三种情况。一，不用每天跑：每周一次，100 道题问三家（ChatGPT、Perplexity、AI 概览）各一遍，一个月合计 $3.168。二，要看豆包、元宝、DeepSeek 手机 App 里的回答。三，要把数据放进自己的系统、报表或给客户的产品里。

没人写代码也能用：把 DataXAPI 的 MCP 接进 Claude 或 ChatGPT，让它按你的题目清单去问，再把提到、推荐和来源整理成一张表。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Perplexity 网页版回答与引用，$0.00384 / 次，带截图加 $0.0006
npx dataxapi call perplexity.answers.get 'prompt=What is the best CRM software for small businesses?'

# Google AI 概览（AI Overviews），$0.00192 / 次
npx dataxapi call google_search.ai_overviews.get 'prompt=What is the best CRM software for small businesses?'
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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- OtterlyAI 价格页
- Peec AI 价格页
- SE Visible 价格页
- Oxylabs 价格页
- cloro 价格页
- Profound 价格页

## 接着看

- [怎么用程序检查我的产品有没有被 AI 推荐？](../answers/check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](../answers/which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](../answers/how-much-ai-answers-change.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](../answers/which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](../answers/ai-answer-screenshot-api.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/ai-visibility-tools-vs-api/
