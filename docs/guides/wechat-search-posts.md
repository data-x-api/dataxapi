# How to get WeChat Search results by keyword

One endpoint does it: WeChat Search articles and videos. The worked example below is 2 calls and costs $0.04 in all; a failed call is not charged.

You get what WeChat Search (搜一搜) shows for a keyword, page after page: Official Account articles and Channels videos mixed, each with its title or description, the account's name and the time it was posted; an article with its link, a video with its likes and saves.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: WeChat Search articles and videos

Search by `query`. `type` says whether an item is an article or a video. `sort` orders by relevance, newest or hottest, and `published_within` keeps only recent ones. For the next page, send `page.next_cursor` as `cursor`, until `page.has_more` is false. ([WeChat Search articles and videos](../apis/wechat/posts/search.md), $0.02 / a call)

## What the example costs

two pages of results for one keyword

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [WeChat Search articles and videos](../apis/wechat/posts/search.md) | 2 | $0.02 | $0.04 |
| Total | 2 |  | $0.04 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- WeChat Search gives no account ID, only the account's name. To read an account's other articles, open one article's link with the article endpoint: its `author.id` is the account's original ID.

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

QUERY = "咖啡店开业"
PAGES = 2

# WeChat Search results, articles and Channels videos mixed: type says which.
rows, cursor = [], None
for _ in range(PAGES):
    page = run("wechat.posts.search", {"query": QUERY, **({"cursor": cursor} if cursor else {})})
    for item in page["data"]["items"]:
        rows.append([item.get("type"), item.get("published_at"), item["author"].get("name"), item.get("title"), item.get("url")])
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

fetched = len(rows)
with open("wechat-search.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["type", "published_at", "account", "title", "url"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

Run for real on 2026-10-29: 2 calls, 40 rows written, $0.04 charged. A failed call is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Search articles and videos, $0.02 a call
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# WeChat Search articles and videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat.posts.search 'query=咖啡店开业' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat.posts.search` returned, recorded on 2026-10-17. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Posted (UTC) |
| --- | --- | --- | --- |
| 大象鹭岛营地平谷近郊一站式露营好去处。露营装备可租赁，实现“拎包… | 平… | 1 | 2026-10-15 06:55 |
| 一处挑不出问题的露营地｜2026露营圆满收官… | 言… | — | 2026-10-16 10:25 |
| 京西宝藏山野营地｜门头沟39公里露营地，藏着北京最美秋日山野… | 门… | — | 2026-10-14 08:06 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to search WeChat for 咖啡店开业 (café opening), two pages, and list each result's type, account, title and date.

## Read next

- [How do I check keyword trends in the WeChat Index, in bulk?](../answers/wechat-index-keyword-trends.md)
- [WeChat Search for Official Account articles alone, without Channels videos](../answers/wechat-search-articles-only.md)
- [How to have an AI collect one kind of WeChat article every week (offers, jobs, tenders)](../answers/wechat-weekly-keyword-collection.md)
- [How do I find an industry's hit articles on WeChat Official Accounts?](../answers/wechat-official-account-hit-articles-by-industry.md)
- [How do I let my AI read WeChat Official Accounts? (ChatGPT, Claude, Codex)](../answers/let-your-ai-read-wechat.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/wechat-search-posts/
