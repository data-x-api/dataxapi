# Export App Store and Google Play reviews, rivals' too

For your own app, Apple and Google have official APIs, though Google's covers the last week only; for a rival's app neither will do. With DataXAPI, an app ID or package name pages through any app's reviews: 30 a page from the App Store, 40 from Google Play, $0.003 a page. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Page through an app's App Store reviews by country: title, text, stars, app version and date, 30 a page | [`app_store.apps.reviews.list`](../apis/app_store/apps/reviews/list.md) | $0.003 a call |
| Page through an app's Google Play reviews: text, stars, app version, date and the developer's reply, 40 a page, by country and language | [`google_play.apps.reviews.list`](../apis/google_play/apps/reviews/list.md) | $0.003 a call |
| Search the App Store by keyword and country: developer, rating, number of ratings, price, version and app ID | [`app_store.apps.search`](../apis/app_store/apps/search.md) | $0.0009 a call |
| Search Google Play by keyword and country: developer, rating, price, installs and package name | [`google_play.apps.search`](../apis/google_play/apps/search.md) | $0.0009 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What do the official APIs give?

Both are for developers replying to their own users:

|  | App Store Connect API | Google Play Reply to Reviews API | DataXAPI |
| --- | --- | --- | --- |
| Which apps | In your own account | In your own account | Any public app |
| How far back | Lists all reviews | Added or changed in the last week | From the latest back: up to 500 per country on the App Store, up to 200 per language on Google Play |
| Limits | Rate limited by key | 200 reads an hour | Pay by the page |
| Developer's replies | Yes | Yes | On Google Play |

## What does it cost to export an app's reviews?

The App Store gives 30 a page: 500 from one country take 17 pages, $0.051. Google Play gives 40: one language goes 5 pages back, 200 reviews returned, $0.015. Another country on the App Store, or another language on Google Play, is another set of reviews, fetched apart; Google Play takes both a country and a language. Pages may repeat a review, so drop repeats by ID: of 200 returned, the four apps we measured kept 160 to 200. Reviews come with stars, text and date, and most with the app version.

For just the latest batch, paste a link: the [app review export](https://dataxapi.com/tools/app-review-export/?ref=gh-answers) is free 3 times a day, keeps the one and two stars in one tap, and downloads as CSV.

## What should you look at first?

Group by app version first and look at the share of one and two stars: a jump on one version points to that release. Then have an AI sort the low ratings into crashes, sign-in, billing, ads and missing features, and count them. For a rival, read it the other way round: what its users keep complaining of is what you can sell.

The App Store keeps reviews by country: set `region` to a two-letter code such as `us`, `jp` or `de`, and fetch each apart. Google Play keeps them by language: change `lang`, as another country alone mostly returns the same ones.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# App Store reviews, $0.003 a call
npx dataxapi call app_store.apps.reviews.list 'id=310633997' 'region=us'

# Google Play reviews, $0.003 a call
npx dataxapi call google_play.apps.reviews.list 'id=com.android.chrome' 'region=us' 'lang=en'

# App Store search, $0.0009 a call
npx dataxapi call app_store.apps.search 'query=coffee' 'region=us'

# App Store reviews: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call app_store.apps.reviews.list 'id=310633997' 'region=us' --pages 5 --max-spend 0.015 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/app_store/apps/reviews/list" \
  --data-urlencode "id=310633997" \
  --data-urlencode "region=us" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `app_store.apps.reviews.list` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "55bbcba7-1aff-4609-ace6-4d6aa2302e38",
  "data": {
    "items": [
      {
        "id": "1162216959062708",
        "parent_id": "1455806316598286",
        "text": "The instructions were clear and easy to follow.",
        "rating": 5,
        "title": "Easy to follow",
        "published_at": "2026-12-16T13:42:02.000Z",
        "version": "3.8.2"
      },
      // … 29 more
    ]
  },
  "page": {
    "next_cursor": "c1.pKNQnVi_kjdIFBRPrzj7XthH9rsMCq2uOSfME9DX",
    "cursor_expires_at": "2026-12-18T00:39:12.000Z",
    "has_more": true,
    "returned": 30
  },
  "warnings": [],
  "meta": {
    "capability": "app_store.apps.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:12.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "reply": "capability", "url": "capability" },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-22.

- [Google: Reply to Reviews API](https://developers.google.com/android-publisher/reply-to-reviews)
- [Apple: list all customer reviews for an app](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-apps-_id_-customerreviews)

## Read next

- Guide: [How to export App Store and Google Play reviews to CSV, for any app](../guides/export-app-store-google-play-reviews.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-app-store-and-google-play-reviews/
