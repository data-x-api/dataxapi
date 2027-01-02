# Toutiao API

7 endpoints read Toutiao: posts, users, comments, trends. From $0.0020 a call. No Toutiao login and no cookie; a failed call is free.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Toutiao post search | Keyword · `GET /v1/toutiao/posts/search` | Post list | $0.0300/call |
| Toutiao account profile | User ID · `GET /v1/toutiao/users/get` | Account | $0.0300/call |
| Toutiao comments | Post ID · `GET /v1/toutiao/posts/comments/list` | Comment list | $0.0020/call |
| Toutiao hot list | No input · `GET /v1/toutiao/trends/list` | Trend list | $0.0300/call |

Also known as: 今日头条, 头条, 头条号, jinritoutiao, toutiao.com, 今日头条号

## The 7 endpoints for Toutiao, and what each returns

- [Toutiao post search](https://dataxapi.com/apis/toutiao/posts/search.md): Search Toutiao articles and videos by keyword: title, excerpt, time posted, reads, likes, comments, author and cover; a result's ID goes straight to the post and comment endpoints.
- [Toutiao post details](https://dataxapi.com/apis/toutiao/posts/get.md): Get one Toutiao article, video or micro post by its ID: whole text, pictures, cover, author, time posted, and reads, likes, comments, shares and saves; a video also gives where it plays from and its length.
- [Toutiao comments](https://dataxapi.com/apis/toutiao/posts/comments/list.md): Get a page of the comments under a Toutiao article, video or micro post by its ID, in the comment section's order: text, commenter, likes, reply count, time posted and IP location; a comment's ID goes on to its replies.
- [Toutiao comment replies](https://dataxapi.com/apis/toutiao/comments/replies/list.md): Get a page of the replies under a Toutiao comment by the comment's ID: text, replier, likes, time posted and IP location.
- [Toutiao account profile](https://dataxapi.com/apis/toutiao/users/get.md): Get a Toutiao account's profile by its ID: name, bio, avatar, verification and what it says, IP location, follower, following and like counts.
- [Toutiao account posts](https://dataxapi.com/apis/toutiao/users/posts/list.md): Get a page of the articles, videos and micro posts a Toutiao account published, in its profile's order (a pinned post may come first), or of one kind: whole text, pictures, cover, reads, likes, comments, whether pinned; a video also gives where it plays from and its length.
- [Toutiao hot list](https://dataxapi.com/apis/toutiao/trends/list.md): Get Toutiao's hot list, 50 entries in one call in the list's order: rank, title, heat score, category, a label (an interpretation or a rumour check, say), picture and link.

## Endpoints

### Posts (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao post search](https://dataxapi.com/apis/toutiao/posts/search.md) | Keyword · `GET /v1/toutiao/posts/search` | Post list | $0.0300/call |
| [Toutiao post details](https://dataxapi.com/apis/toutiao/posts/get.md) | Post ID · `GET /v1/toutiao/posts/get` | Post | $0.0300/call |
| [Toutiao comments](https://dataxapi.com/apis/toutiao/posts/comments/list.md) | Post ID · `GET /v1/toutiao/posts/comments/list` | Comment list | $0.0020/call |

### Users (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao account profile](https://dataxapi.com/apis/toutiao/users/get.md) | User ID · `GET /v1/toutiao/users/get` | Account | $0.0300/call |
| [Toutiao account posts](https://dataxapi.com/apis/toutiao/users/posts/list.md) | User ID · `GET /v1/toutiao/users/posts/list` | Post list | $0.0300/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao comment replies](https://dataxapi.com/apis/toutiao/comments/replies/list.md) | Comment ID · `GET /v1/toutiao/comments/replies/list` | Comment list | $0.0300/call |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao hot list](https://dataxapi.com/apis/toutiao/trends/list.md) | No input · `GET /v1/toutiao/trends/list` | Trend list | $0.0300/call |

## Good to know before you call

- **Page sizes**: A list returns 5 to 50 items a page, depending on the endpoint. 4 of the 5 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 6 of the 7 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.
- **A missing object that reads as empty**: Toutiao comments, Toutiao comment replies: an object that does not exist cannot be told from one with nothing under it, so the answer is an empty result, not a 404.
- **Snapshots**: Toutiao hot list: a board is a snapshot refreshed every 10 minutes, and `meta.fetched_at` says when it was taken.

## When a call does not return what you expected

- **One ID for articles, videos and micro posts**: An article, a video and a micro post (微头条) each have a page named by a number: toutiao.com/article/…, /video/… and /w/…. That number is the post's ID, and the post and comment endpoints take it whatever the kind.
- **The account ID is the number in the profile link**: An account is named by the number after toutiao.com/c/user/. A profile link that carries a token instead (starting with MS4w) is not taken: take the author's id from a search result, a post or a comment.
- **A search gives excerpts**: A search result's text is the excerpt the search shows, about 8 results a page; get the whole text of one from the post endpoint with its id.
- **Profile counts over 10,000 are rounded**: Followers, following and likes of 10,000 and over are the profile's rounded figures (2537万 is 25,370,000) and are marked in approximate. A post's reads, likes and comments are given as the platform counts them, not rounded; an account's post list gives no reads for a micro post.
- **Comments, then replies**: The comment endpoint gives top-level comments, 20 a page, each with its reply count; read the replies of one with the reply endpoint, by the comment's id.

## Questions

### What Toutiao data can I get through the API?

7 endpoints: posts, users, comments, trends. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Toutiao API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/toutiao/posts/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Toutiao API priced?

Per call, no subscription. From $0.0020 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

### Do I need a Toutiao account or a cookie?

No. One DataXAPI key is all you hold: no Toutiao login, no cookie, no device to keep alive. The endpoints return publicly visible data only.

### Is the data live?

A call fetches from Toutiao at that moment, and `meta.fetched_at` says when. Toutiao hot list: a board is a snapshot refreshed every 10 minutes. A result is kept for 24 hours, so a retry with the same `Idempotency-Key` is not charged again.

### What happens when Toutiao changes something?

A call that fails is not charged, whatever the reason. An endpoint that is paused answers `capability_paused`, also free, and `GET /v1/catalog/status` says what is up right now.

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/toutiao/)
