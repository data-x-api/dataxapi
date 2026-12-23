# Zillow API

DataXAPI searches Zillow by city, 20 homes a page, for $0.0030, and looks up a home's price, beds, baths, area, Zestimate and rent estimate from its link for $0.0020. No access request to Zillow.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Zillow property search | Keyword · `GET /v1/zillow/listings/search` | Property listing list | $0.0030/call |
| Zillow property details and Zestimate | URL · `GET /v1/zillow/listings/get` | Property listing | $0.0020/call |

## The 2 endpoints for Zillow, and what each returns

- [Zillow property search](https://dataxapi.com/apis/zillow/listings/search.md): Search Zillow homes by city and state: address, beds, baths, area and link, 20 a page.
- [Zillow property details and Zestimate](https://dataxapi.com/apis/zillow/listings/get.md): Look up one Zillow home by link: address, beds, baths, area, price and status, with its Zestimate and rent estimate.

## Endpoints

### Properties (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zillow property search](https://dataxapi.com/apis/zillow/listings/search.md) | Keyword · `GET /v1/zillow/listings/search` | Property listing list | $0.0030/call |
| [Zillow property details and Zestimate](https://dataxapi.com/apis/zillow/listings/get.md) | URL · `GET /v1/zillow/listings/get` | Property listing | $0.0020/call |

## One real DataXAPI call: 20 homes in Austin, and what one would rent for

`zillow.listings.search` for `Austin, TX` gave 20 homes on the first page, 2,425 square feet at the median, 14 of them with three or four bedrooms. `zillow.listings.get` on another home in the city: 3 beds, 2 baths, 1,104 square feet, a page price and Zestimate of $198,900, and a rent estimate of $1,494 a month.

The two estimates give a rough gross yield: 1,494 × 12 ÷ 198,900, about 9%, before tax, insurance and upkeep. Use it to put a list of homes in order, then look at each.

Recorded on 2026-12-18. Prices and results change; run it again for today's.

## Who can use Zillow's own API

Zillow has a Zestimate API covering about 100 million US homes, but says it is really for commercial use by businesses; you request access and call it through its Bridge platform. For research it points to free CSV files, which are totals by city and neighborhood, not single homes.

| What you need | The official API | With DataXAPI |
| --- | --- | --- |
| Search homes by city | Not among its public offerings | `zillow.listings.search`, $0.0030 a page |
| One home's Zestimate | Bridge, for approved businesses | `zillow.listings.get`, $0.0020 a call |
| City and neighborhood trends | Free CSV files | Total it from the listings |

Read on 2026-12-22 in the platform's own documents: [Zillow Group: Zestimate API](https://www.zillowgroup.com/developers/api/zestimate/zestimates-api/) · [Zillow Group: public data](https://www.zillowgroup.com/developers/public-data/)

## Good to know before you call

- **Page sizes**: A list returns 20 items a page. Every list goes on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own.
- **Fields it cannot give**: 1 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### What do 1,000 valuations cost?

Finding 1,000 homes takes 50 search pages, then one lookup each: $2.15 in all.

### What Zillow data can I get through the API?

2 endpoints: listings. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Zillow API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/zillow/listings/search`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Zillow API priced?

Per call, no subscription. From $0.0020 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Zillow property data by API: 4 ways and what they cost](https://dataxapi.com/compare/zillow-property-data-apis.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-23 01:25 UTC. Catalog revision 973ccc0e2a65106f. [HTML version](https://dataxapi.com/apis/zillow/)
