# Xiaohongshu video to text: the transcript from the platform's own subtitles

1 endpoint does it, with no speech recognition of your own: Xiaohongshu makes Chinese subtitles for its videos, and xiaohongshu.videos.get returns the subtitle file's address (ext.subtitle_url, SRT) with the video at $0.02 a call. Download it and drop the timings: that is the transcript. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Xiaohongshu video note by ID or link: title, text, author, engagement counts, plus the video file's address, its length, its cover | [`xiaohongshu.videos.get`](../apis/xiaohongshu/videos/get.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Give a Xiaohongshu video note's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time | [`xiaohongshu.videos.transcript.get`](../apis/xiaohongshu/videos/transcript/get.md) | $0.02 a call, plus $0.0038 a minute |
| Give a RedNote (Xiaohongshu) video note by ID, link or share text and get the address of every file of its video, without watermark | [`xiaohongshu.videos.media.get`](../apis/xiaohongshu/videos/media/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Three steps to a transcript

1. Call `xiaohongshu.videos.get` with the note's link and `view: "full"`.

2. Download the SRT file `ext.subtitle_url` points to: one line a passage, with start and end times.

3. Drop the numbers and timings and join the lines: that is the full text. Keep the timings to quote by time.

## Worth knowing

The subtitles are the platform's own, made automatically: a strong accent or loud music can bring wrong words. Where the platform made none, `ext.subtitle_url` is empty; `xiaohongshu.videos.transcript.get` then recognises the speech in the video instead, and returns the whole text with timings.

In bulk: find video notes by keyword with `xiaohongshu.notes.search`, or list a creator's with `xiaohongshu.users.notes.list`, then get each one's subtitles.

## How do I turn a batch of Xiaohongshu videos into text at once?

Use a ready-made open-source tool. Paste a list of note links, or give a creator's page and take their latest videos. It writes one timed transcript per video and a table with each one's title, length and words, and the reason where there is no transcript. Links from Bilibili, Douyin, Kuaishou, TikTok and YouTube can go in the same list.

The tool is our open-source [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts), one Python file with nothing to install. Add `--plan` first to see the most it can cost; `--max-spend` is the limit. If it is cut off, run the same command again: what is done is not paid for twice. In a real run on December 24, 2026, a video of 3 minutes 33 seconds came out as 1,081 characters for $0.0352.

In bulk, two ways: 

```bash
git clone https://github.com/data-x-api/bulk-video-transcripts && cd bulk-video-transcripts
export DATAXAPI_API_KEY=dx_...
python3 transcripts.py --plan --file links.txt
python3 transcripts.py --file links.txt
python3 transcripts.py --creator https://www.xiaohongshu.com/user/profile/60963da8000000000100b971 --latest 10
```

With uv there is no code to download: write `uvx bulk-video-transcripts` in place of `python3 transcripts.py`, the rest stays the same.

## What about a video the platform made no subtitles for?

Call the transcript endpoint, `xiaohongshu.videos.transcript.get`, with the note's link, share text or ID: it uses the platform's subtitles where there are some and recognises the speech where there are none, and returns the whole text, each sentence with its start and end, and ready SRT subtitles either way; add `speakers: "yes"` to tell speakers apart. $0.02 a call, plus $0.0038 a minute of video when the speech is recognised, a part minute counting as one, and nothing more when the platform's subtitles are used; nothing when nobody speaks or the call fails.

Where the text came from is in `ext.source` of the full view (ask with `view: "full"`): `platform_subtitle` for the platform's subtitles, `speech_recognition` for recognised speech; `ext.srt` is the SRT text, to save as an .srt file as it is.

A video of up to 5 minutes gets its text in the same call. One of 5 minutes to 2 hours is answered with a `job`, its `status` `processing`: call the same endpoint with `job` after `retry_after_seconds` seconds for the text, within 24 hours of submitting, at the same price, charged only when the text is delivered.

A creator's videos in bulk: page through their notes with `xiaohongshu.users.notes.list` ($0.02 a page), then give each video note's ID or link to `xiaohongshu.videos.transcript.get` in turn. Or with no code: install the ready-made Skill [A creator's videos to text](../skills/creator-transcripts.md) and tell your AI which creator; it lists the latest videos, turns each of up to 5 minutes to text and puts them in one table.

For the video file itself, `xiaohongshu.videos.media.get` ($0.02 a call) gives every quality without watermark with backup addresses, fetched with no header; when one gives 403 or has expired, try `backup_urls`, and once none opens, call again for new addresses. Where another platform's files carry `headers` (Bilibili's want a Referer), send those headers with the request.

The request to `xiaohongshu.videos.transcript.get` as code is under “Run it”, and a response recorded for real under “What comes back”. The code reads the key from the environment variable `DATAXAPI_API_KEY`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu video note with its video and subtitles, $0.02 a call
npx dataxapi call xiaohongshu.videos.get 'id=6ac7701f000000001800508c'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu user notes, $0.02 a call
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/videos/transcript/get" \
  --data-urlencode "id=6ac7701f000000001800508c" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `xiaohongshu.videos.transcript.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "99eeaa23-bff9-4cdf-909f-a936b10a46aa",
  "data": {
    "item": {
      "post_id": "6a5178d600000000903e4fc9",
      "status": "done",
      "text": "大家好，今天带大家看一下我这次周末露营带的东西。先说结论：轻、能装进一个包、不怕摔。下面一件一件说。",
      "segments": [
        {
          "start": 0.06,
          "end": 4.155,
          "text": "大家好，今天带大家看一下我这次周末露营带的东西。",
          "speaker": null
        },
        {
          "start": 4.155,
          "end": 5.565,
          "text": "先说结论：轻、能装进一个包、不怕摔。",
          "speaker": null
        },
        // … 25 more
      ],
      "duration": 85,
      "post": {
        "title": "周末露营装备清单，新手照着买就行",
        "text": "大家好，今天带大家看一下我这次周末露营带的东西。先说结论：轻、能装进一个包、不怕摔。下面一件一件说。",
        "url": "https://www.xiaohongshu.com/explore/6d8f5eeb00000000c912b62e",
        "published_at": "2026-10-08T12:01:43.000Z",
        "duration": 85,
        "author": { "id": "6d96544c000000000dda5560", "name": "山野咖啡馆" },
        "metrics": { "likes": 1370, "comments": 10 }
      }
    }
  },
  "warnings": [
    {
      "code": "fields_unparsed",
      "item": 0,
      "fields": ["job", "retry_after_seconds", "ext.charged_in"]
    }
  ],
  "meta": {
    "capability": "xiaohongshu.videos.transcript.get",
    "result_status": "complete",
    "fetched_at": "2026-11-21T10:00:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "lang": "capability" },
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

For example:

> get the subtitles of this creator's last 10 video notes and sum each up in three sentences

## Read next

- [Xiaohongshu video API: the video file and its subtitles](xiaohongshu-video-url-subtitles-api.md)
- [Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper](best-xiaohongshu-data-api.md)
- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- [Is there an API that gets a video's file address? Douyin, Xiaohongshu and WeChat Channels](video-file-url-api-china.md)
- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-video-to-text/
