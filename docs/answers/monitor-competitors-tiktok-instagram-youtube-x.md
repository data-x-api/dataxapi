# How to monitor competitors on TikTok, Instagram, YouTube and X every day

About $1.80 a month for five accounts on each of the four: put their handles in a text file and run the open-source tool social-media-monitor once a day. It tells you who posted something new and which post is growing fast, from what to what, and sends the report to Slack or Discord. The data is read through DataXAPI, so you need no account or developer app on any of the platforms. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 a call |
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Get a page of what an Instagram user posted, by handle, 12 a page, or its reels only: caption, like, comment and play counts, time posted | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 a call |
| Get a page of a YouTube channel's videos or Shorts by channel ID or handle, newest or most viewed first: title, description, time published | [`youtube.channels.videos.list`](../apis/youtube/channels/videos/list.md) | $0.002 a call |
| Get a page of the posts on an X user's profile by handle, newest first | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 a call |
| Find X posts by search terms, most popular or newest first | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What can you watch on each platform?

Accounts and single posts on all four. Keywords only on TikTok and X: their search can list the newest first, so the tool can tell what appeared since yesterday. Instagram and YouTube search do not work that way, so there you list the accounts that matter.

| Platform | New posts from accounts | New posts for a keyword | Growth of a single post | One check of one account |
| --- | --- | --- | --- | --- |
| TikTok | Yes | Yes | Views, likes, comments, saves | $0.002, 10 videos a page |
| Instagram | Yes, posts and Reels | No | Likes and comments | $0.004: usually two pages of 12 posts |
| YouTube | Yes, videos and Shorts | No | Views, likes, comments | $0.004: one page of videos, one of Shorts |
| X (Twitter) | Yes, reposts included | Yes, with X's search syntax | Views, likes, replies, reposts, bookmarks | $0.002, about 20 posts a page |

## How do you set it up?

**1. Get the tool.** It is one Python file, 3.9 or later, with nothing else to install. Copy the example list and put your competitors in it.

**2. Add a key.** Create one in the [console](https://dataxapi.com/signin/?ref=gh-answers) and write it in `.env`. Your $0.10 in trial credit is applied at the price of each endpoint, no card required.

**3. Look at the price, then run.** `plan` says the most a run can cost and spends nothing. The first `run` notes what is there as the starting point; from the second on you get what changed.

Set up and run: 

```bash
git clone https://github.com/data-x-api/social-media-monitor && cd social-media-monitor
cp examples/tiktok.txt watchlist.txt && cp .env.example .env
# edit watchlist.txt, write your key in .env, then:
python3 monitor.py plan    # the most this run can cost, free
python3 monitor.py run
```

With uv there is no code to download: `uvx social-media-monitor plan` and `uvx social-media-monitor run` read the `watchlist.txt` and `.env` of the folder you are in.

## What goes in the list?

A heading for the platform and what to watch, then one per line: a handle or profile link, a keyword, or the link of a post. `[priority]` at the end of a line puts that account's new posts first.

watchlist.txt: 

```text
[settings]
max per run = 0.5
max per month = 10
priority words = sale, launch, new

[TikTok accounts]
@starbucks [priority]

[TikTok keywords]
matcha latte

[Instagram accounts]
@starbucks

[YouTube accounts]
@starbucks

[X accounts]
@Starbucks

[TikTok posts]
https://www.tiktok.com/@starbucks/video/7722545448229031181
```

## What does the report look like?

A real run on the evening of December 24, 2026, 54 minutes after the one before it; run once a day, it says “in 24 hours”. The list had accounts and posts of Starbucks, Dunkin’ and CNN and two keywords. It cost $0.0273.

Part of the report: 

```text
Competitor watch Dec 24 20:36

Nothing big. 8 new. Checked: every account read in full, every keyword read back to the last check, every post found.

This run cost $0.0273. This month: $0.1458 of $1.

TikTok · post “five iconic dance and cheer teams. one road to Na…”

Posts you follow
- five iconic dance and cheer teams. one road to Nationals. we're fueling their j… | likes 57,644 → 58,098, comments 478 → 480, saves 2,260 → 2,281, views 4,473,542 → 4,476,030 in 54 minutes

Instagram · post “five iconic dance and cheer teams. one road to Na…”

Posts you follow
- five iconic dance and cheer teams. one road to Nationals. we’re fueling their j… | likes 107,855 → 108,113, comments 775 → 781 in 54 minutes

YouTube · post “The Road to Nationals | Episode One”

Posts you follow
- The Road to Nationals | Episode One | views 133,127 → 135,381 in 54 minutes

X · account “CNN”

New
- Dec 24 20:02 A wave of homeowners are about to see their mortgage payments jump. Here’s why:… | 10 likes, 0 comments, 0 saves, 3 reposts, 16,861 views
```

Shortened: links, the seven keyword finds and the closing list of what was checked are left out. The TikTok, Instagram and YouTube numbers were checked against the posts’ own pages two minutes later.

## How do you get it in Slack or Discord every morning?

**Slack.** Create an app, turn on incoming webhooks, choose a channel, and put the address in `.env` as `SLACK_WEBHOOK`. **Discord.** In the channel's settings open Integrations, Webhooks, copy the address and put it in as `DISCORD_WEBHOOK`. If a report cannot be posted, it is kept and posted by the next run, at no cost.

**Every day.** On a Mac or Linux, paste the line below in the tool's folder. The Windows command is in the [README](https://github.com/data-x-api/social-media-monitor#english). An AI assistant that can run tasks on a schedule works too: ask it to run `python3 monitor.py run` at 8 every morning and show you the report.

Every day at 8:07 (Mac, Linux): 

```bash
(crontab -l 2>/dev/null; echo "7 8 * * * cd '$PWD' && '$(command -v python3)' monitor.py run >> data/run.log 2>&1") | crontab -
```

## What does it cost a month?

You pay for each page read, and failed calls are not charged. An account that posts more than a page a day takes a second page. The run stops at the limits you set in `max per run` and `max per month`.

| Checked once a day, 30 days | A month |
| --- | --- |
| 5 TikTok accounts | $0.30 |
| 5 Instagram accounts, 2 pages each | $0.60 |
| 5 YouTube channels, videos and Shorts | $0.60 |
| 5 X accounts | $0.30 |
| 2 TikTok keywords, 2 pages each | $0.24 |
| 10 TikTok videos you want the numbers of | $0.60 |
| **All of the above** | **$2.64** |

## How does it compare with other ways?

Prices and terms as each one's own page had them on December 24, 2026:

| Way | What it watches | Price | What you need |
| --- | --- | --- | --- |
| **social-media-monitor with DataXAPI** | Accounts and posts on TikTok, Instagram, YouTube and X, keywords on TikTok and X, and seven Chinese platforms | Tool: open source. Data: from $0.0003 a call, no subscription | One key |
| Rival IQ | Companies you name, with benchmarks | From $239 a month for 10 companies | A subscription |
| Socialinsider | Profiles you name, with benchmarks | From $99 a month | A subscription |
| Brand24 | Mentions of keywords | From $249 a month for 3 keywords and 2,000 mentions | A subscription |
| X API | X only | $0.005 for each post read | An X developer account and prepaid credits |
| TikTok Research API | TikTok only | Not stated on its page | To be an academic or not-for-profit research body, for non-commercial research |

## Writing it yourself: how do you tell what is new?

**Two conditions, both of them.** The post's ID has not been seen, and `published_at` is later than the last finished check. By ID alone, an old post that surfaces in the search counts as new.

**Do not stop at the first old post.** TikTok puts pinned videos first and marks them `is_pinned`. An Instagram grid can be rearranged by its owner: read on until a whole page is older than your last check. YouTube keeps Shorts in a list of their own, so ask twice, with `type=video` and `type=short`.

**On TikTok, search a keyword twice**, with `published_within=day` and then `week`: on December 24 the search for “matcha latte” gave videos in the first that were missing from the second.

**Take growth from the single post, not from the account's list.** On Instagram and X the list can be an hour or two behind: on December 24 one post stood at 67 likes in the list and 1,232 when looked up on its own. If a list comes back with every number unchanged, treat it as the same copy, not as no news.

| To do | Endpoint | Parameters | A call |
| --- | --- | --- | --- |
| TikTok account's latest videos | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | `username` | $0.002 |
| TikTok keyword, newest first | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | `query`, `sort=latest`, `published_within` | $0.002 |
| Instagram account's posts | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | `username` | $0.002 |
| YouTube channel's videos or Shorts | [`youtube.channels.videos.list`](../apis/youtube/channels/videos/list.md) | `username` or `id`, `type` | $0.002 |
| X account's posts | [`x.users.posts.list`](../apis/x/users/posts/list.md) | `username` | $0.002 |
| X keyword, newest first | [`x.posts.search`](../apis/x/posts/search.md) | `query`, `sort=latest` | $0.002 |

## Who is this for?

Marketing teams and agencies that follow a few to a few dozen competitors and want one short report a day; brands that sell in China too and want Xiaohongshu, Douyin and WeChat in the same report; anyone who would rather give the job to Claude Code, Codex or Cursor than keep a dashboard open.

For X alone, see [watching X accounts](watch-x-accounts-official-api-too-expensive.md). To have an AI go through your competitors once a week and write a summary, see [weekly competitor watch with an AI](track-competitors-with-ai-pay-per-lookup.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok user videos, $0.002 a call
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# Instagram user posts, $0.002 a call
npx dataxapi call instagram.users.posts.list 'username=nasa'

# TikTok user videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.users.videos.list 'username=nasa' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `tiktok.users.videos.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| Something big just landed on Tik… | N… | 103,312 | 3,021 | 3,253 | 1,592,522 | 2026-07-21 20:09 |
| NASA’s mission reached across th… | N… | 5,555 | 183 | 89 | 74,442 | 2026-10-10 17:21 |
| We just released hundreds of new… | N… | 21,710 | 1,382 | 924 | 225,067 | 2026-10-10 15:26 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-24.

- [The open-source tool social-media-monitor](https://github.com/data-x-api/social-media-monitor)
- Rival IQ: pricing
- Socialinsider: pricing
- Brand24: pricing
- [X API: pricing](https://docs.x.com/x-api/getting-started/pricing)
- [TikTok: Research Tools, who can apply](https://developers.tiktok.com/products/research-api/)

## Read next

- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- [Can ChatGPT read TikTok?](can-chatgpt-read-tiktok.md)
- [How do I export TikTok comments to CSV?](export-tiktok-comments-csv.md)
- [TikTok data API alternatives in 2026: price per 1,000 videos and comments compared](tiktok-data-api-alternatives-price-per-1000-videos.md)
- [Watching X (Twitter) accounts, and the official API costs too much: what now?](watch-x-accounts-official-api-too-expensive.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/monitor-competitors-tiktok-instagram-youtube-x/
