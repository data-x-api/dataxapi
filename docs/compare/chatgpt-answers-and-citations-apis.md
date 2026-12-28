# What 1,000 ChatGPT answers with citations cost by API

For the answers people see on ChatGPT's page, public prices per 1,000 start at about $1.50, and the highest is $13. DataXAPI is $2.16, paid by the answer with no monthly fee, and returns the text, the URLs cited and the searches made. The same key reads over 40 AI entries, among them the phone apps of Doubao, Yuanbao and DeepSeek. DataXAPI's endpoints here are from $0.00192 a call, and a failed call is not charged; what others do was checked on 2026-12-22, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Send a question to Gemini on the web and get back the full answer and the pages it cites | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 a call, $0.0006 more with a screenshot |
| Send a question to Perplexity on the web and get back the full answer and every source it lists | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 a call, $0.0006 more with a screenshot |
| See the AI Overview Google shows for a search: its full text and the pages it cites | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 a call |
| Ask Google's AI Mode a question and get the full answer and the pages it cites | [`google_search.ai_mode.get`](../apis/google_search/ai_mode/get.md) | $0.00372 a call, $0.0006 more with a screenshot |
| Send a question to Copilot on the web and get back the full answer and the pages it cites | [`copilot.answers.get`](../apis/copilot/answers/get.md) | $0.00498 a call |
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Diandian, Xiaohongshu's AI assistant, on the web and get the answer and the notes it cites | [`xiaohongshu.diandian.get`](../apis/xiaohongshu/diandian/get.md) | $0.12684 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do 1,000 answers cost, and what does it take to start?

Prices were read on each service's own pages on December 22, 2026. Where a service sells credits, they are converted at the credits it states for one ChatGPT answer.

| Service | Per 1,000 | To start | How it is counted |
| --- | --- | --- | --- |
| **DataXAPI** | $2.16 | No monthly fee | $0.00216 an answer; nothing for one that fails |
| Oxylabs | From $1.50 | $15 a month | “LLM scrapers” on its pricing page, up to 10,000 |
| cloro | $4.00, or $2.00 on the $100 plan | $30 a month (37,500 credits), 500 free a month | 5 credits an answer; $0.80 per 1,000 credits, $0.40 on the $100 plan |
| API for GEO | $13 | By use | The price its own article states |

## Is this the same as OpenAI's API?

No. OpenAI's Responses API with its web search tool also returns answers with citations, but it is the model answering under your settings, which suits a product of your own. ChatGPT's page has its own settings, search and layout. To know what customers see, take the page's.

For the other assistants, and which of them take a country or province or return a screenshot, see [the full list](../answers/which-ai-assistants-have-an-answers-api.md).

## How do you set the budget?

By the number of questions. 100 questions asked once have a smaller margin of error than 50 asked 10 times, with a fifth of the answers. 100 questions once a week is 400 answers a month: $0.864.

How the margin is worked out, with the table and the data to download: [the same questions asked twice](../answers/how-much-ai-answers-change.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# ChatGPT answers with citations, $0.00216 a call
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Gemini answers with citations, $0.0027 a call, $0.0006 more with a screenshot
npx dataxapi call gemini.answers.get 'prompt=What are the best noise cancelling headphones under $200?'

# Perplexity answers with citations, $0.00384 a call, $0.0006 more with a screenshot
npx dataxapi call perplexity.answers.get 'prompt=What is the best CRM software for small businesses?'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## What comes back

What `chatgpt.answers.get` returned, recorded on 2026-12-22. The figures and dates are real; names and text are masked:

| Field | Value |
| --- | --- |
| Answer | The best running shoes for flat feet are generally stability running shoes with a wide, supportive base, comfortable cushioning, and enough room… |
| Citations | runnersworld.com · runrepeat.com · fleetfeet.com |
| Status | answered |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- Oxylabs pricing
- cloro pricing
- API for GEO: article on GEO tool prices
- OpenAI: web search tool

## Read next

- [How to check whether AI recommends your brand, with an API](../answers/check-if-ai-recommends-your-brand.md)
- [Which websites do AI assistants cite? 554 answers tested](../answers/which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](../answers/how-much-ai-answers-change.md)
- [Which AI assistants can you query by API? Full list](../answers/which-ai-assistants-have-an-answers-api.md)
- [Does ChatGPT recommend different brands by country?](../answers/does-chatgpt-recommend-different-brands-by-country.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/chatgpt-answers-and-citations-apis/
