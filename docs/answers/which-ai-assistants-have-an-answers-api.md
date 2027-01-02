# Which AI assistants can you query by API? Full list

All the ones people use, in China and elsewhere. DataXAPI reaches over 40 AI entries with one key: the phone apps and websites of Doubao, Yuanbao, DeepSeek, Qwen and ERNIE, the Kimi app, and ChatGPT, Gemini, Perplexity, Grok, Copilot, Google AI Overviews and more. You get the answer people see and the URLs it cites, from any of 31 Chinese provinces or over 200 countries and territories, with a full screenshot if you ask. ChatGPT is $0.00216 an answer and the Doubao app $0.02292. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 a call |
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Alibaba's Qwen app and get the answer users see and the pages it cites | [`qwen.app.answers.get`](../apis/qwen/app/answers/get.md) | $0.02292 a call, $0.02292 more with a screenshot |
| Send a question to Gemini on the web and get back the full answer and the pages it cites | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 a call, $0.0006 more with a screenshot |
| Send a question to Perplexity on the web and get back the full answer and every source it lists | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 a call, $0.0006 more with a screenshot |
| See the AI Overview Google shows for a search: its full text and the pages it cites | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 a call |
| Send a question to Doubao on the web, signed in, and get the answer, the pages it cites and its searches | [`doubao.web.answers.get`](../apis/doubao/web/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Get what Doubao's website answers without signing in, with the pages it cites, at about a third of the signed-in price | [`doubao.answers.get`](../apis/doubao/answers/get.md) | $0.0075 a call |
| Send a question to Alibaba's Qwen on the web and get the full answer, the pages it cites and its searches | [`qwen.answers.get`](../apis/qwen/answers/get.md) | $0.0075 a call |
| Have DeepSeek answer a question with web search over its official API: text and sources, usually within ten seconds | [`deepseek.answers.get`](../apis/deepseek/answers/get.md) | $0.00768 a call |

Errors and timeouts are not charged. Twelve of them are listed here. Each ID opens its parameters and fields.

## Phone apps in China

The question is put in the phone app, with a full screenshot if you want one: the same place your customer asks. An app and its website often use different sources. In our test Doubao's two shared 23% of the sites they cite.

| App | Deep thinking | Beside the text and sources | An answer | Full screenshot, extra |
| --- | --- | --- | --- | --- |
| Doubao app | Optional | searches, products, videos, live rooms | $0.02292 | $0.02292 |
| Yuanbao app | Optional | follow-ups, products, videos | $0.02292 | $0.02292 |
| DeepSeek app | Optional | searches | $0.02652 | $0.02292 |
| Kimi app | Optional | searches | $0.02292 | $0.02292 |
| Qwen app | — | products | $0.02292 | $0.02292 |
| ERNIE app | — | follow-ups, products, videos, images | $0.02652 | $0.02292 |
| Xiaohongshu Diandian app | — | the notes it cites | $0.25356 | $0.02292 |

## Websites in China, from the province you choose

Add `region` with a province's short name, such as `广东` (Guangdong), and the question is asked from there. All 31 are available. For local services such as hospitals or driving schools, [Guangdong and Sichuan had not one recommendation in common](does-doubao-answer-differ-by-province.md); for products sold nationwide the province matters little.

| Assistant | Deep thinking | An answer | Full screenshot, extra |
| --- | --- | --- | --- |
| Doubao | Optional | $0.02292 | $0.02292 |
| Yuanbao | Optional | $0.02292 | $0.02292 |
| DeepSeek | Optional | $0.02292 | $0.02292 |
| Qwen | Optional | $0.02292 | $0.02292 |
| ERNIE | — | $0.02292 | $0.02292 |
| Douyin AI search | Optional | $0.03036 | $0.02292 |
| Quark AI search | — | $0.02292 | $0.02292 |
| Bing China AI search | — | $0.02292 | $0.02292 |
| Ant Afu | Optional | $0.02652 | $0.02292 |

## Assistants abroad, from the country you choose

The parameter is `country`, a two-letter code such as `DE`; where US states are available, add `region`, such as `TX`. The country matters: in [our test of 24 questions in four countries](does-chatgpt-recommend-different-brands-by-country.md), ChatGPT's first pick for things like food delivery or car insurance changed every time in the UK and Germany.

| Assistant | Countries and territories | US states | An answer | Full screenshot, extra |
| --- | --- | --- | --- | --- |
| ChatGPT, mobile web | 208 | Yes | $0.0027 | $0.0006 |
| ChatGPT | 151 | — | $0.00216 | — |
| Gemini | 208 | Yes | $0.0027 | $0.0006 |
| Perplexity | 242 | — | $0.00384 | $0.0006 |
| Google AI Overviews | 49 | Yes | $0.00192 | — |
| Google AI Mode | 207 | Yes | $0.00372 | $0.0006 |
| Copilot | 242 | — | $0.00498 | — |
| Grok | 242 | — | $0.00522 | $0.0006 |
| Claude | 49 | — | $0.00936 | — |
| Meta AI, full | 231 | Yes | $0.0045 | $0.0006 |
| Bing Copilot Search | 242 | Yes | $0.00564 | $0.0006 |
| Amazon's shopping assistant | 11 | — | $0.01356 | — |

## Which one should you use?

Start from the question you need to answer:

| You want to know | Use | Cost |
| --- | --- | --- |
| What customers see on their phones | The app endpoints, always the same one | 100 questions on Doubao's app: $2.292 |
| Who is recommended in another province | A website endpoint with `region` | 30 questions from 5 provinces on Doubao: $3.438 |
| Who is recommended abroad | ChatGPT, Gemini or AI Mode with `country` | 30 questions from 4 countries on ChatGPT: $0.2592 |
| The trend over thousands of questions | The signed-out websites: `doubao.answers.get`, `qwen.answers.get` | 1,000 from Doubao: $7.50 |
| How the model answers without the app | The official APIs: `deepseek.answers.get`, `perplexity.api.answers.get` | DeepSeek: $0.00768 an answer |

## How many questions at once, and how long does it take?

A job holds up to 300 questions (60 on the free trial), and one job can mix assistants. You get a quote first, and nothing runs until you submit it. The official APIs answer in seconds, ChatGPT mostly within a minute, the apps and deep thinking in one to a few minutes. You can close your program and collect the results later by job ID.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# ChatGPT answers with citations, $0.00216 a call
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Doubao app answers, $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot
npx dataxapi call doubao.app.answers.get 'prompt=扁平足适合穿什么跑步鞋？'

# DeepSeek app answers, $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot
npx dataxapi call deepseek.app.answers.get 'prompt=敏感肌用什么防晒霜比较好？'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## What comes back

What `doubao.app.answers.get` returned, recorded on 2026-12-22. The figures and dates are real; names and text are masked:

| Field | Value |
| --- | --- |
| Answer | 扁平足跑步，首选稳定支撑型跑鞋，内侧带硬质支撑、后跟包裹牢固，能防止足弓塌陷、纠正足外翻，避免膝盖和足底受伤。 一、选购要点 1. 中底内侧有凸起支撑，顶住足弓不塌陷… |
| Citations | — |
| Other sources | iesdouyin.com · modpodpodiatry.com.au · nike.com |
| Status | answered |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Ask an AI twice: does the answer change?](how-much-ai-answers-change.md)
- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Which websites do AI assistants cite? 554 answers tested](which-websites-ai-assistants-cite.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](track-your-brand-in-chinese-ai-assistants.md)
- [Screenshots of AI answers by API: proof for your reports](ai-answer-screenshot-api.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2027-01-02. The same page on the site: https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api/
