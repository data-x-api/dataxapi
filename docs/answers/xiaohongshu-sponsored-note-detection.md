# How to tell a Xiaohongshu note reported as sponsored

3 endpoints mark it: ext.is_sponsored of xiaohongshu.notes.get and xiaohongshu.notes.search says whether a note was reported as sponsored, from $0.02 a call. For the brand, read brand of PGY's xiaohongshu.pgy.notes.get. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get the figures PGY shows a brand for one Xiaohongshu note, by note ID: impressions, reads, likes, saves, comments | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each give?

| Endpoint | What it gives |
| --- | --- |
| `xiaohongshu.notes.get` | One note by link or ID, `ext.is_sponsored` (with `view=full`); not the brand |
| `xiaohongshu.notes.search` | A page of notes by keyword, each with `ext.is_sponsored` |
| `xiaohongshu.pgy.notes.get` | A PGY creator's note: `brand`, `brand_id` and its impressions, reads and the rest |
| `xiaohongshu.pgy.creators.notes.list` | A PGY creator's notes, `is_sponsored` and `brand`; `tab=sponsored` for sponsored ones alone |

## What is it good for?

Search a category word and count the sponsored notes to see how much paid content the niche has; watch a competitor and see which creators took its orders. Paid notes that were not reported are not marked by the platform, so no endpoint can mark them.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu PGY note metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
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

> search the newest 5 pages of Xiaohongshu notes for ‘防晒霜’, count the share reported as sponsored and list their authors

## Read next

- [How do I sync Xiaohongshu note data to a Feishu Base?](xiaohongshu-feishu-base.md)
- [A Xiaohongshu sponsored note's campaign figures (impressions, reads, follows) by API](xiaohongshu-sponsored-note-campaign-report.md)
- [Which creators has a competitor paid on Xiaohongshu? Working back from reported sponsored notes](xiaohongshu-competitor-sponsored-creators.md)
- [Can you see the reads and impressions of someone else's Xiaohongshu note?](xiaohongshu-note-reads-impressions.md)
- [How do I collect the numbers of many Xiaohongshu notes after a campaign?](collect-xiaohongshu-note-metrics-after-campaign.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-sponsored-note-detection/
