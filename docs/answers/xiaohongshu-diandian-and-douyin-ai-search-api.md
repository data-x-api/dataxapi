# API for Xiaohongshu's Diandian and Douyin AI Search answers

Yes. DataXAPI has an endpoint for Diandian, Xiaohongshu's AI assistant, at $0.12684 an answer, with the full text and links to the notes it lists, and one for Douyin's AI Search at $0.03036, with the full text. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Send a question to Diandian, Xiaohongshu's AI assistant, on the web and get the answer and the notes it cites | [`xiaohongshu.diandian.get`](../apis/xiaohongshu/diandian/get.md) | $0.12684 a call |
| Send a question to Diandian, Xiaohongshu's AI assistant, in its app and get the answer and the notes it cites | [`xiaohongshu.app.diandian.get`](../apis/xiaohongshu/app/diandian/get.md) | $0.25356 a call, $0.02292 more with a screenshot |
| Ask Douyin's AI Search a question and get the full answer, with a link to each Douyin video it lists as a source | [`douyin.ai_search.get`](../apis/douyin/ai_search/get.md) | $0.03036 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What are Diandian's sources?

On the two questions we asked, notes on Xiaohongshu and nothing else. On December 22: which sunscreen suits sensitive skin (1,221 characters, 19 notes listed) and how a petite woman should dress for a winter commute (972 characters, 20 notes). To appear in its answers, look to notes, not to your website.

## What can you look up from those notes?

Pass each note's link to the note endpoint and see who wrote it, its likes and saves, when it was posted and how the text reads. After a few questions you can see which accounts and which kinds of title Diandian keeps listing.

| Step | Endpoint | Cost for one question |
| --- | --- | --- |
| Ask Diandian | [`xiaohongshu.diandian.get`](../apis/xiaohongshu/diandian/get.md) | $0.12684 |
| Read the 20 notes it lists | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.40 |
| Ask Douyin AI Search the same | [`douyin.ai_search.get`](../apis/douyin/ai_search/get.md) | $0.03036 |

## What is Douyin AI Search good for?

To see who is recommended in the first thing a searcher reads. We asked it about sunscreen, commuting outfits, three days in Chengdu, robot vacuums and camping gear, and each got a full answer of several hundred to a thousand characters. It can be asked from any of 31 provinces, so a local business can compare places.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu Diandian answers, $0.12684 a call
npx dataxapi call xiaohongshu.diandian.get 'prompt=敏感肌用什么防晒霜比较好？'

# Xiaohongshu Diandian app answers, $0.25356 a call, $0.02292 more with a screenshot
npx dataxapi call xiaohongshu.app.diandian.get 'prompt=敏感肌用什么防晒霜比较好？'

# Douyin AI Search answers, $0.03036 a call, $0.02292 more with deep thinking, $0.02292 more with a screenshot
npx dataxapi call douyin.ai_search.get 'prompt=敏感肌用什么防晒霜比较好？'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## What comes back

What `xiaohongshu.diandian.get` returned, recorded on 2026-12-22. The figures and dates are real; names and text are masked:

| Field | Value |
| --- | --- |
| Answer | 敏感肌选防晒霜，关键是成分温和、肤感舒适。可以从防晒类型、成分和自身肤质几个方面来挑选。 先看懂怎么选 - 防晒类型：纯物理或物化结合 纯物理防晒主要靠氧化锌、二氧化钛… |
| Citations | — |
| Other sources | xiaohongshu.com |
| Status | answered |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I check Xiaohongshu note search rankings in bulk?](xiaohongshu-search-rank-tracking.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [How do I sync Xiaohongshu note data to a Feishu Base?](xiaohongshu-feishu-base.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- Every platform in one table: [AI answer APIs: answers and citations of ChatGPT, Gemini, Perplexity, DeepSeek, Doubao and others](../data-types/ai-answers.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/xiaohongshu-diandian-and-douyin-ai-search-api/
