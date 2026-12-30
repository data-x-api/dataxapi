# Which creators has a competitor paid on Xiaohongshu? Working back from reported sponsored notes

3 steps: xiaohongshu.notes.search for the competitor's brand name, newest first, at $0.02 a page, keeping the notes with ext.is_sponsored true; xiaohongshu.pgy.notes.get for each, to confirm the brand and read impressions and reads; then the creator's rates. It covers the reported notes that search finds. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get the figures PGY shows a brand for one Xiaohongshu note, by note ID: impressions, reads, likes, saves, comments | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What is each step?

| Step | Endpoint and parameters | What it gives |
| --- | --- | --- |
| 1 Search the brand | `xiaohongshu.notes.search`: `query` the brand, `sort=latest`, `published_within=half_year` or `week` | Notes, authors, figures; `ext.is_sponsored` marks the reported sponsored ones |
| 2 Confirm the brand and the results | `xiaohongshu.pgy.notes.get`: the note ID | `brand`, impressions, reads, follows, `creator_id` |
| 3 The creator's rates | `xiaohongshu.pgy.creators.get`: `creator_id`, `view=full` | Image and video rates, followers, agency |

## How many calls for one competitor?

5 pages of search (about 100 notes) are 5 calls of `xiaohongshu.notes.search`; 20 reported notes among them are 20 calls of `xiaohongshu.pgy.notes.get` at $0.04; 15 distinct creators are 15 calls of `xiaohongshu.pgy.creators.get` at $0.04. A failed call is not charged.

## Does it find them all?

No: it finds the reported sponsored notes that search returns. Search goes only as many pages as the platform gives, and a sponsorship that was not reported is not marked anywhere. For a creator you know of, `xiaohongshu.pgy.creators.notes.list` with `tab=sponsored` lists all their sponsored notes and brands, a check from the other side.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu PGY note metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search Xiaohongshu notes of the last half year that mention the brand, keep the reported sponsored ones, and list the creators, their followers and rates, and each note's impressions and reads

## Read next

- [How to list only a Xiaohongshu creator's sponsored notes](xiaohongshu-creator-sponsored-notes.md)
- [How to tell a Xiaohongshu note reported as sponsored](xiaohongshu-sponsored-note-detection.md)
- [How do I sync Xiaohongshu note data to a Feishu Base?](xiaohongshu-feishu-base.md)
- [A Xiaohongshu sponsored note's campaign figures (impressions, reads, follows) by API](xiaohongshu-sponsored-note-campaign-report.md)
- [Can you see the reads and impressions of someone else's Xiaohongshu note?](xiaohongshu-note-reads-impressions.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-competitor-sponsored-creators/
