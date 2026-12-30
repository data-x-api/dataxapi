# Can you see the reads and impressions of someone else's Xiaohongshu note?

1 call a note, for PGY creators' notes only: Xiaohongshu shows no reads, and the ordinary note endpoints give none; when a note's author is a PGY creator, xiaohongshu.pgy.notes.get gives its impressions, reads, likes, saves, comments, shares and follows, at $0.04. A brand's own notes cannot be read this way. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the figures PGY shows a brand for one Xiaohongshu note, by note ID: impressions, reads, likes, saves, comments | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do ordinary notes give?

The note detail, `xiaohongshu.notes.get` ($0.02), gives what the page shows: likes, saves and comments, with the title, text, author, IP location and whether it is a reported sponsored note. Reads (`metrics.views`) the platform does not give.

## What do PGY creators' notes give?

The note ID is the 24 characters after explore/ in its link. A note with no such figures gives a 404. Reads over impressions is a ratio you may work out for reference, but it is not the platform's click-through rate; what the platform gives is the component bands above.

| Field | What it is |
| --- | --- |
| `metrics.impressions`, `metrics.views` | Impressions, reads |
| `metrics.likes`, `favorites`, `comments`, `shares` | Likes, saves, comments, shares |
| `metrics.follows` | Follows the note brought |
| `brand` | The brand it was reported for; null for a note not reported as sponsored |
| `component_clicks` | The click-through band of the brand's components: normal (0-2%), high (2-10%), very_high (over 10%) |

## How do I know the author is a PGY creator?

Call `xiaohongshu.pgy.notes.get` with the note ID: figures mean yes. Or search the author's name in `xiaohongshu.pgy.creators.search`. A creator's recent notes, each with reads, come a page at a time from `xiaohongshu.pgy.creators.notes.list`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY note metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu PGY creator notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator notes: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out result.json
```

## What comes back

What `xiaohongshu.notes.get` returned, recorded on 2026-10-10. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 这画风，很 J-Hope… |
| Author | N… |
| Likes | 927 |
| Comments | 122 |
| Shares | 256 |
| Favorites | 59 |
| Posted (UTC) | 2026-10-09 01:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 20 Xiaohongshu notes (links), take impressions, reads and follows where PGY has them, and likes, saves and comments for the rest

## Read next

- [How do I collect the numbers of many Xiaohongshu notes after a campaign?](collect-xiaohongshu-note-metrics-after-campaign.md)
- [A Xiaohongshu sponsored note's campaign figures (impressions, reads, follows) by API](xiaohongshu-sponsored-note-campaign-report.md)
- [How do I export all of a Xiaohongshu creator's notes to Excel?](export-xiaohongshu-creator-notes-excel.md)
- [How to tell a Xiaohongshu note reported as sponsored](xiaohongshu-sponsored-note-detection.md)
- [How do I sync Xiaohongshu note data to a Feishu Base?](xiaohongshu-feishu-base.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-note-reads-impressions/
