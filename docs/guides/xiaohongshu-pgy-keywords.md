# How to get a keyword's search index and related keywords on Xiaohongshu PGY

2 endpoints do it: Xiaohongshu PGY related keywords → Xiaohongshu PGY keyword search index. The worked example below is 3 calls and costs $0.12 in all; a failed call is not charged.

Start from one keyword: get its related keywords on PGY (蒲公英, Xiaohongshu's creator marketplace), each with its rank and search index, then the day-by-day search index, notes, impressions, views and engagements of your keyword and the ones you pick. You end up with one table by day of how those words are doing on Xiaohongshu.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 a call |
| Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Xiaohongshu PGY related keywords

Ask for one keyword and its related keywords on PGY come back in one call, with no paging. Each item's `keyword` is the related word, `rank` its rank, `search_index` its search index and `relation` how it is related. Pick the words to follow and take their `keyword` into the next step. ([Xiaohongshu PGY related keywords](../apis/xiaohongshu/pgy/keywords/related.md), $0.04 / a call)

### Step 2: Xiaohongshu PGY keyword search index

One keyword a call: put it into `keyword` and one item comes back, whose `points` hold the daily `search_index`, `notes`, `impressions`, `views` and `engagements`. Call once for each word. ([Xiaohongshu PGY keyword search index](../apis/xiaohongshu/pgy/keywords/history.md), $0.04 / a call)

## What the example costs

One keyword's related keywords, then the daily figures of that keyword and the top related one, two words in all

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Xiaohongshu PGY related keywords](../apis/xiaohongshu/pgy/keywords/related.md) | 1 | $0.04 | $0.04 |
| [Xiaohongshu PGY keyword search index](../apis/xiaohongshu/pgy/keywords/history.md) | 2 | $0.04 | $0.08 |
| Total | 3 |  | $0.12 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- A search index is PGY's own index, not a number of searches. Compare a keyword with its own past, or with another keyword on Xiaohongshu.
- Days are calendar days in China time (UTC+8).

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

KEYWORD = "防晒"
MORE = 1

# 1. The keyword's related keywords on PGY, each with its search index.
related = run("xiaohongshu.pgy.keywords.related", {"keyword": KEYWORD})["data"]["items"]
words = [KEYWORD] + [each["keyword"] for each in sorted(related, key=lambda each: each.get("rank", 0))[:MORE]]

# 2. Each word's daily search index, notes, impressions, views and engagements.
rows = []
for word in words:
    item = run("xiaohongshu.pgy.keywords.history", {"keyword": word})["data"]["item"]
    if item:
        for point in item["points"]:
            rows.append([item["keyword"], point["date"], point.get("search_index"), point.get("notes"), point.get("impressions"), point.get("views"), point.get("engagements")])

fetched = len(rows)
with open("pgy-keywords.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["keyword", "date", "search_index", "notes", "impressions", "views", "engagements"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

Run for real on 2026-10-29: 3 calls, 182 rows written, $0.12 charged. A failed call is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY related keywords, $0.04 a call
npx dataxapi call xiaohongshu.pgy.keywords.related 'keyword=面膜'

# Xiaohongshu PGY keyword search index, $0.04 a call
npx dataxapi call xiaohongshu.pgy.keywords.history 'keyword=面膜'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> On Xiaohongshu PGY, get the related keywords of 防晒 (sunscreen), pick the top one, and get the daily search index, notes and engagements of it and 防晒, as one table.

## Read next

- [How do I look up a Xiaohongshu keyword's search index? Can it be done in bulk?](../answers/xiaohongshu-keyword-search-index.md)
- [How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?](../answers/douyin-xiaohongshu-keyword-heat.md)
- [How do I collect hit topic ideas on Xiaohongshu in bulk?](../answers/xiaohongshu-hit-topic-ideas.md)
- [Douyin and Xiaohongshu search box suggestions (autocomplete) by API, in bulk](../answers/douyin-xiaohongshu-search-suggestions-api.md)
- [Chinese social media alternative data for investment research](../answers/chinese-social-media-alternative-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/xiaohongshu-pgy-keywords/
