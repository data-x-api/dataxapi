# What is x-zse-96 on Zhihu?

x-zse-96 is a signature header on the requests Zhihu's web pages send. We found no public explanation from Zhihu; open-source projects add it to each signed request. With a data API you do not produce it: a page of a question's answers is $0.002, and you send only your key and the question. DataXAPI reads Zhihu with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |
| Get one Zhihu answer by ID or link: its question, text, author, time posted | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 a call |
| Get a Zhihu user's profile by the handle in its address: name, headline, follower count, answer and article counts | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why you run into it

It comes up when your own program reads Zhihu and gets refused. MediaCrawler sends `x-zse-96` with `x-zst-81` on its Zhihu requests, and it needs your cookies to do so. One open-source command-line tool reports `403` with `code 10003` on some commands when a related header, `x-zse-93`, was missing. How it is worked out is not something we cover.

## If you would rather not deal with it

Each job is one call at $0.002: `zhihu.posts.search` to search answers and articles, `zhihu.questions.answers.list` for a question's answers, `zhihu.answers.get` for one answer, `zhihu.users.get` for an author. No signature, cookie or account of yours. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Zhihu content search, $0.002 a call
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# Zhihu question answers, $0.002 a call
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# Zhihu answer detail, $0.002 a call
npx dataxapi call zhihu.answers.get 'id=2430879961'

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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- MediaCrawler: Zhihu request headers
- zhihu-cli issue 15: 403 and code 10003

## Read next

- [Zhihu API: questions, answers and comments](zhihu-data-apis.md)
- [How to find Zhihu question and answer ids](zhihu-question-answer-id.md)
- [Zhihu MCP server for Claude and Cursor](zhihu-mcp.md)
- [My Zhihu scraper stopped working: what now?](zhihu-scraper-not-working.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/zhihu-x-zse-96/
