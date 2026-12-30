# WeChat Official Account articles API

Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published. Each also says whether it was the lead article or one below, its format and cover. The page's articles tab by default; its videos or pictures tab when asked. About 10 items a call, 80 at most; $0.0200 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list`
- ID: `wechat_mp.accounts.articles.list`
- Also known as: wechat mp article list, Official Account posts
- Price: $0.0200 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 80 a page, a page, with a cursor for the next
- Returns the standard post object, the same on every platform
- Need the account ID? [WeChat Official Account live search](https://dataxapi.com/apis/wechat/accounts/search/) → `id` · $0.0400 for one call each
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=wechat_mp.accounts.articles.list&params=%7B%22id%22%3A%22gh_13c97ab93ce8%22%7D)
- In Chinese: [微信公众号文章列表 API](https://dataxapi.com/zh/apis/wechat_mp/accounts/articles/list/)

## What you get

Recorded 2026-10-12 19:02 UTC. Editing inputs does not change this sample. Names are masked. A dash means no value in the sample.

| Title or text | Article link (masked) | Author | Posted (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

## Track ten public WeChat accounts and append only new articles

Give DataXAPI up to ten WeChat Official Account IDs to append new article dates, titles and links to `articles.csv`.

Archive replay, 2026-10-12 UTC. The first page for one account added 10 articles at a current cost of $0.0200. Three rows shown.

| ID suffix | Date | Title excerpt |
| --- | --- | --- |
| 2667039145_1 | 2026-10-12 | 【夜读】人生只有一次，请 |
| 2667039128_1 | 2026-10-12 | 食品保质期≠保存期！过期 |
| 2667039115_1 | 2026-10-12 | 沉迷短剧刷走巨款，老年人 |

List posts with `wechat_mp.accounts.articles.list` → compare each article `id` with the CSV and append unseen rows.

At $0.0200 per page, the default account takes one page initially and up to three on reruns, at most $0.0600.

[Get an API key](https://dataxapi.com/console/keys/), set `DATAXAPI_API_KEY`, save as `recipe.py` and run `python3 recipe.py gh_13c97ab93ce8`.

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
                                "X-Max-Price": "0.02"})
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

accounts = list(dict.fromkeys(sys.argv[1:] or ["gh_13c97ab93ce8"]))
if len(accounts) > 10 or any(not re.fullmatch(r"gh_[a-zA-Z0-9_-]+", a)
                             for a in accounts):
    sys.exit("Supply up to ten gh_ IDs")
path = "articles.csv"
seen = set()
if os.path.exists(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        seen.update(r["article_id"] for r in csv.DictReader(f))
with open(path, "a", encoding="utf-8-sig", newline="") as f:
    out = csv.writer(f)
    if f.tell() == 0:
        out.writerow(["article_id", "account", "published_at", "title", "url"])
    old = seen.copy()
    for account in accounts:
        for batch in pages("wechat_mp/accounts/articles/list", 3, id=account):
            for a in batch:
                if a["id"] not in seen:
                    out.writerow([a["id"], account, a["published_at"],
                                  safe(a["title"]), a["url"]])
                    seen.add(a["id"])
            if not old or (batch and all(a["id"] in old for a in batch)):
                break
print("New articles:", len(seen - old))
print("USD", spent, file=sys.stderr)
```

```bash
curl -sS -G 'https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list' \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -d id=gh_13c97ab93ce8
```

To skip maintaining a script, use `social-media-monitor` 1.1.0 and its `only-new` command to export new articles.

Separate `gh_` IDs with spaces. With ten known IDs, allow $0.20 initially and up to $0.60 on reruns. Name searches are separate.

Each article `id` combines `__biz`, `mid` and `idx` from the long link, keeping articles in one push distinct. Deduplicate by that ID. Use `url` to fetch an article.

Cursors expire in one hour. Rerun in the same folder from page one and stop at a full page of known IDs. A `Page cap` warning means a gap is possible. Backfill long gaps separately.

Keep the original parameters and pass `page.next_cursor` as `cursor`. Stop at the end or the cap. Import ID columns as text.

Run locally with Python 3.9 or later. No platform login is needed. Without arguments the script uses the sample input. The separate curl example makes just the first request and is billed separately.

## Tested: a page is about 10 posts, not 10 articles

From December 1 to 23, 2026 we called this 514 times for 286 Official Accounts. In 474 of them the answer held exactly 10 posts, and an account can send several articles in one post, all of which come with it. So the articles on a page depend on how many the account sends at once: 249 answers held exactly 10, 119 held more than 20, and the most was 80. Three pages, each of 10 posts:

| Kind of account | Articles on the page | Days covered |
| --- | --- | --- |
| One that sends 8 articles at a time | 80 | Dec 12 to Dec 21 |
| A technology news account | 36 | Dec 19 to Dec 23 |
| A business news account | 12 | Dec 13 to Dec 20 |

Reckon cost by posts, not by articles: an account that posts once a day has 365 posts a year, about 37 pages, or $0.74 by its original ID.

To follow an account, read the first page every day and stop at an article you already have; if you reach none, take one more page, then drop repeats by `id`. That way little is missed even from a news account that posts many times a day.

For the lead articles only, add `view=full` and keep those whose `ext.position` is 1.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | The account's original ID, mostly starting with gh_ but not always. The account's name in Chinese works too: we look up its ID with wechat.accounts.search first, charged as one more call. Example: `gh_13c97ab93ce8`. |
| `tab` | text |  | Which tab of the account's page: articles (the default), videos or pictures. Values: `articles` (default), `videos`, `images`. Example: `articles`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 10) pages, at most 10, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of post objects. Stable: fields are only ever added.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the get endpoint. On this platform: Made of the __biz, mid and idx of the article's long link; an article is fetched by its url, not by this. | `compact` | Yes |
| `url` | link | Link that opens the post. | `compact` | Yes |
| `type` | text | Content format. Values: `video`, `image`, `text`, `article`. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `text` | text | Body text. On this platform: The article's digest, not its whole text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `lang` | text | Language of the text. | `standard` | Not provided here |
| `published_at` | time | When it was published. | `compact` | Yes |
| `author` | object | Author. | `compact` | Yes |
| `author.id` | text | Author's account ID. | `compact` | Yes |
| `author.username` | text | Author's handle. | `compact` | Not provided here |
| `author.name` | text | Author's display name. | `compact` | Not provided here |
| `author.avatar_url` | link | Author's avatar. | `standard` | Not provided here |
| `author.verified` | yes/no | Whether the author is verified. | `standard` | Not provided here |
| `author.followers` | integer | Author's follower count. | `standard` | Not provided here |
| `metrics` | object | Engagement counts. | `compact` | Not provided here |
| `metrics.likes` | integer | Likes. | `compact` | Not provided here |
| `metrics.comments` | integer | Comments. | `compact` | Not provided here |
| `metrics.shares` | integer | Shares. | `compact` | Not provided here |
| `metrics.favorites` | integer | Saves. | `compact` | Not provided here |
| `metrics.views` | integer | Views. | `compact` | Not provided here |
| `metrics.reposts` | integer | Reposts. | `compact` | Not provided here |
| `images` | list of link | Image addresses. | `standard` | Not provided here |
| `hashtags` | list of text | Hashtags, without the #. | `standard` | The platform has none |
| `mentions` | list of object | Accounts mentioned in the text. | `standard` | The platform has none |
| `mentions[].id` | text | Account ID. | `standard` | The platform has none |
| `mentions[].username` | text | Handle. | `standard` | The platform has none |
| `mentions[].name` | text | Display name. | `standard` | The platform has none |
| `is_pinned` | yes/no | Whether the author pinned it. | `standard` | Not provided here |
| `post_id` | text | ID of the thread's root post when this is a reply; otherwise null. | `compact` | The platform has none |
| `parent_id` | text | ID of the item it replies to directly; otherwise null. | `compact` | The platform has none |
| `root_id` | text | ID of the first-level reply its thread hangs under. | `compact` | The platform has none |
| `ext.position` | integer | Its place in the push it went out in: 1 is the lead article, 2 and on the ones below it. | `full` | Yes |
| `ext.content_type` | text | The account's own content format: article (text and pictures), video, audio, images (a picture post), text (words only) or repost. Values: `article`, `video`, `audio`, `images`, `text`, `repost`. | `full` | Yes |
| `ext.cover_url` | link | Cover image. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 443 B, `standard` 443 B, `full` 675 B (measured on the response recorded 2026-10-12 19:02 UTC).

## Paging

About 10 items a page, 80 at most. The page size is the platform's; with `limit` one request gets several pages, at most 10, each charged as one call ($0.02), so at most $0.2.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

A page is the articles of about 10 pushes: about 10 for an account that sends one at a time, up to 80 for one that sends eight.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0200, once per call |
| Each further page | charged as a call of its own |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0200 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 10 pages: $0.2 at most; with `X-Max-Price`, only the pages it covers |
| Called by name | one lookup more: `wechat.accounts.search`, $0.0200 now; with it, $0.0400 at most a call, which `X-Max-Price` has to cover |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

The answer is 404 `not_found` and nothing is charged. `reason` says which: `not_found` (it does not exist) or `private_or_deleted`.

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
| 404 | `not_found` | The object does not exist, is private or was deleted | No | No |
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
curl -G "https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list" \
  --data-urlencode "id=gh_13c97ab93ce8" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.accounts.articles.list(id="gh_13c97ab93ce8")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.wechat_mp.accounts.articles.list({ id: "gh_13c97ab93ce8" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call wechat_mp.accounts.articles.list id=gh_13c97ab93ce8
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

Add this to your MCP client, then ask your agent to call `wechat_mp.accounts.articles.list`.

## Responses

### 200

From a response recorded 2026-10-12 19:02 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 5.1 KB in the standard view (5.1 KB compact, 7.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "882b7d3d-9a50-48d1-ba28-513bec440e40",
  "data": {
    "items": [
      {
        "id": "2651350693_1",
        "url": "https://mp.weixin.qq.com/s/yEmemDFnwYkjLklz1HGeGz",
        "type": "article",
        "title": "实测一个月周末露营，结论有点意外",
        "text": null,
        "published_at": "2026-10-12T13:35:48.000Z",
        "author": { "id": "gh_baa95f56a86c" }
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": "c1.c3D9oI16A0J5E0SMD5JU_mAesJzXbexIUP2nOHbv",
    "cursor_expires_at": "2026-10-12T20:02:58.000Z",
    "has_more": true,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.accounts.articles.list",
    "result_status": "complete",
    "fetched_at": "2026-10-12T19:02:58.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "lang": "capability",
      "author.username": "capability",
      "author.name": "capability",
      "author.avatar_url": "capability",
      "author.verified": "capability",
      "author.followers": "capability",
      "metrics": "capability",
      "images": "capability",
      "hashtags": "platform",
      "mentions": "platform",
      "is_pinned": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform"
    },
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

### Empty

From a recording of 2026-10-12 19:02 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 767 B in the standard view (767 B compact, 767 B full).

```jsonc
{
  "code": "ok",
  "request_id": "7bd903f3-0251-4903-a82d-de4161cfbe16",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.accounts.articles.list",
    "result_status": "empty",
    "fetched_at": "2026-10-12T19:02:58.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "lang": "capability",
      "author.username": "capability",
      "author.name": "capability",
      "author.avatar_url": "capability",
      "author.verified": "capability",
      "author.followers": "capability",
      "metrics": "capability",
      "images": "capability",
      "hashtags": "platform",
      "mentions": "platform",
      "is_pinned": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform"
    },
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "8458a31c-e4af-4e8b-8813-ef110ece2023",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["id is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "a53ebd95-b3d7-4f45-83c5-580b6ca33adb",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.02",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.02). Top up at top_up_url: $10 at least, about 500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.02）。到 top_up_url 充值：最低 $10，按这次的价格约够 500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "712bb98d-6f4d-4d4f-8242-bc7e46685440",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": false,
  "retry": "no",
  "retry_after_seconds": null,
  "param": null,
  "reason": "not_found",
  "docs_url": "https://dataxapi.com/docs/errors#not_found"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "ba96a49b-de33-4705-8e24-080691329d26",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/wechat_mp/accounts/articles/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `wechat_mp.accounts.articles.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/wechat_mp/accounts/articles/list.md and help me use the DataXAPI endpoint wechat_mp.accounts.articles.list (WeChat Official Account articles).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fwechat_mp%2Faccounts%2Farticles%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20wechat_mp.accounts.articles.list%20%28WeChat%20Official%20Account%20articles%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fwechat_mp%2Faccounts%2Farticles%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20wechat_mp.accounts.articles.list%20%28WeChat%20Official%20Account%20articles%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Kuaishou user videos](https://dataxapi.com/apis/kuaishou/users/videos/list/), [Telegram channel messages](https://dataxapi.com/apis/telegram/channels/messages/list/), [Facebook page posts](https://dataxapi.com/apis/facebook/pages/posts/list/), [LinkedIn company posts](https://dataxapi.com/apis/linkedin/companies/posts/list/), [Threads user posts](https://dataxapi.com/apis/threads/users/posts/list/), [Instagram user posts](https://dataxapi.com/apis/instagram/users/posts/list/), [TikTok user videos](https://dataxapi.com/apis/tiktok/users/videos/list/), [Weibo user posts](https://dataxapi.com/apis/weibo/users/posts/list/), [X user posts](https://dataxapi.com/apis/x/users/posts/list/), [Xiaohongshu user notes](https://dataxapi.com/apis/xiaohongshu/users/notes/list/), [YouTube channel videos](https://dataxapi.com/apis/youtube/channels/videos/list/), [WeChat Channels account videos](https://dataxapi.com/apis/wechat_channels/users/videos/list/), [WeChat Channels account videos (backup)](https://dataxapi.com/apis/wechat_channels/backup/users/videos/list/), [Reddit user posts](https://dataxapi.com/apis/reddit/users/posts/list/), [Zhihu user answers](https://dataxapi.com/apis/zhihu/users/answers/list/), [Zhihu user articles](https://dataxapi.com/apis/zhihu/users/articles/list/), [Zhihu user pins](https://dataxapi.com/apis/zhihu/users/pins/list/), [Bilibili user videos (backup)](https://dataxapi.com/apis/bilibili/backup/users/videos/list/), [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/)

WeChat Official Accounts endpoints: [WeChat Official Account articles](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/), [WeChat Official Account profile](https://dataxapi.com/apis/wechat_mp/accounts/get/), [WeChat Official Account article comments](https://dataxapi.com/apis/wechat_mp/articles/comments/list/), [WeChat Official Account article detail](https://dataxapi.com/apis/wechat_mp/articles/get/), [WeChat Official Account article with its stats](https://dataxapi.com/apis/wechat_mp/articles/full/get/), [WeChat Official Account low-follower viral articles](https://dataxapi.com/apis/wechat_mp/articles/trending/), [WeChat Official Account article stats](https://dataxapi.com/apis/wechat_mp/articles/metrics/), [WeChat Official Account comment replies](https://dataxapi.com/apis/wechat_mp/comments/replies/list/), [WeChat Official Account name search](https://dataxapi.com/apis/wechat_mp/accounts/search/), [WeChat Official Account owner](https://dataxapi.com/apis/wechat_mp/accounts/owner/get/), [WeChat Official Account 100k+ article ranking](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list/)

How-to guides and answers: [How to list a WeChat Official Account's past articles](https://dataxapi.com/guides/wechat-official-account-articles/), [How to get WeChat Official Account article reads and likes](https://dataxapi.com/guides/wechat-article-reads-and-likes/), [Is there an API for WeChat Official Account articles?](https://dataxapi.com/answers/is-there-an-api-for-wechat-official-account-articles/), [What is __biz in a WeChat article link?](https://dataxapi.com/answers/wechat-official-account-biz/), [What do mid, idx and sn mean in a WeChat article link?](https://dataxapi.com/answers/wechat-article-link-mid-idx-sn/), [What is a WeChat Official Account's original ID (gh_)?](https://dataxapi.com/answers/wechat-official-account-original-id/)

Skills that use this endpoint: [Competitor account monitoring](https://dataxapi.com/skills/competitors/), [Account check-up](https://dataxapi.com/skills/account-audit/)

Related: [All WeChat Official Accounts endpoints](https://dataxapi.com/apis/wechat_mp/), [Social media data](https://dataxapi.com/categories/social/), [The same thing on 17 platforms, side by side](https://dataxapi.com/roles/accounts-posts-list/), [The post object's fields](https://dataxapi.com/docs/objects/post/)

## Questions

### How much does the WeChat Official Account articles API cost?

$0.0200 per call. The most one call (one page) can cost is $0.0200. With limit, one request is at most 10 pages, $0.2.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### How many items does one call return, and how do I get the next page?

About 10 items a page, 80 at most. The page size is the platform's; with limit one request gets several pages, at most 10, each charged as one call ($0.02), so at most $0.2. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/)
