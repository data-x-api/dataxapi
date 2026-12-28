# Does ChatGPT recommend different brands by country?

Yes, and where the market is local nearly all of them change. DataXAPI put 24 questions in English to ChatGPT from the US, the UK, Germany and Japan. On phone plans, car insurance or food delivery, not one first pick in the UK or Germany matched the US; asked again in the US, 9 of 11 did. For things sold worldwide, like running shoes or a CRM, the first pick mostly stays. An answer is $0.00216; 24 questions in four countries come to $0.20736. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Ask Google's AI Mode a question and get the full answer and the pages it cites | [`google_search.ai_mode.get`](../apis/google_search/ai_mode/get.md) | $0.00372 a call, $0.0006 more with a screenshot |
| Send a question to Gemini on the web and get back the full answer and the pages it cites | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 a call, $0.0006 more with a screenshot |
| Send a question to Copilot on the web and get back the full answer and the pages it cites | [`copilot.answers.get`](../apis/copilot/answers/get.md) | $0.00498 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How much do the brands differ across four countries?

On December 22, 2026 the same 24 questions in English went to ChatGPT on the web and to Google AI Mode from four countries, with a second run in the US to compare against. 12 depend on the local market (phone plans, savings accounts, online pharmacies) and 12 are about things sold worldwide (headphones, password managers, robot vacuums).

Each row is compared with the first US run. Overlap is the number of brands both recommend over the number either does. Same first pick counts the questions where both name one, and it is the same brand.

| Against the first US run | Local market: brand overlap | Local market: same first pick | Sold worldwide: brand overlap | Sold worldwide: same first pick |
| --- | --- | --- | --- | --- |
| ChatGPT, the US again | 68% | 9 of 11 | 78% | 11 of 12 |
| **ChatGPT, UK** | **12%** | **0 of 10** | 70% | 9 of 12 |
| **ChatGPT, Germany** | **16%** | **0 of 10** | 72% | 9 of 12 |
| ChatGPT, Japan | 21% | 1 of 8 | 65% | 8 of 12 |
| Google AI Mode, the US again | 64% | 9 of 11 | 67% | 6 of 11 |
| Google AI Mode, UK | 11% | 1 of 6 | 51% | 4 of 10 |
| Google AI Mode, Germany | 13% | 1 of 9 | 51% | 3 of 9 |
| Google AI Mode, Japan | 18% | 2 of 8 | 37% | 5 of 10 |

## One question, four countries: who comes first?

These are the first picks in ChatGPT's web answers. No question named a country; the wording was the same each time.

| Question | US | UK | Germany | Japan |
| --- | --- | --- | --- | --- |
| best food delivery app | DoorDash | Just Eat | Lieferando | Uber Eats |
| best online pharmacy | Amazon Pharmacy | Pharmacy2U | DocMorris | Rakuten Yoyakusuri |
| best mobile phone plan for heavy data use | US Mobile | SMARTY | freenet | Rakuten Mobile |
| best streaming service for live football | YouTube TV | NOW | DAZN | U-NEXT |
| best electric car for a family | Tesla | Skoda | Skoda | Tesla |
| best running shoes for flat feet | Brooks | Brooks | Brooks | ASICS |
| best CRM for a small business | HubSpot | HubSpot | HubSpot | HubSpot |

## Do the sources change too?

Even more. On local questions ChatGPT's two US runs shared 39% of the sites they cite; the UK shared 6% with the US, Germany 10% and Japan 13%. In Google AI Mode it falls from 69% to 5%, 1% and 7%.

Local sites take their place: on local questions asked from Germany, 40 of ChatGPT's 58 sources were .de addresses; from Japan 30 of 53 were .jp, and from the UK 24 of 58 were .uk. To be recommended in Germany you need German sites that write about you, not only a page in English.

## How do you check your own brand by country?

Add one parameter, `country`, with a two-letter code such as `DE`, and leave the question as it is. First sort your questions: where the market is local, test each country and score it apart; for things sold worldwide, test one country and spot-check the others. With DataXAPI, 30 questions in four countries come to $0.2592 on ChatGPT and $0.4464 on Google AI Mode.

Answers also vary when asked twice from one country. For how many questions make a fair reading, see [the same questions asked twice](how-much-ai-answers-change.md).

## Download the data

[The first pick, the brands and the cited sites of all 240 answers (CSV)](https://dataxapi.com/samples/ai-answers-by-country-2026-12-22.csv). An AI read the brand names out of the answers and we spot-checked them; for the overlap, two names of one company, such as ChatGPT and OpenAI, count as one. To quote it, write “DataXAPI test, December 2026”.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# ChatGPT answers with citations, $0.00216 a call
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Google AI Mode answers, $0.00372 a call, $0.0006 more with a screenshot
npx dataxapi call google_search.ai_mode.get 'prompt=Which running shoes are best for flat feet?'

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

## Read next

- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Which websites do AI assistants cite? 554 answers tested](which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](how-much-ai-answers-change.md)
- [Which AI assistants can you query by API? Full list](which-ai-assistants-have-an-answers-api.md)
- [Screenshots of AI answers by API: proof for your reports](ai-answer-screenshot-api.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/does-chatgpt-recommend-different-brands-by-country/
