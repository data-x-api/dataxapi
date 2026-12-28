# WeChat Official Account articles API in Python: history and reads (third-party)

WeChat's own Official Account API works only on your own account, and from July 2025 individual and unverified accounts lose even the list of published articles; there is no endpoint for reading another account. To read any account's articles and reads, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 5 calls at the first endpoint’s price. 3 endpoints do it: WeChat Official Account live search → WeChat Official Account articles → WeChat Official Account article stats. The worked example below is 34 calls and costs $0.68 in all; a failed call is not charged.

Find an account by name, take its last 3 pages of articles, then each article's reads, likes and shares, into one CSV.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first | [`wechat.accounts.search`](../apis/wechat/accounts/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to find the 人民日报 (People's Daily) WeChat Official Account, list its last 30 articles, and add each one's reads and likes, as one table. The account search returns related accounts too, so match the name and check `verified`; above 100,000 reads WeChat shows only “10万+”, which comes back as 100001 marked as a lower bound.

## What the recorded calls returned

- One page of the account search: 11 accounts, with a next page; 10 of them were verified.
- One page of an account's articles: 10, all from 2026-10-12, with no digest (`text` is null), each with the long link the stats endpoint takes.
- One article's stats: 100001 reads, marked in `approximate` as a lower bound, with 2,235 likes, 9,041 shares and 605 recommends.

## Step by step

### Step 1: WeChat Official Account live search

Find the account by name in WeChat Search, closest first; `id` is its gh_ original ID. ([WeChat Official Account live search](../apis/wechat/accounts/search.md), $0.02 / a call)

### Step 2: WeChat Official Account articles

Put the original ID into `id` for a page of articles, newest first; the next page comes from `page.next_cursor`. Each item's `url` is the article's link. ([WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md), $0.02 / a call)

### Step 3: WeChat Official Account article stats

Put the article's link into `url` for its reads, likes, recommendations, shares, saves and comments right now. It needs the long link. ([WeChat Official Account article stats](../apis/wechat_mp/articles/metrics.md), $0.02 / a call)

## What the example costs

One account search, 3 pages of articles, then the counts of 30 articles

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [WeChat Official Account live search](../apis/wechat/accounts/search.md) | 1 | $0.02 | $0.02 |
| [WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md) | 3 | $0.02 | $0.06 |
| [WeChat Official Account article stats](../apis/wechat_mp/articles/metrics.md) | 30 | $0.02 | $0.60 |
| Total | 34 |  | $0.68 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- No WeChat account, no QR login and no verified account of yours.
- The whole text comes from `wechat_mp.articles.get` and featured comments from `wechat_mp.articles.comments.list`, both by the article's link.
- Without code: connect DataXAPI to Claude or ChatGPT and say the sentence under “In your AI”.

## The whole script

The task above as one script that runs as it is: Python, the SDK, your key from DATAXAPI_API_KEY. It writes a CSV file and ends by printing what it called, fetched and was charged.

```python
# pip install dataxapi
# export DATAXAPI_API_KEY=dx_...   (your key)
import csv
from decimal import Decimal
from dataxapi import DataXAPI

dx = DataXAPI()
calls, fetched, charged = 0, 0, Decimal("0")

def run(capability, params):
    """One call; counts it and what it was charged."""
    global calls, charged
    result = dx.call(capability, params)
    calls += 1
    charged += Decimal(str(result["meta"]["billing"]["amount"]))
    return result

def safe(value):
    """Text a spreadsheet would run as a formula gets a ' in front and shows as text."""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

NAME = "人民日报"
PAGES = 3

# 1. The account's original ID (gh_...), the closest match first.
account = run("wechat.accounts.search", {"query": NAME})["data"]["items"][0]["id"]

# 2. Its articles, newest first, page after page.
articles, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_mp.accounts.articles.list", {"id": account, **({"cursor": cursor} if cursor else {})})
    articles += page["data"]["items"]
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

# 3. Each article's reads, likes and shares right now.
rows = []
for article in articles:
    counts = run("wechat_mp.articles.metrics", {"url": article["url"]})["data"]["item"]["metrics"]
    rows.append([article.get("published_at"), article.get("title"), counts.get("views"), counts.get("likes"), counts.get("shares"), article.get("url")])

fetched = len(rows)
with open("wechat-articles-reads.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["published_at", "title", "reads", "likes", "shares", "url"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account live search, $0.02 a call
npx dataxapi call wechat.accounts.search 'query=36氪'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account article stats, $0.02 a call
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account live search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.accounts.search 'query=36氪' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat.accounts.search` returned, recorded on 2026-11-02. The figures and dates are real; names and text are masked:

| Name | Original ID (id) | Original articles |
| --- | --- | --- |
| 3… | gh_… | 4,885 |
| 3… | gh_… | 3,219 |
| 后… | gh_… | 863 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Find the 人民日报 Official Account and list its last 30 articles with title, date, reads and likes, as one table.

## Read next

- [Is there an API for a WeChat article's read count? Reads, likes, recommends and shares by its link](../answers/wechat-article-read-count-api.md)
- [wechat-article-exporter has stopped: what else exports WeChat articles in bulk?](../answers/wechat-article-exporter-alternative.md)
- [Exporting an Official Account's latest 30 articles with reads: what it cost and how long it took](../answers/wechat-export-30-articles-cost-test.md)
- [WeChat Official Account follower count: estimated followers, lead-article reads and posting rate](../answers/wechat-official-account-follower-count.md)
- [WeChat returns ret=200013 freq control when listing an account's articles: what now?](../answers/wechat-ret-200013-freq-control.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/wechat-official-account-api-python/
