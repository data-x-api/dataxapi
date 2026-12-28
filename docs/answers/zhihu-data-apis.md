# Zhihu API: questions, answers and comments

Two routes: Zhihu's own data platform has search, a hot list and question answers under its own quotas and prices; a third-party data API reads questions, whole answers, comments, columns, pins and users. DataXAPI has 10+ Zhihu endpoints from $0.002 a call, on one key with no account or cookie of yours. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Get one Zhihu question by ID or link: title, details, when it was asked, answer, follower and view counts | [`zhihu.questions.get`](../apis/zhihu/questions/get.md) | $0.002 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |
| Get one Zhihu answer by ID or link: its question, text, author, time posted | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 a call |
| Get a page of comments on a Zhihu answer: text, commenter, likes, reply count, time posted, IP location | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 a call |
| Get a Zhihu user's profile by the handle in its address: name, headline, follower count, answer and article counts | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 a call |
| Get Zhihu's hot list: the questions on it, their rank, heat (approximate), answer and follower counts, when each was asked | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Does Zhihu have an official API?

Yes: Zhihu's data platform. By its documents, search gives up to 10 results with `HasMore` always false for now, and question answers give 1 to 50 a request, as summaries. There is a free quota a day, by account and group of services, which it calls a limited-time offer and shows in its account page; past it, search and answers are 20 yuan per 1,000 (its price page, read on 2026-12-25).

## What do DataXAPI's Zhihu endpoints return?

Questions, answers and articles take an ID or the link pasted as it is; a user is named by the handle in their profile's address (url_token).

| You want | Endpoint | Returns |
| --- | --- | --- |
| Answers and articles by keyword | `zhihu.posts.search` | About 18 a page with further pages, by relevance, newest or upvotes |
| A question and its answers | `zhihu.questions.get`, `zhihu.questions.answers.list` | The first 20 answers with text, upvotes, comments and saves |
| One answer, its comments and replies | `zhihu.answers.get`, `zhihu.answers.comments.list`, `zhihu.comments.replies.list` | The whole answer; comments about 10 a page |
| Columns, articles, pins | `zhihu.columns.articles.list`, `zhihu.articles.get`, `zhihu.pins.get` | Title, text, upvotes and comments |
| A user and what they wrote | `zhihu.users.get`, `zhihu.users.answers.list`, `zhihu.users.articles.list` | Newest first |
| Hot list | `zhihu.trends.list` | Listed questions, rank, heat and answer count |
| Topics by keyword, with views and followers | [`zhihu.topics.search`](../apis/zhihu/topics/search.md) | The 20 or so topics that match best: name, introduction, views and questions, with followers under `view=full` |
| The search box's suggestions | [`zhihu.keywords.related`](../apis/zhihu/keywords/related.md) | About 10 for a keyword, in Zhihu's order, with no index |

## What does a study cost?

20 keywords 3 pages deep (about 1,080 results) $0.12, the answers to 50 questions (about 1,000) $0.10, 3 pages of comments under 100 answers (about 3,000) $0.60: $0.82 in all. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Zhihu content search, $0.002 a call
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# Zhihu question detail, $0.002 a call
npx dataxapi call zhihu.questions.get 'id=55043447'

# Zhihu question answers, $0.002 a call
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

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

- [Zhihu data platform: home page](https://developer.zhihu.com/)
- [Zhihu data platform: prices](https://developer.zhihu.com/docs?key=billing_price)
- [Zhihu data platform: search API](https://developer.zhihu.com/docs?key=zhihu_search)

## Read next

- [How to find Zhihu question and answer ids](zhihu-question-answer-id.md)
- [My Zhihu scraper stopped working: what now?](zhihu-scraper-not-working.md)
- [Zhihu MCP server for Claude and Cursor](zhihu-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists](china-trending-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/zhihu-data-apis/
