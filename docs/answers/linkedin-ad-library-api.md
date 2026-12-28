# LinkedIn Ad Library API: search a company's ads by keyword or name

1 call, about 24 ads a page: linkedin.ads.search with a keyword (query) or a company name (advertiser), and region if wanted, at $0.002 a page, each ad with advertiser, copy, headline, image and video creatives, landing page, run dates, impressions band and the language and location it targets. DataXAPI reads LinkedIn with 10+ endpoints, from $0.0008 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search the ads of the LinkedIn Ad Library by keyword or by the company that advertises: advertiser, text, headline, images and videos | [`linkedin.ads.search`](../apis/linkedin/ads/search.md) | $0.002 a call |
| Get one ad of the LinkedIn Ad Library by its ID or link: advertiser, text, headline, images and videos, landing page | [`linkedin.ads.get`](../apis/linkedin/ads/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What to know when searching by company?

`advertiser` searches by company name and is not used with `query`; ads from the company's other pages (a developers' page, say) may be among them, told apart by each ad's advertiser. One ad is `linkedin.ads.get` by its ID or library link.

## How much of impressions and targeting?

Impressions are the platform's band (`ext.impressions_range`), not an exact count; targeting gives language (`ext.targeting_language`) and location (`ext.targeting_location`), as far as the platform publishes. Pass `page.next_cursor` back as `cursor`; a failed call is not charged.

What LinkedIn's own API gives, and what DataXAPI's profiles, jobs, companies and posts cost per call and per 1,000: [LinkedIn API pricing](linkedin-api-pricing.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# LinkedIn Ad Library search, $0.002 a call
npx dataxapi call linkedin.ads.search 'query=cloud security'

# LinkedIn ad detail, $0.002 a call
npx dataxapi call linkedin.ads.get 'id=1588761774'

# LinkedIn Ad Library search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call linkedin.ads.search 'query=cloud security' --pages 5 --max-spend 0.01 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> get the recent LinkedIn ads of these 3 companies, 2 pages each, and compare their headlines, calls to action and target locations

## Read next

- [LinkedIn API pricing (2026): what LinkedIn's own API gives, and profiles, jobs, companies and posts per 1,000](linkedin-api-pricing.md)
- Every platform in one table: [Ad library APIs: Meta (Facebook, Instagram), Google, TikTok and LinkedIn](../data-types/ads.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/linkedin-ad-library-api/
