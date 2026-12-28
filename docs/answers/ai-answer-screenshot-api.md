# Screenshots of AI answers by API: proof for your reports

Yes. When you ask Doubao, Yuanbao, DeepSeek, Qwen, Kimi, ERNIE, ChatGPT, Gemini or Perplexity through DataXAPI, add screenshot=true and you get a full screenshot along with the answer and the URLs it cites. It adds $0.02292 on the Chinese assistants and $0.0006 on the others, charged only when it is delivered. You can also have it taken only when your brand is named. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Alibaba's Qwen app and get the answer users see and the pages it cites | [`qwen.app.answers.get`](../apis/qwen/app/answers/get.md) | $0.02292 a call, $0.02292 more with a screenshot |
| See the response in the Kimi mobile app, including the sources it cites and the searches it ran | [`kimi.app.answers.get`](../apis/kimi/app/answers/get.md) | $0.02292 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Send a question to Baidu's ERNIE app and get the answer users see and the pages it cites | [`ernie.app.answers.get`](../apis/ernie/app/answers/get.md) | $0.02652 a call, $0.02292 more with a screenshot |
| Send a question to Diandian, Xiaohongshu's AI assistant, in its app and get the answer and the notes it cites | [`xiaohongshu.app.diandian.get`](../apis/xiaohongshu/app/diandian/get.md) | $0.25356 a call, $0.02292 more with a screenshot |
| Ask Douyin's AI Search a question and get the full answer, with a link to each Douyin video it lists as a source | [`douyin.ai_search.get`](../apis/douyin/ai_search/get.md) | $0.03036 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Get the answer ChatGPT's mobile web page gives to a question, with the pages it cites and its searches | [`chatgpt.full.answers.get`](../apis/chatgpt/full/answers/get.md) | $0.0027 a call, $0.0006 more with a screenshot |
| Send a question to Gemini on the web and get back the full answer and the pages it cites | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 a call, $0.0006 more with a screenshot |
| Send a question to Perplexity on the web and get back the full answer and every source it lists | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 a call, $0.0006 more with a screenshot |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## When do you need a screenshot?

An AI answers differently each time, so a client who asks later will likely see something else. In a report, the screen as it was says more than the words “Doubao recommended you”: the question, the answer, the order, the product cards and the citation marks are all on it. For daily counting the text is enough; you do not need every answer in pictures.

## How do I take one only when my brand is named?

The apps and websites of the Chinese assistants take three parameters together: `screenshot=true`, `screenshot_if_mentioned=true` and `brands=["your brand"]`, with up to 20 names, so add your Chinese name, English name and short forms. The screen is taken only when the answer names one of them; otherwise there is no screenshot and no charge for it.

Say you put 100 questions to the Doubao app each week. With a screenshot of each, that is $4.584; if 20 name you and only those are taken, $2.7504.

## Which assistants have screenshots?

For a phone app it is the screen seen when the question is asked in the app; for a website, the page.

| Assistants | Taken in | Extra, each | Only when named |
| --- | --- | --- | --- |
| Doubao, Yuanbao, DeepSeek, Qwen, Kimi, ERNIE | Phone app or website | $0.02292 | Yes |
| Xiaohongshu Diandian, Douyin AI search, Quark | Diandian in its app, the others on the web | $0.02292 | Yes |
| ChatGPT (mobile web), Gemini, Perplexity, Grok, Google AI Mode | Website | $0.0006 | — |

## How long is a screenshot kept?

`screenshot` in the answer is the image's address, kept for 7 days, so save it when it arrives. In a report, put three things together: the screenshot, the full text, and when and where it was asked. Some Chinese assistants also return an official share link with the screenshot, which opens the same conversation.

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

## Read next

- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Ask an AI twice: does the answer change?](how-much-ai-answers-change.md)
- [Which AI assistants can you query by API? Full list](which-ai-assistants-have-an-answers-api.md)
- [Which websites do AI assistants cite? 554 answers tested](which-websites-ai-assistants-cite.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](track-your-brand-in-chinese-ai-assistants.md)
- Guide: [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](../guides/is-my-brand-recommended-by-chatgpt.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/ai-answer-screenshot-api/
