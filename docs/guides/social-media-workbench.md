# How to have AI build a social media dashboard for Douyin, Xiaohongshu and WeChat

Give the AI the accounts you follow and the script below: it reads each account's newest posts, keeps each one once in a local database, and writes a web page and a CSV file. 3 endpoints do it: Douyin user videos → Xiaohongshu user notes → WeChat Official Account articles. The worked example below is 3 calls and costs $0.042 in all; a failed call is not charged.

You end up with three files: `workbench.db` (every post kept so far), `workbench.html` (the dashboard, opened in a browser, with the posts found for the first time marked NEW) and `posts.csv` (which Excel opens). Running it again refreshes them.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Douyin user videos

Get the newest page of a Douyin account's videos. `id` is the account ID (the string starting with MS4w); with only a profile link, put the link into `url`. Each video's ID is in `id`, its counts in `metrics`. ([Douyin user videos](../apis/douyin/users/videos/list.md), $0.002 / a call)

### Step 2: Xiaohongshu user notes

Get the newest page of a Xiaohongshu account's notes. `id` is the 24-character user ID, or put the profile link into `url`. The fields the script uses have the same names as in step 1 (there is no `url` here), so the same code stores both. ([Xiaohongshu user notes](../apis/xiaohongshu/users/notes/list.md), $0.02 / a call)

### Step 3: WeChat Official Account articles

Get the newest page of an Official Account's articles. `id` is the account's original ID (most start with gh_). With only a name, look the ID up once with `wechat.accounts.search` and keep it in the list of accounts. ([WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md), $0.02 / a call)

## What the example costs

One refresh of one account on each of the three platforms, the newest page only; each extra account adds one call at its platform's price

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Douyin user videos](../apis/douyin/users/videos/list.md) | 1 | $0.002 | $0.002 |
| [Xiaohongshu user notes](../apis/xiaohongshu/users/notes/list.md) | 1 | $0.02 | $0.02 |
| [WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md) | 1 | $0.02 | $0.02 |
| Total | 3 |  | $0.042 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Use an AI that can run code on your computer, such as Claude Code or Codex. To run it yourself, save the script as `workbench.py`, install the SDK, set your key, run `python3 workbench.py`, then open `workbench.html`.
- To use your own accounts, change only `ACCOUNTS` near the top of the script, one a line. Call an account what you like, but leave the platform in the first column as it is once set: it is used to tell posts apart. For WeChat Channels add a line with `wechat_channels.users.videos.list` and the account ID that ends in `@finder`.
- A post is kept once, told apart by platform and ID; read again, only its likes and comments are brought up to date. An account that cannot be read is skipped, with the reason printed, and the others are kept. Run twice in a row on 2026-11-29, the first run marked all 89 posts NEW and the second none.
- The list of an Official Account's articles has no counts, so `likes` and `comments` are empty for them. For reads, likes and comments call `wechat_mp.articles.metrics` for each article, charged separately, and only for the new ones to spend no more than you need.
- Xiaohongshu's note list has no links, so `url` is empty for those posts. To open one, pass its `id` (the last column) to `xiaohongshu.notes.get`: the response has its link, and the call is charged separately.
- To refresh it every day, have the computer or a server run the script on a schedule: cron on a Mac or Linux, Task Scheduler on Windows. A scheduled job does not see a key you exported in a terminal, so give it there as well: in cron, `0 8 * * * DATAXAPI_API_KEY=dx_... /full/path/to/python3 /full/path/to/script.py` runs it at 8:00 every day (`which python3` prints Python's path); on Windows, add the key to your user environment variables. A refresh reads one page for each account, so a day costs that times its refreshes.
- Keep the key only in the environment of the machine that runs the script. The page it writes has no key in it and can be sent to a colleague; if the AI turns it into a site, the key stays on the server and never goes into the page's code.

## The whole script

The task above as one script that runs as it is: Python, the SDK, your key from DATAXAPI_API_KEY. It writes workbench.db, workbench.html and posts.csv, and ends by printing what it called, fetched and was charged.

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

import html
import os
import sqlite3
from datetime import datetime, timezone
from dataxapi import APIConnectionError, DataXAPIError

# The files are kept beside this script, wherever it is started from.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 1. The accounts to follow: platform, any name you like, endpoint, account. Put your own here; each is one call a refresh.
ACCOUNTS = [
    ("Douyin", "Account A", "douyin.users.videos.list", {"id": "MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8"}),
    ("Xiaohongshu", "Account B", "xiaohongshu.users.notes.list", {"id": "63bed214000000002702b862"}),
    ("WeChat", "Account C", "wechat_mp.accounts.articles.list", {"id": "gh_13c97ab93ce8"}),
]

# 2. Keep every post once, by platform and ID, with its latest counts. An account that fails is skipped; what the
#    others gave is kept.
db = sqlite3.connect("workbench.db")
db.execute("""create table if not exists posts (platform text, id text, account text, title text, url text,
    published_at text, likes integer, comments integer, first_seen text, primary key (platform, id))""")
now = datetime.now(timezone.utc).isoformat(timespec="seconds")
for platform, account, capability, params in ACCOUNTS:
    try:
        posts = run(capability, params)["data"]["items"]
    except (DataXAPIError, APIConnectionError) as error:
        print(f"skipped {account}: {error}")
        continue
    for post in posts:
        metrics = post.get("metrics") or {}
        db.execute("""insert into posts values (?, ?, ?, ?, ?, ?, ?, ?, ?) on conflict (platform, id) do update set
            likes = excluded.likes, comments = excluded.comments""",
            (platform, str(post.get("id") or post.get("url")), account, (post.get("title") or post.get("text") or "")[:80],
             post.get("url"), post.get("published_at"), metrics.get("likes"), metrics.get("comments"), now))
        fetched += 1
    db.commit()

# 3. A page for the browser and a CSV, newest first; the posts found for the first time are marked NEW.
COLUMNS = ["new", "platform", "account", "title", "url", "published_at", "likes", "comments", "id"]
rows = db.execute("""select case when first_seen = ? then 'NEW' else '' end, platform, account, title, url, published_at,
    likes, comments, id from posts order by published_at desc""", (now,)).fetchall()

with open("posts.csv", "w", newline="", encoding="utf-8-sig") as file:
    csv.writer(file).writerows([COLUMNS, *(map(safe, row) for row in rows)])

def cell(name, value):
    text = html.escape("" if value is None else str(value))
    is_link = name == "url" and text.startswith(("https://", "http://"))
    return f'<td><a href="{text}">open</a></td>' if is_link else f"<td>{text}</td>"

table = "".join("<tr>" + "".join(cell(name, value) for name, value in zip(COLUMNS, row)) + "</tr>" for row in rows)
with open("workbench.html", "w", encoding="utf-8") as file:
    file.write('<!doctype html><meta charset="utf-8"><title>Workbench</title>'
               "<style>body{font:14px system-ui;margin:24px}td,th{padding:6px 10px;border-bottom:1px solid #ddd;text-align:left}</style>"
               f"<h1>Workbench</h1><p>Refreshed {now}: {sum(row[0] == 'NEW' for row in rows)} new of {len(rows)}</p>"
               "<table><tr>" + "".join(f"<th>{name}</th>" for name in COLUMNS) + f"</tr>{table}</table>")

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

Run for real on 2026-11-29: 3 calls, 89 rows written, $0.042 charged. A failed call is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Xiaohongshu user notes, $0.02 a call
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# Douyin user videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.users.videos.list` returned, recorded on 2026-10-29. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁能拒绝深夜失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 9,137 | 822 | 2,501 | 2026-10-28 13:00 |
| 在如此极寒的天气下，居住在这样的庇护所中生存一晚，你愿意… | 荒… | 21,391 | 3,387 | 3,403 | 2026-10-26 13:30 |
| 谁能拒绝晚上失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 15,242 | 5,902 | 3,202 | 2026-10-25 13:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to build me a dashboard: read the newest posts of the Douyin, Xiaohongshu and WeChat accounts I give you, keep each once by its ID in SQLite, and write a web page sorted by time posted and a CSV, with the new posts marked. Read the key from DATAXAPI_API_KEY, and first tell me what one refresh costs.

## Read next

- [How can my AI watch competitors each week without an annual plan?](../answers/track-competitors-with-ai-pay-per-lookup.md)
- [How do I add WeChat Official Accounts and Xiaohongshu to TrendRadar?](../answers/trendradar-wechat-xiaohongshu.md)
- [How do I use AI to audit and review an account?](../answers/ai-account-audit-and-review.md)
- [Do Chanmama, Qiangua and Newrank have APIs? What if I want the raw data?](../answers/chanmama-qiangua-newrank-api.md)
- [Douyin, WeChat and Xiaohongshu data in Claude Code and Codex](../answers/claude-code-codex-china-social-data.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/social-media-workbench/
