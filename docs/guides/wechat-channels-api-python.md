# WeChat Channels API in Python: account videos and comments

WeChat gives developers no endpoint for reading other accounts' Channels videos and comments; to read them from a program, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 1 calls at the first endpoint’s price. 3 endpoints do it: WeChat Channels account search → WeChat Channels account videos → WeChat Channels video comments. The worked example below is 8 calls and costs $0.20 in all; a failed call is not charged.

Find a Channels account by name, take its last two pages of videos, then the comments under the first 5, into one CSV: caption, likes, comment text, comment likes, time.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find WeChat Channels accounts by name: the name has to match exactly, and every account of that name is returned, with its ID, name | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 a call |
| Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 a call |
| Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: WeChat Channels account search

Find the account by its exact name; `id` is the account ID, starting v2_ and ending @finder. ([WeChat Channels account search](../apis/wechat_channels/users/search.md), $0.06 / a call)

### Step 2: WeChat Channels account videos

Put the account ID into `id` for a page of videos, newest first; the next page comes from `page.next_cursor`. Each item's `id` is the video ID. ([WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md), $0.02 / a call)

### Step 3: WeChat Channels video comments

Put the video ID into `id` for a page of top-level comments, with IP location. ([WeChat Channels video comments](../apis/wechat_channels/videos/comments/list.md), $0.02 / a call)

## What the example costs

One account search, two pages of videos, then a page of comments under 5 videos

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [WeChat Channels account search](../apis/wechat_channels/users/search.md) | 1 | $0.06 | $0.06 |
| [WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md) | 2 | $0.02 | $0.04 |
| [WeChat Channels video comments](../apis/wechat_channels/videos/comments/list.md) | 5 | $0.02 | $0.10 |
| Total | 8 |  | $0.20 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- With only a video's share link, `wechat_channels.videos.get` takes it, and its `author.id` is the account ID.
- No WeChat account and no QR login.
- WeChat's own Channels assistant API serves only an account that authorises you, with live streams, showcase products, lead forms and selling data, and no video lists, likes, comments or search ([its list](https://developers.weixin.qq.com/doc/channels/api/channels), checked 2026-12-02).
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

NAME = "央视新闻"
PAGES, VIDEOS = 2, 5

# 1. The account ID (v2_...@finder) for the exact name.
account = run("wechat_channels.users.search", {"query": NAME})["data"]["items"][0]["id"]

# 2. Its videos, newest first, page after page.
videos, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_channels.users.videos.list", {"id": account, **({"cursor": cursor} if cursor else {})})
    videos += page["data"]["items"]
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

# 3. A page of comments under the first few.
rows = []
for video in videos[:VIDEOS]:
    for comment in run("wechat_channels.videos.comments.list", {"id": video["id"]})["data"]["items"]:
        rows.append([video.get("text"), video["metrics"].get("likes"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])

fetched = len(rows)
with open("channels-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["caption", "video_likes", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Channels account search, $0.06 a call
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# WeChat Channels account videos, $0.02 a call
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# WeChat Channels video comments, $0.02 a call
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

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

> Find the 央视新闻 Channels account, list its last 20 videos with captions and likes, then the comments under the 5 most liked, as one table.

## Read next

- [Can WeChat Channels comments be exported?](../answers/export-wechat-channels-comments.md)
- [How do I collect WeChat Channels data? The Channels assistant, WeChat Search and data APIs](../answers/how-to-collect-wechat-channels-data.md)
- [How do I export all of a WeChat Channels account's videos?](../answers/export-wechat-channels-account-videos.md)
- [Which WeChat Channels account is linked to an Official Account? Watching both together](../answers/wechat-official-account-linked-channels.md)
- [How do I export WeChat Channels data?](../answers/export-wechat-channels-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/wechat-channels-api-python/
