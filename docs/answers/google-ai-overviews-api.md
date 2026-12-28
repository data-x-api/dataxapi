# How to scrape Google AI Overviews with an API

Send the search to DataXAPI's google_search.ai_overviews.get with a country and get the Overview's full text and its source URLs, $0.00192 each or $1.92 for 1,000. Where Google shows no Overview, status says no_answer, so there is no results page to read through. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| See the AI Overview Google shows for a search: its full text and the pages it cites | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 a call |
| Get the expanded AI Overview from Google US with all of its citations, for questions up to 2,000 characters | [`google_search.full.ai_overviews.get`](../apis/google_search/full/ai_overviews/get.md) | $0.00564 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## From the search to the text, in four steps

An Overview takes Google a moment to write, so it is fetched as a job: quote, submit, check, read. In the Python or TypeScript SDK one `jobs.run` does the first three. A job can hold many searches.

## Which fields matter?

These, and they are the same in both tiers:

| Field | What it is | What to do with it |
| --- | --- | --- |
| `status` | `answered`, `no_answer` where none was shown, or `refused` | Your Overview rate: answered ÷ all |
| `text` | The Overview's full text, in Markdown | Look for your brand and your rivals' |
| `sources` | The pages it lists: `url` and `title` | Look for your domain, and for the sites that keep coming up |
| `sources[].usage` | Google does not say which sources went into the text, so it is `unknown` | Report them as listed, not as cited |

## Standard or full? 20 searches on each

On December 22, 2026 we ran 10 searches in Chinese and 10 in English on both tiers at the same time. All 40 showed an Overview: they were “which is best” and “how do I” questions. The rate differs with the search, so test with your own.

|  | Standard | Full |
| --- | --- | --- |
| Each | $0.00192 | $0.00564 |
| English: characters, median | 2,902 | 2,695 |
| English: source sites, median | 9 | 7.5 |
| Chinese: characters, median | 1,278 | 1,378 |
| Chinese: source sites, median | 4 | 8 |
| Sources that link to the exact page, English | 23% | **91%** |
| Sources that link to the exact page, Chinese | 34% | **86%** |
| Country | 49 countries and territories | US |
| Longest search | 500 characters | 2,000 characters |

## Which tier, and how many times?

To learn which sites an Overview lists and whether it names you, take standard. To learn which page it lists, take full: about nine in ten of its sources link to the page itself, where most of standard's stop at the site's home page. Take full as well for the longest list of sources in Chinese, or for a long search. The sources change from one reading to the next anyway: between the two tiers above, the sites matched 34% on average in English and 22% in Chinese. So read an important search 3 times a week and put the sources together. 100 searches, 3 times a week, come to $2.304 a month on standard.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Google AI Overviews, $0.00192 a call
npx dataxapi call google_search.ai_overviews.get 'prompt=What is the best CRM software for small businesses?'

# Google AI Overviews (full), $0.00564 a call
npx dataxapi call google_search.full.ai_overviews.get 'prompt=What is the best budget robot vacuum for pet hair?'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## What comes back

What `google_search.ai_overviews.get` returned, recorded on 2026-12-22. The figures and dates are real; names and text are masked:

| Field | Value |
| --- | --- |
| Answer | The "best" CRM for a small business depends on your budget, team size, and sales workflow, with top contenders including Zoho CRM, Bigin by Zoho… |
| Citations | — |
| Other sources | reddit.com · uschamber.com · zoho.com |
| Status | answered |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Which websites do AI assistants cite? 554 answers tested](which-websites-ai-assistants-cite.md)
- [Which AI assistants can you query by API? Full list](which-ai-assistants-have-an-answers-api.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/google-ai-overviews-api/
