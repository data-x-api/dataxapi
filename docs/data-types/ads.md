# Ad library APIs: Meta (Facebook, Instagram), Google, TikTok and LinkedIn

Search the public ad libraries by keyword or advertiser: DataXAPI has 13 such endpoints on 4 platforms, from $0.002 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to see which creatives competitors run, for how long and in which countries.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| Meta Ad Library | [Meta ad detail](../apis/meta/ads/get.md) | `meta.ads.get` | $0.002 a call |
| Meta Ad Library | [Meta Ad Library search](../apis/meta/ads/search.md) | `meta.ads.search` | $0.002 a call |
| Meta Ad Library | [Meta advertiser's ads](../apis/meta/advertisers/ads/list.md) | `meta.advertisers.ads.list` | $0.002 a call |
| Meta Ad Library | [Meta advertiser search](../apis/meta/advertisers/search.md) | `meta.advertisers.search` | $0.002 a call |
| TikTok | [TikTok Ads Library search](../apis/tiktok/ads/search.md) | `tiktok.ads.search` | $0.002 a call |
| TikTok | [TikTok Ads Library ad detail](../apis/tiktok/ads/get.md) | `tiktok.ads.get` | $0.002 a call |
| TikTok | [TikTok Creative Center Top Ad detail](../apis/tiktok/creative_center/ads/get.md) | `tiktok.creative_center.ads.get` | $0.002 a call |
| TikTok | [TikTok Creative Center Top Ads search](../apis/tiktok/creative_center/ads/search.md) | `tiktok.creative_center.ads.search` | $0.002 a call |
| Google Ads | [Google ad detail](../apis/google/ads/get.md) | `google.ads.get` | $0.002 a call |
| Google Ads | [Google advertiser's ads](../apis/google/advertisers/ads/list.md) | `google.advertisers.ads.list` | $0.002 a call |
| Google Ads | [Google advertiser search](../apis/google/advertisers/search.md) | `google.advertisers.search` | $0.002 a call |
| LinkedIn | [LinkedIn ad detail](../apis/linkedin/ads/get.md) | `linkedin.ads.get` | $0.002 a call |
| LinkedIn | [LinkedIn Ad Library search](../apis/linkedin/ads/search.md) | `linkedin.ads.search` | $0.002 a call |

## What each one returns

- **Google ad detail**: Get one ad of the Google Ads Transparency Center by its ID or link: format, headline, description, landing page, images and videos, when it was first and last shown, the countries or regions it was shown in, and the range of total impressions where the center publishes it.
- **Google advertiser's ads**: Get an advertiser's ads from the Google Ads Transparency Center, by the advertiser's ID: format (text, image, video), when each was first and last shown, and a picture of it.
- **Google advertiser search**: Find advertisers in the Google Ads Transparency Center by name: ID, name, the country or region they are registered in, and the center's estimate of how many ads they have.
- **LinkedIn ad detail**: Get one ad of the LinkedIn Ad Library by its ID or link: advertiser, text, headline, images and videos, landing page, first and last day shown, bracket of impressions, the languages and locations targeted.
- **LinkedIn Ad Library search**: Search the ads of the LinkedIn Ad Library by keyword or by the company that advertises: advertiser, text, headline, images and videos, landing page, first and last day shown, bracket of impressions, the languages and locations targeted.
- **Meta ad detail**: Get one ad of the Meta Ad Library by its library ID or link: advertiser, text, headline, images and videos, landing page, first and last day shown, the platforms it is delivered on, and whether it is still running.
- **Meta Ad Library search**: Search the ads running now in the Meta Ad Library (Facebook, Instagram and Meta's other apps) by keyword: advertiser, text, headline, images and videos, landing page, first and last day shown.
- **Meta advertiser's ads**: Get the ads an advertiser (a Facebook page) is running now in the Meta Ad Library, by the page's ID: text, headline, images and videos, landing page, first and last day shown.
- **Meta advertiser search**: Find advertisers (Facebook pages) in the Meta Ad Library by name: ID, name, picture, category, page likes, the linked Instagram account.
- **TikTok Ads Library search**: Search TikTok's public Ads Library (ads shown in Europe) by keyword or by the advertiser's name: advertiser, headline, videos and images, when each was first and last shown, and a bracket of people reached.
- **TikTok Ads Library ad detail**: Get one ad of TikTok's public Ads Library by its ID or link: advertiser, headline, videos and images, landing page, when it was first and last shown, the countries it was shown in and the campaign's objective.
- **TikTok Creative Center Top Ad detail**: Get one Top Ad of TikTok's Creative Center by its ID: the ad's video, caption, brand name, landing page, likes, comments, shares, length, campaign objective, industry code and the countries it ran in.
- **TikTok Creative Center Top Ads search**: Search the Top Ads of TikTok's Creative Center by keyword: the ad's video, caption, brand name, likes, length and campaign objective.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok Creative Center Top Ads search, $0.002 a call
npx dataxapi call tiktok.creative_center.ads.search 'query=sneakers'

# Meta advertiser search, $0.002 a call
npx dataxapi call meta.advertisers.search 'query=puma'

# Google advertiser search, $0.002 a call
npx dataxapi call google.advertisers.search 'query=nike'

# TikTok Creative Center Top Ads search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.creative_center.ads.search 'query=sneakers' --pages 5 --max-spend 0.01 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
