# How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel

[bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts) takes a list of video links, or a channel's page and how many of its latest videos you want. It writes one Markdown transcript per video, with timestamps, and one table with the title, link, length, words and, where there is no transcript, the reason. The 20 latest videos of a YouTube channel cost $0.042; five from a TikTok account cost $0.012.

```sh
python3 transcripts.py --en --creator https://www.youtube.com/@NASA --latest 20 --out nasa-youtube
```

It needs no Google Cloud project, no TikTok login and no video downloads. Transcripts come through [DataXAPI](https://dataxapi.com/?ref=gh-guide-en-transcripts), paid by the video; failed calls are not charged.

Checked on December 24, 2026.

## Set up

Python 3.9 or later, nothing to install. Create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-guide-en-transcripts); a new account has $0.10 of free credit with no card, enough for a first channel.

```sh
git clone https://github.com/data-x-api/bulk-video-transcripts && cd bulk-video-transcripts
cp .env.example .env      # put your key after DATAXAPI_API_KEY=
```

On Windows use `py` for `python3` and `copy` for `cp`. With [uv](https://docs.astral.sh/uv/) you can skip the download: `uvx bulk-video-transcripts` takes the same options and reads the `.env` of the folder you are in.

## Transcripts of a whole YouTube channel

Add `--plan` to see the price first. It spends nothing: it gives the price of a page of the channel's list and the most the 20 videos can cost. This is what the run itself printed on December 24, 2026, with the middle left out:

```text
YouTube · NASA: latest 20 videos, 1 page(s) read, $0.002 spent on this step

20 videos:
  YouTube: 20, at most $0.04 (captions $0.002 a video; a single link costs $0.001 more for its title and length)
At most $0.04. Limit $0.50, $0.002 already spent in this folder.

[1/20] YouTube · Space Out: NASA's Roman Space  · the captions hold only music and sound labels, no speech
[2/20] YouTube · The Europa Concept (Full Docum · 9035 words
[3/20] YouTube · NASA Connects Lunar Operations · 363 words
...
[20/20] YouTube · Independence Day Wishes from t · 150 words

19 with a transcript, 1 without.
This run cost $0.042; this folder $0.042 in all. In nasa-youtube/: index.csv is the table, all.md has everything.
```

That is 16,290 words, back to June 26. Part of the table:

| published (UTC) | title | length | words | transcript | why not |
|---|---|---:|---:|---|---|
| 2026-12-22 18:50 | NASA: Best of 2026 | 2:24 | 325 | yes | |
| 2026-12-22 15:02 | Space Out: NASA's Roman Space Telescope | 31:21 | | no | the captions hold only music and sound labels, no speech |
| 2026-12-03 20:59 | The Europa Concept (Full Documentary) | 1:02:47 | 9035 | yes | |
| 2026-10-14 15:05 | Planetary Defenders: This Is Not an Exercise | 20:15 | 2709 | yes | |
| 2026-08-04 16:03 | NASA Moon Base: Lunar Landers (August 2026 Update) | 10:15 | 1836 | yes | |

For Shorts, use `https://www.youtube.com/@NASA/shorts`. For captions in another language, add `--captions es`.

## Transcripts of a TikTok account

```sh
python3 transcripts.py --en --creator https://www.tiktok.com/@nasa --latest 5 --out nasa-tiktok
```

```text
3 with a transcript, 2 without.
  TikTok · What does a star being born sound like? : TikTok has no captions for this video
  TikTok · 2026 is one for the history books 🥹💫 #NA: TikTok has no captions for this video
This run cost $0.012; this folder $0.012 in all.
```

The text is TikTok's own captions, and some videos have none. The table names them, so a gap is never mistaken for a silent video. Photo posts are skipped and do not count toward the five.

## A list of links, platforms mixed

Put one link per line in `links.txt`. Text copied from an app's share button works too, and so do `youtu.be`, `/shorts/` and `vm.tiktok.com` links.

```sh
python3 transcripts.py --en --plan --file links.txt
python3 transcripts.py --en --file links.txt --out october
```

The same list can hold Bilibili, Douyin, Kuaishou, Xiaohongshu (RedNote) and WeChat Channels videos. Those are turned into text by speech recognition, so videos without captions work as well. The repository's [example list](https://github.com/data-x-api/bulk-video-transcripts/blob/main/examples/links.txt) has one video from each of six platforms: 1 minute 44 seconds, $0.0654, six transcripts.

## What a transcript looks like

```text
# Another huge week of discovery and progress at @NASA! 🌌 NAS…

TikTok · NASA · 2026-12-11 20:04 · 1:51 · 313 words · platform captions
https://www.tiktok.com/@nasa/video/7718139637323058445

[0:00] A breathtaking new view of the universe, a future home on the moon, and another giant rocket preparing to roll. ...

[0:30] Beginning in January, the telescope will survey vast regions of space ...
```

| File | What it is |
|---|---|
| `index.csv` | The table; opens in Excel |
| `<platform>-<id>.md` | One transcript |
| `all.md` | Everything in one file, for an AI to read |
| `<platform>-<id>.srt` | Subtitles, with `--srt` |

To put them to work, give `all.md` to an AI: "For each video, list the first sentence, the points it makes and how it ends. Then name the openings used at least three times, and quote them."

## If it is interrupted

Run the same command again. Videos already done are not paid for twice. On December 24 we killed a run of six videos twice on purpose; the third run finished it, and the total was $0.0654, the price of doing each video once.

A week later, add `--refresh` to the same command to pick up only the channel's new videos.

## What it costs at your volume

| Job | Cost |
|---|---:|
| 100 latest videos of one YouTube channel | $0.20, plus $0.002 for each page of the list |
| 100 latest videos of one TikTok account | $0.20, plus $0.02 for ten pages of the list |
| 100 single YouTube links, with titles | $0.30 |
| 100 single TikTok links, with titles | $0.40 |
| 100 Douyin or Kuaishou videos of 3 minutes | $1.34 |
| 100 Bilibili videos of 3 minutes | $1.54 |

`--max-spend` caps what one output folder may cost over all runs, $0.50 by default.

| Endpoint | What it does | A call |
|---|---|---:|
| [`youtube.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/youtube/videos/transcript/get.md) | Captions of a YouTube video | $0.002 |
| [`youtube.channels.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/youtube/channels/videos/list.md) | A channel's videos, a page at a time | $0.002 |
| [`tiktok.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/tiktok/videos/transcript/get.md) | Captions of a TikTok video | $0.002 |
| [`tiktok.users.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/tiktok/users/videos/list.md) | An account's videos, 10 a page | $0.002 |

Current prices are in [prices.json](https://dataxapi.com/prices.json?ref=gh-guide-en-transcripts).

## Questions

**Can the YouTube Data API do this?** It lists any channel's videos, but [downloading a caption track](https://developers.google.com/youtube/v3/docs/captions/download) requires permission to edit the video's captions, so it works for your own channel.

**Do auto-generated captions count?** Yes. On YouTube the captions in the video's own language come first.

**Can I use it from an AI assistant?** Yes. Send Claude Code or Codex the repository's link and your list, and ask it to run `--plan` first. For one video, [connect DataXAPI](https://dataxapi.com/mcp/?ref=gh-guide-en-transcripts) and paste the link.

**May I republish a transcript?** The words belong to whoever said them. Study them, quote them with the link, and ask before you republish.

More: [Guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) · [How to get a TikTok video transcript](https://dataxapi.com/guides/tiktok-video-transcript/?ref=gh-guide-en-transcripts)

The DataXAPI team
