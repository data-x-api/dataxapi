# How do I collect hit topic ideas on Xiaohongshu in bulk?

1 seed keyword comes to about $0.26 a round: expand it with xiaohongshu.pgy.keywords.related, search 10 of the words with xiaohongshu.notes.search sorted by heat, and add the hot topics of xiaohongshu.trends.list. That is about 200 notes in one table, to pick from by saves and comments. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get the hot topics Xiaohongshu suggests to creators: name and the platform's heat score | [`xiaohongshu.trends.list`](../apis/xiaohongshu/trends/list.md) | $0.02 a call |
| Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 a call |
| Get a Xiaohongshu account by user ID or profile link: name, handle, bio, follower, following and note counts, verification | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Three calls, one table

Start from a word your readers would search. Each call gives a different part of the idea.

| Endpoint | What it gives | Each |
| --- | --- | --- |
| `xiaohongshu.pgy.keywords.related` | About 98 words people search before and after yours, each with its place and search index. `view=full` adds the notes about it and their reads | $0.04 |
| `xiaohongshu.notes.search` | About 20 notes a page with `sort=popular`: title, text, author, likes, saves, comments, shares, images, a link that opens | $0.02 |
| `xiaohongshu.trends.list` | About 20 hot topics Xiaohongshu suggests to creators, with the platform's heat score | $0.02 |

## From the table to a list of ideas

With an AI that has DataXAPI connected, say: “Expand this keyword, search the 10 words closest to my readers sorted by heat, and group the notes by angle. For each angle give the notes, total saves and comments, and 3 titles of my own in that style.” It picks the endpoints and tells you what it spent.

Saves and comments say more than likes: someone who saves a note means to come back to it, and comments show what people still want to know. A round a week for one seed word comes to 4 × $0.26 = $1.04 a month.

## Good to know

Search results have no read counts and no follower counts. To find hits from small accounts, read the author with `xiaohongshu.users.get`, at $0.02, for the notes that made your shortlist. The search index is a score the platform works out, not a number of searches, and it is null for a word the platform gives no figures for. DataXAPI reads public data only.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu trends, $0.02 a call
npx dataxapi call xiaohongshu.trends.list

# Xiaohongshu PGY related keywords, $0.04 a call
npx dataxapi call xiaohongshu.pgy.keywords.related 'keyword=面膜'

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

## Read next

- [My Xiaohongshu scraper keeps getting blocked: what does keeping it up cost against paying per call?](xiaohongshu-scraper-blocked-cost.md)
- [Xiaohongshu trending notes: getting the viral notes by API](xiaohongshu-trending-notes-api.md)
- [How do I look up a Xiaohongshu keyword's search index? Can it be done in bulk?](xiaohongshu-keyword-search-index.md)
- [MediaCrawler gets blocked on Xiaohongshu with status 461: what do I switch to?](mediacrawler-alternative.md)
- [How do I check Xiaohongshu note search rankings in bulk?](xiaohongshu-search-rank-tracking.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-hit-topic-ideas/
