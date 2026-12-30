# How do I match YouTube Most Replayed peaks to transcript lines?

Fetch the replay curve and the transcript with the same video ID. Calls start at $0.002. The pair costs $0.005. Convert the curve to seconds, then keep every caption that overlaps the peak. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get about 100 replay intervals with relative intensity, start and duration in milliseconds | [`youtube.videos.replays.list`](../apis/youtube/videos/replays/list.md) | $0.003 a call |
| Get the transcript of a YouTube video by ID or link: the whole text and timed segments | [`youtube.videos.transcript.get`](../apis/youtube/videos/transcript/get.md) | $0.002 a call |
| Get one YouTube video by ID or link: title, description, channel, time published, view, like and comment counts, length | [`youtube.videos.get`](../apis/youtube/videos/get.md) | $0.001 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Choose a peak inside one video

The curve gives a start and duration in milliseconds and a relative intensity. A value of 1 marks the strongest interval in this curve. It gives no viewer count. Compare intervals within a video before looking at another upload.

For a chapter list, merge adjacent high intervals before choosing one timestamp per section. Otherwise a single scene can occupy several rows of your shortlist.

## A 2.06-second peak that touches three captions

For video `4czjS9h4Fpg` we matched 100 replay intervals to 63 caption segments from the same video. The maximum begins at 189520 ms and lasts 2060 ms. Divide both bounds by 1000 to get [189.52, 191.58) seconds.

A lookup by caption start alone would pick only the third line. Two earlier lines remain on screen when the peak starts. Retain a line if its start is before 191.58 and its end is after 189.52.

| Caption start (s) | Caption end (s) | Overlap (s) |
| --- | --- | --- |
| 184.239 | 190.400 | 0.880 |
| 187.360 | 193.200 | 2.060 |
| 190.400 | 196.319 | 1.180 |

## Export an edit list in seconds

Use the actual segment duration. A second clip in our test had intervals of only 190 ms. Preserve the video ID and both bounds, then review a little context on either side. Overlapping captions can repeat words, so read the combined lines before naming a chapter.

Find the strongest interval and its captions: 

```python
def peak_lines(curve, transcript):
    peak = max(curve, key=lambda row: row["intensity"])
    start = peak["start_ms"] / 1000
    end = (peak["start_ms"] + peak["duration_ms"]) / 1000
    lines = [s for s in transcript["segments"]
             if s["start"] < end and s["end"] > start]
    return start, end, lines
```

Pass data.items from the curve and data.item from the matching transcript. Run it on a video that has both.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# YouTube most replayed segments, $0.003 a call
npx dataxapi call youtube.videos.replays.list 'id=jNQXAC9IVRw'

# YouTube video transcript, $0.002 a call
npx dataxapi call youtube.videos.transcript.get 'id=dQw4w9WgXcQ'

# YouTube video detail, $0.001 a call
npx dataxapi call youtube.videos.get 'id=dQw4w9WgXcQ'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/youtube/videos/replays/list" \
  --data-urlencode "id=jNQXAC9IVRw" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `youtube.videos.replays.list` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "7d1692c8-b9a7-4f51-9933-fda037ccd9c5",
  "data": {
    "items": [
      {
        "video_id": "RVQV7TaxL-5",
        "start_ms": 0,
        "duration_ms": 190,
        "intensity": 1
      },
      // … 99 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 100
  },
  "warnings": [],
  "meta": {
    "capability": "youtube.videos.replays.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:25.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/youtube-most-replayed-timestamps-with-transcript/
