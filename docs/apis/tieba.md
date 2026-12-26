# Baidu Tieba API

Use tieba.posts.search to find threads across forums for $0.0210 per page. Sort by recency or relevance and get titles, excerpts, authors, dates and original links. Use ext.forum_name in the full response to group results by forum.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Baidu Tieba post search | Keyword · `GET /v1/tieba/posts/search` | Post list | $0.0210/call |

Also known as: 百度贴吧, 贴吧, 百度贴吧帖子, tieba posts

## The endpoint for Baidu Tieba, and what each returns

- [Baidu Tieba post search](https://dataxapi.com/apis/tieba/posts/search.md): Search Baidu Tieba threads by keyword, in Tieba's latest or relevance order: title, excerpt, the forum (吧) it is in, when it was posted and last updated, likes and shares, author, link and pictures.

## Endpoints

### Posts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu Tieba post search](https://dataxapi.com/apis/tieba/posts/search.md) | Keyword · `GET /v1/tieba/posts/search` | Post list | $0.0210/call |

## Separating new camping-lantern threads from older ones with recent activity

The first page for 露营灯 (camping lantern) held ten threads and a next-page cursor. Filter on published_at to find new threads. Compare it with ext.updated_at in the full response to spot older threads with recent updates. Deduplicate across pages by thread ID.

Recorded on 2026-12-08. Prices and results change; run it again for today's.

## Read the full thread on Tieba

The text field is a search excerpt and the images may be a subset. Before quoting an author or counting replies, follow the result URL to the original thread on Tieba and record the thread ID and date checked.

Read on 2026-12-26 in the platform's own documents: [Baidu Tieba](https://tieba.baidu.com/)

## Good to know before you call

- **Page sizes**: A list returns 10 to 20 items a page, depending on the endpoint. Every list goes on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own.
- **Fields it cannot give**: 1 of the 1 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Does each result represent one reply?

Each result represents a thread. Count unique thread IDs for the number of threads found. Check replies separately.

### How do I read the next page?

Keep the keyword and sort order, then pass the next cursor back to the same endpoint. Each additional page is billed separately.

### What Baidu Tieba data can I get through the API?

1 endpoint: posts. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Baidu Tieba API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/tieba/posts/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Baidu Tieba API priced?

Per call, no subscription. The endpoint costs $0.0210 a call. You are charged when data comes back; a failed call costs nothing.

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-26 06:23 UTC. Catalog revision bcc5f20474afd972. [HTML version](https://dataxapi.com/apis/tieba/)
