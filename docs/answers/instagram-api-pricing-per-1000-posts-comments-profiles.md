# Instagram API pricing in 2026: is Meta's own API free, and what 1,000 posts, comments and profiles cost elsewhere

Meta gives no price for Instagram's own API, but it reads other accounts within 200 calls an hour per user of the app: Business Discovery for professional accounts, counts only, and hashtag search for 30 hashtags in 7 days, after App Review. With DataXAPI 1,000 of an account's posts come to about $0.168, 1,000 comments about $0.134 and 1,000 profiles $1.10, with no Meta app and no subscription. The other services' public prices run from about €0.60 to $2.70 for 1,000 posts and from $1.30 to $6.67 for 1,000 profiles, by plan and by whether an allowance is used in full (each read on its pricing page on 2026-12-04). The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of what an Instagram user posted, by handle, 12 a page, or its reels only: caption, like, comment and play counts, time posted | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 a call |
| Get a page of comments on an Instagram post or reel by shortcode or link, about 15 a page, newest first: text, commenter, likes, time posted | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 a call |
| Get an Instagram user's profile by handle: name, bio, follower and following counts, verification, whether it is private | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 a call |
| Get a page of the Instagram posts under a hashtag, by its name, about 15 a page, new posts and earlier popular ones together: caption | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Is Instagram's own API free?

Meta's developer documents state no price; what it costs is in who may use it and how much. Each line below is from Meta's own documents, read on 2026-12-04 and linked at the end.

What each way of using it takes, and what it gives of your own account: [how to collect Instagram data](how-to-collect-instagram-data.md).

| Meta's way in | What it gives | Limits and conditions |
| --- | --- | --- |
| Business Discovery | Another professional account by its username: follower and post counts, and each post's likes, comments and views; nothing of age-gated accounts | Professional accounts (business or creator) only, never a personal one; with hashtag search, within the platform limit of 200 calls an hour times the number of users |
| Hashtag search | A hashtag's top posts, or its recent ones published within the last 24 hours, at most 50 a page | 30 different hashtags per account in a rolling 7 days; App Review and the Instagram Public Content Access feature; from 2027-02-16 at most 200 top posts |
| The Meta Content Library | Public content from Facebook and Instagram; of Instagram's personal accounts, only verified ones or those with 100 followers or more | No fee for access or computation; only for people affiliated with a qualified not-for-profit academic institution or a research institution whose main purpose is scientific or public-interest research; review takes 2 to 3 weeks, then Meta 2 to 3 more |

## What 1,000 posts, comments and profiles cost, service by service

Each figure is from the service's own pricing page or documents, read on 2026-12-04 and linked at the end. It is not a ranking: what a call returns and what is counted differ, and the next section says how to compare them. “Cannot be worked out” means its pages do not say how many a call returns, or what a comment counts as.

| Service | How it charges | Per 1,000 posts | Per 1,000 comments | Per 1,000 profiles | Before the first call |
| --- | --- | --- | --- | --- | --- |
| Apify: Instagram Scraper, Comment Scraper and Profile Scraper | By result, cheaper on higher Apify plans | $2.70 on the free plan, $2.30 Starter, $1.90 Scale, $1.50 Business | $2.60 on the free plan, $2.30 Starter, $2.10 Scale, $1.90 Business | $2.60 on the free plan, $2.30 Starter, $2.00 Scale, $1.60 Business | The free plan includes $5 of use a month, the API included |
| Bright Data: Instagram Scraper API | By record, none charged for a failed delivery; its pages do not say what a record holds | $1.50 per 1,000 records; $1.30 past the 384,000 of the $499 a month plan | As for posts | As for posts | 5,000 free records a month, no card needed |
| Data365 | A monthly plan of credits; a post is 1 credit, a profile with its details 9 | €0.60, when the 500,000 credits of the €300 a month plan are all used | Cannot be worked out: “a post with comments” is 5 credits, for a number of comments it does not give | €5.40, on the same terms | €300 a month and up; a 14-day trial, no card needed |
| SociaVault | Credit packs; 1 credit a request, $0.002 to $0.0048 a credit by pack | Cannot be worked out: a page's size is not given | $0.32 to $0.13: about 15 a request, top-level comments only | $4.83 to $1.99: one a request | 50 free credits; credits never expire |
| EnsembleData | A monthly plan of units a day, reset each day; posts by the number returned, a profile 3 units | $2.22 on the $100 a month plan to $0.93 on the $1,400 plan, each with every day's units used | $0.53 to $0.22, on the same terms, by its post details endpoint, which takes at most the 50 newest comments of a post | $6.67 to $2.80, on the same terms | From $100 a month; a free plan of 50 units a day |
| DataXAPI | By the call: an account's posts $0.002 for 12; comments $0.002 for about 15; a profile $0.0011 | About $0.168 | About $0.134 | $1.10 | $0.10 on sign-up; a balance from $10 that never expires |

## What the price per 1,000 leaves out

**What is counted**: Apify and Bright Data charge by the item returned; SociaVault and DataXAPI by the request, its size set by the endpoint; Data365 and EnsembleData by the credit or unit. Bring each to the same thing before comparing: the 1,000 posts, comments or profiles you want.

**Profiles**: a profile is one request or one result everywhere, so 1,000 of them cost a thousand times one, with no page size to spread it. Apify's Profile Scraper adds “about this account” details for $4.00 to $7.00 more per 1,000 accounts.

**Monthly plans**: where there is a subscription, the per-1,000 figure is for an allowance used in full; EnsembleData's units come by the day and lapse at midnight UTC, so a day not used in full makes each item dearer, and the month is paid either way.

**Meta's own limits**: 30 hashtags in 7 days, and recent posts only from the last 24 hours, are soon reached when you follow topics over time; Business Discovery gives counts, never the comments themselves, and no personal account.

DataXAPI has no monthly fee and no tiers, a failed call is not charged, and every answer says what it cost.

## What DataXAPI's Instagram endpoints cost, per call and per 1,000

All public data of public accounts, on one key, with no Meta developer app and no Instagram account of yours; personal accounts are read as professional ones are. The 1,000 column is worked out from what a call gives, as each endpoint's recorded answers show.

Every Instagram endpoint's price: [Instagram API pricing](https://dataxapi.com/pricing/instagram/?ref=gh-answers).

| You want | Endpoint | A call | Per 1,000 |
| --- | --- | --- | --- |
| An account's posts, 12 a call; `type=reel` for reels alone | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 | 84 calls, $0.168 |
| A post's comments, about 15 a call | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 | 67 calls, $0.134 |
| A hashtag's posts, about 15 a call, with no weekly cap on hashtags | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 | 67 calls, $0.134 |
| An account's profile: bio, followers, following, verified, the links on it | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 | 1,000 profiles, $1.10 |
| One post or reel: caption, author, likes, comments, plays | [`instagram.posts.get`](../apis/instagram/posts/get.md) | $0.002 | 1,000 posts, $2.00 |

## What does one profile give?

Give the handle without the @, and it returns the name, bio, followers, following, whether it is verified or private, and the website and links on the profile. Unlike Business Discovery, a personal account can be looked up too.

## And without code?

Once connected, say “look up these 200 Instagram accounts as a table of handle, followers, verified and profile link, then take the latest 12 posts of the 20 with most followers and work out their average likes and comments”.

For a table alone, with no assistant: [export Instagram profiles](https://dataxapi.com/exports/instagram-profiles/?ref=gh-answers) runs in the browser.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Instagram user posts, $0.002 a call
npx dataxapi call instagram.users.posts.list 'username=nasa'

# Instagram post comments, $0.002 a call
npx dataxapi call instagram.posts.comments.list 'id=DeCPVhERA8e'

# Instagram user profile, $0.0011 a call
npx dataxapi call instagram.users.get 'username=nasa'

# Instagram user posts: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call instagram.users.posts.list 'username=nasa' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/instagram/users/get" \
  --data-urlencode "username=nasa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `instagram.users.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Name | N… |
| Followers | 104,341,165 |
| Following | 90 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-04.

- [Meta for Developers: Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)
- [Meta for Developers: Hashtag Search](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- [Meta for Developers: IG Hashtag recent media](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-hashtag/recent-media)
- [Meta for Developers: Rate limiting](https://developers.facebook.com/docs/graph-api/overview/rate-limiting)
- [Meta Transparency Center: Meta Content Library](https://transparency.meta.com/researchtools/meta-content-library)
- [Meta for Developers: getting access to the Content Library](https://developers.facebook.com/docs/content-library-and-api/get-access)
- Apify: Instagram Scraper
- Apify: Instagram Comment Scraper
- Apify: Instagram Profile Scraper
- Apify pricing
- Bright Data: Instagram Scraper API
- Bright Data pricing
- Data365 pricing
- SociaVault pricing
- SociaVault: Instagram comments API docs
- EnsembleData pricing
- EnsembleData API docs

## Read next

- [How do I collect Instagram data? The official API, the Meta Content Library, scrapers and data APIs](how-to-collect-instagram-data.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/instagram-api-pricing-per-1000-posts-comments-profiles/
