# Finding accounts and creators: Who are the accounts to work with in this category?

Finding accounts and creators runs on 12 platforms: the example run makes 2 calls and costs at most $0.004.

Searches one page of accounts on each platform you pick, as one table with a platform column: name, bio, followers, posts. Every platform is one call charged on its own. Rates and audience profiles exist only on Xingtu and Pugongying and are not in this table.

**Channels found on YouTube for “nasa”**

| Channel | Subscribers |
| --- | --- |
| Channel 1 | 15,100,000 |
| Channel 2 | 64,500 |
| Channel 3 | 1,530,000 |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [YouTube channel search](../apis/youtube/channels/search.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill influencer-search from https://dataxapi.com/skills/influencer-search.zip.

[Download the package](https://dataxapi.com/skills/influencer-search.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.004 (at most. A failed call is never charged)
- Calls: 2 (with the example inputs)
- Hard ceiling: 5 calls, no run is opened above $0.1

## Ask it like this

- Who are the coffee accounts worth working with on Douyin and TikTok?
- Find skincare creators on Xiaohongshu and Instagram, with follower counts.
- Search “home gym” accounts on YouTube and give me a shortlist to look at.

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run creators platforms=douyin,tiktok 'query=咖啡' --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [Douyin user search](../apis/douyin/users/search.md) `GET /v1/douyin/users/search` | 1 × $0.002 | $0.002 |
| [TikTok user search](../apis/tiktok/users/search.md) `GET /v1/tiktok/users/search` | 1 × $0.002 | $0.002 |

2 calls · at most $0.004. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run creators platforms=douyin,tiktok 'query=咖啡' --yes --max-spend 0.004 --out creators.csv
```

3. Line everything up in one table: 9 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Platform | Handle | Name | Bio | Followers | Posts |
| --- | --- | --- | --- | --- | --- |
| tiktok | trailbrew | Trail Brew | Coffee you can carry. | 218400 | 342 |
| youtube | beanlab | Bean Lab | A roaster on origins and processing | 129800 | 274 |
| instagram | pourdaily | Pour Daily | One cup a day, gear reviewed | 86200 | 512 |

All 9 columns: `platform` (Platform), `account_id` (Account ID), `username` (Handle), `name` (Name), `url` (Link), `bio` (Bio), `verified` (Verified), `followers` (Followers), `posts` (Posts)

## What a real run returned

Run on 2026-10-13: the query coffee on Douyin, YouTube and TikTok, one call each.

- Douyin gave 27 accounts, YouTube 20 and TikTok 30: 77 rows.
- All 77 have a display name and a profile link; 75 have a follower count and 57 a post count, so filter by followers first.
- 48 rows carry a username, 16 a bio, and 20 say whether the account is verified.

## Want it on a schedule? Call the endpoint from cron

No need to ask an AI each time: hand this endpoint to a scheduler, every Monday at 9:00, and keep each answer in a dated file.

[TikTok user search](../apis/tiktok/users/search.md) `GET /v1/tiktok/users/search` · $0.002

Search the same word each week and compare with last week's list by account ID: the new IDs are accounts new on the first page this week; their follower counts say which to look at.

```bash
# after crontab -e, put your key on the first line (on your own machine only)
DATAXAPI_API_KEY=<your key>
# every Monday at 9:00, one file per run
0 9 * * 1 curl -sG "https://api.dataxapi.com/v1/tiktok/users/search" --data-urlencode "query=coffee" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/tiktok-creators-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

$0.002 a call at the current price; a failed call is not charged. Every Monday at 9:00 is at most 5 calls in 30 days: about $0.01 at the current price.

The endpoint's page has every parameter, a real answer (names and text swapped for examples) and how its pages work.

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platforms` | platforms, up to 5 | The platforms to search, at most 5 | `douyin, tiktok` |
| `query` | text | A category or a keyword | `咖啡` |

## Last real run

- Date: 2026-10-13
- Platforms: Douyin, YouTube, TikTok
- Calls: 3
- Charged: $0.0045
- Rows: 77
- Data: live from the platforms

## Related

A ready-made Skill of [Finding and vetting creators](https://dataxapi.com/solutions/creators/?ref=gh-answers)

The 12 endpoints it uses: [Douyin user search](../apis/douyin/users/search.md) ($0.002), [Instagram user search](../apis/instagram/users/search.md) ($0.004), [Kuaishou user search](../apis/kuaishou/users/search.md) ($0.02), [TikTok user search](../apis/tiktok/users/search.md) ($0.002), [WeChat Official Account live search](../apis/wechat/accounts/search.md) ($0.02), [WeChat Channels account search](../apis/wechat_channels/users/search.md) ($0.06), [WeChat Official Account name search](../apis/wechat_mp/accounts/search.md) ($0.05635 / item), [Weibo user search](../apis/weibo/users/search.md) ($0.002), [X user search](../apis/x/users/search.md) ($0.0004 / item), [Xiaohongshu user search](../apis/xiaohongshu/users/search.md) ($0.02), [YouTube channel search](../apis/youtube/channels/search.md) ($0.002), [Zhihu user search](../apis/zhihu/users/search.md) ($0.002)

Platforms it runs on: [Douyin API](../apis/douyin.md), [Instagram API](../apis/instagram.md), [Kuaishou API](../apis/kuaishou.md), [TikTok API](../apis/tiktok.md), [WeChat Search API](../apis/wechat.md), [WeChat Channels API](../apis/wechat_channels.md), [WeChat Official Accounts API](../apis/wechat_mp.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [YouTube API](../apis/youtube.md), [Zhihu API](../apis/zhihu.md)

---

Generated from catalog revision 2ab257e9aaf88344, price book 161. [Page](https://dataxapi.com/skills/creators/?ref=gh-answers)
