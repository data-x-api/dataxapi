# Zhihu MCP server for Claude and Cursor

DataXAPI's MCP server has 10+ Zhihu endpoints: search of answers and articles, questions and their answers, comments and replies, columns, pins, users and the hot list. In Claude, Cursor or ChatGPT you ask in a sentence at $0.002 a call, with no Zhihu account of yours. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |
| Get a page of comments on a Zhihu answer: text, commenter, likes, reply count, time posted, IP location | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 a call |
| Get Zhihu's hot list: the questions on it, their rank, heat (approximate), answer and follower counts, when each was asked | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What can I ask about Zhihu?

A link to a question, answer or article, or a keyword.

| You say | What it calls |
| --- | --- |
| The most upvoted Zhihu answers on 咖啡机推荐, and which models they name | `zhihu.posts.search` |
| The views in this question's first 20 answers | `zhihu.questions.answers.list` |
| What the comments under this answer argue about | `zhihu.answers.comments.list` |
| The top 10 of Zhihu's hot list | `zhihu.trends.list` |

## Good to know

A question's answers are the first 20, one page. It reads public data only, and a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Zhihu content search, $0.002 a call
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# Zhihu question answers, $0.002 a call
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# Zhihu answer comments, $0.002 a call
npx dataxapi call zhihu.answers.comments.list 'id=2509154330'

# Zhihu content search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `zhihu.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 2026家用全自动咖啡机横测：咖博士H3、飞利浦新5系Ultra… | 搬… | 224 | 3 | 2026-03-03 08:11 |
| 2026年（10月）咖啡机选购指南：附上闭眼入手的TOP10推荐… | 胡… | 420 | 1 | 2025-01-11 03:24 |
| 2026年（10月）公认最建议买的10咖啡机推荐（3000元、4… | 胡… | 107 | 2 | 2026-01-13 06:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Zhihu API: questions, answers and comments](zhihu-data-apis.md)
- [My Zhihu scraper stopped working: what now?](zhihu-scraper-not-working.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [How to find Zhihu question and answer ids](zhihu-question-answer-id.md)
- [China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists](china-trending-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/zhihu-mcp/
