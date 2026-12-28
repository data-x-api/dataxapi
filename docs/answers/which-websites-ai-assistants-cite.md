# Which websites do AI assistants cite? 554 answers tested

Each looks in its own places. On December 22, 2026 DataXAPI put 57 buyer's questions about data APIs to 9 AI entries: 554 answers listed 958 source websites, and 70% of those appeared in one assistant only. 80% of the DeepSeek app's answers cited GitHub or another code host, 20% of Yuanbao's a WeChat article, and 68% of Google's English AI Overviews listed Reddit or another forum. To ask six of them 30 questions of your own comes to $2.4084. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Send a question to Perplexity on the web and get back the full answer and every source it lists | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 a call, $0.0006 more with a screenshot |
| See the AI Overview Google shows for a search: its full text and the pages it cites | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 a call |
| Ask Google's AI Mode a question and get the full answer and the pages it cites | [`google_search.ai_mode.get`](../apis/google_search/ai_mode/get.md) | $0.00372 a call, $0.0006 more with a screenshot |
| Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Alibaba's Qwen on the web and get the full answer, the pages it cites and its searches | [`qwen.answers.get`](../apis/qwen/answers/get.md) | $0.0075 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where does each assistant look?

**Only one kind of site passes half in every row: a company's own**, from 56% (Doubao) to 100% (AI Overviews in English). So get your own site and documents right first, then appear where each one looks: code hosts for DeepSeek, developer communities and forums for Qwen, Reddit for AI Overviews in English.

Each percentage is the share of answers with at least one site of that kind among their sources. Most assistants mark which sources went into the answer, and we count those alone; Qwen and Google's AI Overviews make no such distinction, so all they list is counted. On marked sources alone there are 777 sites, 74% of them in one assistant only: the same picture. 35 questions in Chinese and 22 in English, all of the “which data API, and how do I get this data” kind, asked on one morning, December 22, 2026. WeChat articles have no column, because of these 9 entries only Yuanbao cites them, in 20% of its answers. ERNIE and Baidu's AI search, tested the same day apart from these, listed one in 29% and 15%.

| AI entry and answers | Source sites, median | A company's own site | Code hosts | Chinese dev communities | Forums |
| --- | --- | --- | --- | --- | --- |
| DeepSeek app, Chinese, 35 | 5 | 80% | **80%** | 34% | 0 |
| Yuanbao web, Chinese, 35 | 6 | 83% | 9% | 26% | 3% |
| Qwen web, Chinese, 35 | 7 | 83% | 9% | 60% | 54% |
| Doubao web, Chinese, 34 | 2 | 56% | 6% | 9% | 12% |
| ChatGPT web, Chinese, 70 | 4 | 70% | 7% | 7% | 1% |
| Perplexity web, Chinese, 64 | 6 | 92% | 25% | 55% | 19% |
| Google AI Overviews, Chinese, 35 | 8 | 71% | 23% | 63% | 37% |
| Google AI Overviews, English, 22 | 7.5 | 100% | 32% | 5% | **68%** |
| Google AI Mode, English, 22 | 2 | 82% | 0 | 0 | 23% |
| ChatGPT web, English, 44 | 4 | 82% | 7% | 0 | 2% |
| Gemini web, Chinese, 70 | 4 | 81% | 10% | 37% | 14% |
| Gemini web, English, 44 | 3.5 | 95% | 0 | 2% | 7% |
| Perplexity web, English, 44 | 7 | 98% | 23% | 0 | 18% |

## Do two assistants cite the same sites?

Rarely. Comparing 7 assistants in pairs on the same Chinese questions, 4% to 15% of their source sites were shared on average, ChatGPT and Doubao the most. Only a handful of sites were listed from 8 entries or more, among them the official documents of Apple and Trustpilot.

Find out which one your customers use, then be where it looks. These are starting points from this test; another trade needs its own.

| To be seen by | Try first |
| --- | --- |
| ChatGPT | Your own product pages and documents: only 15 of 114 answers used a community, forum or code host |
| DeepSeek | GitHub READMEs and your PyPI and npm pages |
| Yuanbao | WeChat Official Account articles |
| ERNIE and Baidu's AI search | CSDN, Zhihu columns, Baijiahao |
| Qwen, and Perplexity and AI Overviews in Chinese | CSDN, Juejin, Alibaba Cloud's and Tencent Cloud's communities, Zhihu |
| AI Overviews in English | Real discussion on Reddit and industry forums |

## How do you test it with your own questions?

Ours stand for one trade, data APIs; yours will differ. List 30 things customers ask, put each to every assistant, and count the domains in `sources`. 30 questions to ChatGPT, Perplexity, the DeepSeek, Doubao and Yuanbao apps and AI Overviews come to $2.4084.

Try one question first: the [AI citation checker](https://dataxapi.com/tools/ai-citation-checker/?ref=gh-answers) asks ChatGPT and Google's AI Overviews at once, free.

## Download the sources of every answer

[The sites each answer cites (CSV)](https://dataxapi.com/samples/ai-answer-sources-2026-12-22.csv): one row for each source, with the question, the time and the kind of site. Companies' own sites are given as codes, the same code always being the same site, so every share above can be worked out again. The file also holds 55 answers for comparison, from the Doubao and Yuanbao apps and DeepSeek's official API: leave those three out when you count the total. To quote it, write “DataXAPI test, December 2026”. For how much a second answer differs, see [the same questions asked twice](how-much-ai-answers-change.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# ChatGPT answers with citations, $0.00216 a call
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Perplexity answers with citations, $0.00384 a call, $0.0006 more with a screenshot
npx dataxapi call perplexity.answers.get 'prompt=What is the best CRM software for small businesses?'

# Google AI Overviews, $0.00192 a call
npx dataxapi call google_search.ai_overviews.get 'prompt=What is the best CRM software for small businesses?'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## What comes back

What `deepseek.app.answers.get` returned, recorded on 2026-12-22. The figures and dates are real; names and text are masked:

| Field | Value |
| --- | --- |
| Answer | 敏感肌选防晒，核心原则是优先选纯物理防晒（成分主要为氧化锌、二氧化钛），并避开酒精、香精及刺激性防腐剂。物理防晒像给皮肤穿了一层“反射衣”，刺激性低，更适合屏障脆弱的皮… |
| Citations | ubeauty.com.hk · cloud.kepuchina.cn · zhuanlan.zhihu.com |
| Status | answered |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Which AI assistants can you query by API? Full list](which-ai-assistants-have-an-answers-api.md)
- [Ask an AI twice: does the answer change?](how-much-ai-answers-change.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](track-your-brand-in-chinese-ai-assistants.md)
- [Screenshots of AI answers by API: proof for your reports](ai-answer-screenshot-api.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/which-websites-ai-assistants-cite/
