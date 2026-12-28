# How do I collect Kuaishou data? The creator platform, the open platform, scrapers and data APIs

5 ways: your own account's numbers are in Kuaishou's creator platform; Kuaishou's open platform asks for a qualification first and reads the authorising user's own videos; other people's videos can be watched by hand in Kuaishou; for other people's videos, comments and accounts in quantity or on a schedule, write a scraper or use a data API. With DataXAPI a video's details and plays are $0.002 and a page of video search $0.02, with no Kuaishou account of yours. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-11-20, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Kuaishou video by ID or link: caption, author, play and engagement counts, time posted | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 a call |
| Search Kuaishou posts by terms, a page at a time, sorted newest or most liked first and filtered by time posted and video length: caption | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 a call |
| Search Kuaishou accounts by terms, a page at a time, with only verified accounts or only those live now, by gender, or ordered by followers | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 a call |
| Get a page of top-level comments on a Kuaishou video: text, commenter, likes, time posted, IP location | [`kuaishou.videos.comments.list`](../apis/kuaishou/videos/comments/list.md) | $0.002 a call |
| Get a page of the replies under a Kuaishou comment, by the comment's ID and its video's ID: text, replier, likes, time posted, IP location | [`kuaishou.comments.replies.list`](../apis/kuaishou/comments/replies/list.md) | $0.002 a call |
| Get a Kuaishou user's profile by user ID: name, handle, bio, follower, following and post counts, total likes, verification | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 a call |
| Get a page of the videos a Kuaishou account has posted, newest or most popular first: caption, play and engagement counts, time posted | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 a call; $0.002 with sort=popular |
| Get Kuaishou's hot list: 50 trending terms and whatever the platform pins above them, with rank and heat | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

Side by side on what each gets, the account it needs, cost, upkeep and risk. Prices are DataXAPI's current ones; a failed call is not charged.

| Way | What you get | Account and sign-in | Cost | Upkeep | Risk |
| --- | --- | --- | --- | --- | --- |
| The creator platform | Your own videos' plays, interactions and followers | Your own account | Free | None | Your own account only |
| The open platform | The authorising user's own videos and their details, up to 200 a page; its documents list no comment or search endpoint | A qualification (company, legal representative, admin), approval, then an app and the user's consent | As the platform's documents say | Follows the platform's changes | Nothing of anyone else's |
| By hand in Kuaishou | What the app shows: videos, likes, comments | The app or the site | Free, but it is hand work | None | Too slow once there is much |
| Your own scraper | Whatever the web pages return | A device identity (parameters such as `did` and `kww`) and a login | A developer's time, accounts and proxies | Repairs when the parameters change | Verification once requests come fast |
| A data API (DataXAPI) | Video search, a video's details and plays, comments and replies, accounts and their videos, the hot list, in one shape | A key; no platform account of yours | Per call, from $0.002 | None on your side | No account of yours, so none is at risk |

## Which way?

To review your own account: the creator platform. For an app that Kuaishou users sign in to: the open platform. A few dozen videos now and then: by hand in Kuaishou. Other people's videos, comments and accounts in bulk or on a schedule, or fed to a spreadsheet, BI or an AI: a data API, with no accounts or device parameters to look after.

## What does an API get, at what price?

A page of video search and a page of comments under 20 of the videos come to $0.06. Details and plays of 50 videos, $0.10.

| You want | Endpoint | Price |
| --- | --- | --- |
| Videos by keyword | `kuaishou.videos.search` | $0.02 a page |
| Accounts by keyword | `kuaishou.users.search` | $0.02 a page |
| A video's plays and engagement | `kuaishou.videos.get` | $0.002 a video |
| A video's comments and replies | `kuaishou.videos.comments.list`, `kuaishou.comments.replies.list` | $0.002 a page |
| An account and all its videos, newest or most popular first | `kuaishou.users.get`, `kuaishou.users.videos.list` | $0.02 a page of videos |
| The hot list | `kuaishou.trends.list` | $0.002 a call |

## By the job: a month's bill, and how to spend less

Counted over 30 days at the current prices; a failed call is not charged. Put your own numbers in.

| The job | The calls | A month | To spend less |
| --- | --- | --- | --- |
| New videos of 20 accounts you follow | The first page of each one's videos every day (`kuaishou.users.videos.list`, newest first): 600 calls | $12.00 | Stop at the first video you already have; once a week instead comes to about $1.60 |
| A keyword's new videos and their comments | A page of search, newest first, every day, and a page of comments under the 5 with the most engagement: 30 searches and 150 comment pages | $0.90 | Search results already carry plays and engagement, so skip the details; fetch comments only where there is a lot |
| Accounts to work with | 5 pages of account search (sortable by followers, verified only if you like), then a page of videos for 20 of them | $0.50 once | Filter by followers and verification first, and read videos only for those you keep |

## What does a real call look like?

The request of `kuaishou.videos.get` is under “Run it”, and a response recorded for real under “What comes back”. Plays are in `metrics.views`, with likes, comments, shares and saves beside them in `metrics`, and the author in `author`. The code reads the key from the environment variable `DATAXAPI_API_KEY`; with your own key it runs as it is.

## Does Kuaishou have an official API?

Yes. Kuaishou's open platform wants company, legal representative and admin details for a qualification, and an app can be made only once it is approved; its video endpoints read the authorising user's own videos, up to 200 a page, and its documents list no comment or search endpoint. To read other people's public videos and comments, use a data API.

## Where are a video's and a user's IDs?

A video ID is the part of its link that starts with 3x; a user ID is digits (not the Kuaishou handle). With only a link or share text, paste it into `url` as it is.

## Is the data current?

Calls by ID, keyword or account are fetched at call time, and every response carries `meta.fetched_at`, the time the data was read.

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own Kuaishou account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kuaishou video detail, $0.002 a call
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# Kuaishou video search, $0.02 a call
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# Kuaishou user search, $0.02 a call
npx dataxapi call kuaishou.users.search 'query=人民日报'

# Kuaishou video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/kuaishou/videos/get" \
  --data-urlencode "id=3x5pf8ia4zc76tc" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `kuaishou.videos.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Author | 人… |
| Likes | 214,274 |
| Comments | 2,420 |
| Shares | 1,615 |
| Views | 4,677,862 |
| Posted (UTC) | 2026-10-07 02:29 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-20.

- [Kuaishou creator platform](https://cp.kuaishou.com/)
- [Kuaishou open platform: getting started](https://open.kuaishou.com/platformDocs/newGuide/entry)
- [Kuaishou open platform: the user's videos](https://open.kuaishou.com/platformDocs/openAbility/contentManagement/searchForVideos)

## Read next

- [Kuaishou data API: videos, users and comments](../answers/kuaishou-data-apis.md)
- [Kuaishou MCP server for Claude and Cursor](../answers/kuaishou-mcp.md)
- [How to find Kuaishou video and user ids](../answers/kuaishou-video-user-id.md)
- [How to find Kuaishou creators: by followers, verified or live now, by gender](../answers/kuaishou-find-creators.md)
- [Is a Kuaishou post a video or a photo set? Telling them apart by API](../answers/kuaishou-photo-set-vs-video.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/how-to-collect-kuaishou-data/
