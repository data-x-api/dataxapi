# Weibo data API: posts, comments and trending

Weibo Open Platform's read endpoints centre on the authorising user, and its comment endpoint returns that user's comments only; to search public posts and read any post's comments and likes, any account's posts and followers, and the hot search list, use a third-party data API. DataXAPI has 10+ Weibo endpoints from $0.002 a call. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |
| Get the accounts that most recently liked a Weibo post by post ID, about 50 at a time: name, bio, avatar, verification and its kind | [`weibo.posts.likers.list`](../apis/weibo/posts/likers/list.md) | $0.002 a call |
| Get a Weibo user's profile by user ID: name, bio, avatar, verification, follower and following counts, number of posts | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 a call |
| Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 a call |
| Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like) | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Does Weibo have an official API?

Yes. `statuses/user_timeline` returns the authorising user's posts and `comments/show` says it returns that user's comments only; topic search is marked an advanced endpoint needing approval and is no longer in the main list. An unreviewed app can authorise 15 test accounts, and more than the standard limits goes through the commercial API.

## What do DataXAPI's Weibo endpoints return?

A post ID is digits; with only a link or share text, paste it into `url`, desktop or phone link alike. A user ID (uid) is the digits after weibo.com/u/.

| You want | Endpoint | Returns |
| --- | --- | --- |
| Posts by keyword | `weibo.posts.search` | Newest first: text, author and followers, likes, comments, reposts |
| Posts by keyword from a past span, a day last year, say | [`weibo.posts.timerange.search`](../apis/weibo/posts/timerange/search.md) | Give a keyword, a start and an end, for any span since 2018, by whole hours; newest or most popular first, $0.03 for about 10 |
| One post in full | `weibo.posts.get` | The whole text even of a long post, with views |
| Comments, replies, likers | `weibo.posts.comments.list`, `weibo.comments.replies.list`, `weibo.posts.likers.list` | With IP location; about 50 likers a call |
| Who reposted a post, and what they said | [`weibo.posts.reposts.list`](../apis/weibo/posts/reposts/list.md) | Newest first, up to 20 a page; `view=full` adds the IP location and which repost each was made from (`ext.reposted_via_id`, null when it reposts the original directly), enough to draw how a post spread |
| An account, its posts, its followers | `weibo.users.get`, `weibo.users.posts.list`, `weibo.users.followers.list` | Followers 20 a page |
| Hot search list | `weibo.trends.list` | 50 terms with rank and heat |
| Topics by keyword, with reads and discussions | [`weibo.topics.search`](../apis/weibo/topics/search.md) | The topic's name, page and reads, with discussions under `view=full`; from 10,000 on the counts are Weibo's own rounded ones |

## What does monitoring cost?

10 brand terms searched 5 pages deep every day are 1,500 calls a month at $0.002, $3. Comments under 200 of the posts add $0.40. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo realtime search, $0.002 a call
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# Weibo post detail, $0.002 a call
npx dataxapi call weibo.posts.get 'id=5352571897120856'

# Weibo post comments, $0.002 a call
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# Weibo realtime search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out result.json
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

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [Weibo Open Platform: API list](https://open.weibo.com/wiki/%E5%BE%AE%E5%8D%9AAPI)
- [Weibo Open Platform: comments/show](https://open.weibo.com/wiki/2/comments/show)
- [Weibo Open Platform: call limits](https://open.weibo.com/wiki/%E6%8E%A5%E5%8F%A3%E8%AE%BF%E9%97%AE%E9%A2%91%E6%AC%A1%E6%9D%83%E9%99%90)

## Read next

- [Weibo MCP server for Claude and Cursor](weibo-mcp.md)
- [My Weibo scraper got blocked: what now?](weibo-scraper-blocked.md)
- [Weibo video plays by API](weibo-video-play-count.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](chinese-social-media-brand-monitoring.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/weibo-data-apis/
