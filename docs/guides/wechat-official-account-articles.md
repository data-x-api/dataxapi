# How to list a WeChat Official Account's past articles

2 endpoints do it: WeChat Official Account article detail → WeChat Official Account articles. The worked example below is 4 calls and costs $0.08 in all; a failed call is not charged.

You end up with the articles a WeChat Official Account (公众号) has published, newest first: title, digest, link and time, page after page. All you need to start is the link of one of its articles.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: WeChat Official Account article detail

Open one article of the account by its link. Besides the title and full text, the answer names the account: `author.id` is its original ID, starting with `gh_`, and the next step takes it. Already have the `gh_` ID? Skip this step. ([WeChat Official Account article detail](../apis/wechat_mp/articles/get.md), $0.02 / a call)

### Step 2: WeChat Official Account articles

List the account's articles by that `gh_` ID, newest first. To go further back, send `page.next_cursor` from one answer as `cursor` in the next call, until `page.has_more` is false. ([WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md), $0.02 / a call)

## What the example costs

one article's detail to find the account, then three pages of its article list

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [WeChat Official Account article detail](../apis/wechat_mp/articles/get.md) | 1 | $0.02 | $0.02 |
| [WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md) | 3 | $0.02 | $0.06 |
| Total | 4 |  | $0.08 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Only need one article's full text? Give its link to the article endpoint (step 1 above): one call returns the title, the whole text and the account, with no list needed.
- For a [weekly WeChat digest](../apis/wechat_mp/articles/get.md), cap two index pages and two full articles at $0.08 per run.
- A page holds the articles of about 10 pushes: about 10 articles for an account that sends one at a time, up to 80 for one that sends eight. A cursor works for an hour; after that, start again from the first page.
- Some pages hold more: a page is every article of a few pushes, and one has held 63.
- The list gives each article's digest in `text`, not its whole text, and no counts. Get the full text from the article detail and the reads and likes from the article stats, both by the article's `url`.
- An article's `id` is made of the `__biz`, `mid` and `idx` in its long link. The endpoints that read one article take its `url`, not this `id`.
- A `gh_` ID no account has is answered `not_found` and is not charged.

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

ARTICLE_URL = "https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc"
PAGES = 3

# 1. One article of the account: its author.id is the account's original ID (gh_...).
article = run("wechat_mp.articles.get", {"url": ARTICLE_URL})["data"]["item"]
account = article["author"]["id"]

# 2. The account's articles, newest first, page after page.
rows, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_mp.accounts.articles.list", {"id": account, **({"cursor": cursor} if cursor else {})})
    for item in page["data"]["items"]:
        rows.append([item.get("published_at"), item.get("title"), item.get("url")])
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

fetched = len(rows)
with open("articles.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["published_at", "title", "url"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

Run for real on 2026-10-29: 4 calls, 30 rows written, $0.08 charged. A failed call is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# WeChat Official Account articles: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `wechat_mp.accounts.articles.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Article link (masked) | Author | Posted (UTC) |
| --- | --- | --- | --- |
| …人生只有一次，请主动再主动 | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 13:35 |
| 食品保质期≠保存期… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 12:27 |
| 沉迷短剧刷走巨款… | mp.weixin.qq.com/s?… | gh_… | 2026-10-12 10:54 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Here is a WeChat article link. Use DataXAPI to find the Official Account that published it and list its 30 latest articles: title, date and link.

## Read next

- [How do I get an AI to write WeChat articles into Feishu Base with Skills and the Feishu CLI?](../answers/skill-feishu-cli-write-base.md)
- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](../answers/monitor-wechat-accounts-feishu.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](../answers/we-mp-rss-mining-alternative.md)
- [Is a WeChat article the headline or a second article? Telling them apart by API](../answers/wechat-article-headline-position.md)
- [How do I send WeChat Official Account articles to an ima knowledge base automatically?](../answers/wechat-articles-to-ima-knowledge-base.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/wechat-official-account-articles/
