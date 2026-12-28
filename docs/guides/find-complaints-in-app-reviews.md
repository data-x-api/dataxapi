# How to find a rival app's weak spots in its store reviews

DataXAPI pulls a rival's reviews from the App Store and Google Play; keep the one and two stars, and count the complaints by kind. 3 endpoints do it: Google Play search → Google Play reviews → App Store reviews. The worked example below is 23 calls and costs $0.0669 in all; a failed call is not charged.

You end up with a ranked list of complaints: what a rival's users dislike most, which version has a high share of low ratings and is worth a closer look, and where you already do better.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Google Play by keyword and country: developer, rating, price, installs and package name | [`google_play.apps.search`](../apis/google_play/apps/search.md) | $0.0009 a call |
| Page through an app's Google Play reviews: text, stars, app version, date and the developer's reply, 40 a page, by country and language | [`google_play.apps.reviews.list`](../apis/google_play/apps/reviews/list.md) | $0.003 a call |
| Page through an app's App Store reviews by country: title, text, stars, app version and date, 30 a page | [`app_store.apps.reviews.list`](../apis/app_store/apps/reviews/list.md) | $0.003 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Google Play search

Search your category for each app's package name in `id`, its rating and installs, and pick 3 to 5. ([Google Play search](../apis/google_play/apps/search.md), $0.0009 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_play.apps.search(query="coffee", region="us")
print(result["data"]["items"])
```

### Step 2: Google Play reviews

Page through reviews by package name, 40 a page, by country and language. Keep those with a `rating` of 1 or 2 first. ([Google Play reviews](../apis/google_play/apps/reviews/list.md), $0.003 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_play.apps.reviews.list(id="com.android.chrome", region="us", lang="en")
print(result["data"]["items"])
```

### Step 3: App Store reviews

Then the App Store's, 30 a page, by the numeric ID and `region`, such as us. Work out the share of low ratings for each store apart, and look first at the complaints both have. ([App Store reviews](../apis/app_store/apps/reviews/list.md), $0.003 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.app_store.apps.reviews.list(id="310633997", region="us")
print(result["data"]["items"])
```

## What the example costs

One search, then one app's latest 200 on Google Play and 500 on the App Store

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Google Play search](../apis/google_play/apps/search.md) | 1 | $0.0009 | $0.0009 |
| [Google Play reviews](../apis/google_play/apps/reviews/list.md) | 5 | $0.003 | $0.015 |
| [App Store reviews](../apis/app_store/apps/reviews/list.md) | 17 | $0.003 | $0.051 |
| Total | 23 |  | $0.0669 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- Of Spotify's latest 40 on December 17, 10 had one or two stars: 2 said they still get ads while paying, 1 that shuffle repeats the same songs, and several that choosing or skipping songs costs money. 40 show which complaints exist; ranking them takes a few hundred.
- An average hides things. Of 30 Facebook reviews from one day, 14 had five stars and 12 had one: look at the spread.
- Group the reviews that have a version by it and work out each version's share of low ratings, not the count: a version more people run has more complaints anyway. Where the share jumps, read the reviews to find out why.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Google Play search, $0.0009 a call
npx dataxapi call google_play.apps.search 'query=coffee' 'region=us'

# Google Play reviews, $0.003 a call
npx dataxapi call google_play.apps.reviews.list 'id=com.android.chrome' 'region=us' 'lang=en'

# App Store reviews, $0.003 a call
npx dataxapi call app_store.apps.reviews.list 'id=310633997' 'region=us'

# Google Play reviews: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call google_play.apps.reviews.list 'id=com.android.chrome' 'region=us' 'lang=en' --pages 5 --max-spend 0.015 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to read the latest 200 English reviews of com.spotify.music on Google Play in the US. Take the one and two stars, sort the complaints into groups with counts and two quotes each, and tell me which I could turn into selling points. Spend no more than $0.02.

## Read next

- [Export App Store and Google Play reviews, rivals' too](../answers/export-app-store-and-google-play-reviews.md)
- Guide: [How to export App Store and Google Play reviews to CSV, for any app](../guides/export-app-store-google-play-reviews.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/find-complaints-in-app-reviews/
