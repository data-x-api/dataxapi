# TikTok video comments API

Get a page of comments on a TikTok video by ID or link, 50 a page: text, commenter, likes, reply count, time posted. Each comment also says the commenter account's country or region. Up to 50 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/tiktok/videos/comments/list`
- ID: `tiktok.videos.comments.list`
- Also known as: tiktok comment list, tiktok comments
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 50 a page, a page, with a cursor for the next
- Returns the standard comment object, the same on every platform
- Need the video ID? [TikTok video search](https://dataxapi.com/apis/tiktok/videos/search/) → `id` · $0.0040 for one call each
- `id` is in the link: `tiktok.com/@nasa/video/<id>`. Or pass the whole link as `url`.
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=tiktok.videos.comments.list&params=%7B%22id%22%3A%227665840565958872333%22%7D)
- In Chinese: [TikTok 视频评论 API](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/)

## What you get

Recorded 2026-10-12 18:45 UTC. Editing inputs does not change this sample. Names are masked. A dash means no value in the sample.

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| Let's go to Andromeda lol.😅… | D… | 1,430 | 37 | 2026-10-08 14:20 |
| but sure lets say that space is… | l… | 297 | 13 | 2026-10-08 18:38 |
| Can’t believe this stuff is maki… | T… | 875 | 4 | 2026-10-08 13:28 |

## Export top TikTok comments and replies for 40 videos to CSV

Give DataXAPI full TikTok video URLs to export top comments, replies and video links to one CSV.

Archive replay, 2026-10-12 UTC. One comment page and one reply page for the selected thread cost $0.0040 at current rates. IDs show the last eight digits.

| Root | ID | Parent | Likes |
| --- | --- | --- | --- |
| 58878750 | 58878750 |  | 1430 |
| 58878750 | 69817874 | 58878750 | 12 |
| 58878750 | 04964374 | 69817874 | 58 |
| 58878750 | 06885650 | 04964374 | 3 |

List comments with `tiktok.videos.comments.list` → pass video `post_id` and comment `id` to `tiktok.comments.replies.list`.

At $0.0020 per comment page and $0.0020 per reply page, the default video costs at most $0.0160 for 2 comment and 6 reply pages.

[Get an API key](https://dataxapi.com/console/keys/), set `DATAXAPI_API_KEY`, save as `recipe.py` and run `python3 recipe.py > threads.csv`.

```python
import csv, json, os, re, sys, time
from decimal import Decimal
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

key = os.environ["DATAXAPI_API_KEY"]
spent = Decimal(0)

def get(path, **params):
    global spent
    url = "https://api.dataxapi.com/v1/" + path + "?" + urlencode(params)
    req = Request(url, headers={"Authorization": "Bearer " + key,
                                "X-Max-Price": "0.002"})
    time.sleep(1.1)
    try:
        with urlopen(req, timeout=150) as response:
            body = json.load(response)
    except HTTPError as e:
        body = json.load(e)
        spent += Decimal(str(body.get("amount") or 0))
        print(path, body.get("code"), body.get("why"), file=sys.stderr)
        e.why = body.get("why")
        raise
    spent += Decimal(str(body["meta"]["billing"]["amount"]))
    return body

def safe(value):
    if isinstance(value, str) and re.match(r"\s*[=+@＝＋－＠-]", value):
        return "'" + value
    return value

def pages(path, limit, **params):
    for _ in range(limit):
        body = get(path, **params)
        yield body["data"]["items"]
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            return
        params["cursor"] = cursor
    print("Page cap:", path, file=sys.stderr)

links = sys.argv[1:] or ["https://www.tiktok.com/@nasa/video/7665840565958872333"]
videos = {}
for link in links:
    match = re.search(r"/video/([0-9]+)", link)
    if not match:
        sys.exit("Use full video URLs: " + link)
    videos[match[1]] = link
if len(videos) > 40:
    sys.exit("Supply up to 40 videos")

def export(vid, link, main, replies):
    def write(out, c, root):
        out.writerow([safe(link), vid, root, c["id"], c.get("parent_id"),
                      (c.get("metrics") or {}).get("likes"), safe(c.get("text"))])

    top = {}
    for batch in pages("tiktok/videos/comments/list", 2, id=vid):
        top.update((c["id"], c) for c in batch)
    def likes(c):
        return (c.get("metrics") or {}).get("likes") or 0
    roots = sorted(top.values(), key=likes, reverse=True)[:3]
    seen = set()
    for c in roots:
        write(main, c, c["id"])
        if (c.get("metrics") or {}).get("comments") == 0:
            continue
        for batch in pages("tiktok/comments/replies/list", 2,
                           post_id=vid, id=c["id"]):
            for r in batch:
                if r["id"] not in seen:
                    write(replies, r, c["id"])
                    seen.add(r["id"])

header = ["url", "video", "root", "id", "parent", "likes", "text"]
out = csv.writer(sys.stdout)
out.writerow(header)
for vid, link in videos.items():
    export(vid, link, out, out)
print("USD", spent, file=sys.stderr)
```

```bash
curl -sS -G 'https://api.dataxapi.com/v1/tiktok/videos/comments/list' \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'url=https://www.tiktok.com/@nasa/video/7665840565958872333'
```

Pass up to 40 quoted URLs after `recipe.py` for at most $0.64. Deduplicate by the number after `/video/`. Read two pages per video, deduplicate by comment ID and select the three most liked in this sample. Skip this approach for an exhaustive ranking.

Skip zero replies and read up to two pages per thread. Top-level rows have matching `root` and `id`. Restart at page one and append only new (video, id) pairs to include fresh replies on older threads. Threads can drop out of the top three.

Keep the original parameters and pass `page.next_cursor` as `cursor`. Stop at the end or the cap. Import ID columns as text.

Run locally with Python 3.9 or later. No platform login is needed. Without arguments the script uses the sample input. The separate curl example makes just the first request and is billed separately.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | Video ID, a string of digits. Example: `7665840565958872333`. |
| `url` | text | give exactly one of `id`, `url` | Link to the video, pasted as it is: the https://www.tiktok.com/@handle/video/… web link, the www.tiktok.com/t/… or vm.tiktok.com short link the app copies, or a whole share text with one of these in it. A short link is opened once to see which video it leads to. Example: `https://www.tiktok.com/@nasa/video/7665840565958872333`. Full link: `https://www.tiktok.com/@nasa/video/7665840565958872333`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 50) pages, at most 2, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of comment objects. Stable: fields are only ever added.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID. | `compact` | Yes |
| `url` | link | Link that opens the comment. | `compact` | The platform has none |
| `text` | text | Text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `published_at` | time | When it was posted. | `compact` | Yes |
| `author` | object | Commenter. | `compact` | Yes |
| `author.id` | text | Commenter's account ID. | `compact` | Yes |
| `author.username` | text | Commenter's handle. | `compact` | Yes |
| `author.name` | text | Commenter's display name. | `compact` | Yes |
| `author.avatar_url` | link | Commenter's avatar. | `standard` | Yes |
| `metrics` | object | Engagement counts. | `compact` | Yes |
| `metrics.likes` | integer | Likes. | `compact` | Yes |
| `metrics.comments` | integer | Replies. | `compact` | Yes |
| `post_id` | text | ID of the post it is under. | `compact` | Yes |
| `parent_id` | text | ID of the comment it replies to directly; null for a top-level comment. | `compact` | Yes |
| `root_id` | text | ID of the top-level comment of its thread; null for a top-level comment. | `compact` | Yes |
| `ext.region` | text | The country or region the platform keeps for the commenter's account, as a two-letter code. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 314 B, `standard` 632 B, `full` 654 B (measured on the response recorded 2026-10-12 18:45 UTC).

## Paging

50 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 2, each charged as one call ($0.002), so at most $0.004.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 2 pages: $0.0040 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A video that does not exist cannot be told from a video without comments: both return an empty result, not a 404.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | No | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 400 | `cursor_invalid` | The cursor does not exist | No | No |
| 400 | `cursor_mismatch` | The cursor was issued for another endpoint or other parameters | No | After a fix |
| 401 | `unauthorized` | No credential was sent, or it is invalid, disabled or expired | No | No |
| 402 | `insufficient_balance` | The balance is too low | No | After a fix |
| 402 | `key_budget_exceeded` | This key's spending limit does not cover the call | No | After a fix |
| 402 | `run_budget_exceeded` | This run's amount or call limit does not cover the call | No | No |
| 403 | `account_suspended` | The account is suspended | No | No |
| 403 | `forbidden` | This credential may not use that option | No | No |
| 403 | `key_scope_denied` | This key may not call this endpoint | No | No |
| 404 | `run_not_found` | No run under this run ID | No | No |
| 409 | `call_in_progress` | The call under this idempotency key is still running; ask again with the same key shortly | No | With the same idempotency key |
| 409 | `idempotency_conflict` | This idempotency key was used for a different request | No | After a fix |
| 410 | `cursor_expired` | The cursor expired; start again from the first page | No | No |
| 410 | `run_expired` | This run has expired and starts no more calls | No | No |
| 429 | `rate_limited` | Too many requests, or too many calls in progress | No | Yes |
| 429 | `cost_cap_exceeded` | This account's allowance for today is used up | No | Yes |
| 429 | `uncharged_cost_limit` | Too many of this account's calls today returned nothing and were not charged; endpoints of this kind can be called again tomorrow (UTC) | No | Yes |
| 500 | `settlement_unknown` | Whether this call settled is not known; ask again with the same idempotency key, or look it up by request ID | Unknown: look the call up | With the same idempotency key |
| 500 | `internal_error` | The service failed | No | Yes |
| 502 | `upstream_failed` | No result came back this time and nothing was charged; retry shortly | No | Yes |
| 502 | `cursor_unavailable` | This cursor is unavailable just now; retry later or start again from the first page | No | Yes |
| 503 | `upstream_busy` | Busy just now; retry shortly | No | Yes |
| 503 | `capability_paused` | This endpoint is paused | No | Yes |
| 503 | `overloaded` | The service is busy; retry shortly | No | Yes |
| 504 | `timeout` | The data did not arrive in time; retry with the same idempotency key | No | Yes |

[All error codes](https://dataxapi.com/docs/errors/)

## Request

The key is read from the environment; no key is ever written into a page.

### cURL

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/videos/comments/list" \
  --data-urlencode "id=7665840565958872333" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.comments.list(id="7665840565958872333")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.videos.comments.list({ id: "7665840565958872333" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call tiktok.videos.comments.list id=7665840565958872333
```

### MCP

```json
{
  "mcpServers": {
    "dataxapi": {
      "type": "http",
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer ${DATAXAPI_API_KEY}"
      }
    }
  }
}
```

Add this to your MCP client, then ask your agent to call `tiktok.videos.comments.list`.

## Responses

### 200

From a response recorded 2026-10-12 18:45 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 31.3 KB in the standard view (15.8 KB compact, 32.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "49a9388e-860b-401b-9189-91392b4dbe4c",
  "data": {
    "items": [
      {
        "id": "7249404573671997643",
        "text": "Finally someone explains it properly.",
        "published_at": "2026-10-08T14:20:19.000Z",
        "author": {
          "id": "6405221235864634600",
          "username": "northside_coffee",
          "name": "Leo Park",
          "avatar_url": "https://p16-sign-va.tiktokcdn.com/tos-maliva-avt-0068/b53b29284ec746c5795e~c5_100x100.jpeg"
        },
        "metrics": { "likes": 1430, "comments": 37 },
        "post_id": "7314577132464284710",
        "parent_id": null,
        "root_id": null
      },
      // … 49 more
    ]
  },
  "page": {
    "next_cursor": "c1.ILIjF_oJ0LYoN_N-5Pz5rAlsEbq5IITvnA7EL4Hr",
    "cursor_expires_at": "2026-10-12T19:45:47.000Z",
    "has_more": true,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.videos.comments.list",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:45:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "url": "platform" },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### Empty

From a response recorded 2026-10-12 18:45 UTC. The request ID and balance are made up.

Size as sent: 426 B in the standard view (426 B compact, 426 B full).

```jsonc
{
  "code": "ok",
  "request_id": "265f53b4-1def-41f1-8395-9f54052fa614",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.videos.comments.list",
    "result_status": "empty",
    "fetched_at": "2026-10-12T18:45:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "url": "platform" },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "cc01e878-32c9-43a8-9bd6-93a79068f854",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of id, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "d085a2ef-0e83-41a8-9937-869728b9abb9",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.002",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.002). Top up at top_up_url: $10 at least, about 5,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.002）。到 top_up_url 充值：最低 $10，按这次的价格约够 5,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "a4b4377f-9b17-45db-a90f-243425b53ee2",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

This recorded response is 89k tokens as the platform's own JSON, 12k as DataXAPI's JSON, and 5,335 as an AI reads it through DataXAPI's MCP server: 94% fewer (counted 2026-11-06).

[This example as a JSON file](https://dataxapi.com/apis/tiktok/videos/comments/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `tiktok.videos.comments.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/tiktok/videos/comments/list.md and help me use the DataXAPI endpoint tiktok.videos.comments.list (TikTok video comments).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fvideos%2Fcomments%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.videos.comments.list%20%28TikTok%20video%20comments%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fvideos%2Fcomments%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.videos.comments.list%20%28TikTok%20video%20comments%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Kuaishou video comments](https://dataxapi.com/apis/kuaishou/videos/comments/list/), [Facebook post comments](https://dataxapi.com/apis/facebook/posts/comments/list/), [Instagram post comments](https://dataxapi.com/apis/instagram/posts/comments/list/), [Weibo post comments](https://dataxapi.com/apis/weibo/posts/comments/list/), [X post replies](https://dataxapi.com/apis/x/posts/replies/list/), [Xiaohongshu note comments](https://dataxapi.com/apis/xiaohongshu/notes/comments/list/), [YouTube video comments](https://dataxapi.com/apis/youtube/videos/comments/list/), [WeChat Channels video comments](https://dataxapi.com/apis/wechat_channels/videos/comments/list/), [Reddit post comments](https://dataxapi.com/apis/reddit/posts/comments/list/), [Zhihu answer comments](https://dataxapi.com/apis/zhihu/answers/comments/list/)

TikTok endpoints: [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search/), [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search/), [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get/), [TikTok comment replies](https://dataxapi.com/apis/tiktok/comments/replies/list/), [TikTok hashtag videos](https://dataxapi.com/apis/tiktok/hashtags/videos/list/), [TikTok user profile](https://dataxapi.com/apis/tiktok/users/get/), [TikTok user search](https://dataxapi.com/apis/tiktok/users/search/), [TikTok user videos](https://dataxapi.com/apis/tiktok/users/videos/list/), [TikTok video comments](https://dataxapi.com/apis/tiktok/videos/comments/list/), [TikTok video detail](https://dataxapi.com/apis/tiktok/videos/get/), [TikTok video search](https://dataxapi.com/apis/tiktok/videos/search/), [TikTok video transcript](https://dataxapi.com/apis/tiktok/videos/transcript/get/), [TikTok user followers](https://dataxapi.com/apis/tiktok/users/followers/list/), [TikTok trending hashtags](https://dataxapi.com/apis/tiktok/trends/list/), [TikTok user following](https://dataxapi.com/apis/tiktok/users/following/list/), [TikTok For You feed sample](https://dataxapi.com/apis/tiktok/videos/trending/), [TikTok sound detail](https://dataxapi.com/apis/tiktok/music/get/), [TikTok sound videos](https://dataxapi.com/apis/tiktok/music/videos/list/), [TikTok video downloader, no watermark](https://dataxapi.com/apis/tiktok/videos/media/get/), [TikTok audience by country](https://dataxapi.com/apis/tiktok/users/audience/metrics/), [TikTok account region](https://dataxapi.com/apis/tiktok/users/region/get/), [TikTok hashtag ranking snapshots](https://dataxapi.com/apis/tiktok/trends/history/list/)

TikTok Creative Center endpoints: [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get/), [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics/), [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get/), [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/), [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/), [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search/)

TikTok Shop endpoints: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [TikTok Shop categories](https://dataxapi.com/apis/tiktok/shop/categories/list/), [TikTok Shop category products](https://dataxapi.com/apis/tiktok/shop/categories/products/list/), [TikTok Shop creator sales](https://dataxapi.com/apis/tiktok/shop/creators/get/), [TikTok Shop creator showcase](https://dataxapi.com/apis/tiktok/shop/creators/products/list/), [TikTok Shop keyword suggestions](https://dataxapi.com/apis/tiktok/shop/keywords/related/), [TikTok Shop variant prices](https://dataxapi.com/apis/tiktok/shop/products/skus/list/), [TikTok Shop best sellers](https://dataxapi.com/apis/tiktok/shop/products/trending/)

How-to guides and answers: [How to get TikTok comments with Python](https://dataxapi.com/guides/tiktok-comments-python/), [Can ChatGPT read TikTok?](https://dataxapi.com/answers/can-chatgpt-read-tiktok/), [How do I export TikTok comments to CSV? (2026)](https://dataxapi.com/answers/export-tiktok-comments-csv/), [TikTok API for AI agents and LLMs: fewer tokens, called from Claude and Cursor (2026)](https://dataxapi.com/answers/tiktok-api-for-ai-agents/)

Skills that use this endpoint: [Comments and word of mouth](https://dataxapi.com/skills/comments/)

Related: [All TikTok endpoints](https://dataxapi.com/apis/tiktok/), [Social media data](https://dataxapi.com/categories/social/), [The same thing on 13 platforms, side by side](https://dataxapi.com/roles/posts-comments-list/), [The comment object's fields](https://dataxapi.com/docs/objects/comment/)

## Questions

### How much does the TikTok video comments API cost?

$0.0020 per call. The most one call (one page) can cost is $0.0020. With limit, one request is at most 2 pages, $0.0040.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

50 items a page. The page size is the platform's; with limit one request gets several pages, at most 2, each charged as one call ($0.002), so at most $0.004. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### What happens if the object does not exist?

A video that does not exist cannot be told from a video without comments: both return an empty result, not a 404.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/tiktok/videos/comments/list/)
