# Account check-up: How is this account doing?

Account check-up runs on 17 platforms: the example run makes 2 calls and costs at most $0.004.

Gets one account's profile (followers, posts) and its latest page of posts, as one table: a row for every post, with the account's own figures beside it. Two calls, each charged on its own.

**One Instagram account's latest posts**

| Post | Likes | Comments |
| --- | --- | --- |
| A polio-free world for every chi… | 2,630 | 65 |
| Statement by Regional Director f… | 7,342 | 171 |
| It’s back-to-school season and O… | 1,569 | 1,006 |

A real response recorded on 2026-11-01, shortened; names of accounts, shops and advertisers are left out. [Instagram user posts](../apis/instagram/users/posts/list.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill account-audit from https://dataxapi.com/skills/account-audit.zip.

[Download the package](https://dataxapi.com/skills/account-audit.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.004 (at most. A failed call is never charged)
- Calls: 2 (with the example inputs)
- Hard ceiling: 2 calls, no run is opened above $0.06

## Ask it like this

- How is the TikTok account @trailbrew doing? Followers, how often it posts, and what its recent posts get.
- Run a check-up on our own Instagram account and tell me which posts underperform.
- Before we work with this creator, show me their numbers and their last page of posts.

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run account-audit platform=tiktok account=nasa --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [TikTok user profile](../apis/tiktok/users/get.md) `GET /v1/tiktok/users/get` | 1 × $0.002 | $0.002 |
| [TikTok user videos](../apis/tiktok/users/videos/list.md) `GET /v1/tiktok/users/videos/list` | 1 × $0.002 | $0.002 |

2 calls · at most $0.004. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run account-audit platform=tiktok account=nasa --yes --max-spend 0.004 --out account-audit.csv
```

3. Line everything up in one table: 14 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Account name | Followers | Posts in all | Text | Published at | Views |
| --- | --- | --- | --- | --- | --- |
| Trail Brew | 218400 | 342 | POV: pour-over at 2,400 m | 2026-10-08T15:02:11Z | 482310 |
| Trail Brew | 218400 | 342 | Unboxing the travel grinder | 2026-10-11T17:40:03Z | 171006 |
| Trail Brew | 218400 | 342 | Three filters, one cup | 2026-10-05T16:21:30Z | 64880 |

All 14 columns: `account_name` (Account name), `followers` (Followers), `account_posts` (Posts in all), `post_id` (Post ID), `url` (Link), `type` (Format), `title` (Title), `text` (Text), `published_at` (Published at), `likes` (Likes), `comments` (Comments), `shares` (Shares), `favorites` (Favorites), `views` (Views)

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platform` | one platform | The platform the account is on | `tiktok` |
| `account` | text | The account's handle or ID, whichever the platform's account capability takes | `nasa` |

## Last real run

- Date: 2026-10-13
- Platforms: TikTok
- Calls: 2
- Charged: $0.003
- Rows: 10
- Data: live from the platforms

## Related

A ready-made Skill of [Competitor monitoring](https://dataxapi.com/solutions/competitor-monitoring/?ref=gh-answers)

Other Skills of this job: [Competitor account monitoring](competitors.md)

The 34 endpoints it uses: [Bilibili user profile](../apis/bilibili/users/get.md) ($0.002), [Bilibili user videos](../apis/bilibili/users/videos/list.md) ($0.002), [Douyin user profile](../apis/douyin/users/get.md) ($0.002), [Douyin user videos](../apis/douyin/users/videos/list.md) ($0.002), [Facebook page profile](../apis/facebook/pages/get.md) ($0.002), [Facebook page posts](../apis/facebook/pages/posts/list.md) ($0.002), [Instagram user profile](../apis/instagram/users/get.md) ($0.0011), [Instagram user posts](../apis/instagram/users/posts/list.md) ($0.002), [Kuaishou user profile](../apis/kuaishou/users/get.md) ($0.02), [Kuaishou user videos](../apis/kuaishou/users/videos/list.md) ($0.02), [LinkedIn company page](../apis/linkedin/companies/get.md) ($0.002), [LinkedIn company posts](../apis/linkedin/companies/posts/list.md) ($0.002), [Reddit user profile](../apis/reddit/users/get.md) ($0.002), [Reddit user posts](../apis/reddit/users/posts/list.md) ($0.002), [Telegram channel profile](../apis/telegram/channels/get.md) ($0.002), [Telegram channel messages](../apis/telegram/channels/messages/list.md) ($0.002), [Threads user profile](../apis/threads/users/get.md) ($0.002), [Threads user posts](../apis/threads/users/posts/list.md) ($0.002), [TikTok user profile](../apis/tiktok/users/get.md) ($0.002), [TikTok user videos](../apis/tiktok/users/videos/list.md) ($0.002), [WeChat Channels account profile](../apis/wechat_channels/users/get.md) ($0.02), [WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md) ($0.02), [WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md) ($0.02), [WeChat Official Account profile](../apis/wechat_mp/accounts/get.md) ($0.02), [Weibo user profile](../apis/weibo/users/get.md) ($0.002), [Weibo user posts](../apis/weibo/users/posts/list.md) ($0.002), [X user profile](../apis/x/users/get.md) ($0.0004 / item), [X user posts](../apis/x/users/posts/list.md) ($0.002), [Xiaohongshu user profile](../apis/xiaohongshu/users/get.md) ($0.02), [Xiaohongshu user notes](../apis/xiaohongshu/users/notes/list.md) ($0.02), [YouTube channel profile](../apis/youtube/channels/get.md) ($0.001), [YouTube channel videos](../apis/youtube/channels/videos/list.md) ($0.002), [Zhihu user answers](../apis/zhihu/users/answers/list.md) ($0.002), [Zhihu user profile](../apis/zhihu/users/get.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Facebook API](../apis/facebook.md), [Instagram API](../apis/instagram.md), [Kuaishou API](../apis/kuaishou.md), [LinkedIn API](../apis/linkedin.md), [Reddit API](../apis/reddit.md), [Telegram API](../apis/telegram.md), [Threads API](../apis/threads.md), [TikTok API](../apis/tiktok.md), [WeChat Channels API](../apis/wechat_channels.md), [WeChat Official Accounts API](../apis/wechat_mp.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md), [Zhihu API](../apis/zhihu.md)

---

Generated from catalog revision bcc5f20474afd972, price book 169. [Page](https://dataxapi.com/skills/account-audit/?ref=gh-answers)
