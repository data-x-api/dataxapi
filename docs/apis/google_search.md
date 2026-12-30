# Google Search API

DataXAPI returns Google's organic results for $0.0009 a search ($0.90 for 1,000) and AI Overviews for $0.00192. The same key reads AI Mode, News, Maps businesses, Images, Scholar, Patents, Jobs, autocomplete and monthly search volume.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Google search with page text | Keyword · `GET /v1/google_search/sources/search` | Result with page text list | $0.0075/call |
| Google search results | Keyword · `GET /v1/google_search/results/search` | Web search result list | $0.0009/call |
| Google Images search | Keyword · `GET /v1/google_search/images/search` | Web image list | $0.0009/call |
| Google Scholar search | Keyword · `GET /v1/google_search/scholar/search` | Scholarly work list | $0.0020/call |

Also known as: Google 搜索, 谷歌搜索

## The 27 endpoints for Google Search, and what each returns

- [Google search with page text](https://dataxapi.com/apis/google_search/sources/search.md): Search Google and get the text of up to five result pages as Markdown in the same call, ready for an AI to read.
- [Google search results](https://dataxapi.com/apis/google_search/results/search.md): Get Google's organic results for a query: position, title, link and snippet, by country, language and city, up to two pages.
- [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related.md): Enter a word and get what the Google search box suggests now, in order, by country and language.
- [Google Images search](https://dataxapi.com/apis/google_search/images/search.md): Search Google Images by keyword: image link, size, thumbnail and the page each is on, 20 a call.
- [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search.md): Search Google Scholar by keyword: paper title, year, publication, citation count, snippet and PDF link.
- [Google Patents search](https://dataxapi.com/apis/google_search/patents/search.md): Search Google Patents by keyword: publication number, title, assignee, inventor, filing and publication dates, and PDF link.
- [Google local results](https://dataxapi.com/apis/google_search/local_results/search.md): Get the local businesses Google shows for a keyword and city: 20 a call with address, rating, review count and coordinates.
- [Google News search](https://dataxapi.com/apis/google_search/news/search.md): Search Google News by keyword: headline, publisher, time published and link, with a snippet where there is one, up to 20 a call.
- [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history.md): See how searches for a term moved on Google over the last 12 months (0 to 100), or from the last hour back to 2004, by country.
- [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list.md): Compare 2 to 5 keywords on one Google Trends scale: a series for each, where 100 is the busiest moment of any of them, from the last hour back to 2004, by country.
- [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list.md): See where 1 to 5 keywords are searched most: by country, or by state or province within one country. One keyword gives relative interest, 100 in the top place; several give each one's percentage in every place.
- [Google Flights search](https://dataxapi.com/apis/google_search/flights/search.md): Search Google Flights for one day between two airports, one way or round trip: each flight's price, airline, flight numbers, times, stops and total duration.
- [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list.md): Get the lowest fare for each day of a span on one route, one way or a round trip of set length, up to 120 days a call, to see which day is cheapest.
- [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search.md): Search Google Hotels by place and dates: each hotel's nightly and total price, rating, reviews, stars, amenities, position and photos, about 20 a call.
- [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get.md): Look up one hotel by ID: the nightly and total price and booking link on each site that sells it, with its address, phone, website, check-in and check-out times and amenities.
- [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search.md): Search the openings Google gathers from job sites: title, company, location, description and every apply link.
- [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get.md): See the AI Overview Google shows for a search: its full text and the pages it cites. Options include country, US state, city.
- [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get.md): Ask Google's AI Mode a question and get the full answer and the pages it cites. Options include country, US state, city, full screenshots.
- [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get.md): Get the expanded AI Overview from Google US with all of its citations, for questions up to 2,000 characters.
- [Google SERP](https://dataxapi.com/apis/google_search/full/results/search.md): Get a whole Google US results page in one call: ranked organic results plus People Also Ask, related searches, videos and products.
- [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list.md): Turn up to 20 Google redirect links into the addresses they point to, in one call.
- [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get.md): Get the US monthly search volume of up to 1,000 keywords in one call, with month-by-month figures.
- [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list.md): Track Google breakouts, volumes, growth, start time and activity by country and time window.
- [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list.md): Get up to 25 top queries by relative score and 25 rising queries by growth percentage.
- [Google Shopping search](https://dataxapi.com/apis/google_search/products/search.md): Search Google Shopping by keyword: product title, current and original price, seller, rating, review count, image and link across stores, in 18 countries, up to 10 a call. Made for comparing prices.
- [Google Videos search](https://dataxapi.com/apis/google_search/videos/search.md): Search Google Videos by keyword: title, link, position and description of videos on YouTube, Facebook, news sites and elsewhere, from the last day, week or year if you wish, 10 a call.
- [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search.md): Give the URL of a picture and Google Lens finds the same and similar pictures online and the pages they are on, up to 60 a call. For tracing a picture's source, copies and look-alike products.

## Endpoints

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Videos search](https://dataxapi.com/apis/google_search/videos/search.md) | Keyword · `GET /v1/google_search/videos/search` | Web search result list | $0.0015/call |

### Images (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Images search](https://dataxapi.com/apis/google_search/images/search.md) | Keyword · `GET /v1/google_search/images/search` | Web image list | $0.0009/call |

### Keywords (7)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list.md) | Several terms in one request + Country or region code · `POST /v1/google_search/keywords/comparison/list` | Search interest series list | $0.0040/call |
| [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history.md) | The keyword asked about + Country or region code · `GET /v1/google_search/keywords/history` | Search interest series | $0.0040/call |
| [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list.md) | Several terms in one request · `POST /v1/google_search/keywords/regions/list` | Search interest by region list | $0.0040/call |
| [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related.md) | Keyword · `GET /v1/google_search/keywords/related` | Search suggestion list | $0.0009/call |
| [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list.md) | The keyword asked about + Country or region code · `GET /v1/google_search/keywords/rising/list` | Related search list | $0.0040/call |
| [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list.md) | Country or region code · `GET /v1/google_search/keywords/trending/list` | Trending search list | $0.0040/call |
| [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get.md) | Several terms in one request · `POST /v1/google_search/keywords/volume/get` | Monthly keyword metrics list | $0.162/call |

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Shopping search](https://dataxapi.com/apis/google_search/products/search.md) | Keyword · `GET /v1/google_search/products/search` | Product list | $0.0010/call |

### Search and read (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google search with page text](https://dataxapi.com/apis/google_search/sources/search.md) | Keyword · `GET /v1/google_search/sources/search` | Result with page text list | $0.0075/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google search results](https://dataxapi.com/apis/google_search/results/search.md) | Keyword · `GET /v1/google_search/results/search` | Web search result list | $0.0009/call |

### Scholar (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search.md) | Keyword · `GET /v1/google_search/scholar/search` | Scholarly work list | $0.0020/call |

### Patents (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Patents search](https://dataxapi.com/apis/google_search/patents/search.md) | Keyword · `GET /v1/google_search/patents/search` | Patent publication list | $0.0009/call |

### Local results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google local results](https://dataxapi.com/apis/google_search/local_results/search.md) | Keyword + Where the account or creator is, as the platform writes it · `GET /v1/google_search/local_results/search` | Local business list | $0.0003/call |

### News (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google News search](https://dataxapi.com/apis/google_search/news/search.md) | Keyword · `GET /v1/google_search/news/search` | News result list | $0.0007/call |

### Flights (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Flights search](https://dataxapi.com/apis/google_search/flights/search.md) | Three-letter code of the departure airport + Three-letter code of the arrival airport + Departure date, such as 2027-03-10 · `GET /v1/google_search/flights/search` | Flight list | $0.0030/call |
| [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list.md) | Three-letter code of the departure airport + Three-letter code of the arrival airport + First snapshot date + Last snapshot date · `GET /v1/google_search/flights/calendar/list` | Lowest fare by day list | $0.0030/call |

### Hotels (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search.md) | Keyword + Check-in date, such as 2027-03-10 + Check-out date, after the check-in · `GET /v1/google_search/hotels/search` | Hotel list | $0.0030/call |
| [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get.md) | ID + Check-in date, such as 2027-03-10 + Check-out date, after the check-in · `GET /v1/google_search/hotels/get` | Hotel | $0.0030/call |

### Jobs (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search.md) | Keyword + Country or region code + Language code + Where the account or creator is, as the platform writes it · `GET /v1/google_search/jobs/search` | Job vacancy list | $0.0020/call |

### AI Overviews (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get.md) | Question · `POST /v1/google_search/ai_overviews/get` | AI answer and sources | $0.00192/call |

### AI Mode (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get.md) | Question · `POST /v1/google_search/ai_mode/get` | AI answer and sources | $0.00372/call |

### Full results (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google SERP](https://dataxapi.com/apis/google_search/full/results/search.md) | Keyword · `GET /v1/google_search/full/results/search` | Search results page | $0.00138/call |
| [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get.md) | Question · `POST /v1/google_search/full/ai_overviews/get` | AI answer and sources | $0.00564/call |

### Link resolution (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list.md) | Redirect links to resolve · `POST /v1/google_search/links/list` | Redirect target list | $0.00018/call |

### Image search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search.md) | Image URL · `GET /v1/google_search/lens/search` | Web image list | $0.0015/call |

## DataXAPI tested: 68% of English AI Overviews list a forum as a source

We looked up 57 buyer's questions, and every one had an AI Overview, with 8 sites among its sources at the median, twice ChatGPT's 4. In English 68% of them listed Reddit or another forum and 32% GitHub or another code host; in Chinese 63% listed developer communities such as CSDN. An overview gives a list of sources without saying which were used in the text, so all are counted.

| The same English questions | Source sites, median | Answers with a forum among them |
| --- | --- | --- |
| AI Overviews | 8 | 68% |
| AI Mode | 2 | 23% |
| Perplexity | 7 | 18% |
| ChatGPT | 4 | 2% |

Recorded on 2026-12-22. Prices and results change; run it again for today's.

## Does Google have a search results API?

The one most people used, the Custom Search JSON API, is closed to new customers, and existing ones have until January 1, 2027 to move. Google points to Vertex AI Search, for up to 50 chosen domains, and asks you to contact it for the whole web. We found no official API that returns AI Overviews or AI Mode answers.

| What you need | Google's own | With DataXAPI |
| --- | --- | --- |
| Results from the whole web | Custom Search, closed to new customers | `google_search.results.search`, $0.0009 a search |
| AI Overviews with their sources | None found | `google_search.ai_overviews.get`, $0.00192 an answer |
| People Also Ask, related, videos, products | None found | `google_search.full.results.search`, $0.00138 a search |
| Businesses on Maps | Places API, billed apart | `google_search.local_results.search`, $0.0003 a search |

Read on 2026-12-22 in the platform's own documents: [Google: Custom Search JSON API](https://developers.google.com/custom-search/v1/overview)

## Good to know before you call

- **Page sizes**: A list returns 5 to 2000 items a page, depending on the endpoint. 2 of the 21 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 10 of the 27 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I scrape Google AI Overviews with an API?

Send the search to `google_search.ai_overviews.get` and get the overview's full `text` and the pages it cites in `sources`, from any of 49 countries and territories, and in the US from a state or city. 1,000 searches come to $1.92.

### What do 10,000 Google searches cost?

Organic results come to $9.00; the whole page, with People Also Ask, related searches, videos and products, to $13.80. No monthly fee: you pay by the search.

### What Google Search data can I get through the API?

27 endpoints: videos, images, keywords, products, sources, flights, hotels, full. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Google Search API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/google_search/sources/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Google Search API priced?

Per call, no subscription. From $0.00018 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Which websites do AI assistants cite? 554 answers tested](https://dataxapi.com/answers/which-websites-ai-assistants-cite.md)
- [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand.md)
- [Bing Search API is retired: what to use instead](https://dataxapi.com/answers/bing-search-api-alternative.md)
- [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call.md)
- [Job postings API for Indeed, LinkedIn and Glassdoor](https://dataxapi.com/answers/job-postings-data-api.md)
- [Google search volume vs AI prompt volume for one keyword](https://dataxapi.com/answers/google-search-volume-vs-ai-prompt-volume.md)
- [Web search API for AI agents: how to choose, and prices](https://dataxapi.com/answers/web-search-api-for-ai-agents.md)
- [URL to Markdown API: web pages as text an AI can read](https://dataxapi.com/answers/url-to-markdown-api.md)
- [How to scrape Google AI Overviews with an API](https://dataxapi.com/answers/google-ai-overviews-api.md)
- [Google Scholar API: papers, citations and PDFs by keyword](https://dataxapi.com/answers/google-scholar-api.md)
- [DuckDuckGo search API: what the official one returns](https://dataxapi.com/answers/duckduckgo-search-api.md)
- [Google Patents API: search patents by keyword](https://dataxapi.com/answers/google-patents-api.md)
- [Does ChatGPT recommend different brands by country?](https://dataxapi.com/answers/does-chatgpt-recommend-different-brands-by-country.md)
- [Which AI assistants can you query by API? Full list](https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api.md)
- [What 1,000 ChatGPT answers with citations cost by API](https://dataxapi.com/compare/chatgpt-answers-and-citations-apis.md)
- [Google SERP API pricing: 5 services compared](https://dataxapi.com/compare/google-serp-apis.md)
- [AI visibility tracking cost per 1,000 answers: tools vs API](https://dataxapi.com/compare/ai-visibility-tools-vs-api.md)
- [AI answer data APIs compared: coverage, places, proof](https://dataxapi.com/compare/ai-answer-data-apis.md)

## Open-source tools on GitHub

- [Competitor teardown and bulk website traffic](https://github.com/data-x-api/seo-research-skills)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/google_search/)
