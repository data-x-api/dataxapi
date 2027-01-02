# ERNIE answers API

DataXAPI puts your question to ERNIE, Baidu's assistant, and returns the full answer with the sources it lists. Web answers cost $0.02292 each, with a choice of 31 provinces. App answers cost $0.02652 each. Both offer screenshots for an extra charge.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| ERNIE app answers | Question · `POST /v1/ernie/app/answers/get` | AI answer and sources | $0.02652/call |
| ERNIE web answers with optional screenshots | Question · `POST /v1/ernie/web/answers/get` | AI answer and sources | $0.02292/call |

Also known as: 文心, 文心一言

## The 2 endpoints for ERNIE, and what each returns

- [ERNIE app answers](https://dataxapi.com/apis/ernie/app/answers/get.md): Send a question to Baidu's ERNIE app and get the answer users see and the pages it cites. Options include full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer.
- [ERNIE web answers with optional screenshots](https://dataxapi.com/apis/ernie/web/answers/get.md): Get ERNIE’s web response with sources, follow-ups and any product, video or consultation cards shown. Options include province, full or mention-only screenshots. Official share links are included when available with screenshots.

## Endpoints

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ERNIE app answers](https://dataxapi.com/apis/ernie/app/answers/get.md) | Question · `POST /v1/ernie/app/answers/get` | AI answer and sources | $0.02652/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ERNIE web answers with optional screenshots](https://dataxapi.com/apis/ernie/web/answers/get.md) | Question · `POST /v1/ernie/web/answers/get` | AI answer and sources | $0.02292/call |

## DataXAPI tested: all 35 of ERNIE's answers listed CSDN

We put 35 buyer's questions in Chinese to ERNIE's website. All 35 answers listed sources, 18 sites each at the median, more than Qwen (7), Yuanbao (6) or DeepSeek (5) on the same questions. The former full tier also recorded a median of 5 searches per answer. ERNIE does not mark which sources went into the text, so all are counted.

For content in Chinese, CSDN, Zhihu columns and Baidu's Baijiahao are the three to start with. WeChat articles count too: 29% of the answers listed one.

| Of 35 answers, those that listed | Answers |
| --- | --- |
| CSDN | 35 |
| Zhihu columns | 26 |
| Tencent Cloud's community | 19 |
| Baijiahao | 12 |
| Alibaba Cloud's community | 11 |
| WeChat articles | 10 |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## How this differs from Baidu's Qianfan APIs

Baidu's Qianfan platform sells the ERNIE models, and a search-and-answer API that returns an answer with sources: 100 calls a day free, then charged by use. Its answer depends on the model and instructions you choose, which suits an app of your own. What people see in the ERNIE app and on its website has to be taken there.

| What you need | The official model API | With DataXAPI |
| --- | --- | --- |
| The website's answer | The model's answer under your settings | `ernie.web.answers.get`, $0.02292 an answer |
| What people in one province see | None | `ernie.web.answers.get`, from any of 31 provinces |
| The app's answer | None | `ernie.app.answers.get`, $0.02652 an answer |

Read on 2026-12-22 in the platform's own documents: [Baidu AI Cloud: search-and-answer API](https://cloud.baidu.com/doc/qianfan-api/s/Hmbu8m06u)

## Good to know before you call

- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I see which of my articles ERNIE lists?

Put your customers' questions to `ernie.web.answers.get` and filter the returned `sources` by your domain or article links. 100 questions come to $2.292.

### How long does an answer take?

You quote it (free) and submit it, a job ID comes back at once, and the answer is fetched with it. Web and app answers wait for the assistant to search and write, usually one to a few minutes; official APIs take seconds. If the line drops, fetch again with the same ID; it is not charged twice.

### What ERNIE data can I get through the API?

2 endpoints: app, web. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the ERNIE API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `POST https://api.dataxapi.com/v1/ernie/app/answers/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the ERNIE API priced?

Per call, no subscription. From $0.02292 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Screenshots of AI answers by API: proof for your reports](https://dataxapi.com/answers/ai-answer-screenshot-api.md)

## Open-source tools on GitHub

- [See whether AI recommends your brand](https://github.com/data-x-api/ai-answers-api)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/ernie/)
