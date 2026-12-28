# URL to Markdown API: web pages as text an AI can read

Send the address to DataXAPI's web.pages.get and get the title and the text as Markdown, with the description where the page has one: $0.001 a page, $1.00 for 1,000. With a question and no address yet, google_search.sources.search searches and converts up to five pages in one call. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Give a URL and get the page back as Markdown with its title and description, ready for an AI to read | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 a call |
| Search Google and get the text of up to five result pages as Markdown in the same call, ready for an AI to read | [`google_search.sources.search`](../apis/google_search/sources/search.md) | $0.0075 a call |
| Give a URL and get the page's HTML, title, description and final address after redirects | [`web.html.get`](../apis/web/html/get.md) | $0.0015 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why Markdown?

Most of a page's source is styling, scripts and navigation: costly to feed to an AI, and distracting. Markdown keeps headings, paragraphs, lists, tables and links, so the AI sees the structure and you can store it as it is.

## One page as HTML and as Markdown

On December 22, 2026 we took our own page of error codes, `https://dataxapi.com/docs/errors/`, once in each form. Use the same address to judge the conversion for yourself.

|  | HTML `web.html.get` | Markdown `web.pages.get` |
| --- | --- | --- |
| Length | 45,063 characters | 20,779 characters, 54% less |
| Headings | 4 | 4, as `#` and `##` |
| Links | 183 | 141, with their addresses |
| Code blocks | 1 | 1, kept as it is |
| At the top | The page's whole `<head>` | The page's title and description |

## Four needs, and what fits each

Start from what you have in hand:

| You have | Endpoint | Returns | A call |
| --- | --- | --- | --- |
| One address | [`web.pages.get`](../apis/web/pages/get.md) | That page as Markdown | $0.001 |
| A question | [`google_search.sources.search`](../apis/google_search/sources/search.md) | Up to 5 relevant pages as Markdown | $0.0075 |
| A need for the tags | [`web.html.get`](../apis/web/html/get.md) | The page's HTML | $0.0015 |
| A WeChat article link | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | The article's text, author and date | $0.02 |

## How do you use it for a knowledge base?

Store one row a page: address, title, time read and the Markdown. Split it at the `##` headings rather than by length, so sentences stay whole. Read pages again now and then, and refresh the vectors only where the text changed.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# URL to Markdown, $0.001 a call
npx dataxapi call web.pages.get 'url=https://example.org/'

# Google search with page text, $0.0075 a call
npx dataxapi call google_search.sources.search 'query=ceramic pour over'

# Web page HTML, $0.0015 a call
npx dataxapi call web.html.get 'url=https://example.org/'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/web/pages/get" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `web.pages.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "10a3e130-1fde-4cbb-9ab7-e02e578acbc8",
  "data": {
    "item": {
      "url": "https://www.dataxapi.com/examples/1869944981249810",
      "final_url": "https://www.dataxapi.com/examples/1566172220986998",
      "title": "I tried weekend hiking for 30 days. Here is what happened",
      "description": null,
      "markdown": "# I tried weekend hiking for 30 days. Here is what happened\n\nWeekend hiking from last night, no filter. Settings in the comments."
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:38:14.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "html": "capability" },
    "billing": {
      "amount": "0.001",
      "currency": "USD",
      "balance_after": "9.999"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I get an AI to write WeChat articles into Feishu Base with Skills and the Feishu CLI?](skill-feishu-cli-write-base.md)
- [Website screenshot API: a full page from a URL](website-screenshot-api.md)
- [How do I watch dozens of WeChat Official Accounts and push updates to Feishu?](monitor-wechat-accounts-feishu.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](track-your-brand-in-chinese-ai-assistants.md)
- [A miner turned up in a we-mp-rss container: what now for WeChat RSS?](we-mp-rss-mining-alternative.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/url-to-markdown-api/
