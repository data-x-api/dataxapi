# How to get a TikTok video transcript

2 endpoints do it: TikTok user videos → TikTok video transcript. The worked example below is 11 calls and costs $0.022 in all; a failed call is not charged.

You get what is said in a TikTok video as text: the whole transcript and timed segments, for one video by its link or for every video of an account.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 a call |
| Get what is said in a TikTok video by ID or link: the whole text and timed segments | [`tiktok.videos.transcript.get`](../apis/tiktok/videos/transcript/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to list the 10 latest videos of the TikTok account @nasa and get each one's transcript with its timings. The first video in the list can be an older pinned one (check `is_pinned`), and a video without captions is answered `not_found` and not charged: skip it rather than retry.

## What the recorded calls returned

- The account's video list: 10 videos, with a next page. The first was pinned (`is_pinned`) and from 2026-07-21; the other 9 ran from 2026-10-10 back to 2026-09-28, newest first.
- Views of the 10 ran from 74,442 to 1,592,522.
- One transcript: 37 timed segments, the last ending at 88.12 seconds, with the whole text in `text`.

## Step by step

### Step 1: TikTok user videos

For a whole account, list its videos by handle, 10 a page, newest first (`sort=popular` for the most popular). The next step takes each item's `id`. For one video you already have, go straight to the next step. ([TikTok user videos](../apis/tiktok/users/videos/list.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.users.videos.list(username="nasa")
print(result["data"]["items"])
```

### Step 2: TikTok video transcript

Get the transcript by the video's `id`, or by its link as `url`. `text` is the whole transcript; `segments` gives it line by line, with `start` and `end` in seconds. ([TikTok video transcript](../apis/tiktok/videos/transcript/get.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.transcript.get(id="7665840565958872333")
print(result["data"]["item"])
```

## What the example costs

one page of an account's videos, then the transcript of each of those 10 videos

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [TikTok user videos](../apis/tiktok/users/videos/list.md) | 1 | $0.002 | $0.002 |
| [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) | 10 | $0.002 | $0.02 |
| Total | 11 |  | $0.022 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Only a video TikTok has captions for has a transcript, and many have none. Such a video is answered `not_found`, and so is one that does not exist. The bill above is the most this can cost.
- The answer does not say which language the transcript is in: `lang` is not returned.
- The account's video list gives 10 a page; a cursor works for an hour.
- For many videos at once there is our open-source [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts): give it a list of links or an account's page, and it writes one Markdown transcript per video and a table that says which have none and why. On December 24, 2026 the five latest videos of @nasa cost $0.012 in all: three had captions.
- The transcript is the words only. A summary or a translation is for your own AI to write from `text`.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok user videos, $0.002 a call
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# TikTok video transcript, $0.002 a call
npx dataxapi call tiktok.videos.transcript.get 'id=7665840565958872333'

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

For example:

> Use DataXAPI to get the transcripts of the 10 latest videos of the TikTok account @nasa, and sum up each in one sentence.

## Read next

- [Can ChatGPT read TikTok?](../answers/can-chatgpt-read-tiktok.md)
- [How to look up TikTok creators' followers and video stats in bulk: followers, likes and recent views](../answers/tiktok-creators-followers-video-stats-bulk.md)
- [How do I export TikTok comments to CSV?](../answers/export-tiktok-comments-csv.md)
- [TikTok data API alternatives in 2026: price per 1,000 videos and comments compared](../answers/tiktok-data-api-alternatives-price-per-1000-videos.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../answers/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/tiktok-video-transcript/
