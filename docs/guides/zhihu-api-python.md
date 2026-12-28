# Zhihu API in Python: questions and answers

Yes: Zhihu's data platform has search and question answers, but search gives up to 10 results and answers come as summaries; for whole answers, comments and paged search, use a third-party data API. Below it is done with DataXAPI's Python SDK; the trial covers 50 calls at the first endpoint’s price. 2 endpoints do it: Zhihu content search → Zhihu question answers. The worked example below is 6 calls and costs $0.012 in all; a failed call is not charged.

Search answers on a keyword, then the first page of answers in full, 20 at most, under the questions of the 5 most upvoted, into one CSV: question, author, upvotes, text.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Zhihu answers and articles matching a search | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search Zhihu for 咖啡机推荐 (coffee machine picks) with `type` set to `answer`, find the questions of the 5 most upvoted answers, get the first 20 answers to each, and sum up which models people recommend. Without `type` the results are mostly articles, which have no question to follow; upvotes are `metrics.likes`.

## What the recorded calls returned

- One search page with no `type`: 17 results, 16 of them articles and 1 an answer, with a next page, published from 2019-07-05 to 2026-10-09.
- Upvotes on the 17 ran from 0 to 4,473.
- One question's answers: 19, on one page with no next page, written from 2017-01-23 to 2026-01-12. One had 228 upvotes; none of the others had more than 25.

## Step by step

### Step 1: Zhihu content search

A page of answers and articles for the search terms; `type` keeps answers only and `sort` puts the most upvoted first. An answer's `parent_id` is its question's ID. ([Zhihu content search](../apis/zhihu/posts/search.md), $0.002 / a call)

### Step 2: Zhihu question answers

Put the question ID into `id` for the first page of its answers, 20 at most, with text, author, upvotes, comments and saves. For the next page, call again with `page.next_cursor` as `cursor`. ([Zhihu question answers](../apis/zhihu/questions/answers/list.md), $0.002 / a call)

## What the example costs

One page of search results, then the answers to 5 questions

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Zhihu content search](../apis/zhihu/posts/search.md) | 1 | $0.002 | $0.002 |
| [Zhihu question answers](../apis/zhihu/questions/answers/list.md) | 5 | $0.002 | $0.01 |
| Total | 6 |  | $0.012 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Upvotes are in `metrics.likes`. No Zhihu account or cookie, and no `x-zse-96` signature.
- Comments under an answer come from `zhihu.answers.comments.list`, by the answer's ID.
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

QUERY = "咖啡机推荐"
QUESTIONS = 5

# 1. A page of answers for the search terms; parent_id is each answer's question.
answers = run("zhihu.posts.search", {"query": QUERY, "type": "answer", "sort": "popular"})["data"]["items"]
answers = sorted(answers, key=lambda each: -(each["metrics"].get("likes") or 0))
questions = list(dict.fromkeys(each["parent_id"] for each in answers if each.get("parent_id")))[:QUESTIONS]

# 2. The first page of answers to each of those questions, in full.
rows = []
for question in questions:
    for answer in run("zhihu.questions.answers.list", {"id": question})["data"]["items"]:
        rows.append([answer.get("title"), answer["author"].get("name"), answer["metrics"].get("likes"), answer.get("text")])

fetched = len(rows)
with open("zhihu-answers.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["question", "author", "upvotes", "text"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## Save a Zhihu article as Markdown

Install the `dataxapi` Python package and set `DATAXAPI_API_KEY`. Replace the example ID with the digits after `/p/` in the article URL. Open the resulting .md file in the current folder. The `text` field from `zhihu.articles.get` is plain text. The script turns line breaks into paragraphs and leaves out the original images and styling.

```python
from pathlib import Path
from dataxapi import DataXAPI

article_id = "521711978"
article = DataXAPI().call("zhihu.articles.get", {"id": article_id})["data"]["item"]
parts = [f"# {article['title']}", article["author"]["name"],
         article["published_at"], f"<{article['url']}>", *article["text"].splitlines()]
Path(f"{article_id}.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Zhihu content search, $0.002 a call
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' 'type=answer' 'sort=popular'

# Zhihu question answers, $0.002 a call
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# Zhihu content search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' 'type=answer' 'sort=popular' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `zhihu.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 2026家用全自动咖啡机横测：咖博士H3、飞利浦新5系Ultra… | 搬… | 224 | 3 | 2026-03-03 08:11 |
| 2026年（10月）咖啡机选购指南：附上闭眼入手的TOP10推荐… | 胡… | 420 | 1 | 2025-01-11 03:24 |
| 2026年（10月）公认最建议买的10咖啡机推荐（3000元、4… | 胡… | 107 | 2 | 2026-01-13 06:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Search Zhihu for 咖啡机推荐 (coffee machine picks), find the questions of the 5 most upvoted answers, get the first page of answers to each, and sum up which models people recommend.

## Read next

- [Zhihu MCP server for Claude and Cursor](../answers/zhihu-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](../answers/ai-read-zhihu-bilibili-weibo.md)
- [Zhihu API: questions, answers and comments](../answers/zhihu-data-apis.md)
- [My Zhihu scraper stopped working: what now?](../answers/zhihu-scraper-not-working.md)
- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](../answers/social-listening-api-china.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/zhihu-api-python/
