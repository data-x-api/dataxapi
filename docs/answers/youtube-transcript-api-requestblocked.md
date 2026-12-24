# youtube-transcript-api raises RequestBlocked or IpBlocked on a server: three ways to fix it

YouTube blocks most addresses that belong to cloud providers, so code that works on your laptop fails on AWS, Google Cloud, Azure, GitHub Actions or Colab. Run it from a home connection (free), put rotating residential proxies in front of it (paid by the gigabyte), or send only the blocked videos through an API at $0.002 each, $2 per 1,000. The last one is a change of one import, and every transcript YouTube still gives you directly stays free.

Checked on 2026-12-25 with youtube-transcript-api 1.2.6.

## Change one import

```bash
pip install https://github.com/data-x-api/youtube-transcript-fallback/archive/refs/heads/main.tar.gz
export DATAXAPI_API_KEY=dx_...
```

```python
from youtube_transcript_fallback import YouTubeTranscriptApi   # was: from youtube_transcript_api import ...

transcript = YouTubeTranscriptApi().fetch("dQw4w9WgXcQ")
```

It returns the library's own `FetchedTranscript`, so formatters, LangChain loaders you wrote around it and the rest of your code stay as they are. Without a key it behaves exactly like the library. Source, arguments and command line: [youtube-transcript-fallback](https://github.com/data-x-api/youtube-transcript-fallback).

On 2026-12-25 we asked for ten well-known videos from a GitHub-hosted machine with youtube-transcript-api alone: the first came back, the other nine raised `RequestBlocked` ([the run is public](https://github.com/data-x-api/youtube-transcript-fallback/actions/workflows/blocked.yml)). The same ten through the API: nine transcripts, one video without captions in the languages asked for, $0.018 in all.

## Which fix for which job

| Fix | Cost | Good for |
|---|---|---|
| Run it at home, slowly | Free | A few hundred videos, once |
| Rotating residential proxies | By the gigabyte | Large volumes, with someone to look after them |
| Blocked videos through an API | $0.002 for each one blocked | A server, a scheduled job, a notebook |

Static and datacenter proxies get blocked again after a while. Cookies do not help at present: the library's README says YouTube's changes broke cookie authentication.

## What the errors mean

| Error | Meaning |
|---|---|
| `RequestBlocked`, `IpBlocked` | YouTube refuses this address |
| `PoTokenRequired` | YouTube wants a proof-of-origin token |
| `ParseError: no element found` | YouTube sent an empty page, mostly to blocked addresses |
| `TranscriptsDisabled` | No captions; on a blocked server it can be wrong |
| `NoTranscriptFound` | Captions exist, in other languages than you asked for |

## Without Python

| Endpoint | What it does | A call |
|---|---|---|
| [`youtube.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/youtube/videos/transcript/get.md) | The transcript of a video by ID or link, with times | $0.002 |
| [`youtube.channels.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/youtube/channels/videos/list.md) | The videos of a channel | $0.002 |

For a whole channel in one command see [YouTube and TikTok transcripts in bulk](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/bulk-youtube-tiktok-transcripts.md). A video without captions and a failed call are not charged. Create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-answer-yt-blocked): free trial of up to 333 calls, no card.

## Sources

[youtube-transcript-api's README](https://github.com/jdepoix/youtube-transcript-api#working-around-ip-bans-requestblocked-or-ipblocked-exception), read on 2026-12-25: YouTube has started blocking most IPs known to belong to cloud providers, and its author recommends rotating residential proxies.
