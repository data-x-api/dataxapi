# How do I export Xiaohongshu PGY creators in bulk?

5 pages of search come to $0.20 for about 100 creators with their rates and medians: call xiaohongshu.pgy.creators.search with view=full, at $0.04 a page. For your shortlist, xiaohongshu.pgy.creators.metrics and xiaohongshu.pgy.creators.audience.get add performance and audience, at $0.04 each. One key, and no PGY login of yours. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What PGY's own help says

Its guide to the creator square, read on 2026-11-04, covers searching by note or by name, filtering by labels, finding similar creators, and recruiting many at once by a posted brief. We found no word in it of exporting the list of creators. Its partnership guide does mention data export, of notes' data, 90 days from publication by default, with a period you can set. We did not log in, so what the buttons inside do is not something we can tell you.

## Exporting a list

1. Search. `dataxapi call xiaohongshu.pgy.creators.search query=咖啡 view=full --pages 5 --max-spend 0.2 --out creators.json`: 20 creators a page. The result is JSON, which a few lines of code or your AI turn into a CSV or an Excel file.

2. Clean it. The word is matched against what creators write about, and for a word nobody matches the platform still returns loosely related creators, so check `categories`. Across several words, the same creator can turn up again: keep one row per `id`.

3. Go deeper on the shortlist with the PGY creator ID in `id`. Or say to your AI: “Search PGY for creators on 咖啡, 5 pages. Keep those with a video-note rate under 5,000 yuan and over 10,000 followers. For 20 of them, add the last 30 days' figures and their audience, one row a creator.”

## Which column comes from where

The `ext` fields in the search come only with `view=full`. `window` on the metrics takes `30d` or `90d`.

| Endpoint | Columns |
| --- | --- |
| `xiaohongshu.pgy.creators.search` | `id`, `account_id`, `username`, `name`, `location`, `categories`, `subcategories`, `metrics.followers` |
| The same, with `view=full` | `ext.rate_image_note`, `ext.rate_video_note` (in yuan), `ext.sponsored_notes`, `ext.median_reads`, `ext.median_engagements` |
| `xiaohongshu.pgy.creators.metrics` | `notes`, `median_impressions`, `median_reads`, `median_engagements`, `engagement_rate`, `video_completion_rate`, `hundred_like_share`, `thousand_like_share`, `reads_percentile` |
| `xiaohongshu.pgy.creators.audience.get` | `gender`, `age`, `province`, `city`, `interest`, `device`, each segment with its `share`; `measured_at` is the day of the figures |

## What it comes to, and what to know

The first three lines together come to $1.80. The audience gives shares only, with no head counts and no city tier or purchase breakdowns. `id` is the PGY creator ID, not the Xiaohongshu handle; `account_id` is the user ID, for `xiaohongshu.users.notes.list`. A creator's notes with whether each was sponsored are in `xiaohongshu.pgy.creators.notes.list`, at $0.04 a page. It cannot place an order.

| Job | Calls | Comes to |
| --- | --- | --- |
| One word, 5 pages: about 100 creators with rates | 5 × $0.04 | $0.20 |
| The figures of 20 of them | 20 × $0.04 | $0.80 |
| The audience of the same 20 | 20 × $0.04 | $0.80 |
| 10 words, 5 pages each: about 1,000 rows, with repeats | 50 × $0.04 | $2 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator audience profile, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [PGY help: guide to the creator square](https://pgy.xiaohongshu.com/help/detail?id=fcd9c98c29152a7826a676350f63bef9&userType=4)
- [PGY help: partnership guide](https://pgy.xiaohongshu.com/help/detail?id=97e5a307cc23aeefc7295c76926088c6&userType=4)

## Read next

- [Where a Xiaohongshu creator's notes get their traffic: explore, search, following](xiaohongshu-note-traffic-sources.md)
- [Organic and promoted traffic on PGY notes: how to read organic reads alone](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [How to shortlist Xiaohongshu tech and gadget creators in bulk](xiaohongshu-tech-creators.md)
- [How do I export all of a Xiaohongshu creator's notes to Excel?](export-xiaohongshu-creator-notes-excel.md)
- [How do I collect the numbers of many Xiaohongshu notes after a campaign?](collect-xiaohongshu-note-metrics-after-campaign.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/export-xiaohongshu-pgy-creators/
