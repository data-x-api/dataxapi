# How to export App Store and Google Play reviews to CSV, for any app

Give the script a store link and it writes the reviews to CSV and counts the low ratings of each version. It works for any public app, a competitor's too, with no developer account. A page costs $0.003: 40 reviews on Google Play, 30 on the App Store, so 200 Google Play reviews are $0.015 and 500 App Store reviews are $0.051.

```sh
python3 app_reviews.py md.obsidian --region us --english --yes
```

**How far back it goes:** the latest 500 reviews per country on the App Store, and the latest 200 per language on Google Play. We paged six apps to the end on December 23, 2026; some stop earlier, such as Instagram in the US at 150. Another country on the App Store, or another language on Google Play, is another set. For a longer record, start now and export regularly.

Reviews come through [DataXAPI](https://dataxapi.com/?ref=gh-guide-en-app-reviews), paid by the page; errors are not charged.

Checked on December 24, 2026.

## Set up

Python 3.9 or later, nothing to install. Create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-guide-en-app-reviews); a new account has $0.10 of free credit with no card, enough for 33 pages.

```sh
git clone --depth 1 https://github.com/data-x-api/dataxapi
cd dataxapi/examples/app-reviews
export DATAXAPI_API_KEY=your_key
```

## Google Play reviews

The package name is what follows `id=` in the store link; the whole link works too. The first command only shows the price:

```sh
python3 app_reviews.py md.obsidian --region us --lang en --out obsidian-android.csv --english
python3 app_reviews.py md.obsidian --region us --lang en --out obsidian-android.csv --english --yes
```

The output on December 24, 2026:

```text
Page 1: 40 reviews, back to 2026-12-10
Page 2: 40 reviews, back to 2026-11-24
Page 3: 40 reviews, back to 2026-11-10
Page 4: 40 reviews, back to 2026-10-28
Page 5: 40 reviews, back to 2026-10-15

| Version | Reviews | 2 stars or fewer | Share | Average |
|---|---:|---:|---:|---:|
| 1.16.2 | 1 | 0 | 0% | 5.0 |
| 1.15.1 | 82 | 7 | 9% | 4.3 |
| 1.15.0 | 33 | 4 | 12% | 4.3 |
| 1.14.4 | 43 | 4 | 9% | 4.5 |
| 1.13.8 | 2 | 0 | 0% | 5.0 |
| 1.12.7 | 4 | 1 | 25% | 3.8 |
| 1.10.6 | 1 | 0 | 0% | 3.0 |
| 1.6.7 | 1 | 0 | 0% | 5.0 |
| 1.5.11 | 1 | 0 | 0% | 5.0 |
| not given | 32 | 6 | 19% | 4.2 |

200 reviews written to obsidian-android.csv. Charged $0.015 in all.
```

Version 1.15.1 has the most reviews, 82, and 7 of them are low. Compare versions with dozens of reviews: 1.12.7 shows 25%, but that is one review in four. "Not given" are reviews Google Play returned without a version.

## App Store reviews

A link already has the country in it, so `--region` is not needed:

```sh
python3 app_reviews.py https://apps.apple.com/us/app/id1557175442 --pages 20 --out obsidian-ios.csv --english --yes
```

```text
Page 1: 30 reviews, back to 2026-10-23
Page 2: 30 reviews, back to 2026-08-22
...
Page 17: 20 reviews, back to 2023-02-26

| Version | Reviews | 2 stars or fewer | Share | Average |
|---|---:|---:|---:|---:|
| 1.15.1 | 20 | 6 | 30% | 3.7 |
| 1.15.0 | 4 | 2 | 50% | 3.2 |
| 1.14.5 | 15 | 3 | 20% | 3.8 |
| 1.14.4 | 5 | 1 | 20% | 3.0 |
| 1.13.7 | 18 | 5 | 28% | 3.8 |
| 1.13.6 | 1 | 0 | 0% | 5.0 |
| 1.13.4 | 11 | 4 | 36% | 3.1 |
| 1.12.7 | 61 | 21 | 34% | 3.4 |
...

500 reviews written to obsidian-ios.csv. Charged $0.051 in all.
```

The dots stand for the pages and versions left out here; the run printed 17 pages and 38 versions. The App Store ratings are lower: 154 of the 500 reviews are 2 stars or fewer, 31%, against 22 of 200 on Google Play, 11%. The two sets cover different years, almost four on the App Store and ten weeks on Google Play, so compare a version with the same version: 1.15.1 is 30% low on the App Store (20 reviews) and 9% on Google Play (82).

## What is in the CSV

Both stores have the same columns, so the two files can go into one sheet: `store`, `country/language`, `version`, `rating`, `date`, `title`, `text`, `developer_reply`, `link`, `id`. Replies come from Google Play. User names are not included.

To keep only the 1 and 2 star reviews of both files:

```python
import csv

rows = [r for name in ("obsidian-android.csv", "obsidian-ios.csv") for r in csv.DictReader(open(name, encoding="utf-8-sig")) if r["rating"] and float(r["rating"]) <= 2]
with open("low.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print(f"{len(rows)} low ratings written to low.csv")
```

For the two files above it prints `176 low ratings written to low.csv`: 22 from Google Play and 154 from the App Store. Among those for 1.15, syncing comes up several times, such as "deleting half my notes after a simple sync error".

Give the `text` column to an AI and ask for the complaints grouped by cause, with a quote for each. Do not read the share of low ratings as customer satisfaction: people who write a review usually have something to say.

## Options

| Option | What it does |
|---|---|
| `--pages 20` | The most pages to fetch, 5 by default |
| `--since 2026-12-01` | Stop at this date, which saves money on regular exports |
| `--region gb` | The country; on the App Store each has its own reviews |
| `--lang de` | The language of the reviews, Google Play only |
| `--bad 3` | Count 3 stars as low too; 2 or fewer by default |
| `--out file.csv` | Use a new file for another app, language or date |
| `--english` | Messages and column names in English |

**For more from Google Play, change the language, not the country.** We tried it with OsmAnd on December 23: in English, Germany returned the same first 40 reviews as the US, while in German not one was the same.

## If it is interrupted

Run the same command again within an hour. Progress is saved after every page, and the page it stopped on is charged once. On December 23 we killed a run during page 3; the rerun went on from page 3, and four pages cost $0.012 in all. After an hour the position in the list expires: what was fetched is already in the CSV, and a new export needs another `--out`.

## What it costs at your volume

| Job | Pages | Cost |
|---|---:|---:|
| One app, Google Play in English, 200 reviews | 5 | $0.015 |
| One app, App Store in one country, 500 reviews | 17 | $0.051 |
| One app, App Store in the US, UK, Canada and Australia, 500 each | 68 | $0.204 |
| 10 competitors, both stores, as far back as they go | 220 | $0.66 |
| 10 competitors, both stores, 2 new pages a week, four weeks | 160 | $0.48 |

The endpoints and their prices on December 24, 2026:

| Endpoint | What it does | A call |
|---|---|---:|
| [`app_store.apps.reviews.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/app_store/apps/reviews/list.md) | Reviews of an app in one country, 30 a page | $0.003 |
| [`google_play.apps.reviews.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/google_play/apps/reviews/list.md) | Reviews of an app in one language, 40 a page | $0.003 |

Current prices are in [prices.json](https://dataxapi.com/prices.json?ref=gh-guide-en-app-reviews).

## How the official options differ

| Option | Whose apps | How much |
|---|---|---|
| This script | Any public app | Both stores in one format; paging, duplicates and resuming handled |
| [Google Play Developer API](https://developers.google.com/android-publisher/reply-to-reviews) | Your own | Reviews with text, created or changed in the last week |
| [App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-apps-_id_-customerreviews) | Your own | All reviews; needs a key from your developer account |
| [Play Console CSV files](https://support.google.com/googleplay/android-developer/answer/6135870?hl=en) | Your own | Monthly files of past reviews |

To export without code, the [web tool](https://dataxapi.com/tools/app-review-export/?ref=gh-guide-en-app-reviews) gives the latest 100 reviews of any app, free 3 times a day.

## Questions

**Why are there fewer rows than pages times 40?** Pages can overlap, and the script drops repeats by review ID. On December 23, five pages of Duolingo left 196 rows and five of ChatGPT 160.

**Can I get reviews from six months ago?** For an app with few reviews, often. OsmAnd's 200 on Google Play went back almost four months, while ChatGPT's covered less than an hour.

**Can I call it from another language?** Yes, it is one GET request with `id`, `region` and, on Google Play, `lang`. The next page is `page.next_cursor`, sent back as `cursor`.

More: [Guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) · [Finding complaints in app reviews](https://dataxapi.com/guides/find-complaints-in-app-reviews/?ref=gh-guide-en-app-reviews)

The DataXAPI team
