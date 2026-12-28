# How do I collect Instagram data? The official API, the Meta Content Library, scrapers and data APIs

5 ways, depending on whose data you want and how much: your own professional account (business or creator) through Instagram's own API; academic research through the Meta Content Library, on application; for other people's public posts, comments, profiles and reels, look at a few dozen by hand, and for many, or on a schedule, write a scraper or use a data API. With DataXAPI a page of 12 of an account's posts is $0.002 and a page of about 15 comments $0.002, with no Instagram account of yours. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of what an Instagram user posted, by handle, 12 a page, or its reels only: caption, like, comment and play counts, time posted | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 a call |
| Get a page of comments on an Instagram post or reel by shortcode or link, about 15 a page, newest first: text, commenter, likes, time posted | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 a call |
| Get a page of the replies to an Instagram comment, by the comment's ID and its post's shortcode: text, replier, time posted | [`instagram.comments.replies.list`](../apis/instagram/comments/replies/list.md) | $0.002 a call |
| Get one Instagram post or reel by shortcode or link: caption, author, like, comment and play counts, and image and video addresses | [`instagram.posts.get`](../apis/instagram/posts/get.md) | $0.002 a call |
| Get an Instagram user's profile by handle: name, bio, follower and following counts, verification, whether it is private | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 a call |
| Search Instagram accounts by keyword, about 50 in one answer and no further pages: handle, name, avatar, verification, whether it is private | [`instagram.users.search`](../apis/instagram/users/search.md) | $0.004 a call |
| Get a page of the Instagram posts under a hashtag, by its name, about 15 a page, new posts and earlier popular ones together: caption | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

| Way | What you get | What it takes | For |
| --- | --- | --- | --- |
| Instagram's own API (the Instagram Platform) | The authorising account's own posts, reels, stories, comments and insights; of other professional accounts only follower and post counts and each post's likes, comments and views | A professional account and a Meta developer app; serving accounts you do not own takes Advanced Access, App Review and Business Verification | Running your own account, tools for businesses |
| The Meta Content Library | Public content from Facebook, Instagram and more | Affiliation with a not-for-profit whose core is research, an application and a review | Academic research |
| By hand, or a browser plugin | What the page shows: captions, likes, comments | Your own account, one post at a time | A few dozen |
| Your own scraper | Whatever you can keep working | Accounts, proxies, the login wall and rate limits, and repairs when the site changes | A developer and much data |
| A data API (DataXAPI) | Public accounts' profiles, posts, reels, comments and replies, and a hashtag's posts, in one shape | A key, paid per call | Much data, on a schedule, or for an AI |

## What does Instagram's own API get, and what not?

It gets an authorising professional account's (business or creator) own posts, reels and stories, the comments under its own posts (which it can also answer, hide and delete), its insights, and the posts that @mention it. The documents say a permission reaches only data the user who granted it created, and serving accounts you do not own takes Advanced Access, App Review and Business Verification. The account using it must be a professional one.

Other accounts are reached two ways only. Business Discovery looks up another professional account by its username: follower and post counts, and each post's likes, comments and views, counts without the comments themselves, and nothing of age-gated accounts. Hashtag search takes App Review and the Instagram Public Content Access feature, allows 30 different hashtags per account in a rolling 7 days, and is not offered to apps that use Instagram Login. Neither gives the profile or posts of a personal account.

The Meta Content Library has public content from Facebook, Instagram and more, for researchers at not-for-profit organizations whose core is research, on an application that is reviewed. Sources: Meta's developer documents, [the Instagram Platform overview](https://developers.facebook.com/docs/instagram-platform/overview), [Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery) and [hashtag search](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search), and Meta's Transparency Center on [the Meta Content Library](https://transparency.meta.com/researchtools/meta-content-library), checked 2026-12-02.

## Posts, comments, profiles and reels by API: how and at what price?

Priced by the call; the 1,000 column is worked out from how many each call gives. A failed call is not charged, and every answer says what it cost. No Meta developer app, and no Instagram account of yours.

What 1,000 posts, comments and profiles come to here and at other services, and Meta's own limits: [Instagram API pricing: what 1,000 posts, comments and profiles cost, service by service](instagram-api-pricing-per-1000-posts-comments-profiles.md).

| You want | Endpoint | A call | Per 1,000 |
| --- | --- | --- | --- |
| An account's posts, 12 a page; `type=reel` for reels alone | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 | About 84 pages, $0.168 |
| A post's comments, about 15 a page, newest first | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 | About 67 pages, $0.134 |
| The replies under a comment, about 15 a page | [`instagram.comments.replies.list`](../apis/instagram/comments/replies/list.md) | $0.002 | About 67 pages, $0.134 |
| One post or reel: caption, author, likes, comments, plays, image and video links | [`instagram.posts.get`](../apis/instagram/posts/get.md) | $0.002 | 1,000 posts, $2.00 |
| A profile: bio, followers, following, verified, the links on it | [`instagram.users.get`](../apis/instagram/users/get.md) | $0.0011 | 1,000 profiles, $1.10 |
| Accounts by keyword, about 50 a call | [`instagram.users.search`](../apis/instagram/users/search.md) | $0.004 | 20 calls, $0.08 |
| Reels by keyword, about 10 a call | [`instagram.reels.search`](../apis/instagram/reels/search.md) | $0.002 | 100 calls, $0.20 |
| A hashtag's posts, about 15 a page | [`instagram.hashtags.posts.list`](../apis/instagram/hashtags/posts/list.md) | $0.002 | About 67 pages, $0.134 |

## An account's posts: the request and a recorded answer

Give the username (without the @): 12 posts a page, with caption, likes, comments, plays, time posted, image and video links; for the next page pass `page.next_cursor` back as `cursor`. The code below runs as it is, reading the key from the environment.

## A post's comments: the request and a recorded answer

Give the post's shortcode (the part of its link after /p/ or /reel/) or its link; each comment has its text, author, likes and time, and the replies under one come from `instagram.comments.replies.list`.

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own Instagram account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Instagram user posts, $0.002 a call
npx dataxapi call instagram.users.posts.list 'username=nasa'

# Instagram post comments, $0.002 a call
npx dataxapi call instagram.posts.comments.list 'id=DeCPVhERA8e'

# Instagram comment replies, $0.002 a call
npx dataxapi call instagram.comments.replies.list 'id=17968670751170878' 'post_id=DeCPVhERA8e'

# Instagram user posts: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call instagram.users.posts.list 'username=nasa' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/instagram/users/posts/list" \
  --data-urlencode "username=nasa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `instagram.users.posts.list` returned, recorded on 2026-11-01. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| A polio-free world for every chi… | U… | 2,630 | 65 | 70,166 | 2026-10-24 04:02 |
| Statement by Regional Director f… | U… | 7,342 | 171 | — | 2026-10-22 16:41 |
| It’s back-to-school season and O… | U… | 1,569 | 1,006 | — | 2026-09-15 13:01 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> take @nasa's latest 50 reels as a table of caption, time, likes, comments and plays, then a page of comments under the 3 most commented

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-02.

- [Meta for Developers: Instagram Platform overview](https://developers.facebook.com/docs/instagram-platform/overview)
- [Meta for Developers: Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)
- [Meta for Developers: Hashtag Search](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- [Meta Transparency Center: Meta Content Library](https://transparency.meta.com/researchtools/meta-content-library)

## Read next

- [Instagram API pricing in 2026: is Meta's own API free, and what 1,000 posts, comments and profiles cost elsewhere](instagram-api-pricing-per-1000-posts-comments-profiles.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/how-to-collect-instagram-data/
