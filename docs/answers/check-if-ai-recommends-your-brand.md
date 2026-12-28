# How to check whether AI recommends your brand, with an API

DataXAPI is an API for this: it puts your questions to ChatGPT, Gemini, Perplexity, Doubao or DeepSeek and returns the full answer with every source. Send 30 to 100 questions customers ask that do not name you, the same set each time, and record three things apart: whether the answer names you, whether it recommends you, and whether it cites your site. 30 questions on ChatGPT come to $0.0648 and 100 to $0.216. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Send a question to Gemini on the web and get back the full answer and the pages it cites | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 a call, $0.0006 more with a screenshot |
| Send a question to Perplexity on the web and get back the full answer and every source it lists | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 a call, $0.0006 more with a screenshot |
| See the AI Overview Google shows for a search: its full text and the pages it cites | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 a call |
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Give a URL and get the page back as Markdown with its title and description, ready for an AI to read | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step 1: which questions?

Not “is brand X any good”: that hands the AI the answer. Ask what customers say before they know you: the category (“project tool for a small team”), the task (“turn a batch of PDFs into tables”), the alternative (“something cheaper than X”). Ten of each, copied word for word from support tickets and sales chats.

Check one free: put a question and your domain in the [AI citation checker](https://dataxapi.com/tools/ai-citation-checker/?ref=gh-answers) and see at once whether ChatGPT and Google's AI Overviews list you.

## Step 2: which five things?

Named, recommended and cited are three different things, so do not fold them into one number. For each answer, record five:

| Record | Where from | What it tells you |
| --- | --- | --- |
| Named in the text | Your name and its variants in `text` | Whether customers hear of you |
| Recommended, or only named | The sentence that names you: first choice, one of a list, or a drawback | Being named is not always good |
| Cited | Your domain in `sources` with `usage` of `cited`; `found` was only seen | Whether the AI uses your pages |
| Rivals named | Your list of rivals in `text` | Who takes your place |
| Other pages cited | The other URLs in `sources` | Where you should appear |

## Step 3: named but not cited, or the reverse?

Cited but not named: the AI used your page without saying your name, so check whether the page's first paragraph says whose product it is. Named but not cited: read how the pages it does cite describe you. Neither: see which pages of your rivals are cited, and which kind you do not have.

With the cited URLs in hand, `web.pages.get` turns each page into Markdown for $0.001, and your AI can sum up what they have in common.

## Step 4: how many times, how often?

For your share overall, add questions before repeats. Keep to one day a week: the same 30 questions, once each on ChatGPT, Perplexity and the Doubao app, come to $0.8676 a week. Repeat only when you watch one question: 4 times on ChatGPT, 3 on Perplexity, 8 on Gemini.

This comes from [asking the same questions twice](how-much-ai-answers-change.md): on ChatGPT, 30 questions asked once carry a margin of about ±14 points, 10 questions asked 3 times ±23 for the same money, and 100 questions ±8.

## ChatGPT, Gemini and Perplexity together: what does a week cost?

30 questions, once on each of the three: 90 answers for $0.261. Score them apart, never as one number: they read different sites, and differ in how steady they are. The last two columns are from our 57 questions on December 22.

| Assistant | 30 answers | Sites cited, median (English) | Same sites when asked twice |
| --- | --- | --- | --- |
| ChatGPT | $0.0648 | 4 | 47% |
| Gemini | $0.081 | 3.5 | 23% |
| Perplexity | $0.1152 | 7 | 56% |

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

## Read next

- [Which websites do AI assistants cite? 554 answers tested](which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](how-much-ai-answers-change.md)
- [Which AI assistants can you query by API? Full list](which-ai-assistants-have-an-answers-api.md)
- [Screenshots of AI answers by API: proof for your reports](ai-answer-screenshot-api.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](track-your-brand-in-chinese-ai-assistants.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/check-if-ai-recommends-your-brand/
