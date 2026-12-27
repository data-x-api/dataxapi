# Web scraping API

Give DataXAPI's web scraping API an address and it returns the content: a page as Markdown for $0.0010, a site crawled at $0.0015 for every 10 pages, a page turned into a table for $0.0020, a screenshot for $0.00234. No browsers or proxies to run, and an AI can use it over MCP.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Web search | Keyword · `GET /v1/web/results/search` | Web search result list | $0.0015/call |
| URL to Markdown | URL · `GET /v1/web/pages/get` | Web page | $0.0010/call |
| Page SEO audit | URL · `GET /v1/web/pages/audit/get` | Page SEO audit | $0.0010/call |
| Page speed and Lighthouse audit | URL · `POST /v1/web/pages/speed/get` | Page speed and Lighthouse report | $0.0100/call |

Also known as: 网页, 网页读取

## The 10 endpoints for Web, and what each returns

- [URL to Markdown](https://dataxapi.com/apis/web/pages/get.md): Give a URL and get the page back as Markdown with its title and description, ready for an AI to read.
- [Web page HTML](https://dataxapi.com/apis/web/html/get.md): Give a URL and get the page's HTML, title, description and final address after redirects.
- [Site crawl](https://dataxapi.com/apis/web/pages/list.md): Give one address and get the title and text of up to 10 pages of the same site in one call.
- [Site URL discovery](https://dataxapi.com/apis/web/urls/list.md): Give one address and list the pages found on the same site, 10 by default and up to 200 a call.
- [Web search](https://dataxapi.com/apis/web/results/search.md): Search the web by keyword and get up to 10 pages: title, link, snippet and a passage of the text. Made for giving an AI assistant the web.
- [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get.md): Audit one page for SEO: its score, title and description, headings, word count, internal and external links, load time, and which of over thirty checks it fails. For a whole site, list its URLs with web.urls.list, then audit each.
- [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get.md): Run Lighthouse on a page: performance, SEO, accessibility and best practices scores, Core Web Vitals and other speed metrics (LCP, CLS, TBT), and the audits it fails. As a phone by default, or a computer. Submit, then fetch the result by ID, usually in half a minute to a minute.
- [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get.md): Give a URL and get a PNG of the whole page from top to bottom, with its size.
- [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list.md): Give up to 20 URLs and a question and get only the passages of each page that bear on it, in Markdown, instead of whole pages. Made for AI research; charged by the page read.
- [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list.md): Give a URL and the names of the fields you want, such as title, price and stock, and get them for every record on the page, with no selectors to write. Up to 50 records on a list page, one on a detail page.

## Endpoints

### Pages (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get.md) | URL · `GET /v1/web/pages/audit/get` | Page SEO audit | $0.0010/call |
| [URL to Markdown](https://dataxapi.com/apis/web/pages/get.md) | URL · `GET /v1/web/pages/get` | Web page | $0.0010/call |
| [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get.md) | URL · `POST /v1/web/pages/speed/get` | Page speed and Lighthouse report | $0.0100/call |
| [Site crawl](https://dataxapi.com/apis/web/pages/list.md) | URL · `GET /v1/web/pages/list` | Site page list | $0.0015/call |
| [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list.md) | URLs + Keyword · `POST /v1/web/pages/passages/list` | Relevant passages of a page list | $0.0015/item |
| [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list.md) | URL + Names of the fields to extract · `POST /v1/web/pages/records/list` | Record read from a page list | $0.0020/call |

### HTML (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Web page HTML](https://dataxapi.com/apis/web/html/get.md) | URL · `GET /v1/web/html/get` | Web page | $0.0015/call |

### URLs (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Site URL discovery](https://dataxapi.com/apis/web/urls/list.md) | URL · `GET /v1/web/urls/list` | Site link list | $0.0015/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Web search](https://dataxapi.com/apis/web/results/search.md) | Keyword · `GET /v1/web/results/search` | Web search result list | $0.0015/call |

### Screenshots (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get.md) | URL · `GET /v1/web/screenshots/get` | Full-page screenshot | $0.00234/call |

## One page, five ways to take it

One call each on Stripe's rate limits page. Its HTML runs to 869,000 characters; as Markdown it is 18,500; the passages about how many requests a second live mode allows come to 3,000, and the answer, 100 a second, is in the first of them. What you hand a model decides what the model costs, so settle first whether you need the page or the answer.

| What you want | Endpoint and price a call | Returned for this page |
| --- | --- | --- |
| To read an article or a document | [Page to Markdown](/apis/web/pages/get/), $0.0010 | 18,547 characters, headings and links kept |
| Only the parts that answer a question | [Relevant passages](/apis/web/pages/passages/list/), $0.0015 a page | 2,982 characters, opening with the table of limits |
| To parse the page yourself | [Page HTML](/apis/web/html/get/), $0.0015 | The whole HTML, 869,361 characters |
| To keep evidence or see the layout | [Screenshot](/apis/web/screenshots/get/), $0.00234 | A PNG 1,280 pixels wide |
| To find which page has the answer | [Web search](/apis/web/results/search/), $0.0015 | 10 results with excerpts, this page fourth |

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## A whole site: crawl the pages, then turn a list page into a table

Tried on the practice site books.toscrape.com. `web.pages.list` crawls from the home page and returned 10 pages with their titles and text in one call. Then `web.pages.records.list` on the Travel category, asked for title, price and availability, returned 11 books with all three filled in; the first is It's Only the Himalayas, £45.17, In stock. The two calls cost $0.0035, with no selectors to write and none to fix when the page changes.

| For a whole site | Which one | Cost |
| --- | --- | --- |
| The text of every page | [Site crawl](/apis/web/pages/list/), up to 10 pages a call, for a small site or a first look | $0.0015 for 10 pages |
| Hundreds of pages or more: list the addresses, then read each | [Site URL list](/apis/web/urls/list/), up to 200 for $0.0015, then page by page | $1.00 to read 1,000 |
| The same fields from every page | [Structured extraction](/apis/web/pages/records/list/), one page a call | $2.00 for 1,000 pages |

Recorded on 2026-12-26. Prices and results change; run it again for today's.

## Write your own scraper, or call an endpoint?

For one or two simple sites that seldom change, your own script will do. For many different sites, pages that load by script, or an AI that needs to read a page now and then, call an endpoint: the browser, proxies, parsing and retries are inside it, and a failed call is free. DataXAPI reads public pages only and does not sign in for you.

## Good to know before you call

- **Page sizes**: A list returns 5 to 200 items a page, depending on the endpoint. Each list is one page: there is no next page to ask for.
- **Fields it cannot give**: 3 of the 10 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### What is the difference between a web scraping API and a web crawler API?

Scraping takes an address and returns that page: `web.pages.get`. Crawling takes a site and follows its links to bring back up to 10 pages a call: `web.pages.list`. Both work with the same key.

### Can it read pages that load by script?

Yes, for public pages. Call `web.pages.get` once and see whether the text is all there; take a screenshot to compare with what a visitor sees. Pages behind a login cannot be read.

### How do Claude and Cursor read pages with it?

Connect DataXAPI's MCP server and say “read this page, tell me the limit and quote it”; the AI picks the whole page or just the passages. One search and three pages read come to about $0.0045.

### What Web data can I get through the API?

10 endpoints: pages, html, urls, results, screenshots. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Web API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/web/pages/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Web API priced?

Per call, no subscription. From $0.0010 a call; each endpoint's page shows its own price. 1 endpoint is charged by the item returned, with a least and a most a call. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to find the pages AI cites and read them in full](https://dataxapi.com/guides/read-the-pages-ai-assistants-cite.md)
- [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](https://dataxapi.com/answers/track-your-brand-in-chinese-ai-assistants.md)
- [Web search API for AI agents: how to choose, and prices](https://dataxapi.com/answers/web-search-api-for-ai-agents.md)
- [URL to Markdown API: web pages as text an AI can read](https://dataxapi.com/answers/url-to-markdown-api.md)
- [Website screenshot API: a full page from a URL](https://dataxapi.com/answers/website-screenshot-api.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-27 06:22 UTC. Catalog revision 974cce55a7e1570e. [HTML version](https://dataxapi.com/apis/web/)
