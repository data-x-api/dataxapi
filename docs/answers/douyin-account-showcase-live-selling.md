# Does a Douyin account have a shop showcase, sell live, or carry a business badge?

1 call to douyin.users.get with view=full ($0.002) says whether an account has a showcase, may sell live, is live now or has a business badge. It gives ext.has_shop, ext.live_commerce, ext.is_live, ext.is_business, what the badge says and the IP location. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I read the fields?

`url` can be the web profile link, the phone share page, a v.douyin.com short link or the whole share text; with the sec_uid, use `id`.

| Field | What it is |
| --- | --- |
| `ext.has_shop` | Whether the profile has a product showcase |
| `ext.live_commerce` | Whether the platform marks it as able to sell live |
| `ext.is_live`, `ext.live_room_id` | Whether live at the time, and the live room's ID |
| `ext.verified_label`, `ext.is_business` | What the badge says; whether it is a business, organisation or shop badge |
| `ext.ip_location` | The IP location the profile shows |

## With only a streamer's name, how do I see whether they are live?

With `douyin.lives.search`: `query` is a Douyin ID or a nickname, and a page is $0.02. It returns a page of accounts with their Douyin IDs, nicknames and followers; tell similar names apart by the Douyin ID. `view=full` adds whether each is live (`ext.is_live`) and, while live, the room's ID and title. It searches by account, not by what a stream is about. With a profile link or the sec_uid in hand, `douyin.users.get` above costs less.

Its parameters, a recorded response and its price: [Douyin live search](../apis/douyin/lives/search.md).

## What is it good for?

Tag a list of creators: who sells, who is a brand's own account. For a creator's e-commerce level on Xingtu, read `ext.ecommerce_level` of the Xingtu creator search, `douyin.xingtu.creators.search` (with `view=full`).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin user profile, $0.002 a call
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' 'view=full'

# Douyin Xingtu creator search, $0.004 a call
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# Douyin Xingtu creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out result.json
```

## What comes back

What `douyin.users.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Name | 衡… |
| Followers | 4,022 |
| Posts | 1,094 |
| Following | 115 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 50 Douyin accounts (profile links), mark those with a showcase, those that sell live and those with a business badge, in a table

## Read next

- [Where are a Douyin video's commenters? Exporting and counting comment IP locations](douyin-comment-ip-location-stats.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](douyin-xingtu-find-creators-by-cpm.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-account-showcase-live-selling/
