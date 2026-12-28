# Is there an API that gets a video's file address? Douyin, Xiaohongshu and WeChat Channels

1 call on each of 3 platforms: Douyin's douyin.videos.get gives ext.video_url ($0.002), a Xiaohongshu video note's xiaohongshu.videos.get gives ext.video_url and the platform's Chinese subtitles ($0.02), WeChat Channels' wechat_channels.videos.get gives ext.video_url with ext.decode_key to decrypt it ($0.02); the addresses expire, so use them straight away. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get one Xiaohongshu video note by ID or link: title, text, author, engagement counts, plus the video file's address, its length, its cover | [`xiaohongshu.videos.get`](../apis/xiaohongshu/videos/get.md) | $0.02 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Give a Douyin video or image post by ID, link or share text and get the address of every file it has | [`douyin.videos.media.get`](../apis/douyin/videos/media/get.md) | $0.002 a call |
| Give a RedNote (Xiaohongshu) video note by ID, link or share text and get the address of every file of its video, without watermark | [`xiaohongshu.videos.media.get`](../apis/xiaohongshu/videos/media/get.md) | $0.02 a call |
| Give a WeChat Channels video by its ID, share link or a search result's export/ ID and get the video file's address (with width, height | [`wechat_channels.videos.media.get`](../apis/wechat_channels/videos/media/get.md) | $0.02 a call |
| Give a Douyin video's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time | [`douyin.videos.transcript.get`](../apis/douyin/videos/transcript/get.md) | $0.002 a call, plus $0.0038 a minute |
| Give a Xiaohongshu video note's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time | [`xiaohongshu.videos.transcript.get`](../apis/xiaohongshu/videos/transcript/get.md) | $0.02 a call, plus $0.0038 a minute |
| Give a WeChat Channels video's share link, ID or a search result's export/ ID and get what is said in it: the whole text | [`wechat_channels.videos.transcript.get`](../apis/wechat_channels/videos/transcript/get.md) | $0.02 a call, plus $0.0038 a minute |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do the three differ?

The address and key differ in every answer; use the pair from one answer. They are the platforms' own addresses: mind copyright and the platforms' rules when you download.

| Platform | Give | Get |
| --- | --- | --- |
| Douyin | The video ID, its link or a whole share text | A signed video address, its length and cover; each answer signs it anew, and an old address stops opening within weeks |
| Xiaohongshu | A video note's ID or link (an image note is for the note detail) | The video file's address, its length and cover, and the Chinese subtitles the platform made (SRT, usable as a transcript) |
| WeChat Channels | The video's ID, a search result's export/ ID or its share link | An encrypted file's address and its key: only the first 131072 bytes are encrypted; seed ISAAC64 with `ext.decode_key` for a key stream, XOR it over them, and it is a playable MP4 |

## How do I use it from an AI?

Once connected, say “get this Douyin video's file address and length”, or “get this Xiaohongshu video note's subtitles as a transcript”.

## Which endpoint gets all of a post's files without watermark, or what is said in it?

Each platform has a file endpoint and a transcript endpoint, and each takes the link or share text (or the ID). A file endpoint returns the video without watermark in each quality, the cover and the pictures, one entry each in `files` with width, height and size; a transcript endpoint returns the whole text, each sentence with its start and end, and ready SRT subtitles, and can tell speakers apart. Bilibili, Kuaishou and Weibo have both kinds too.

The address gives 403: where a file carries `headers` (Bilibili's want a Referer), send those headers with the request; Douyin's, Xiaohongshu's and WeChat Channels' addresses are fetched as they are, with no header. Once an address has expired (`expires_at` is when its signature says so) or stops opening, call again for new ones. On WeChat Channels, use the address and key of one answer together.

For a transcript, a video of up to 5 minutes gets its text in the same call. One of 5 minutes to 2 hours is answered with a `job`, its `status` `processing`: call the same endpoint with `job` after `retry_after_seconds` seconds for the text, within 24 hours of submitting, at the same price, charged only when the text is delivered. Nothing is charged when nobody speaks or the call fails.

A creator's videos in bulk: list them with the account's video list, Douyin's `douyin.users.videos.list` ($0.002 a page), Xiaohongshu's `xiaohongshu.users.notes.list` ($0.02 a page) or WeChat Channels' `wechat_channels.users.videos.list` ($0.02 a page), then give each one's ID or link to the transcript endpoint in turn. Or with no code: install the ready-made Skill [A creator's videos to text](../skills/creator-transcripts.md) and tell your AI which creator; it lists the latest videos, turns each of up to 5 minutes to text and puts them in one table.

Under the table is the request to `wechat_channels.videos.media.get` as code, and a response recorded for real, with the day it was recorded under it: `files` holds the video's and the cover's addresses, `decrypt` the method, the key and how many bytes are encrypted. The code reads the key from the environment variable `DATAXAPI_API_KEY`.

| Platform | All the files | What is said |
| --- | --- | --- |
| Douyin | `douyin.videos.media.get`, $0.002 a call; with the platform's play address, `stable_url` | `douyin.videos.transcript.get`, $0.002 a call plus $0.0038 a minute of video |
| Xiaohongshu | A video note: `xiaohongshu.videos.media.get`, $0.02 a call, with the platform's subtitle files; an image note's pictures and live photos: `xiaohongshu.notes.media.get`, $0.02 a call | `xiaohongshu.videos.transcript.get`, $0.02 a call plus $0.0038 a minute when the speech is recognised, nothing more when the platform's subtitles are used |
| WeChat Channels | `wechat_channels.videos.media.get`, $0.02 a call; with how to decrypt and the key, `decrypt` | `wechat_channels.videos.transcript.get`, $0.02 a call plus $0.0038 a minute of video; DataXAPI does the decrypting |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video detail, $0.002 a call
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# Xiaohongshu video note with its video and subtitles, $0.02 a call
npx dataxapi call xiaohongshu.videos.get 'id=6ac7701f000000001800508c'

# WeChat Channels video detail, $0.02 a call
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/wechat_channels/videos/media/get" \
  --data-urlencode "id=14559898883113486609" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `wechat_channels.videos.media.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "d3eaa234-4ceb-45a8-a6ab-c9b37fd52ca7",
  "data": {
    "item": {
      "post_id": "14833772479643579233",
      "type": "video",
      "title": "实测一个月周末露营，结论有点意外",
      "author": {
        "id": "v2_060000231003b20f64765bfb093d8f881405da47994648edacfebae30a3cee9664717acdb4@finder",
        "name": "认真生活的阿雅"
      },
      "duration": 30,
      "files": [
        {
          "kind": "video",
          "quality": "1080p",
          "width": 1080,
          "height": 1920,
          "size": 23054585,
          "format": "mp4",
          "duration": 30,
          "url": "https://www.dataxapi.com/examples/14008566095158451105"
        },
        {
          "kind": "cover",
          "quality": null,
          "width": null,
          "height": null,
          "size": null,
          "format": null,
          "duration": null,
          "url": "https://www.dataxapi.com/examples/14875544654647004266"
        }
      ],
      "decrypt": {
        "method": "isaac64_xor_head",
        "key": "441143331",
        "bytes": 131072
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_channels.videos.media.get",
    "result_status": "complete",
    "fetched_at": "2026-10-12T19:04:01.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "files.index": "platform",
      "files.codec": "capability",
      "files.bitrate": "capability",
      "files.title": "platform",
      "files.lang": "platform",
      "files.watermark": "capability",
      "files.backup_urls": "capability",
      "files.expires_at": "capability",
      "files.headers": "platform",
      "files.stable_url": "platform",
      "files.live": "platform"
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
- [Douyin video download URL: getting a video's play address by API](douyin-video-play-url-api.md)
- [Xiaohongshu video API: the video file and its subtitles](xiaohongshu-video-url-subtitles-api.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [Douyin video completion rate and plays: Xingtu's video report by API](douyin-video-completion-rate.md)
- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/video-file-url-api-china/
