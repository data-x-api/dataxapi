# How to monitor competitors on TikTok, Instagram, YouTube and X every day

Put their handles in a text file and run one command a day. [social-media-monitor](https://github.com/data-x-api/social-media-monitor), an open-source tool, tells you who posted something new, which post is growing fast and from what to what, and posts the report to Slack or Discord. Five accounts on each of the four platforms cost about $1.80 a month, with no login, cookie or developer account on any of them.

```sh
python3 monitor.py plan    # the most this run can cost, free
python3 monitor.py run
```

The data comes from [DataXAPI](https://dataxapi.com/?ref=gh-guide-en-monitor), paid by the call; errors are not charged. A new account has $0.10 of free credit with no card.

Checked on December 24, 2026.

## What you get

A real run on the evening of December 24, 2026, 54 minutes after the one before it; run once a day, it says “in 24 hours”. The list had accounts and posts of Starbucks, Dunkin’ and CNN and two keywords. It cost $0.0273.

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

## Set it up

**1. Download it and make your list.** Python 3.9 or later, nothing to install. On Windows write `copy` for `cp` and `py` for `python3`.

```sh
git clone --depth 1 https://github.com/data-x-api/social-media-monitor
cd social-media-monitor
cp examples/tiktok.txt watchlist.txt
cp .env.example .env
```

With [uv](https://docs.astral.sh/uv/) you can skip the download: put your list in a `watchlist.txt` and write `uvx social-media-monitor` in place of `python3 monitor.py`.

Open `watchlist.txt` and put in your own. All platforms go in one list, one thing to a line:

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

An account is a handle or a profile link, a post is its link. `[priority]` puts that account's new posts at the top of the report.

**2. Add your key.** Create one in the [console](https://dataxapi.com/console/keys/?ref=gh-guide-en-monitor) and write it in `.env` after `DATAXAPI_API_KEY=`.

**3. See the price, then run.** `plan` spends nothing. The first `run` only notes what is there as the starting point; from the second run on you get what changed. If a run is cut off, run the same command again within half an hour and it picks up where it stopped.

## Post it to Slack or Discord

Put the address of a webhook in `.env`:

| Where | Line in `.env` | How to get the address |
|---|---|---|
| Slack | `SLACK_WEBHOOK` | [Create an app](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks), turn on incoming webhooks, choose the channel |
| Discord | `DISCORD_WEBHOOK` | Channel settings, Integrations, Webhooks, New webhook, Copy webhook URL |

If a report cannot be posted, the next run posts it first. To post it at once: `python3 monitor.py push`, which costs nothing.

## Run it every day

On a Mac or Linux, paste this in the tool's folder. It runs at 8:07 each day, and a day you miss is made up on the next run:

```sh
(crontab -l 2>/dev/null; echo "7 8 * * * cd '$PWD' && '$(command -v python3)' monitor.py run >> data/run.log 2>&1") | crontab -
```

The Windows command is in the [README](https://github.com/data-x-api/social-media-monitor#run-it-every-day). You can also hand the whole job to Claude Code, Codex or Cursor: give it the link of the repository, say whom to watch, and ask it to run `python3 monitor.py run` every morning and show you the report.

## What can be watched where

| | Accounts | Keywords | Single posts |
|---|---|---|---|
| TikTok | Yes | Yes | Views, likes, comments, saves |
| Instagram | Yes, posts and Reels | No | Likes and comments |
| YouTube | Yes, videos and Shorts | No | Views, likes, comments |
| X | Yes, reposts included | Yes, with X's search syntax | Views, likes, replies, reposts, bookmarks |

Search on Instagram and YouTube does not list posts by time, so it cannot tell what is new since yesterday. There, list the accounts that matter. The same list also takes Xiaohongshu, Douyin, WeChat, WeChat Channels, Bilibili, Kuaishou and Weibo.

## What it costs

Checked once a day for 30 days:

| Watch | A month |
|---|---:|
| 5 TikTok accounts | $0.30 |
| 5 Instagram accounts, 2 pages each | $0.60 |
| 5 YouTube channels, videos and Shorts | $0.60 |
| 5 X accounts | $0.30 |
| 2 TikTok keywords, 2 pages each | $0.24 |
| 10 TikTok videos | $0.60 |

An account that posts more than a page a day takes a second page, and each page is a call. The run stops at `max per run` and `max per month`.

| Endpoint | What it does | A call |
|---|---|---:|
| [`tiktok.users.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/tiktok/users/videos/list.md) | A TikTok account's latest videos | $0.002 |
| [`tiktok.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/tiktok/videos/search.md) | TikTok videos for a keyword, newest first | $0.002 |
| [`tiktok.videos.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/tiktok/videos/get.md) | One TikTok video | $0.002 |
| [`instagram.users.posts.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/instagram/users/posts/list.md) | An Instagram account's posts and Reels | $0.002 |
| [`instagram.posts.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/instagram/posts/get.md) | One Instagram post | $0.002 |
| [`youtube.channels.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/youtube/channels/videos/list.md) | A channel's videos, or its Shorts | $0.002 |
| [`youtube.videos.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/youtube/videos/get.md) | One YouTube video or Short | $0.001 |
| [`x.users.posts.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/x/users/posts/list.md) | An X account's posts | $0.002 |
| [`x.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/x/posts/search.md) | X posts for a keyword, newest first | $0.002 |
| [`x.posts.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/x/posts/get.md) | One X post | $0.0003 |

Current prices are in [prices.json](https://dataxapi.com/prices.json?ref=gh-guide-en-monitor), and every run reads them before it starts.

## Questions

**What counts as new?** A post not seen before and published after the last finished check of that account or keyword. Every run reads from the newest post back to the last check.

**What does "not finished" mean?** There was more than the page limit allowed. The report says how far back it read and about how many pages it would take; raise `max keyword pages`, or watch the brand and product name together.

**How current is it?** Every run asks the platform again. An account's list on X or Instagram can still be an hour or two behind; when it is the same copy as last time the report says so, and later posts come in the next report. Posts you follow are looked up one by one.

**What counts as growing fast?** Likes, comments, saves or shares up by at least 100 and by at least 50% since the last run; views up by at least 10,000 and 50%. Both numbers can be changed in the list.

**Can I open it in Excel?** Yes. Each run also saves a `.csv` in `data/reports/`.

For other jobs, see [Guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) or [the same job, compared with subscriptions and official APIs](https://dataxapi.com/answers/monitor-competitors-tiktok-instagram-youtube-x/?ref=gh-guide-en-monitor).

The DataXAPI team
