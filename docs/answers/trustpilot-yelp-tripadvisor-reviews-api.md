# Trustpilot, Yelp, Tripadvisor and Airbnb reviews API

On Yelp's own API, plans with reviews start at $299 a month, for up to 3 excerpts per business. DataXAPI returns full reviews from all four with one key: Yelp $0.0003 for 10, Tripadvisor $0.0009 for 20, Trustpilot $0.002 for 20, Airbnb $0.003 for 20. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Page through a business's Yelp reviews by ID: text, stars and date, or only the reviews that mention a word | [`yelp.places.reviews.list`](../apis/yelp/places/reviews/list.md) | $0.0003 a call |
| Page through the Tripadvisor reviews of a hotel, restaurant or attraction from its link: title, text, rating and date | [`tripadvisor.places.reviews.list`](../apis/tripadvisor/places/reviews/list.md) | $0.0009 a call |
| Enter a company's website domain and get its 20 latest Trustpilot reviews: title, text, stars and date | [`trustpilot.companies.reviews.list`](../apis/trustpilot/companies/reviews/list.md) | $0.002 a call |
| Get an Airbnb listing's guest reviews by ID: text, rating, date and the host's reply, optionally only those since a day | [`airbnb.listings.reviews.list`](../apis/airbnb/listings/reviews/list.md) | $0.003 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do you send to each, and what comes back?

The fields are the same on all four, `text`, `rating` and `published_at`, so one parser reads them.

| Site | You send | Reviews a call | Also has | A call |
| --- | --- | --- | --- | --- |
| Yelp | Business ID, and a word if you like | 10, pages on | Only reviews that mention a word | $0.0003 |
| Tripadvisor | A hotel, restaurant or attraction link | 20, pages on | Review titles | $0.0009 |
| Trustpilot | A company's domain | The latest 20 | Review titles | $0.002 |
| Airbnb | Listing ID | 20 | Host replies, a start date | $0.003 |

## What does Yelp's own API cost?

Its public prices on December 22, 2026: Base at $229 a month has no reviews, Enhanced at $299 has up to 3 excerpts per business, Premium at $643 up to 7, and all are excerpts, not full reviews. Tripadvisor's Content API is marked deprecated, with a move to its new platform, Terra.

## What is the fastest way to see a problem?

Two numbers: the share of low ratings and the share answered. For one listing in Tokyo, 17 of 20 reviews had five stars and the host had answered 19. If your low share is rising and your replies are falling, answer first, then read what the low ones have in common.

To see how common one complaint is, send `query` to the Yelp endpoint, `parking` for example, and only reviews that mention it come back.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Yelp reviews, $0.0003 a call
npx dataxapi call yelp.places.reviews.list 'id=qsvPv_kG54edl-pOF9mDbA'

# Tripadvisor reviews, $0.0009 a call
npx dataxapi call tripadvisor.places.reviews.list 'url=https://www.tripadvisor.com/Hotel_Review-g60763-d93450-Reviews-Hotel.html'

# Trustpilot reviews, $0.002 a call
npx dataxapi call trustpilot.companies.reviews.list 'domain=example.org'

# Yelp reviews: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call yelp.places.reviews.list 'id=qsvPv_kG54edl-pOF9mDbA' --pages 5 --max-spend 0.0015 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/yelp/places/reviews/list" \
  --data-urlencode "id=qsvPv_kG54edl-pOF9mDbA" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `yelp.places.reviews.list` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "06b3bd0e-fc93-4453-bdae-6c3a26f2bc3f",
  "data": {
    "items": [
      {
        "id": "1507014946602560",
        "parent_id": "1525511166297232",
        "text": "The instructions were clear and easy to follow.",
        "rating": 5,
        "published_at": "2026-12-17T05:59:49.000Z",
        "url": "https://reviews.example.org/1507014946602560"
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": "c1.GyoNiHUkIcWttA6unxeqN_GLFJAsPTYoLTsZ4FtA",
    "cursor_expires_at": "2026-12-18T00:22:31.000Z",
    "has_more": true,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "yelp.places.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:52:31.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "capability",
      "version": "capability",
      "reply": "capability"
    },
    "billing": {
      "amount": "0.0003",
      "currency": "USD",
      "balance_after": "9.9997"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [Yelp: Places API plans](https://business.yelp.com/data/products/places-api/)
- [Tripadvisor: Content API deprecation](https://tripadvisor-content-api.readme.io/reference/overview)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/trustpilot-yelp-tripadvisor-reviews-api/
