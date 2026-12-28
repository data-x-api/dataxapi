# How to look up a Douyin creator's Xingtu rate card

2 endpoints do it: Douyin Xingtu creator search → Douyin Xingtu creator rate card. The worked example below is 6 calls and costs $0.204 in all; a failed call is not charged.

Find creators on Xingtu, Douyin's own marketplace for sponsored content, by name, then get each one's rate card: the rate for every kind of sponsored work, how it is settled, and whether they take it now. Useful for comparing rates and shortlisting creators before a campaign.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Douyin Xingtu creator search

Search Xingtu creators by words in their name, 20 a page. Each item's `id` is the Xingtu creator ID the next step takes. Add `view=full` to see up front what an integrated video and a custom video cost (`ext.rate_integrated`, `ext.rate_custom`) and the views expected of one (`ext.expected_views`), for a first cut. ([Douyin Xingtu creator search](../apis/douyin/xingtu/creators/search.md), $0.004 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.xingtu.creators.search(query="美食")
print(result["data"]["items"])
```

### Step 2: Douyin Xingtu creator rate card

Put the Xingtu creator ID into `id` to get the creator's rate for each kind of work. Each entry of `rates` has the kind of work (`name`), the rate (`amount`) and how it is settled (`settlement`); `open` says whether they take that kind of work now. ([Douyin Xingtu creator rate card](../apis/douyin/xingtu/creators/rates/get.md), $0.04 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.xingtu.creators.rates.get(id="6629656444889202692")
print(result["data"]["item"])
```

## What the example costs

One page of Xingtu creators (20), then the full rate card of 5 of them

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Douyin Xingtu creator search](../apis/douyin/xingtu/creators/search.md) | 1 | $0.004 | $0.004 |
| [Douyin Xingtu creator rate card](../apis/douyin/xingtu/creators/rates/get.md) | 5 | $0.04 | $0.20 |
| Total | 6 |  | $0.204 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- A Xingtu creator ID is a string of digits and is not the Douyin account ID; the other Xingtu endpoints take it too. Search results carry no Douyin account ID or handle (`account_id`, `username`): get them from the Xingtu creator profile, by ID.
- Once rates are agreed, use the Douyin sec_uid for a [weekly check on the three newest posts per creator](../apis/douyin/videos/batch/get.md), including changes since last week.
- `currency` gives the currency of the rates. A kind of work with no fixed rate (one settled by views, say) has a `null` `amount`.
- Search matches creators' names, not what they post about; a `page.next_cursor` is good for an hour. A rate card that cannot be found is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu creator search, $0.004 a call
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Douyin Xingtu creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Douyin's Xingtu for creators matching 美食 (food), take the 5 with the most followers, and list the rate and settlement of each kind of sponsored work they offer, as one table.

## Read next

- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](../answers/douyin-xingtu-find-creators-by-cpm.md)
- [Xingtu integrated and custom video rates: the difference, and getting them by API](../answers/douyin-xingtu-integrated-vs-custom-rate.md)
- [How do I filter Xingtu creators in bulk and see their rates?](../answers/douyin-xingtu-creators-bulk-filter.md)
- [Does a Douyin account have a shop showcase, sell live, or carry a business badge?](../answers/douyin-account-showcase-live-selling.md)
- [Douyin MCP server for Claude and Cursor](../answers/douyin-mcp.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/douyin-xingtu-creator-rates/
