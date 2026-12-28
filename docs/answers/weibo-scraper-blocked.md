# My Weibo scraper got blocked: what now?

2 routes need no scraper: Weibo's own business data API, for companies and partly paid, or a per-call data API such as weibo.posts.search, about 10 posts a page at $0.002. On the second, weibo.posts.comments.list gives about 20 comments a page at the same price, with one key and no account or cookie of yours. DataXAPI reads Weibo with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |
| Get a page of replies to a Weibo comment by comment ID: text, replier, likes, what it answers, time posted, IP location | [`weibo.comments.replies.list`](../apis/weibo/comments/replies/list.md) | $0.002 a call |
| Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 a call |
| Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like) | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What Weibo itself offers

Its ordinary API list is built around a signed-in user: `statuses/user_timeline` reads the authorised user's own posts, and `comments/show` a post's comments. We saw no keyword search in that list.

Its business data API is described as for companies offering analysis, opinion monitoring and the like. Its REST list has `search/statuses/limited` for posts containing a keyword, `search/statuses/historical/create` for searching past data, and `comments/show/all` for all of a post's comments. It says part of it is paid; the pages we read on 2026-11-04 gave no price, and two of them were last updated in May 2025.

## Which endpoint does what your scraper did

Each call is $0.002. With `view=full`, search and comments add `ext.ip_location`, and search adds `ext.text_truncated`, which says whether a post was cut short.

| Job | Endpoint | What comes back |
| --- | --- | --- |
| Keyword search, newest first | `weibo.posts.search` | About 10 posts a page: text, author and followers, likes, comments, reposts, pictures, topics |
| A long post in full, with reads | `weibo.posts.get` | One post by ID or link; `metrics.views` is the reads, the plays on a video post of the author's own, and null on a post that shows neither |
| Comments | `weibo.posts.comments.list` | About 20 a page: text, commenter, likes, replies, time |
| Replies under a comment | `weibo.comments.replies.list` | About 20 a page, by the comment's `id` |
| An account's posts | `weibo.users.posts.list` | About 20 a page, newest first, by its user ID |
| The hot search list | `weibo.trends.list` | 50 terms with rank and heat |

## What a job comes to

On the command line: `dataxapi call weibo.posts.comments.list url=POST_LINK --pages 5 --max-spend 0.01 --out comments.json`. Or tell your AI: “Search Weibo for these words every hour and keep the new posts in a table.”

| Job | Calls | Comes to |
| --- | --- | --- |
| 10 keywords once an hour, for a month | 7,200 × $0.002 | $14.40 |
| 5 pages of comments under 50 posts: about 5,000 comments | 250 × $0.002 | $0.50 |
| The hot search list once an hour, for a month | 720 × $0.002 | $1.44 |

## Good to know

Search takes only `query`: newest first, with no date or sort. To keep a record, run it on a schedule and store each post by its `id`. Long posts are cut short in search and in an account's list, and neither has read counts: use `weibo.posts.get` for the ones that matter. A cursor is good for an hour, and a failed call is not charged. It reads public data only and cannot post. How to keep a scraper from being blocked is not something this page covers.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo realtime search, $0.002 a call
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# Weibo post comments, $0.002 a call
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# Weibo post detail, $0.002 a call
npx dataxapi call weibo.posts.get 'id=5352571897120856'

# Weibo realtime search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/weibo/posts/search" \
  --data-urlencode "query=新能源汽车" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `weibo.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Weibo open platform: API list](https://open.weibo.com/wiki/API)
- [Weibo open platform: business data API](https://open.weibo.com/wiki/%E5%95%86%E4%B8%9A%E6%95%B0%E6%8D%AEAPI)
- [Weibo open platform: business REST API list](https://open.weibo.com/wiki/Business_API%E6%96%87%E6%A1%A3)

## Read next

- [Weibo MCP server for Claude and Cursor](weibo-mcp.md)
- [Weibo data API: posts, comments and trending](weibo-data-apis.md)
- [Weibo video plays by API](weibo-video-play-count.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](chinese-social-media-brand-monitoring.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/weibo-scraper-blocked/
