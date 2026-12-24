# Competitor account monitoring: What did competitors post this week, and which post took off?

Competitor account monitoring runs on 17 platforms: the example run makes 2 calls and costs at most $0.004.

Gets the latest page of posts of each account, with each post's engagement figures, as one table; every account is one call charged on its own. What is new since last time and which post is rising is for your own agent or spreadsheet to work out.

**One TikTok account's latest videos**

| Video | Views | Likes |
| --- | --- | --- |
| Something big just landed on Tik… | 1,592,522 | 103,312 |
| NASA’s mission reached across th… | 74,442 | 5,555 |
| We just released hundreds of new… | 225,067 | 21,710 |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [TikTok user videos](../apis/tiktok/users/videos/list.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill competitor-monitoring from https://dataxapi.com/skills/competitor-monitoring.zip.

[Download the package](https://dataxapi.com/skills/competitor-monitoring.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.004 (at most. A failed call is never charged)
- Calls: 2 (with the example inputs)
- Hard ceiling: 10 calls, no run is opened above $0.3

## Ask it like this

- What did @trailbrew and @summitcup post on TikTok this week, and which post took off?
- Get the latest posts of these five competitor accounts as one table, sorted by views.
- Check my competitor list on Xiaohongshu and tell me what is new since Monday.

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run competitors platform=tiktok accounts=nasa,natgeo --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [TikTok user videos](../apis/tiktok/users/videos/list.md) `GET /v1/tiktok/users/videos/list` | 2 × $0.002 | $0.004 |

2 calls · at most $0.004. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run competitors platform=tiktok accounts=nasa,natgeo --yes --max-spend 0.004 --out competitors.csv
```

3. Line everything up in one table: 13 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Account | Text | Published at | Likes | Comments | Views |
| --- | --- | --- | --- | --- | --- |
| trailbrew | POV: pour-over at 2,400 m | 2026-10-08T15:02:11Z | 61204 | 912 | 482310 |
| trailbrew | Unboxing the travel grinder | 2026-10-11T17:40:03Z | 20118 | 344 | 171006 |
| summitcup | The under-$15 kit list | 2026-10-07T13:15:47Z | 33870 | 505 | 310442 |

All 13 columns: `account` (Account), `post_id` (Post ID), `url` (Link), `type` (Format), `title` (Title), `text` (Text), `author` (Author), `published_at` (Published at), `likes` (Likes), `comments` (Comments), `shares` (Shares), `favorites` (Favorites), `views` (Views)

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platform` | one platform | The platform the accounts are on | `tiktok` |
| `accounts` | list, up to 10 | The accounts to watch, at most 10: handles or account IDs, whichever the platform's account-posts capability takes | `nasa, natgeo` |

## Last real run

- Date: 2026-10-13
- Platforms: TikTok
- Calls: 2
- Charged: $0.003
- Rows: 20
- Data: live from the platforms

## Related

A ready-made Skill of [Competitor monitoring](https://dataxapi.com/solutions/competitor-monitoring/?ref=gh-answers)

Other Skills of this job: [Account check-up](account-audit.md)

The 17 endpoints it uses: [Bilibili user videos](../apis/bilibili/users/videos/list.md) ($0.002), [Douyin user videos](../apis/douyin/users/videos/list.md) ($0.002), [Facebook page posts](../apis/facebook/pages/posts/list.md) ($0.002), [Instagram user posts](../apis/instagram/users/posts/list.md) ($0.002), [Kuaishou user videos](../apis/kuaishou/users/videos/list.md) ($0.02), [LinkedIn company posts](../apis/linkedin/companies/posts/list.md) ($0.002), [Reddit user posts](../apis/reddit/users/posts/list.md) ($0.002), [Telegram channel messages](../apis/telegram/channels/messages/list.md) ($0.002), [Threads user posts](../apis/threads/users/posts/list.md) ($0.002), [TikTok user videos](../apis/tiktok/users/videos/list.md) ($0.002), [WeChat Channels account videos](../apis/wechat_channels/users/videos/list.md) ($0.02), [WeChat Official Account articles](../apis/wechat_mp/accounts/articles/list.md) ($0.02), [Weibo user posts](../apis/weibo/users/posts/list.md) ($0.002), [X user posts](../apis/x/users/posts/list.md) ($0.002), [Xiaohongshu user notes](../apis/xiaohongshu/users/notes/list.md) ($0.02), [YouTube channel videos](../apis/youtube/channels/videos/list.md) ($0.002), [Zhihu user answers](../apis/zhihu/users/answers/list.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Facebook API](../apis/facebook.md), [Instagram API](../apis/instagram.md), [Kuaishou API](../apis/kuaishou.md), [LinkedIn API](../apis/linkedin.md), [Reddit API](../apis/reddit.md), [Telegram API](../apis/telegram.md), [Threads API](../apis/threads.md), [TikTok API](../apis/tiktok.md), [WeChat Channels API](../apis/wechat_channels.md), [WeChat Official Accounts API](../apis/wechat_mp.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md), [Zhihu API](../apis/zhihu.md)

---

Generated from catalog revision 2ab257e9aaf88344, price book 161. [Page](https://dataxapi.com/skills/competitors/?ref=gh-answers)
