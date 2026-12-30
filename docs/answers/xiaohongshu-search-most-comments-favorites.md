# How to find the Xiaohongshu notes of the last week with the most comments or saves, videos or image notes alone

1 call, 20 notes a page: xiaohongshu.notes.search with a keyword, sort=most_comments or sort=most_favorites, published_within=week for the last week and type=video or image for one kind, at $0.02 a page. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which values do the parameters take?

Each note has its title, an excerpt, the author, likes, saves, comments and time, and `ext.is_sponsored` marks reported sponsored notes. Many comments often mean debate or people asking where to buy; many saves mean something worth keeping. Both orders together point to topics better than either.

| Parameter | Values |
| --- | --- |
| `sort` | `relevance` (default), `latest`, `popular` (most likes), `most_comments`, `most_favorites` |
| `published_within` | `day`, `week`, `half_year`; none for any time |
| `type` | `video`, `image`; none for both |

## And then?

For the full text and IP location use `xiaohongshu.notes.get`; for what the comments say, `xiaohongshu.notes.comments.list` with `sort=popular` gives the most liked first. Pass `page.next_cursor` back as `cursor` for the next page, each page charged on its own.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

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

> search Xiaohongshu for 露营装备 video notes of the last week, take the top 20 by comments and by saves, merge them and sum up what people ask

## Read next

- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- [How do I get Xiaohongshu data into n8n?](xiaohongshu-n8n.md)
- [Can Xiaohongshu's open platform read notes and comments?](xiaohongshu-open-platform-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-search-most-comments-favorites/
