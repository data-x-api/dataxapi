# Trends and topics: What is trending right now?

Trends and topics runs on 8 platforms: the example run makes 3 calls and costs at most $0.006.

Gets the trending board (each platform's default one) of every platform you pick, as one table with a platform column: rank, topic, heat. Every platform is one call charged on its own.

**Reddit's trending searches**

| Rank | Topic |
| --- | --- |
| 2 | iPhone Duo |
| 3 | Best Browser Games to Play in 2026 |
| 4 | Discord Servers |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [Reddit trending searches](../apis/reddit/trends/list.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill trending-topics from https://dataxapi.com/skills/trending-topics.zip.

[Download the package](https://dataxapi.com/skills/trending-topics.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.006 (at most. A failed call is never charged)
- Calls: 3 (with the example inputs)
- Hard ceiling: 8 calls, no run is opened above $0.06

## Ask it like this

- What is trending on Douyin, Weibo and Bilibili right now?
- Give me today's hot topics on X and Reddit, and three content ideas that fit an outdoor brand.
- Which topics are on more than one platform's board right now?

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run trends platforms=douyin,weibo,bilibili --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [Douyin hot search board](../apis/douyin/trends/list.md) `GET /v1/douyin/trends/list` | 1 × $0.002 | $0.002 |
| [Weibo hot search board](../apis/weibo/trends/list.md) `GET /v1/weibo/trends/list` | 1 × $0.002 | $0.002 |
| [Bilibili hot searches](../apis/bilibili/trends/list.md) `GET /v1/bilibili/trends/list` | 1 × $0.002 | $0.002 |

3 calls · at most $0.006. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run trends platforms=douyin,weibo,bilibili --yes --max-spend 0.006 --out trends.csv
```

3. Line everything up in one table: 4 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Platform | Rank | Topic | Heat |
| --- | --- | --- | --- |
| x | 1 | First camp of the season | 1187234 |
| reddit | 1 | return travel | 238411 |
| tiktok | 1 | October new shows | 894021 |

All 4 columns: `platform` (Platform), `rank` (Rank), `name` (Topic), `heat` (Heat)

## What a real run returned

Run on 2026-10-13: the default board of Douyin, Weibo, Bilibili and Zhihu, one call each.

- Douyin gave 51 entries, Weibo 50, Bilibili 50 and Zhihu 30: 181 rows.
- Every row has the topic and its heat; 180 have a rank, as the entry pinned on top of Douyin's board has none.
- Each platform measures heat its own way, so compare ranks across platforms, not heat.

## Want it on a schedule? Call the endpoint from cron

No need to ask an AI each time: hand this endpoint to a scheduler, every 6 hours, and keep each answer in a dated file.

[Reddit trending searches](../apis/reddit/trends/list.md) `GET /v1/reddit/trends/list` · $0.002

Reddit's trending searches change through the day; four snapshots a day record when a search was first and last seen and how many snapshots it was in; what changes between two snapshots is not seen.

```bash
# after crontab -e, put your key on the first line (on your own machine only)
DATAXAPI_API_KEY=<your key>
# every 6 hours, one file per run
0 */6 * * * curl -sG "https://api.dataxapi.com/v1/reddit/trends/list" --data-urlencode "board=searches" -H "Authorization: Bearer $DATAXAPI_API_KEY" -o "$HOME/reddit-trending-$(date +\%Y\%m\%d-\%H\%M\%S).json"
```

$0.002 a call at the current price; a failed call is not charged. Every 6 hours is at most 120 calls in 30 days: about $0.24 at the current price.

The endpoint's page has every parameter, a real answer (names and text swapped for examples) and how its pages work.

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platforms` | platforms, up to 8 | The platforms to look at, at most 8 | `douyin, weibo, bilibili` |

## Last real run

- Date: 2026-10-13
- Platforms: Douyin, Weibo, Bilibili, Zhihu
- Calls: 4
- Charged: $0.006
- Rows: 181
- Data: live from the platforms

## Related

A ready-made Skill of [Trends and topics](https://dataxapi.com/solutions/trends/?ref=gh-answers)

Other Skills of this job: [Breaking down a hit](viral.md), [Videos to text](transcripts.md), [A creator's videos to text](creator-transcripts.md)

The 8 endpoints it uses: [Bilibili hot searches](../apis/bilibili/trends/list.md) ($0.002), [Douyin hot search board](../apis/douyin/trends/list.md) ($0.002), [Kuaishou hot list](../apis/kuaishou/trends/list.md) ($0.002), [Reddit trending searches](../apis/reddit/trends/list.md) ($0.002), [Weibo hot search board](../apis/weibo/trends/list.md) ($0.002), [X trends](../apis/x/trends/list.md) ($0.009), [Xiaohongshu trends](../apis/xiaohongshu/trends/list.md) ($0.02), [Zhihu hot list](../apis/zhihu/trends/list.md) ($0.002)

Platforms it runs on: [Bilibili API](../apis/bilibili.md), [Douyin API](../apis/douyin.md), [Kuaishou API](../apis/kuaishou.md), [Reddit API](../apis/reddit.md), [Weibo API](../apis/weibo.md), [X (Twitter) API](../apis/x.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md), [Zhihu API](../apis/zhihu.md)

---

Generated from catalog revision bcc5f20474afd972, price book 169. [Page](https://dataxapi.com/skills/trends/?ref=gh-answers)
