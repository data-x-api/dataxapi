# Zillow property data by API: 4 ways and what they cost

Zillow's own Zestimate API covers about 100 million homes, but for businesses that apply. Without waiting you can read the listings, prices, Zestimates and rent estimates on Zillow itself: with DataXAPI, 1,000 homes come to $2.00 and a page of 20 from a city search to $0.003, as soon as you sign up. DataXAPI's endpoints here are from $0.002 a call, and a failed call is not charged; what others do was checked on 2026-12-22, with sources below.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up one Zillow home by link: address, beds, baths, area, price and status, with its Zestimate and rent estimate | [`zillow.listings.get`](../apis/zillow/listings/get.md) | $0.002 a call |
| Search Zillow homes by city and state: address, beds, baths, area and link, 20 a page | [`zillow.listings.search`](../apis/zillow/listings/search.md) | $0.003 a call |
| Search Airbnb by destination: title, price shown, check-in and check-out dates, rating, review count and image | [`airbnb.listings.search`](../apis/airbnb/listings/search.md) | $0.003 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do the four differ?

Read on each site on December 22, 2026. Ask first whether you want Zillow's own figures, or a record of the property.

| Way | What you get | 1,000 home lookups | To start |
| --- | --- | --- | --- |
| Zillow's Zestimate API | Estimates for about 100 million homes | Not published | Business use, by request, through Bridge |
| **DataXAPI** | Zillow's listings, prices, Zestimate and rent estimate | $2.00; finding the 1,000 first is $0.15 (50 pages of 20) | Sign up; no monthly fee |
| ZillAPI | Zillow homes and search | $5 (1,000 credits; a home is 1, and a search 1 for each home returned) | $5 a month |
| RentCast | 150 million property records, sale and rent comparables, from its own database | $74 | 50 requests a month free, then from $74 a month |

## Which endpoint has the number you want?

A search gives the list without prices; prices and estimates are in the lookup of one home.

| What you want | Endpoint | What you send | A call |
| --- | --- | --- | --- |
| Homes listed in a city: address, beds, baths, area, link | `zillow.listings.search` | City and state, like Austin, TX | $0.003 (20 homes) |
| One home's price, Zestimate, rent estimate and status | `zillow.listings.get` | The Zillow link | $0.002 |
| Short stays in the same city: total price, rating, reviews | `airbnb.listings.search` | Destination, with dates if you like | $0.003 (a page) |

## Long let or short stay: Zillow and Airbnb together

Two lines for one city. For Austin on December 22: a page of 20 homes on Zillow, then the price and rent estimate of each; and a page of 20 stays on Airbnb for five nights, January 3 to 8, 2027, which came to $98.80 to $601 a night with a median of $172.50. They are not the same homes, so this shows the city's level, not what one home would earn.

Airbnb gives the total for the stay as text, such as “$932 USD for 5 nights”: divide it yourself for a night, and keep the dates with it.

## How many calls to screen a city for rentals?

50 pages of search give 1,000 homes, and one lookup each gives price and rent: $2.15. Put them in rough order by rent × 12 ÷ price, then look at each. One in Austin: $1,494 × 12 ÷ $198,900, about 9%, both of them estimates and before tax, insurance and upkeep.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Zillow property details and Zestimate, $0.002 a call
npx dataxapi call zillow.listings.get 'url=https://www.zillow.com/homedetails/Example/12345678_zpid/'

# Zillow property search, $0.003 a call
npx dataxapi call zillow.listings.search 'query=Boston, MA'

# Airbnb listings search, $0.003 a call
npx dataxapi call airbnb.listings.search 'query=Rome'

# Zillow property search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call zillow.listings.search 'query=Boston, MA' --pages 5 --max-spend 0.015 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/zillow/listings/get" \
  --data-urlencode "url=https://www.zillow.com/homedetails/Example/12345678_zpid/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `zillow.listings.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "ef55564d-ebda-4020-93ba-62d9d2e0a56c",
  "data": {
    "item": {
      "id": "1050193338645071",
      "url": "https://homes.example.org/boston/1050193338645071",
      "street": "18 Juniper Hollow Way",
      "city": "Boston",
      "state": "MA",
      "beds": 3,
      "baths": 2,
      "area_sqft": 1104,
      "price": "198900",
      "currency": "USD",
      "zestimate": "198900",
      "rent_zestimate": "1494",
      "status": "For sale"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "zillow.listings.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- Zillow Group: Zestimate API
- ZillAPI pricing
- RentCast API

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/compare/zillow-property-data-apis/
