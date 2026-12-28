# Yuanbao answers API

DataXAPI puts your question to Tencent's Yuanbao and returns the full answer with the WeChat articles and pages it cites. The app and the website each have an endpoint, $0.02292 an answer, with deep thinking and a full screenshot if you ask; the website can be asked from any of 31 provinces.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Yuanbao web answers | Question · `POST /v1/yuanbao/answers/get` | AI answer and sources | $0.02292/call |
| Yuanbao app answers | Question · `POST /v1/yuanbao/app/answers/get` | AI answer and sources | $0.02292/call |

Also known as: 元宝, 腾讯元宝

## The 2 endpoints for Yuanbao, and what each returns

- [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get.md): Send a question to Tencent Yuanbao on the web and get the answer with the WeChat articles and pages it cites. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots.
- [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get.md): Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer.

## Endpoints

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get.md) | Question · `POST /v1/yuanbao/answers/get` | AI answer and sources | $0.02292/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get.md) | Question · `POST /v1/yuanbao/app/answers/get` | AI answer and sources | $0.02292/call |

## DataXAPI tested: of 7 assistants, only Yuanbao cited WeChat articles

We asked 7 assistants 35 buyer's questions in Chinese. 7 of the Yuanbao website's answers (20%) cited a WeChat Official Account article; none of the other six did, once. Another 26% cited developer communities. If you want Yuanbao to see you, WeChat articles are worth trying first. The same day we also tested ERNIE and Baidu's AI search, where 29% and 15% of the answers listed one.

| Chinese questions, share of answers | Cite WeChat articles | Cite developer communities | Cite code hosts |
| --- | --- | --- | --- |
| Yuanbao | 20% | 26% | 9% |
| Qwen | 0 | 60% | 9% |
| DeepSeek app | 0 | 34% | 80% |
| Doubao | 0 | 9% | 6% |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## Can Yuanbao's open platform give you its answers?

No. Yuanbao's open platform lets a business put its own service into Yuanbao as a Skill, such as booking, ordering or shopping, after applying to join. It does not offer what Yuanbao answers to a question.

| What you need | Yuanbao's open platform | With DataXAPI |
| --- | --- | --- |
| The app's answer and citations | Not offered | `yuanbao.app.answers.get`, $0.02292 an answer |
| The website's, from a province | Not offered | `yuanbao.answers.get`, $0.02292 an answer |
| The WeChat articles it cites | Not offered | `wechat_mp.articles.get`, $0.0200 an article |

Read on 2026-12-22 in the platform's own documents: [Yuanbao open platform](https://open.yuanbao.tencent.com/)

## Good to know before you call

- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Is there an API for Yuanbao's answers?

Yes. `yuanbao.app.answers.get` returns the app's answer and `yuanbao.answers.get` the website's, $0.02292 each, both with the text and the URLs cited. The WeChat articles among them can then be read in full with `wechat_mp.articles.get`.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What Yuanbao data can I get through the API?

2 endpoints: answers, app. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Yuanbao API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/yuanbao/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Yuanbao API priced?

Per call, no subscription. All 2 endpoints cost $0.02292 a call. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to check weekly if AI assistants mention your brand](https://dataxapi.com/guides/check-brand-in-ai-answers-weekly.md)
- [Which websites do AI assistants cite? 554 answers tested](https://dataxapi.com/answers/which-websites-ai-assistants-cite.md)
- [Ask an AI twice: does the answer change?](https://dataxapi.com/answers/how-much-ai-answers-change.md)
- [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](https://dataxapi.com/answers/track-your-brand-in-chinese-ai-assistants.md)
- [Which AI assistants can you query by API? Full list](https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api.md)
- [Screenshots of AI answers by API: proof for your reports](https://dataxapi.com/answers/ai-answer-screenshot-api.md)
- [Does Doubao answer differently by province? 10 tested](https://dataxapi.com/answers/does-doubao-answer-differ-by-province.md)
- [What 1,000 ChatGPT answers with citations cost by API](https://dataxapi.com/compare/chatgpt-answers-and-citations-apis.md)
- [AI visibility tracking cost per 1,000 answers: tools vs API](https://dataxapi.com/compare/ai-visibility-tools-vs-api.md)
- [AI answer data APIs compared: coverage, places, proof](https://dataxapi.com/compare/ai-answer-data-apis.md)

## Open-source tools on GitHub

- [See whether AI recommends your brand](https://github.com/data-x-api/ai-answers-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/yuanbao/)
