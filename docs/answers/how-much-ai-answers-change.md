# Ask an AI twice: does the answer change?

Yes, a lot. DataXAPI asked 57 questions twice each, seconds to 4 minutes apart. The sites cited overlapped 56% on Perplexity, 47% on ChatGPT and 23% on Gemini; the brands named were steadier, at 66%, 60% and 46%. For monitoring, add questions before repeats: on ChatGPT, 30 questions asked once have a margin of error a third smaller than 10 questions asked 3 times, for the same $0.0648. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Send a question to Perplexity on the web and get back the full answer and every source it lists | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 a call, $0.0006 more with a screenshot |
| Send a question to Gemini on the web and get back the full answer and the pages it cites | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 a call, $0.0006 more with a screenshot |
| Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Have DeepSeek answer a question with web search over its official API: text and sources, usually within ten seconds | [`deepseek.answers.get`](../apis/deepseek/answers/get.md) | $0.00768 a call |
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Doubao on the web, signed in, and get the answer, the pages it cites and its searches | [`doubao.web.answers.get`](../apis/doubao/web/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent Yuanbao on the web and get the answer with the WeChat articles and pages it cites | [`yuanbao.answers.get`](../apis/yuanbao/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How different is the second answer?

On the morning of December 22, 2026 we asked 57 buyer's questions, 35 in Chinese and 22 in English, twice each on the web versions. The second answer came about 5 seconds after the first on ChatGPT and about a minute after on Perplexity and Gemini, 4 minutes at the longest. Over so short a gap the difference is mostly the assistant itself, which does not find and pick the same pages each time.

Overlap is the number that appear both times over the number that appear either time. Sites are compared where both answers have sources; brands are the well-known data and tool names in the text, compared where at least one is named (36 to 46 questions).

| Assistant | Questions | Sites cited, overlap | Brands named, overlap | No cited site in common |
| --- | --- | --- | --- | --- |
| Perplexity | 50 | 56% | 66% | 1 |
| ChatGPT | 57 | 47% | 60% | 2 |
| Gemini | 51 | 23% | 46% | 15 |

## More questions, or more repeats?

To learn what share of answers cite you, add questions first. Say the true share is 20%. This is the margin of error of each plan on ChatGPT (95% confidence, in percentage points), worked out from the differences above, on the sites that appeared 4 times or more.

The reason: most of the variation lies between questions. On ChatGPT about three quarters comes from the question and a quarter from asking again, and brand names behave the same way. Gemini changes more when asked again, so repeats pay there: at 50 questions, 3 runs bring ±11 down to ±9.

| Plan | Answers | Margin of error | Total on ChatGPT |
| --- | --- | --- | --- |
| 10 questions, 3 times each | 30 | ±23 | $0.0648 |
| **30 questions, once each** | 30 | **±14** | $0.0648 |
| 50 questions, 10 times each | 500 | ±10 | $1.08 |
| **100 questions, once each** | 100 | **±8** | $0.216 |

## And for one question, how many times?

**3 times on Perplexity, 4 on ChatGPT, 8 on Gemini.** On average a site cited in one answer is cited in the next 66%, 54% and 32% of the time. If every run has those odds, that many runs give a 95% chance of seeing it at least once. A site cited only now and then takes more.

A 2026 paper from the University of St. Gallen repeated its prompts up to 10 times in a day and came out close: at least 7 runs a prompt for brand visibility, and 8 where sources matter.

## Are the app, the website and the API the same?

No. Ask on another entry and many of the sources change. The common mistake is to use a model's API in place of its app: DeepSeek's two answers are about as long as each other, yet about 4 in 10 sites the app cites are missing from the API's answer.

| Compared | Questions | Average overlap | Median characters |
| --- | --- | --- | --- |
| DeepSeek: app and official API | 35 | 51% | 1,270 and 1,285 |
| Yuanbao: app and website | 10 | 24% | 1,810 and 2,086 |
| Doubao: app and website | 8 | 23% | 1,542 and 1,418 |

## So how should you set up monitoring?

First, gather questions: 30 to start, 100 if you can, the same set each time, asked once on ChatGPT and Perplexity and 2 or 3 times on Gemini. Second, fix the entry: if your customers are on phones, ask the app, and keep to it. Third, ignore small moves: comparing two readings of the same set on ChatGPT, a gap is worth taking seriously from about 10 points with 30 questions, or about 5 with 100. That floor comes from changes within minutes; a week apart, answers move more.

100 questions once each, once a week, is 400 answers a month: $0.864 on ChatGPT, $9.168 on the Doubao app.

## Download the data

[The sites cited by 609 answers (CSV)](https://dataxapi.com/samples/ai-answer-sources-2026-12-22.csv): one row for each source, with the question, the run, the time and the kind of site. Companies' own sites are given as codes, the same code always being the same site, so you can work out the overlaps above yourself. To quote it, write “DataXAPI test, December 2026”.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# ChatGPT answers with citations, $0.00216 a call
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Perplexity answers with citations, $0.00384 a call, $0.0006 more with a screenshot
npx dataxapi call perplexity.answers.get 'prompt=What is the best CRM software for small businesses?'

# Gemini answers with citations, $0.0027 a call, $0.0006 more with a screenshot
npx dataxapi call gemini.answers.get 'prompt=What are the best noise cancelling headphones under $200?'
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

- [University of St. Gallen: Don't Measure Once, measuring visibility in AI search (2026)](https://arxiv.org/abs/2604.07585)

## Read next

- [Which AI assistants can you query by API? Full list](which-ai-assistants-have-an-answers-api.md)
- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](track-your-brand-in-chinese-ai-assistants.md)
- [Which websites do AI assistants cite? 554 answers tested](which-websites-ai-assistants-cite.md)
- [Screenshots of AI answers by API: proof for your reports](ai-answer-screenshot-api.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2027-01-02. The same page on the site: https://dataxapi.com/answers/how-much-ai-answers-change/
