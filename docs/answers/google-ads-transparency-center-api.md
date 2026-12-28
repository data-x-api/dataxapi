# Google Ads Transparency Center API: an advertiser's ads, their copy and where they ran

3 endpoints: google.advertisers.search finds the advertiser ID by name, google.advertisers.ads.list lists their ads (40 a page, with format, first and last shown, screenshot), and google.ads.get gives one ad's headline, description, landing page, regions and impressions range, at $0.002 a call. DataXAPI reads Google Ads with 5 endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find advertisers in the Google Ads Transparency Center by name: ID, name, the country or region they are registered in | [`google.advertisers.search`](../apis/google/advertisers/search.md) | $0.002 a call |
| Get an advertiser's ads from the Google Ads Transparency Center, by the advertiser's ID: format (text, image, video) | [`google.advertisers.ads.list`](../apis/google/advertisers/ads/list.md) | $0.002 a call |
| Get one ad of the Google Ads Transparency Center by its ID or link: format, headline, description, landing page, images and videos | [`google.ads.get`](../apis/google/ads/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each step take?

The ad list carries no copy or landing page: `google.ads.get` gives them ad by ad. A failed call is not charged.

| Endpoint | Takes | Gives |
| --- | --- | --- |
| `google.advertisers.search` | The advertiser or brand name; `region` the US by default | ID (starting AR), name, registered country, estimated ad count |
| `google.advertisers.ads.list` | The advertiser ID, with `region` and `type=text\|image\|video` if wanted | Format, first and last shown, screenshot; 40 a page |
| `google.ads.get` | The ad ID (AR…/CR…) or its Transparency Center link | Headline, description, landing page, creatives, regions shown, impressions range (where published) |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Google advertiser search, $0.002 a call
npx dataxapi call google.advertisers.search 'query=nike'

# Google advertiser's ads, $0.002 a call
npx dataxapi call google.advertisers.ads.list 'id=AR16735076323512287233'

# Google ad detail, $0.002 a call
npx dataxapi call google.ads.get 'id=AR16735076323512287233/CR13384474926044413953'

# Google advertiser's ads: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call google.advertisers.ads.list 'id=AR16735076323512287233' --pages 5 --max-spend 0.01 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> find nike's video ads shown lately in the UK in the Google Ads Transparency Center, take 40, and read the copy and landing page of 10

## Read next

- Every platform in one table: [Ad library APIs: Meta (Facebook, Instagram), Google, TikTok and LinkedIn](../data-types/ads.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/google-ads-transparency-center-api/
