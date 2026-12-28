# How to get Douyin keyword trends in bulk

2 endpoints do it: Douyin trend-index related keywords → Douyin trend-index keyword trends. The worked example below is 5 calls and costs $0.026 in all; a failed call is not charged.

Start from one keyword, widen it into a list with its related keywords from the trend-index (巨量算数), then get the daily search index and composite index five keywords at a time. You end up with one day-by-day table that shows which words are rising and when each one peaked.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Douyin trend-index related keywords

Ask for one keyword and a day, and that week's related keywords come back in one call, with no paging. Each item's `keyword` is the related word; `relation` says whether it is searched together with yours (`query`) or appears with it in content (`posts`); a higher `relevance` means closer. Pick the words to compare and take their `keyword` into the next step. ([Douyin trend-index related keywords](../apis/douyin/index/keywords/related.md), $0.002 / a call)

### Step 2: Douyin trend-index keyword trends

Put your keyword and the related ones you picked into `keywords`, up to five a call, with `since` and `until`. Each keyword with figures comes back as one item, whose `points` hold the daily `search_index` and `composite_index`. For more words, call again, five at a time. ([Douyin trend-index keyword trends](../apis/douyin/index/keywords/history.md), $0.006 / a call)

## What the example costs

One keyword's related keywords for a week, then the daily index of 20 keywords over 30 days, in 4 calls of five

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Douyin trend-index related keywords](../apis/douyin/index/keywords/related.md) | 1 | $0.002 | $0.002 |
| [Douyin trend-index keyword trends](../apis/douyin/index/keywords/history.md) | 4 | $0.006 | $0.024 |
| Total | 5 |  | $0.026 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- An index is the platform's own score, not a number of searches. Compare a keyword with its own past, or with another keyword on Douyin.
- Days are calendar days in China time (UTC+8). The platform publishes a day's figure a day or two late, and a day without a figure yet has a `null` index. Related keywords come by the week (Monday to Sunday); the latest week usually appears early the next week.
- A keyword the index does not cover is left out of the answer.
- Keywords come back as the platform writes them, with Latin letters in lower case: ask for CityWalk and you get citywalk.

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

KEYWORD = "露营"
WEEK = "2026-10-19T00:00:00Z"
SINCE, UNTIL = "2026-09-01T00:00:00Z", "2026-09-30T00:00:00Z"

# 1. The keyword's related keywords in that week, the most relevant first.
related = run("douyin.index.keywords.related", {"keyword": KEYWORD, "until": WEEK})["data"]["items"]
words = [KEYWORD] + [each["keyword"] for each in sorted(related, key=lambda each: -each.get("relevance", 0))[:19]]

# 2. The daily index of every word, five at a time.
rows = []
for start in range(0, len(words), 5):
    for item in run("douyin.index.keywords.history", {"keywords": words[start:start + 5], "since": SINCE, "until": UNTIL})["data"]["items"]:
        for point in item["points"]:
            rows.append([item["keyword"], point["date"], point.get("search_index"), point.get("composite_index")])

fetched = len(rows)
with open("douyin-keywords.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["keyword", "date", "search_index", "composite_index"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

Run for real on 2026-10-29: 5 calls, 600 rows written, $0.026 charged. A failed call is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trend-index related keywords, $0.002 a call
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'

# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Look up the related keywords of 露营 (camping) for the latest week in Douyin's trend-index, pick the 4 most related, and get the daily search index and composite index of those and 露营 for September 2026, as one table.

## Read next

- [Who searches a word on Douyin? Keyword audience by age, gender, region and TGI](../answers/douyin-keyword-audience.md)
- [Is the Douyin search index a number of searches?](../answers/douyin-search-index-vs-search-count.md)
- [How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?](../answers/douyin-xiaohongshu-keyword-heat.md)
- [I don't write code: how do I get my AI to fetch Official Account, Xiaohongshu and Douyin data?](../answers/get-social-data-with-ai-no-code.md)
- [How do I export Douyin data?](../answers/export-douyin-data.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/douyin-keyword-trends/
