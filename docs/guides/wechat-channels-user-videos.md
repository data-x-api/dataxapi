# How to list a WeChat Channels account's videos

One endpoint does it: WeChat Channels account videos. The worked example below is 2 calls and costs $0.04 in all; a failed call is not charged.

You get the videos a WeChat Channels (视频号) account has posted, newest first, page after page: each video's ID, description, time posted, and its likes, comments, shares and saves.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: WeChat Channels account videos

List the account's videos by its ID, the username ending in `@finder`. Each item's `id` is the video's ID, which the video and comments endpoints take; `metrics` holds its counts. For the next page, send `page.next_cursor` as `cursor`, until `page.has_more` is false. ([WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md), $0.02 / a call)

## What the example costs

two pages of one account's videos

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md) | 2 | $0.02 | $0.04 |
| Total | 2 |  | $0.04 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- With only the account's name, look its ID up first: send `wechat_channels.users.search` the name exactly as it is written. Every account of that name comes back with its bio, its avatar and whether it is verified (add `view=full` for what the verification says), so you can tell which one you want; its `id` (it ends in `@finder`) goes into this step's `id`. Keep the ID and there is nothing to look up next time.
- A `page.next_cursor` is good for an hour: use it within that time to go on.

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

ACCOUNT = "v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder"
PAGES = 2

# The account's videos, newest first, page after page.
rows, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_channels.users.videos.list", {"id": ACCOUNT, **({"cursor": cursor} if cursor else {})})
    for video in page["data"]["items"]:
        counts = video.get("metrics", {})
        rows.append([video["id"], video.get("published_at"), counts.get("likes"), counts.get("comments"), counts.get("shares"), counts.get("favorites"), video.get("text")])
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

fetched = len(rows)
with open("channels-videos.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["id", "published_at", "likes", "comments", "shares", "favorites", "text"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

Run for real on 2026-10-29: 2 calls, 30 rows written, $0.04 charged. A failed call is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels account videos, $0.02 a call
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels account videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_channels.users.videos.list` returned, recorded on 2026-10-17. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 《时空回响：云上的印加帝国》第8集·卡哈马卡的陷阱 仅仅一百六十… | 上… | 4 | 0 | 8 | 2026-10-17 04:01 |
| 《时空回响：云上的印加帝国》第7集·兄弟相残 瓦斯卡尔与阿塔瓦尔… | 上… | 17 | 0 | 20 | 2026-10-16 03:57 |
| 《时空回响：云上的印加帝国》第6集·神的惩罚 预言中长胡须的白人… | 上… | 20 | 0 | 22 | 2026-10-15 03:54 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to list the latest videos of this WeChat Channels account, with each one's likes and comments, as one table.

## Read next

- [How do I export all of a WeChat Channels account's videos?](../answers/export-wechat-channels-account-videos.md)
- [Can WeChat Channels comments be exported?](../answers/export-wechat-channels-comments.md)
- [Which WeChat Channels account is linked to an Official Account? Watching both together](../answers/wechat-official-account-linked-channels.md)
- [How do I export WeChat Channels data?](../answers/export-wechat-channels-data.md)
- [Where do you see WeChat Channels plays? What can be had of someone else's Channels videos](../answers/wechat-channels-play-count.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/wechat-channels-user-videos/
