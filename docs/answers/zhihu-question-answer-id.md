# How to find Zhihu question and answer ids

A question's ID is the digits after zhihu.com/question/; an answer's, the digits after /answer/; a column article's, the digits after zhuanlan.zhihu.com/p/; a user is the handle after zhihu.com/people/ (url_token). DataXAPI's Zhihu endpoints take the ID or the link pasted as it is, at $0.002 a call. DataXAPI reads Zhihu with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Zhihu question by ID or link: title, details, when it was asked, answer, follower and view counts | [`zhihu.questions.get`](../apis/zhihu/questions/get.md) | $0.002 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |
| Get one Zhihu answer by ID or link: its question, text, author, time posted | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 a call |
| Get a page of comments on a Zhihu answer: text, commenter, likes, reply count, time posted, IP location | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 a call |
| Get one Zhihu column article by ID or link: title, text, author, upvotes, comment count, topics | [`zhihu.articles.get`](../apis/zhihu/articles/get.md) | $0.002 a call |
| Get a Zhihu user's profile by the handle in its address: name, headline, follower count, answer and article counts | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 a call |
| Get Zhihu's hot list: the questions on it, their rank, heat (approximate), answer and follower counts, when each was asked | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where is each ID?

An answer's link carries both the question's ID and the answer's.

| ID | In the link | Used by |
| --- | --- | --- |
| Question ID | `zhihu.com/question/55043447` | `zhihu.questions.get`, `zhihu.questions.answers.list` |
| Answer ID | `…/question/…/answer/2430879961` | `zhihu.answers.get`, `zhihu.answers.comments.list` |
| Article ID | `zhuanlan.zhihu.com/p/…` | `zhihu.articles.get` |
| Handle (url_token) | `zhihu.com/people/zhihuadmin` | `zhihu.users.get`, `zhihu.users.answers.list` |

## IDs from the hot list and search

Each `zhihu.trends.list` item's ID is a question ID, ready for `zhihu.questions.answers.list`; an answer from `zhihu.posts.search` carries `parent_id`, its question's ID.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Zhihu question detail, $0.002 a call
npx dataxapi call zhihu.questions.get 'id=55043447'

# Zhihu question answers, $0.002 a call
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# Zhihu answer detail, $0.002 a call
npx dataxapi call zhihu.answers.get 'id=2430879961'

# Zhihu question answers: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call zhihu.questions.answers.list 'id=55043447' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `zhihu.questions.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 求大佬推荐一款家用意式咖啡机顺便说下价… |
| Comments | 0 |
| Views | 149,214 |
| Posted (UTC) | 2017-01-22 20:48 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Zhihu API: questions, answers and comments](zhihu-data-apis.md)
- [My Zhihu scraper stopped working: what now?](zhihu-scraper-not-working.md)
- [Zhihu MCP server for Claude and Cursor](zhihu-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists](china-trending-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/zhihu-question-answer-id/
