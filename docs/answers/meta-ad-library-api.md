# Meta Ad Library API: search ads and get every ad a Facebook page runs

1 call, 30 ads a page: meta.ads.search searches the Meta Ad Library's running ads by keyword and meta.advertisers.ads.list lists one page's ads by advertiser ID, at $0.002 a page each, with copy, headline, image and video creatives, landing page and run dates. A page's advertiser ID is ext.ad_library_id of facebook.pages.get. DataXAPI reads Meta Ad Library with 7 endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search the ads running now in the Meta Ad Library (Facebook, Instagram and Meta's other apps) by keyword: advertiser, text, headline | [`meta.ads.search`](../apis/meta/ads/search.md) | $0.002 a call |
| Get the ads an advertiser (a Facebook page) is running now in the Meta Ad Library, by the page's ID: text, headline, images and videos | [`meta.advertisers.ads.list`](../apis/meta/advertisers/ads/list.md) | $0.002 a call |
| Get a public Facebook page by handle, ID or link: name, intro, follower count, likes, category, website, creation date | [`facebook.pages.get`](../apis/facebook/pages/get.md) | $0.002 a call |
| Find advertisers (Facebook pages) in the Meta Ad Library by name: ID, name, picture, category, page likes, the linked Instagram account | [`meta.advertisers.search`](../apis/meta/advertisers/search.md) | $0.002 a call |
| Get one ad of the Meta Ad Library by its library ID or link: advertiser, text, headline, images and videos, landing page | [`meta.ads.get`](../apis/meta/ads/get.md) | $0.002 a call |
| Get what is said in the video of a Meta Ad Library ad by its library ID or link, as one text | [`meta.ads.transcript.get`](../apis/meta/ads/transcript/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I get one page's ads?

| Step | Endpoint | What it gives |
| --- | --- | --- |
| 1 Find the advertiser ID | `facebook.pages.get` with the page's username or link, taking `ext.ad_library_id`; or `meta.advertisers.search` by name | The library's advertiser ID (not the page's `id`) |
| 2 Get the ads | `meta.advertisers.ads.list`: `id`, with `region`, `type=image\|video`, `sort=popular\|latest` if wanted | 30 ads a page |
| 3 What a video ad says | `meta.ads.transcript.get`: the Library ID or link | The words spoken in it, in full |

## And by keyword?

`meta.ads.search` takes `query`, with `region` (two letters), image or video alone, and order by impressions or newest; each ad has the advertiser, copy, creatives, landing page, whether it is still running (`ext.active`) and where it runs (`ext.platforms`). One ad is `meta.ads.get` by its Library ID.

## How many calls for one competitor?

1 page profile, 3 pages of ads (about 90) and 10 video transcripts are 14 calls at $0.002 each. No Meta developer account is needed; a failed call is not charged.

How to collect Instagram posts, comments, profiles and reels, and what Instagram's own API gets and does not: [how to collect Instagram data](how-to-collect-instagram-data.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Meta Ad Library search, $0.002 a call
npx dataxapi call meta.ads.search 'query=running shoes'

# Meta advertiser's ads, $0.002 a call
npx dataxapi call meta.advertisers.ads.list 'id=182162001806727'

# Facebook page profile, $0.002 a call
npx dataxapi call facebook.pages.get 'id=100044561550831'

# Meta Ad Library search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call meta.ads.search 'query=running shoes' --pages 5 --max-spend 0.01 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> get the video ads these 5 brands' Facebook pages (links) are running in the US, the latest 30 each, and sum up their selling points and calls to action

## Read next

- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/meta-ad-library-api/
