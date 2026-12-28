# How to look up TikTok creators' followers and video stats in bulk: followers, likes and recent views

List the creators' handles, call tiktok.users.get once for each to get followers, following, video count and likes received, and tiktok.users.videos.list once for the plays, likes, comments and shares of a page of their videos (10); 100 creators come to $0.20 for the profiles and $0.20 for a page of videos each, with no TikTok account and no creator's authorization. TikTok One, TikTok's own place for brands to find creators, filters creators in its web app and opens them one by one, and its help pages mention no export or API (read on 2026-12-03). DataXAPI reads TikTok with 30+ endpoints, from $0.001 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a TikTok user's profile by handle or ID: name, bio, follower, following and video counts, likes received, verification | [`tiktok.users.get`](../apis/tiktok/users/get.md) | $0.002 a call |
| Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 a call |
| Search TikTok accounts by keyword, 30 a page: handle, name, follower, following and video counts, likes received | [`tiktok.users.search`](../apis/tiktok/users/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which figures, from which endpoint?

All of it is public accounts and public videos; profiles and videos are looked up by handle, whatever programme a creator has or has not joined.

| You want | Endpoint | A call | What a call gives |
| --- | --- | --- | --- |
| How big a creator is | [`tiktok.users.get`](../apis/tiktok/users/get.md) | $0.002 | Followers, following, video count, likes received, verification, bio, when the account was made |
| How a creator's recent videos do | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 | 10 videos, each with plays, likes, comments, shares, saves, length, time posted and whether it is pinned; newest or most popular first |
| No list yet: find creators by keyword | [`tiktok.users.search`](../apis/tiktok/users/search.md) | $0.002 | Up to 30 accounts a page, each with followers, video count and likes received |
| One video's figures now (by its ID or link) | [`tiktok.videos.get`](../apis/tiktok/videos/get.md) | $0.002 | Plays, likes, comments, shares and saves, its author, its cover |
| Where a creator's followers are | [`tiktok.users.followers.list`](../apis/tiktok/users/followers/list.md) | $0.002 | Up to 50 of the newest followers a page, each with the country or region of the account |

## What does a batch of creators cost?

Priced by the call, with no monthly fee. A creator's profile and one page of videos (10) are two calls; for more videos, take more pages. A failed call is not charged, and a successful answer says what it cost in `meta.billing.amount`.

| Creators | Profiles only | Profiles + 1 page of videos | Profiles + 3 pages of videos |
| --- | --- | --- | --- |
| 50 | $0.10 | $0.10 + $0.10 | $0.10 + $0.30 |
| 100 | $0.20 | $0.20 + $0.20 | $0.20 + $0.60 |
| 500 | $1.00 | $1.00 + $1.00 | $1.00 + $3.00 |

## With the figures in hand, how do you judge a creator?

Followers say what a creator built up in the past; the figures below say more about now. Page through the newest videos until you have 10 to 30 that count, then work them out.

**Leave out pinned posts, other people's and photo posts**: newest first, the pinned ones come at the top (`is_pinned` true), often old hits; the list now and then holds one another account posted (a collaboration and the like), so keep only the creator's own by `author.username`; a photo post's `type` is not `video`, so leave it out too.

**Take the median of plays**: one hit can lift the average several times over; the median is closer to what an ordinary video of theirs gets.

**Engagement rate**: (likes + comments + shares) ÷ plays for each video, then the median.

**Plays against followers**: median plays ÷ followers, for comparing creators within a batch. Plays are all of a video's plays, not only followers'; many followers and a low ratio is worth a closer look.

**How often they post**: the days between the oldest and the newest of those 10 videos.

For where the followers are, count a few thousand of the newest by the country or region of their accounts, which describes recent followers: [Which countries are a TikTok account's followers from?](tiktok-follower-countries.md).

## Does TikTok offer a way?

TikTok's place for brands to find creators is the Creator Marketplace in TikTok One. By its help pages, a brand filters a list of creators by country or region, followers, audience age and gender, median views and engagement rate, then opens creators one by one for follower growth, views and audience insights, shortlists and invites them.

Its support page says that for Business Accounts TikTok One is on the web browser only; none of these help pages mentions an export, a bulk download or an API.

On TikTok's developer platform, the Research API is for eligible researchers, once approved, for non-commercial research, and its FAQ says creators, advertisers and commercial users are not eligible; the Display API reads only the profile and public videos of a user who authorizes your app.

Several platforms' data APIs side by side on price: [Social media data APIs: price per 1,000 posts](social-media-data-api-price-per-1000-posts.md); TikTok alone: [TikTok data API alternatives](tiktok-data-api-alternatives-price-per-1000-videos.md).

## What does a page of videos give?

One recorded call gave `nasa`'s newest videos, 10 a page, the first one pinned (`is_pinned` true). Each has plays (`metrics.views`), likes, comments, shares, saves and time posted, its author with followers; for the next page pass `page.next_cursor` back as `cursor`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok user profile, $0.002 a call
npx dataxapi call tiktok.users.get 'id=6767146744805213190'

# TikTok user videos, $0.002 a call
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# TikTok user search, $0.002 a call
npx dataxapi call tiktok.users.search 'query=nike'

# TikTok user videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.users.videos.list 'username=nasa' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/users/get" \
  --data-urlencode "id=6767146744805213190" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `tiktok.users.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Name | U… |
| Followers | 605,660 |
| Posts | 364 |
| Following | 92 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 50 TikTok accounts (paste the handles), take each one's profile, then page through their newest videos, leaving out pinned ones, other people's and photo posts, until there are 10 videos, and make a table of handle, followers, likes received, median plays, median engagement rate and the days the 10 span, highest median plays first

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-03.

- [TikTok One: how to find creators](https://ads.tiktok.com/resources/help/article/how-to-find-creators-who-work-with-tiktok-one)
- [TikTok Support: joining TikTok One](https://support.tiktok.com/en/business-and-creator/tiktok-one/creator-marketing)
- [TikTok: Research API FAQ](https://developers.tiktok.com/doc/research-api-faq)
- [TikTok: Display API overview](https://developers.tiktok.com/doc/display-api-overview)

## Read next

- [Can ChatGPT read TikTok?](can-chatgpt-read-tiktok.md)
- [How do I export TikTok comments to CSV?](export-tiktok-comments-csv.md)
- [TikTok data API alternatives in 2026: price per 1,000 videos and comments compared](tiktok-data-api-alternatives-price-per-1000-videos.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/tiktok-creators-followers-video-stats-bulk/
