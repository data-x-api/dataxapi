# How do I collect the numbers of many Xiaohongshu notes after a campaign?

200 notes come to $4: put their links in a list and read each one with xiaohongshu.notes.get for likes, saves, comments and shares, at $0.02 a note. For creators on PGY, xiaohongshu.pgy.creators.notes.list gives reads, at $0.04 for 8 notes. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |
| Get the figures PGY shows a brand for one Xiaohongshu note, by note ID: impressions, reads, likes, saves, comments | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which way?

Which way depends on whose notes they are and whether they went through PGY. Below is what each gets and takes; the rest of the page is the last way.

| Way | What you get | What it takes |
| --- | --- | --- |
| Orders placed in PGY: PGY's own pages | Each sponsored note's results | The brand or agency account that placed them |
| Notes on your own account: the creator platform | Reads, likes, saves, comments | Your own account; nobody else's notes |
| By hand | Likes, saves, comments as the note shows them | Opening each link, each time |
| A data API (DataXAPI) | Any public note from its link; for a note by a creator on PGY, PGY's impressions and reads too, with `xiaohongshu.pgy.notes.get` | A key, paid per call; no account of yours |

## What it comes to

Links can be pasted as they are: the web link, a share text or an xhslink.com short link. Numbers are as they stand when read, so read on set days to see them grow. A failed call is not charged.

| Job | Calls | Comes to |
| --- | --- | --- |
| 200 notes, once | 200 × $0.02 | $4 |
| 200 notes on days 1, 7 and 30 | 600 × $0.02 | $12 |
| Reads for 30 creators, 2 pages each | 60 × $0.04 | $2.40 |

## How to run it

With an AI that has DataXAPI connected: “Read the note links in this file and add likes, saves, comments and shares to each row.” In code: a loop over the list, writing a row with the date, so each round adds to the table.

PGY's list goes by creator, newest first, and also says whether a note is sponsored and for which brand. It needs the PGY creator ID from `xiaohongshu.pgy.creators.search`. Check that your notes are within the pages you took.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu PGY creator notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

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

## Read next

- [Can you see the reads and impressions of someone else's Xiaohongshu note?](xiaohongshu-note-reads-impressions.md)
- [Where a Xiaohongshu creator's notes get their traffic: explore, search, following](xiaohongshu-note-traffic-sources.md)
- [Organic and promoted traffic on PGY notes: how to read organic reads alone](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [A Xiaohongshu sponsored note's campaign figures (impressions, reads, follows) by API](xiaohongshu-sponsored-note-campaign-report.md)
- [How do I export all of a Xiaohongshu creator's notes to Excel?](export-xiaohongshu-creator-notes-excel.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/collect-xiaohongshu-note-metrics-after-campaign/
