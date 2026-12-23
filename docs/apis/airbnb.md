# Airbnb API

DataXAPI searches Airbnb by destination with price, dates, rating and review count for $0.0030, and gets a listing's guest reviews and the host's replies by its ID for $0.0030.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Airbnb listings search | Keyword · `GET /v1/airbnb/listings/search` | Short stay list | $0.0030/call |
| Airbnb reviews | ID · `GET /v1/airbnb/listings/reviews/list` | App or business review list | $0.0030/call |

## The 2 endpoints for Airbnb, and what each returns

- [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list.md): Get an Airbnb listing's guest reviews by ID: text, rating, date and the host's reply, optionally only those since a day.
- [Airbnb listings search](https://dataxapi.com/apis/airbnb/listings/search.md): Search Airbnb by destination: title, price shown, check-in and check-out dates, rating, review count and image.

## Endpoints

### Properties (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Airbnb listings search](https://dataxapi.com/apis/airbnb/listings/search.md) | Keyword · `GET /v1/airbnb/listings/search` | Short stay list | $0.0030/call |
| [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list.md) | ID · `GET /v1/airbnb/listings/reviews/list` | App or business review list | $0.0030/call |

## One real DataXAPI call: on Tokyo's first page, most are rated 4.9 or more

`airbnb.listings.search` for `Tokyo` gave 20 results on the first page: 17 of them rated 4.9 or more, and the lowest 4.77. Each has the dates and total the page showed, and the dates differ, so line them up before you compare prices.

The reviews of one of them: 17 of 20 with five stars, and the host had replied to 19.

Recorded on 2026-12-18. Prices and results change; run it again for today's.

## Does Airbnb have a public API?

Airbnb's API is for partners: it lets software for hosts with many listings bring them onto Airbnb and keep calendars and prices in sync. Reading other people's listings and reviews is not among what it does.

Read on 2026-12-22 in the platform's own documents: [Airbnb: partners](https://www.airbnb.com/partner)

## Good to know before you call

- **Page sizes**: A list returns 20 items a page. 1 of the 2 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 1 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### How do I get only recent reviews?

Send `since` with a date and only later reviews come back. Run it weekly and you pay for new ones only.

### What Airbnb data can I get through the API?

2 endpoints: listings. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Airbnb API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/airbnb/listings/reviews/list`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Airbnb API priced?

Per call, no subscription. All 2 endpoints cost $0.0030 a call. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Trustpilot, Yelp, Tripadvisor and Airbnb reviews API](https://dataxapi.com/answers/trustpilot-yelp-tripadvisor-reviews-api.md)
- [Zillow property data by API: 4 ways and what they cost](https://dataxapi.com/compare/zillow-property-data-apis.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-23 01:25 UTC. Catalog revision 973ccc0e2a65106f. [HTML version](https://dataxapi.com/apis/airbnb/)
