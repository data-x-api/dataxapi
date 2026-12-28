# 各家 AI 爱引用哪些网站？57 道题、554 条回答实测

各看各的。DataXAPI 在 2026 年 12 月 22 日用 57 道“数据接口”类买家问题问了 9 个 AI 入口，554 条回答一共列出 958 个来源网站，70% 只在一家出现。DeepSeek App 80% 的回答引用 GitHub 这类代码站，元宝 20% 引用公众号，英文 Google AI 概览 68% 列了 Reddit 等论坛。用你自己的 30 道题问一遍 6 家，合计 $2.4084。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址 | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 / 次，带截图加 $0.0006 |
| 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页 | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 / 次 |
| 把问题交给 Google 的 AI Mode，取回回答全文和它引用的网页 | [`google_search.ai_mode.get`](../apis/google_search/ai_mode/get.md) | $0.00372 / 次，带截图加 $0.0006 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给网页版千问，取回回答全文、引用网页和搜索词 | [`qwen.answers.get`](../apis/qwen/answers/get.md) | $0.0075 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每家 AI 从哪里找资料？

**每一行都过半的只有一类：公司自己的网站**，最低 56%（豆包），最高 100%（英文 AI 概览）。所以先把自己的官网和文档写清楚，再去每家偏爱的地方露面：DeepSeek 看代码站，千问看技术社区和论坛，英文 AI 概览看 Reddit。

表里的百分比是“有多少条回答的来源里有这一类网站”。多数 AI 会标明哪些来源真正用进了回答，我们只数这些；千问和 Google AI 概览不作区分，列出的全部计入。只算明确标明的，是 777 个网站，74% 只在一家出现，结论一样。中文 35 道题，英文 22 道题，都是“某类数据接口哪家好、怎么拿”这种买家会问的话，2026 年 12 月 22 日同一个上午问的。这 9 个入口里只有元宝引用公众号文章（20% 的回答），就不单列了；当天另外加测的文心和百度 AI 搜索，分别有 29% 和 15% 的回答列了公众号。

| AI 入口和回答数 | 来源网站中位 | 公司自己的网站 | 代码站 | 技术社区 | 论坛和问答 |
| --- | --- | --- | --- | --- | --- |
| DeepSeek App，中文 35 条 | 5 | 80% | **80%** | 34% | 0 |
| 元宝网页，中文 35 条 | 6 | 83% | 9% | 26% | 3% |
| 千问网页，中文 35 条 | 7 | 83% | 9% | 60% | 54% |
| 豆包网页，中文 34 条 | 2 | 56% | 6% | 9% | 12% |
| ChatGPT 网页，中文 70 条 | 4 | 70% | 7% | 7% | 1% |
| Perplexity 网页，中文 64 条 | 6 | 92% | 25% | 55% | 19% |
| Google AI 概览，中文 35 条 | 8 | 71% | 23% | 63% | 37% |
| Google AI 概览，英文 22 条 | 7.5 | 100% | 32% | 5% | **68%** |
| Google AI 模式，英文 22 条 | 2 | 82% | 0 | 0 | 23% |
| ChatGPT 网页，英文 44 条 | 4 | 82% | 7% | 0 | 2% |
| Gemini 网页，中文 70 条 | 4 | 81% | 10% | 37% | 14% |
| Gemini 网页，英文 44 条 | 3.5 | 95% | 0 | 2% | 7% |
| Perplexity 网页，英文 44 条 | 7 | 98% | 23% | 0 | 18% |

## 两家 AI 会引用同一个网站吗？

很少。同一道中文题，把 7 家 AI 两两比较，来源网站平均重合 4% 到 15%，最高的一对是 ChatGPT 和豆包。只有少数网站被 8 个以上入口列过，其中有苹果和 Trustpilot 的官方文档。

先看你的客户用哪家，再去那家常看的地方出现。下面是按这次结果给的起点，换一个行业要重新测。

| 想被谁看到 | 可以先试 |
| --- | --- |
| ChatGPT | 自己的官网产品页和文档：114 条里只有 15 条用到社区、论坛或代码站 |
| DeepSeek | GitHub 仓库说明、PyPI 和 npm 的包页面 |
| 元宝 | 公众号文章 |
| 文心、百度 AI 搜索 | CSDN、知乎专栏、百家号 |
| 千问、Perplexity 中文、AI 概览中文 | CSDN、掘金、阿里云和腾讯云开发者社区、知乎 |
| AI 概览英文 | Reddit 和行业论坛里的真实讨论 |

## 怎么用自己的问题测一遍？

我们的题只代表“数据接口”这个行业，你的行业会不一样。列 30 道客户会问的话，把每家各问一遍，数一数 `sources` 里的域名就行。30 道题问 ChatGPT、Perplexity、DeepSeek App、豆包 App、元宝 App 和 AI 概览，合计 $2.4084。

先拿一道题试试：[AI 回答引用查询](https://dataxapi.com/zh/tools/ai-citation-checker/?ref=gh-answers)，同时问 ChatGPT 和 Google AI 概览，免费。

## 下载每条回答的来源

[每条回答引用的网站（CSV）](https://dataxapi.com/samples/ai-answer-sources-2026-12-22.csv)：每个来源一行，带题目、回答时间和网站类型；公司自己的网站用代号代替，同一个代号就是同一个网站，上面的比例都能重算。表里另有 55 条对照回答（豆包 App、元宝 App、DeepSeek 官方接口），算总数时去掉这三组。引用时请写“DataXAPI，2026 年 12 月实测”。同一题重问会差多少，看[问两遍的实测](how-much-ai-answers-change.md)。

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

`deepseek.app.answers.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | 敏感肌选防晒，核心原则是优先选纯物理防晒（成分主要为氧化锌、二氧化钛），并避开酒精、香精及刺激性防腐剂。物理防晒像给皮肤穿了一层“反射衣”，刺激性低，更适合屏障脆弱的皮… |
| 引用来源 | ubeauty.com.hk · cloud.kepuchina.cn · zhuanlan.zhihu.com |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](how-much-ai-answers-change.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](ai-answer-screenshot-api.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/which-websites-ai-assistants-cite/
