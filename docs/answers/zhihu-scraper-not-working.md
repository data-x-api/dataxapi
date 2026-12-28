# My Zhihu scraper stopped working: what now?

2 routes need no scraper: Zhihu's own data platform, with search, a hot list and question answers under its own quotas, or a per-call data API. On the second, zhihu.posts.search gives about 18 answers and articles a page and zhihu.questions.answers.list the first 20 answers to a question with their text, each at $0.002, with one key and no account or cookie of yours. DataXAPI reads Zhihu with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |
| Get a page of comments on a Zhihu answer: text, commenter, likes, reply count, time posted, IP location | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 a call |
| Get one Zhihu question by ID or link: title, details, when it was asked, answer, follower and view counts | [`zhihu.questions.get`](../apis/zhihu/questions/get.md) | $0.002 a call |
| Get one Zhihu answer by ID or link: its question, text, author, time posted | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 a call |
| Get one Zhihu column article by ID or link: title, text, author, upvotes, comment count, topics | [`zhihu.articles.get`](../apis/zhihu/articles/get.md) | $0.002 a call |
| Get a page of the answers a Zhihu user has written, newest first | [`zhihu.users.answers.list`](../apis/zhihu/users/answers/list.md) | $0.002 a call |
| Get Zhihu's hot list: the questions on it, their rank, heat (approximate), answer and follower counts, when each was asked | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Zhihu's own platform, and a data API

What Zhihu's column says is from its documents as read on 2026-11-04, and its free quota is called a limited-time offer.

| Job | Zhihu data platform | DataXAPI |
| --- | --- | --- |
| Search | `zhihu_search`: up to 10 results, and it says `HasMore` is always false for now | `zhihu.posts.search`: about 18 a page, with further pages; `type` picks answers or articles, `sort` orders by relevance, newest or upvotes |
| A question's answers | `question_answers`: 1 to 50 a request, with paging; each is a summary, not the whole answer | `zhihu.questions.answers.list`: the first 20 in Zhihu's order, one page only, with text, author, upvotes, comment and save counts |
| Comments under an answer | Its documents list comments on your own creations | `zhihu.answers.comments.list`: about 10 a page, by the answer's `id` |
| Quota and price | A free quota a day by group of services, a limited-time offer shown in its account page. Past it, search and question answers are 20 yuan per 1,000. Question answers share a default of 100 a day | $0.002 a call, from your balance; a failed call is not charged |

## The rest of what a scraper usually did

`zhihu.questions.get` reads a question: title, details, views; `view=full` adds `ext.answers` and `ext.followers`. `zhihu.answers.get` reads one answer's text and `zhihu.articles.get` one article with its counts. `zhihu.users.answers.list` gives an author's answers, newest first, by the handle in their profile's address. `zhihu.trends.list` gives the hot list, about 30 questions.

You send your key and the question. No signature headers to produce, and no cookie or account of yours.

## What a study comes to

The three lines together come to $0.82. On the command line: `dataxapi call zhihu.posts.search query=咖啡机推荐 type=answer --pages 3 --max-spend 0.006 --out answers.json`.

| Job | Calls | Comes to |
| --- | --- | --- |
| 20 keywords, 3 pages each: about 1,080 answers and articles | 60 × $0.002 | $0.12 |
| The answers to 50 questions: about 1,000 | 50 × $0.002 | $0.10 |
| 3 pages of comments under 100 answers: about 3,000 | 300 × $0.002 | $0.60 |

## Good to know

Upvotes come in `metrics.likes`. It reads public data only.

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

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/zhihu/posts/search" \
  --data-urlencode "query=咖啡机推荐" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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
- [Zhihu data platform: question answers API](https://developer.zhihu.com/docs?key=question_answers)

## Read next

- [Zhihu API: questions, answers and comments](zhihu-data-apis.md)
- [How to find Zhihu question and answer ids](zhihu-question-answer-id.md)
- [Zhihu MCP server for Claude and Cursor](zhihu-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists](china-trending-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/zhihu-scraper-not-working/
