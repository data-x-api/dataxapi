# App Store API

DataXAPI pages through any App Store app's reviews by its ID, 30 a page, for $0.0030, and searches apps and reads their ratings and versions for $0.0009. Rivals' apps too, with no Apple developer account.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| App Store search | Keyword + Country or region code · `GET /v1/app_store/apps/search` | Store app list | $0.0009/call |
| App Store reviews | ID + Country or region code · `GET /v1/app_store/apps/reviews/list` | App or business review list | $0.0030/call |
| App Store app details | ID + Country or region code · `GET /v1/app_store/apps/get` | Store app | $0.0009/call |

## The 3 endpoints for App Store, and what each returns

- [App Store app details](https://dataxapi.com/apis/app_store/apps/get.md): Look up one app on the US App Store by ID: description, developer, rating, price, current version and last update.
- [App Store search](https://dataxapi.com/apis/app_store/apps/search.md): Search the App Store by keyword and country: developer, rating, number of ratings, price, version and app ID.
- [App Store reviews](https://dataxapi.com/apis/app_store/apps/reviews/list.md): Page through an app's App Store reviews by country: title, text, stars, app version and date, 30 a page.

## Endpoints

### Apps (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [App Store search](https://dataxapi.com/apis/app_store/apps/search.md) | Keyword + Country or region code · `GET /v1/app_store/apps/search` | Store app list | $0.0009/call |
| [App Store app details](https://dataxapi.com/apis/app_store/apps/get.md) | ID + Country or region code · `GET /v1/app_store/apps/get` | Store app | $0.0009/call |
| [App Store reviews](https://dataxapi.com/apis/app_store/apps/reviews/list.md) | ID + Country or region code · `GET /v1/app_store/apps/reviews/list` | App or business review list | $0.0030/call |

## One real DataXAPI call: 30 Facebook reviews from one day, split down the middle

The latest page of Facebook's US reviews, from `app_store.apps.reviews.list`, held 30 written on one day: 14 with five stars, 12 with one, and hardly any between. An average would say “a little over three”; the spread says a group of users is angry. What the one-star reviews kept saying: accounts suspended by mistake, friends' posts not showing, and no wish for AI.

| Stars | Reviews |
| --- | --- |
| 5 | 14 |
| 3 | 2 |
| 2 | 2 |
| 1 | 12 |

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## Can Apple's API give you a rival's reviews?

No. The App Store Connect API lists the reviews of apps in your own account, for a developer to reply to, and is called with your account's key.

| What you need | The official API | With DataXAPI |
| --- | --- | --- |
| Your own app's reviews | Yes, with a developer account | Yes, $0.0030 a page |
| A rival app's reviews | No | Yes, $0.0030 a page |
| Search apps by keyword | Not in App Store Connect; Apple has a separate public search API | `app_store.apps.search`, $0.0009 a call |

Read on 2026-12-22 in the platform's own documents: [Apple: list all customer reviews for an app](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-apps-_id_-customerreviews)

## Good to know before you call

- **Page sizes**: A list returns 18 to 30 items a page, depending on the endpoint. 1 of the 2 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 3 of the 3 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Where is the app ID?

In the App Store link: the digits after `id`, as in `id284882215` at the end of an apps.apple.com address. Or search the name with `app_store.apps.search`; each result has its ID.

### What does it cost to export an app's reviews?

At 30 a page, the latest 500 from one country take 17 pages, $0.0510.

### What App Store data can I get through the API?

3 endpoints: apps. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the App Store API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/app_store/apps/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the App Store API priced?

Per call, no subscription. From $0.0009 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to find a rival app's weak spots in its store reviews](https://dataxapi.com/guides/find-complaints-in-app-reviews.md)
- [Export App Store and Google Play reviews, rivals' too](https://dataxapi.com/answers/export-app-store-and-google-play-reviews.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-24 01:00 UTC. Catalog revision 77ee6af28bb1a495. [HTML version](https://dataxapi.com/apis/app_store/)
