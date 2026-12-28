# How do I collect Weibo data? The open platform, the business data API, scrapers and data APIs

5 ways: the ordinary endpoints of Weibo's open platform centre on the authorising user, and its comment endpoint returns only that user's comments; keyword search is in the business data API, for companies and partly paid; the hot list and single posts can be read by hand on the site; to search public posts and take comments and accounts in quantity or on a schedule, write a scraper or use a data API. With DataXAPI a page of post search is $0.002, with no Weibo account or cookie of yours. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-11-20, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |
| Get a page of replies to a Weibo comment by comment ID: text, replier, likes, what it answers, time posted, IP location | [`weibo.comments.replies.list`](../apis/weibo/comments/replies/list.md) | $0.002 a call |
| Get the accounts that most recently liked a Weibo post by post ID, about 50 at a time: name, bio, avatar, verification and its kind | [`weibo.posts.likers.list`](../apis/weibo/posts/likers/list.md) | $0.002 a call |
| Get a Weibo user's profile by user ID: name, bio, avatar, verification, follower and following counts, number of posts | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 a call |
| Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 a call |
| Get a page of the accounts following a Weibo user, 20 a page: name, bio, avatar, verification and its kind, follower and following counts | [`weibo.users.followers.list`](../apis/weibo/users/followers/list.md) | $0.002 a call |
| Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like) | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

Side by side on what each gets, the account it needs, cost, upkeep and risk. Prices are DataXAPI's current ones; a failed call is not charged.

| Way | What you get | Account and sign-in | Cost | Upkeep | Risk |
| --- | --- | --- | --- | --- | --- |
| The open platform (ordinary endpoints) | The authorising user's posts; `comments/show` returns only authorised users' comments | An app and the users' consent; an unreviewed app can authorise 15 test accounts | As the platform's documents say | Follows the platform's changes | Calls past the limits can get the app and IP taken for a bot |
| The business data API | Keyword search, past data, all of a post's comments | Companies | Partly paid | Follows the platform's changes | A company's application first |
| By hand on the site | The hot list, single posts and comments | A browser | Free, but it is hand work | None | Too slow once there is much |
| Your own scraper | Whatever the mobile site's endpoints (`m.weibo.cn`) return | Cookies, and proxies for much | A developer's time, accounts and proxies | Repairs when the risk controls change | Often `432 Client Error`, usually a limit for a while |
| A data API (DataXAPI) | Keyword search, whole posts and views, comments and replies, likers, accounts and their posts, followers, the hot list, in one shape | A key; no platform account of yours | Per call, $0.002 | None on your side | No account of yours, so none is at risk |

## Which way?

For an app that Weibo users sign in to: the open platform. A company with very large needs that will go through an application: ask about the business data API. A few dozen posts now and then: by hand on the site. Keyword searches on a schedule, comments for monitoring, or data fed to a spreadsheet, BI or an AI: a data API, callable the same day on one key, with no accounts or cookies to keep.

## What can you learn from Weibo data?

Start with Weibo’s own Data Center for your account. To compare posts about the same phone in Excel, here are three posts from one brand account via `weibo.users.posts.list`. Times are in Beijing time and links are masked.

The launch post led with 63 reposts. Of the 20 comments on the first page, 8 came between 8 and 11 pm on launch night, 5 mentioned price and 3 mentioned screen privacy. Totals alone can’t tell you when sharing peaked or who drove it.

Pass the post `id` to `weibo.posts.reposts.list` and `weibo.posts.comments.list`. Build a pivot table of reposts by hour, then check which accounts shared the post in the busiest hour. Remove names from comments and ask AI to count each theme and list comment IDs so you can check its work.

| Post | Published (2026) | Likes | Comments | Reposts | Original |
| --- | --- | --- | --- | --- | --- |
| Launch | Sep 23 20:01 | 452 | 235 | 63 | weibo.com/…/Rjt… |
| Battery | Oct 11 14:00 | 111 | 5 | 3 | weibo.com/…/Rma… |
| Haptics | Oct 12 14:05 | 118 | 22 | 1 | weibo.com/…/Rmj… |

## What does an API get, at what price?

10 brand terms searched 5 pages deep every day are 1,500 calls a month, $3.00; a page of comments under 200 of the posts adds $0.40. The hot list read every hour for a month is $1.44.

| You want | Endpoint | Price |
| --- | --- | --- |
| Posts by keyword, newest first | `weibo.posts.search` | $0.002 for about 10 |
| Posts by keyword within a start and end time, any span since 2018 | [`weibo.posts.timerange.search`](../apis/weibo/posts/timerange/search.md) | $0.03 for about 10 |
| A post in full, with views | `weibo.posts.get` | $0.002 a post |
| Comments, replies, likers | `weibo.posts.comments.list`, `weibo.comments.replies.list`, `weibo.posts.likers.list` | $0.002 for about 20 comments |
| Who reposted a post, and what they said | [`weibo.posts.reposts.list`](../apis/weibo/posts/reposts/list.md) | $0.002 for up to 20 |
| Topics by keyword, with reads and discussions (discussions with `view=full`) | [`weibo.topics.search`](../apis/weibo/topics/search.md) | $0.002 for about 20 |
| An account, its posts, its followers | `weibo.users.get`, `weibo.users.posts.list`, `weibo.users.followers.list` | $0.002 for about 20 posts |
| The hot list: 50 terms with rank and heat | `weibo.trends.list` | $0.002 a call |

## By the job: a month's bill, and how to spend less

Counted over 30 days at the current prices; a failed call is not charged. Put your own numbers in.

| The job | The calls | A month | To spend less |
| --- | --- | --- | --- |
| Brand mentions | 10 terms, 2 pages each every day (`weibo.posts.search`, newest first): 600 calls | $1.20 | Newest first, so stop at the first post you already have; most terms need a page or two. Fetch comments only under posts with many |
| New posts of 20 accounts | The first page of each account every day (`weibo.users.posts.list`, newest first): 600 calls | $1.20 | Skip the pinned post, and stop at the first one you already have |
| The hot list | `weibo.trends.list` every hour: 720 calls | $1.44 | If every few hours is enough, our [Weibo hot search page](https://dataxapi.com/tools/hot-search/weibo/?ref=gh-answers) is refreshed every 4 hours and free to read |

## What does a real call look like?

The request of `weibo.posts.search` is under “Run it”, and a response recorded for real under “What comes back”. Each post's ID is in `id`, the author and followers in `author`, and likes, comments and reposts in `metrics`; for the next page pass `page.next_cursor` back as `cursor`. The code reads the key from the environment variable `DATAXAPI_API_KEY`; with your own key it runs as it is.

## Does Weibo have an official API?

Two kinds. The ordinary endpoints centre on the authorising user: `comments/show` says it returns only authorised users' comments, and an unreviewed app can authorise 15 test accounts; where the open endpoints are not enough, the commercial open platform sells paid ones. The business data API is described as for companies offering analysis, opinion monitoring and the like, and is partly paid.

## Can I get a post's views and a long post in full?

Yes, with `weibo.posts.get`: one post by ID or link, the whole text even of a long post, with `metrics.views` the views, or the plays on a video post of the author's own. A desktop or phone link goes into `url` as it is.

## Is the data current?

Calls by ID, keyword or account are fetched at call time, and every response carries `meta.fetched_at`, the time the data was read.

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own Weibo account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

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

What this page says of other services is from their own pages and documents, read on 2026-11-20.

- [Weibo open platform: comments/show](https://open.weibo.com/wiki/2/comments/show)
- [Weibo open platform: call limits](https://open.weibo.com/wiki/%E6%8E%A5%E5%8F%A3%E8%AE%BF%E9%97%AE%E9%A2%91%E6%AC%A1%E6%9D%83%E9%99%90)
- [Weibo open platform: business data API](https://open.weibo.com/wiki/%E5%95%86%E4%B8%9A%E6%95%B0%E6%8D%AEAPI)
- weibo-crawler issue 565: what 432 is

## Read next

- [Weibo data API: posts, comments and trending](../answers/weibo-data-apis.md)
- [Weibo MCP server for Claude and Cursor](../answers/weibo-mcp.md)
- [My Weibo scraper got blocked: what now?](../answers/weibo-scraper-blocked.md)
- [Weibo video plays by API](../answers/weibo-video-play-count.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](../answers/chinese-social-media-brand-monitoring.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/how-to-collect-weibo-data/
