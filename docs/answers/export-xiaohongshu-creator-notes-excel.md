# How do I export all of a Xiaohongshu creator's notes to Excel?

Page through xiaohongshu.users.notes.list with the creator's profile link, then turn the result into a table. At about 20 notes a page and $0.02 a page, 500 notes come to $0.50. That gives the first 100 characters of each note; the whole text for all 500 adds $10. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which way?

Which way depends on whose notes and how many. Below is what each gets and takes; the rest of the page is the last way.

| Way | What you get | What it takes |
| --- | --- | --- |
| Your own account: Xiaohongshu's creator platform | Your own notes' reads, likes, saves, comments | Your own account; nobody else's notes |
| By hand, or a browser plugin | What the creator's page shows, scrolled to the end | Your own account, signed in; scrolling hundreds gets it limited |
| Your own script | Whatever you can keep working | Cookies, signatures, and repairs when the site changes |
| A data API (DataXAPI) | Every note from the profile link, then a table | A key, paid per call; no account of yours |

## How to do it

On the command line: `dataxapi call xiaohongshu.users.notes.list url=PROFILE_LINK --pages 25 --max-spend 0.5 --out notes.json`. It stops when the pages run out or at the limit. Or tell your AI: “Get all the notes of this creator and make them a spreadsheet, one note a row: title, text, likes, saves, comments, shares, time.”

In your own code, pass `page.next_cursor` back as `cursor` until `page.has_more` is false. A cursor is good for an hour. The result is JSON, so a few lines of code, or your AI, make it a CSV or an Excel file.

## What 500 notes come to

A page can hold up to 30, so the list can come to less. A failed call is not charged.

| You want | Calls | Comes to |
| --- | --- | --- |
| Titles, first 100 characters, likes, saves, comments, shares, time | 25 pages × $0.02 | $0.50 |
| All of that with the whole text | + 500 × $0.02 | $10.50 |
| Reads too, if the creator is on PGY | 63 pages of 8 × $0.04 | $2.52 on its own |

## Good to know

The note list and the note details have no read counts. Xiaohongshu's PGY (蒲公英) gives them through `xiaohongshu.pgy.creators.notes.list`, which takes the PGY creator ID from `xiaohongshu.pgy.creators.search`. What you read is public; republishing it is another matter, so keep to the law and the author's rights.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu user notes, $0.02 a call
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu PGY creator notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu user notes: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.users.notes.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 🌑🖤被这双黑丝绒狠狠拿… | N… | 3 | 0 | 0 | 2026-10-11 01:00 |
| 🍂棕粉撞色｜这双AJ直接戳中美拉… | N… | 13 | 1 | 2 | 2026-10-09 01:30 |
| ☕棕粉调｜秋冬球鞋氛围感天… | N… | 4 | 0 | 0 | 2026-10-08 08:46 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Can you see the reads and impressions of someone else's Xiaohongshu note?](xiaohongshu-note-reads-impressions.md)
- [How do I collect the numbers of many Xiaohongshu notes after a campaign?](collect-xiaohongshu-note-metrics-after-campaign.md)
- [How do I export Xiaohongshu (RedNote) data?](export-xiaohongshu-data.md)
- [How do I export Xiaohongshu PGY creators in bulk?](export-xiaohongshu-pgy-creators.md)
- [How do I collect Xiaohongshu data? The official back ends, plugins, scrapers and data APIs](how-to-collect-xiaohongshu-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/export-xiaohongshu-creator-notes-excel/
