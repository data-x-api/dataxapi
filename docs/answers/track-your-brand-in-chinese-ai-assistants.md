# Track your brand in Doubao, DeepSeek, Yuanbao and Qwen

Ask Doubao, Yuanbao, Qwen and DeepSeek in their phone apps with DataXAPI, and score each apart: the four hardly share a source, and each app differs from its own website. Prices start at $0.02292 an answer, with the full text and the URLs cited; 30 questions to each once come to $2.8584. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Alibaba's Qwen app and get the answer users see and the pages it cites | [`qwen.app.answers.get`](../apis/qwen/app/answers/get.md) | $0.02292 a call, $0.02292 more with a screenshot |
| Send a question to Doubao on the web, signed in, and get the answer, the pages it cites and its searches | [`doubao.web.answers.get`](../apis/doubao/web/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent Yuanbao on the web and get the answer with the WeChat articles and pages it cites | [`yuanbao.answers.get`](../apis/yuanbao/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Alibaba's Qwen on the web and get the full answer, the pages it cites and its searches | [`qwen.answers.get`](../apis/qwen/answers/get.md) | $0.0075 a call |
| Have DeepSeek answer a question with web search over its official API: text and sources, usually within ten seconds | [`deepseek.answers.get`](../apis/deepseek/answers/get.md) | $0.00768 a call |
| Give a URL and get the page back as Markdown with its title and description, ready for an AI to read | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each of them trust?

We put 35 buyer's questions in Chinese to the websites of Doubao, Yuanbao and Qwen and to the DeepSeek app, and the four looked in quite different places.

|  | Made by | Sources in this test | Entries and price an answer |
| --- | --- | --- | --- |
| Doubao | ByteDance | Few: 2 sites at the median, after 5 searches at the median | App $0.02292, web $0.02292 |
| Yuanbao | Tencent | WeChat articles (20% of answers), developer communities (26%) | App $0.02292, web $0.02292 |
| DeepSeek | DeepSeek | GitHub, PyPI and other code hosts (80% of answers) | App $0.02652, official API $0.00768 |
| Qwen | Alibaba | CSDN, Alibaba Cloud's community, Zhihu (60% of answers) | App $0.02292, web $0.0075 |

## Can their official APIs stand in?

No. Volcano Engine, Alibaba Cloud's Model Studio and DeepSeek's platform sell models, whose answers follow your prompt and search settings; Yuanbao's platform is for businesses to plug in a service. We compared DeepSeek on 35 questions: the app and the official API had 51% of their cited sites in common.

## Ask in Chinese or in English?

In Chinese, in the customer's words. Match your Chinese name, your English name and the usual misspellings, or you will miss mentions. The websites of Doubao, Yuanbao, DeepSeek and Qwen can be asked from any of 31 provinces, which matters for local business, and a full screenshot can be added as proof for a client.

## What do you do with the citations?

Read the pages they cite and see how others wrote them: `wechat_mp.articles.get` for a WeChat article, `web.pages.get` for any web page ($0.001 a page), all with the same key.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Doubao app answers, $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot
npx dataxapi call doubao.app.answers.get 'prompt=扁平足适合穿什么跑步鞋？'

# Yuanbao app answers, $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot
npx dataxapi call yuanbao.app.answers.get 'prompt=500元以内的降噪耳机哪款值得买？'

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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [Alibaba Cloud Model Studio: web search](https://help.aliyun.com/zh/model-studio/web-search)
- [DeepSeek: API documentation](https://api-docs.deepseek.com/)
- [Yuanbao open platform](https://open.yuanbao.tencent.com/)

## Read next

- [Ask an AI twice: does the answer change?](how-much-ai-answers-change.md)
- [Which AI assistants can you query by API? Full list](which-ai-assistants-have-an-answers-api.md)
- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Which websites do AI assistants cite? 554 answers tested](which-websites-ai-assistants-cite.md)
- [Screenshots of AI answers by API: proof for your reports](ai-answer-screenshot-api.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/track-your-brand-in-chinese-ai-assistants/
