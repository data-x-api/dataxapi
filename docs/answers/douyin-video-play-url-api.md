# Douyin video download URL: getting a video's play address by API

Call Douyin's video detail, douyin.videos.get, with the video's ID or link: ext.video_url in the answer is the address the video plays from, at $0.002 a call. Every video of a video search or an account's video list carries it too. The address expires, so use it soon. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Give a Douyin video or image post by ID, link or share text and get the address of every file it has | [`douyin.videos.media.get`](../apis/douyin/videos/media/get.md) | $0.002 a call |
| Get one piece of Douyin music by its ID: name, author, length, the address of its audio file (mostly an MP3), cover | [`douyin.music.get`](../apis/douyin/music/get.md) | $0.002 a call |
| Give a Douyin video's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time | [`douyin.videos.transcript.get`](../apis/douyin/videos/transcript/get.md) | $0.002 a call, plus $0.0038 a minute |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which endpoints carry the address?

Every video the three endpoints return carries `ext.video_url`, with its length in `ext.duration` (seconds) and its cover in `ext.cover_url`. They are in the full view: ask with `view: "full"`. An image post has no video, so it has none of them.

| You have | Endpoint | Price |
| --- | --- | --- |
| A video's ID, link or share text | `douyin.videos.get` | $0.002 |
| A keyword | `douyin.videos.search` | $0.02 a page |
| An account | `douyin.users.videos.list` | $0.002 a page |

## How long does the address work?

It is a signed address of the platform's, and it expires: an address recorded in October no longer opened in November when we tried it. Download or play it soon after; once it has expired, call the endpoint again for a new one. DataXAPI returns the address only and keeps no video.

Use the videos within the platform's rules and their authors' rights.

## How do I use it from an AI?

Once connected, say “give me the play address of this Douyin video (a link)”, or “list the play addresses and lengths of this account's last 20 videos”.

## How do I get every file without watermark, the music, and what is said?

The files are `douyin.videos.media.get`'s: give it the video's ID, link or whole share text, at $0.002 a call, and it returns the video without watermark in each quality (each with its width, height, codec and bit rate), the cover and the background music, and for an image post each picture as a JPEG with its live photo video, one entry each in `files`. Many players cannot play a file whose `codec` is bytevc2: for a common format pick h264 or h265.

The address gives 403 or has expired: Douyin's addresses are fetched as they are, with no header; where another platform's files carry `headers` (Bilibili's want a Referer), send those headers with the request. `expires_at` is when the address's signature says it expires: once it has, or the address stops opening, call again for new ones. Each video file also has `stable_url`, the platform's play address, which lasts longer than `url`.

The background music's name, author, length, audio file (mostly an MP3), whether it is commercial music and how many have posted with it come from `douyin.music.get`, by the music's ID, at $0.002 a call.

What is said in it is `douyin.videos.transcript.get`'s: give it the link or share text, and it returns the whole text, each sentence with its start and end, and ready SRT subtitles; speakers can be told apart. $0.002 a call, plus $0.0038 a minute of video, a part minute counting as one; nothing when nobody speaks or the call fails.

A video of up to 5 minutes gets its text in the same call. One of 5 minutes to 2 hours is answered with a `job`, its `status` `processing`: call the same endpoint with `job` after `retry_after_seconds` seconds for the text, within 24 hours of submitting, at the same price, charged only when the text is delivered.

A creator's videos in bulk: page through them with `douyin.users.videos.list` ($0.002 a page), then give each one's ID or link to `douyin.videos.transcript.get` in turn. Or with no code: install the ready-made Skill [A creator's videos to text](../skills/creator-transcripts.md) and tell your AI which creator; it lists the latest videos, turns each of up to 5 minutes to text and puts them in one table.

The request to `douyin.videos.media.get` as code is under “Run it”, and a response recorded for real under “What comes back”. The code reads the key from the environment variable `DATAXAPI_API_KEY`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/douyin/videos/media/get" \
  --data-urlencode "id=7694940173372575014" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `douyin.videos.media.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "91269756-7751-463e-983d-46d8da516a46",
  "data": {
    "item": {
      "post_id": "7833109286609086520",
      "type": "video",
      "title": "关于周末露营，我踩过的五个坑",
      "author": {
        "id": "MS4wLjABAAAAym-ezULCocGd6O4LOtyemCC70xSavR-Fz9TkEy9fr5y",
        "name": "一颗柠檬糖"
      },
      "duration": 17.62,
      "files": [
        {
          "kind": "video",
          "index": null,
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "bytevc2",
          "bitrate": 660528,
          "size": 1454980,
          "format": "mp4",
          "duration": 17.62,
          "title": null,
          "watermark": false,
          "url": "https://www.douyin.com/video/7532013836158439430",
          "backup_urls": [
            "https://www.douyin.com/video/7103843412149753325"
          ],
          "expires_at": "2026-10-12T23:42:12.000Z",
          "stable_url": "https://www.douyin.com/video/7379017266167968009",
          "live": null
        },
        {
          "kind": "video",
          "index": null,
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "bytevc2",
          "bitrate": 560639,
          "size": 1234949,
          "format": "mp4",
          "duration": 17.62,
          "title": null,
          "watermark": false,
          "url": "https://www.douyin.com/video/7218692493584648804",
          "backup_urls": [
            "https://www.douyin.com/video/7806649436349130471"
          ],
          "expires_at": "2026-10-12T23:42:12.000Z",
          "stable_url": "https://www.douyin.com/video/7069581524645027774",
          "live": null
        },
        // … 6 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.videos.media.get",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:41:55.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "files.lang": "platform",
      "files.headers": "platform",
      "decrypt": "platform"
    },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](how-to-collect-douyin-data.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- [How do I export Douyin data?](export-douyin-data.md)
- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-video-play-url-api/
