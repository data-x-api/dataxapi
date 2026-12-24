# Google Play API

DataXAPI pages through any Google Play app's reviews by package name, 40 a page with the developer's replies, for $0.0030, and reads its rating, review count, installs and last update for $0.0009. Rivals' apps too.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Google Play search | Keyword + Country or region code · `GET /v1/google_play/apps/search` | Store app list | $0.0009/call |
| Google Play reviews | ID + Country or region code + Language code · `GET /v1/google_play/apps/reviews/list` | App or business review list | $0.0030/call |
| Google Play app details | ID + Country or region code · `GET /v1/google_play/apps/get` | Store app | $0.0009/call |

## The 3 endpoints for Google Play, and what each returns

- [Google Play app details](https://dataxapi.com/apis/google_play/apps/get.md): Look up one Google Play app by package name: description, developer, rating, review count, installs and last update, by country.
- [Google Play search](https://dataxapi.com/apis/google_play/apps/search.md): Search Google Play by keyword and country: developer, rating, price, installs and package name.
- [Google Play reviews](https://dataxapi.com/apis/google_play/apps/reviews/list.md): Page through an app's Google Play reviews: text, stars, app version, date and the developer's reply, 40 a page, by country and language.

## Endpoints

### Apps (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Play search](https://dataxapi.com/apis/google_play/apps/search.md) | Keyword + Country or region code · `GET /v1/google_play/apps/search` | Store app list | $0.0009/call |
| [Google Play app details](https://dataxapi.com/apis/google_play/apps/get.md) | ID + Country or region code · `GET /v1/google_play/apps/get` | Store app | $0.0009/call |
| [Google Play reviews](https://dataxapi.com/apis/google_play/apps/reviews/list.md) | ID + Country or region code + Language code · `GET /v1/google_play/apps/reviews/list` | App or business review list | $0.0030/call |

## One real DataXAPI call: what Spotify's low ratings complain of

The latest page of Spotify's US reviews held 40, all from one day: 24 with five stars, 10 with one or two, and a reply from the developer on 8 of the 40. What those 10 said most was that they still get ads while paying, then that shuffle keeps playing the same songs. If you make a music product, those are two selling points ready to use.

That day `google_play.apps.get` gave a rating of 4.35, 36.8 million ratings, over a billion installs and an update on December 15.

Recorded on 2026-12-17. Prices and results change; run it again for today's.

## Can Google's API give you a rival's reviews?

No, and even your own go back a week. Google Play's Reply to Reviews API returns reviews of your app that were added or changed in the last week, with 200 reads an hour; older ones are downloaded as CSV from the console.

| What you need | The official API | With DataXAPI |
| --- | --- | --- |
| Reviews older than a week | CSV from the console, your own only | The latest 200 in each language, $0.0030 a page |
| A rival app's reviews | No | Yes, by package name |
| A rival's installs and last update | Not offered | `google_play.apps.get`, $0.0009 a call |

Read on 2026-12-22 in the platform's own documents: [Google: Reply to Reviews API](https://developers.google.com/android-publisher/reply-to-reviews)

## Good to know before you call

- **Page sizes**: A list returns 20 to 40 items a page, depending on the endpoint. 1 of the 2 lists go on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own. The others return one page only.
- **Fields it cannot give**: 3 of the 3 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Where is the package name?

In the Google Play link, after `id=`: `com.spotify.music`, for example.

### What Google Play data can I get through the API?

3 endpoints: apps. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Google Play API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/google_play/apps/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Google Play API priced?

Per call, no subscription. From $0.0009 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [How to find a rival app's weak spots in its store reviews](https://dataxapi.com/guides/find-complaints-in-app-reviews.md)
- [Export App Store and Google Play reviews, rivals' too](https://dataxapi.com/answers/export-app-store-and-google-play-reviews.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-24 01:00 UTC. Catalog revision 77ee6af28bb1a495. [HTML version](https://dataxapi.com/apis/google_play/)
