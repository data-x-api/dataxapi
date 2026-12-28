# How to look up Xiaohongshu (RedNote) PGY creator rates and audience

2 endpoints do it: Xiaohongshu PGY creator search → Xiaohongshu PGY creator audience profile. The worked example below is 6 calls and costs $0.24 in all; a failed call is not charged.

Find creators on PGY, Xiaohongshu (RedNote)'s own marketplace for sponsored notes, by what they post about, with each one's rate for an image note and a video note on the same page; then get the audience of the ones you pick: the share by gender, age, province, city, interest and device.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Xiaohongshu PGY creator search

Search creators by terms matched against what they write about, 20 a page. Add `view=full` to see the rate for an image note (`ext.rate_image_note`) and a video note (`ext.rate_video_note`), with median reads and interactions. Each item's `id` is the PGY creator ID the next step takes; `account_id` is the Xiaohongshu user ID, for the account and note endpoints. ([Xiaohongshu PGY creator search](../apis/xiaohongshu/pgy/creators/search.md), $0.04 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.pgy.creators.search()
print(result["data"]["items"])
```

### Step 2: Xiaohongshu PGY creator audience profile

Put the PGY creator ID into `id` to get the audience: `gender`, `age`, `province`, `city`, `interest` and `device`, each segment with its `share`, and `measured_at`, the day the figures are of. ([Xiaohongshu PGY creator audience profile](../apis/xiaohongshu/pgy/creators/audience/get.md), $0.04 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.pgy.creators.audience.get(id="5c0017ef6b58b740c92463fb")
print(result["data"]["item"])
```

## What the example costs

One page of PGY creators (20, with their rates), then the audience of 5 of them

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Xiaohongshu PGY creator search](../apis/xiaohongshu/pgy/creators/search.md) | 1 | $0.04 | $0.04 |
| [Xiaohongshu PGY creator audience profile](../apis/xiaohongshu/pgy/creators/audience/get.md) | 5 | $0.04 | $0.20 |
| Total | 6 |  | $0.24 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- A PGY creator ID is 24 hexadecimal characters and is not the Xiaohongshu handle; every other PGY endpoint takes it.
- For terms no creator matches, the platform still returns loosely related creators rather than nothing, so check their `categories` first. A page holds 20; a `page.next_cursor` is good for an hour.
- The audience gives shares only, not the count in each segment (`count`); city tier, consumer groups and purchase breakdowns are not given by the platform.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator audience profile, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Xiaohongshu's PGY for creators who post about 咖啡 (coffee), list each one's image-note and video-note rates, then get the audience of the 5 with the lowest rates.

## Read next

- [How to shortlist Xiaohongshu tech and gadget creators in bulk](../answers/xiaohongshu-tech-creators.md)
- [Xiaohongshu creator follower growth: followers day by day](../answers/xiaohongshu-creator-follower-growth.md)
- [How do I export Xiaohongshu PGY creators in bulk?](../answers/export-xiaohongshu-pgy-creators.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](../answers/xiaohongshu-kol-selection-api.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](../answers/xiaohongshu-pgy-filter-values.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/xiaohongshu-pgy-creator-rates/
