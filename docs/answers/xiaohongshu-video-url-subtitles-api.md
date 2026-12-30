# Xiaohongshu video API: the video file and its subtitles

Call Xiaohongshu's video note endpoint, xiaohongshu.videos.get, with the note's ID or link, at $0.02 a call: it returns the video file's address (an H.264 MP4), its length, its cover, and the Chinese subtitles the platform made for it (an SRT file with timings). DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Xiaohongshu video note by ID or link: title, text, author, engagement counts, plus the video file's address, its length, its cover | [`xiaohongshu.videos.get`](../apis/xiaohongshu/videos/get.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Give a RedNote (Xiaohongshu) video note by ID, link or share text and get the address of every file of its video, without watermark | [`xiaohongshu.videos.media.get`](../apis/xiaohongshu/videos/media/get.md) | $0.02 a call |
| Give a RedNote (Xiaohongshu) image note by ID, link or share text and get each picture's address without watermark | [`xiaohongshu.notes.media.get`](../apis/xiaohongshu/notes/media/get.md) | $0.02 a call |
| Give a Xiaohongshu video note's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time | [`xiaohongshu.videos.transcript.get`](../apis/xiaohongshu/videos/transcript/get.md) | $0.02 a call, plus $0.0038 a minute |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What comes back?

The note's title, text, author, likes, saves and comments, plus these (in the full view: ask with `view: "full"`):

| Field | What it is |
| --- | --- |
| `ext.video_url` | The video file, the H.264 MP4 the platform plays |
| `ext.subtitle_url` | The platform's Chinese subtitles, an SRT file with timings; empty where it made none |
| `ext.duration` | Length, in seconds |
| `ext.cover_url` | The cover |

## Does it work on an image note?

No: this endpoint takes video notes only. An image note's ID is answered as not found; an image note is the note detail's, `xiaohongshu.notes.get`, which reads a video note's text and counts too, without the video and subtitles. A note taken down or hidden is answered as no longer visible.

## How do I use it from an AI?

Once connected, say “get the subtitles of this Xiaohongshu video, make them a transcript and sum it up (a link)”. Use the videos and their words within the platform's rules and their authors' rights.

## How do I get every file without watermark, or the words of a video the platform made no subtitles for?

The files are `xiaohongshu.videos.media.get`'s: give it the video note's ID, link or share text, at $0.02 a call, and it returns every quality of the video without watermark in each codec (H.264, H.265 and the like), with width, height, bit rate and size and backup addresses, plus the cover and the subtitle files the platform made (SRT, by language). An image note's original pictures and live photos, without watermark, are `xiaohongshu.notes.media.get`'s, at $0.02 a call.

The address gives 403 or has expired: Xiaohongshu's addresses are fetched as they are, with no header; where another platform's files carry `headers` (Bilibili's want a Referer), send those headers with the request. When the main address fails, try those in `backup_urls`; once none opens, call again for new addresses.

For a video the platform made no subtitles for, `xiaohongshu.videos.transcript.get` takes the link, share text or ID: it uses the platform's subtitles where there are some and recognises the speech where there are none, and returns the whole text, each sentence with its start and end, and ready SRT subtitles either way. $0.02 a call, plus $0.0038 a minute of video when the speech is recognised, nothing more when the platform's subtitles are used; nothing when nobody speaks or the call fails.

A video of up to 5 minutes gets its text in the same call. One of 5 minutes to 2 hours is answered with a `job`, its `status` `processing`: call the same endpoint with `job` after `retry_after_seconds` seconds for the text, within 24 hours of submitting, at the same price, charged only when the text is delivered.

A creator's videos in bulk: page through their notes with `xiaohongshu.users.notes.list` ($0.02 a page), then give each video note's ID or link to `xiaohongshu.videos.transcript.get` in turn. Or with no code: install the ready-made Skill [A creator's videos to text](../skills/creator-transcripts.md) and tell your AI which creator; it lists the latest videos, turns each of up to 5 minutes to text and puts them in one table.

The request to `xiaohongshu.videos.media.get` as code is under “Run it”, and a response recorded for real under “What comes back”. The code reads the key from the environment variable `DATAXAPI_API_KEY`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu video note with its video and subtitles, $0.02 a call
npx dataxapi call xiaohongshu.videos.get 'id=6ac7701f000000001800508c'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/videos/media/get" \
  --data-urlencode "id=6ac7701f000000001800508c" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `xiaohongshu.videos.media.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "3ec4992d-dda6-42cb-9ef4-dc7747932788",
  "data": {
    "item": {
      "post_id": "6611b329000000001a2828ff",
      "type": "video",
      "title": "关于周末露营，我踩过的五个坑",
      "author": { "id": "6d819c8a00000000b2088b38", "name": "小林的周末" },
      "duration": 85,
      "files": [
        {
          "kind": "video",
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "h264",
          "bitrate": 2336329,
          "size": 24901764,
          "format": "mp4",
          "duration": 85.268,
          "lang": null,
          "watermark": false,
          "url": "https://www.xiaohongshu.com/explore/6b6461f800000000777633d7",
          "backup_urls": [
            "https://www.xiaohongshu.com/explore/6593898400000000e555c826",
            "https://www.xiaohongshu.com/explore/664aafcc00000000cc397d5b"
          ]
        },
        {
          "kind": "video",
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "h265",
          "bitrate": 956555,
          "size": 10195443,
          "format": "mp4",
          "duration": 85.268,
          "lang": null,
          "watermark": false,
          "url": "https://www.xiaohongshu.com/explore/62954f2900000000862c7fec",
          "backup_urls": [
            "https://www.xiaohongshu.com/explore/6525f4d100000000ecd3a15a",
            "https://www.xiaohongshu.com/explore/6ba7148d00000000dd92957b"
          ]
        },
        // … 4 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.videos.media.get",
    "result_status": "complete",
    "fetched_at": "2026-11-06T16:42:10.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "files.index": "platform",
      "files.title": "platform",
      "files.expires_at": "capability",
      "files.headers": "platform",
      "files.stable_url": "platform",
      "files.live": "platform",
      "decrypt": "platform"
    },
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Xiaohongshu video to text: the transcript from the platform's own subtitles](xiaohongshu-video-to-text.md)
- [How do I check Xiaohongshu note search rankings in bulk?](xiaohongshu-search-rank-tracking.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [How do I sync Xiaohongshu note data to a Feishu Base?](xiaohongshu-feishu-base.md)
- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-video-url-subtitles-api/
