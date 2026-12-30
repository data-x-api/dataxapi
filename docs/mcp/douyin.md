# Douyin data in your AI

Ask your AI about Douyin and it answers with live data: 56 endpoints through 5 MCP tools or one skill package, from $0.0015 a call. Paste one prompt with your key to connect; a failed call is never charged.

Updated 2026-12-29

- Endpoints: 56 (on Douyin, one response shape)
- Price: from $0.0015 (each endpoint at its own price; a failed call is free)
- MCP tools: `find`, `describe`, `call`, `read_more`, `account` (4 of them free, without a key)
- Skill package: [dataxapi-douyin](https://dataxapi.com/skills/dataxapi-douyin.zip)

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

Paste it into your agent. It reads the page the prompt points to and connects itself.

Ask about Douyin:

- What is on Douyin's hot search board right now?
- How has the 巨量算数 (trend-index) heat of “camping” moved over the last 30 days?
- What does this creator charge on 星图 (Xingtu) for one video?
- What are people saying in the comments of this Douyin video?

## What to ask about Douyin, and the endpoint that answers

Your AI picks the endpoint itself, looking it up with `find` when it is not sure. These are the ones it lands on, with what each call costs.

| You ask | Endpoint | Price |
| --- | --- | --- |
| What is on Douyin's hot search board right now? | [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/) `douyin.trends.list` | $0.0020 |
| How has the 巨量算数 (trend-index) heat of “camping” moved over the last 30 days? | [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/) `douyin.index.keywords.history` | $0.0060 |
| What does this creator charge on 星图 (Xingtu) for one video? | [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get` | $0.0400 |
| What are people saying in the comments of this Douyin video? | [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/) `douyin.videos.comments.list` | $0.0020 |

## One question, two tool calls

What happens when you ask about Douyin: your AI looks the endpoint up for free, then pays for one call. When the endpoint is plain from the list, it skips the lookup.

> What is on Douyin's hot search board right now?

|  |  |  |
| --- | --- | --- |
| `find({ query: "What is on Douyin's hot search board right now?", platform: "douyin" })` | Found douyin.trends.list · $0.0020 a call | Free |
| `call({ capability: "douyin.trends.list", max_price: "0.002" })` | Up to 50 trend objects · compact view | $0.0020 |

2 tool calls · 1 charged · $0.0020. Up to 50 trend objects came back in the standard shape. Your AI answers from it and says what the call cost.

## The Douyin skill package

For agents that read skills (Claude Code, Codex, Cursor): one SKILL.md that lists the 56 Douyin endpoints with their prices, how to call them by MCP, command line or REST, how paging works and which endpoint answers which question.

Tell your AI: Install the DataXAPI skill dataxapi-douyin from https://dataxapi.com/skills/dataxapi-douyin.zip.

## All 56 Douyin endpoints your AI can call

Each one is a capability ID your AI passes to `call`. The name leads to the endpoint's page: its parameters, fields and a recorded response.

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/) | `douyin.comments.replies.list` | $0.0020 |
| [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/) | `douyin.hashtags.videos.list` | $0.0020 |
| [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/) | `douyin.index.brands.history` | $0.0020 |
| [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/) | `douyin.index.brands.metrics` | $0.0020 |
| [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/) | `douyin.index.creators.videos.list` | $0.0020 |
| [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/) | `douyin.index.creators.audience.get` | $0.0020 |
| [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/) | `douyin.index.creators.metrics` | $0.0020 |
| [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/) | `douyin.index.keywords.audience.get` | $0.0020 |
| [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/) | `douyin.index.keywords.history` | $0.0060 |
| [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/) | `douyin.index.keywords.related` | $0.0020 |
| [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/) | `douyin.index.trends.list` | $0.0020 |
| [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/) | `douyin.index.videos.search` | $0.0020 |
| [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/) | `douyin.trends.list` | $0.0020 |
| [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/) | `douyin.users.get` | $0.0020 |
| [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/) | `douyin.users.history` | $0.0020 |
| [Douyin user search](https://dataxapi.com/apis/douyin/users/search/) | `douyin.users.search` | $0.0020 |
| [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/) | `douyin.users.videos.list` | $0.0020 |
| [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/) | `douyin.videos.comments.list` | $0.0020 |
| [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/) | `douyin.videos.get` | $0.0020 |
| [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/) | `douyin.videos.transcript.get` | $0.0020 a call, plus $0.0038 a minute when the speech is recognised |
| [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/) | `douyin.videos.metrics` | $0.0020 |
| [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/) | `douyin.videos.related` | $0.0020 |
| [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/) | `douyin.videos.search` | $0.0200 |
| [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/) | `douyin.videos.trending` | $0.0020 |
| [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/) | `douyin.xingtu.creators.rates.get` | $0.0400 |
| [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/) | `douyin.xingtu.creators.search` | $0.0040 |
| [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/) | `douyin.xingtu.creators.get` | $0.0040 |
| [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/) | `douyin.xingtu.creators.audience.get` | $0.0040 |
| [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/) | `douyin.xingtu.creators.metrics` | $0.0040 |
| [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/) | `douyin.xingtu.creators.videos.list` | $0.0040 |
| [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/) | `douyin.xingtu.creators.keywords.get` | $0.0020 |
| [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/) | `douyin.xingtu.creators.scores.get` | $0.0080 |
| [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/) | `douyin.xingtu.creators.content_mix.get` | $0.0040 |
| [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/) | `douyin.xingtu.creators.conversion.get` | $0.0040 |
| [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/) | `douyin.xingtu.campaigns.list` | $0.0040 |
| [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/) | `douyin.xingtu.videos.get` | $0.0040 |
| [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/) | `douyin.keywords.related` | $0.0200 |
| [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/) | `douyin.lives.search` | $0.0200 |
| [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/) | `douyin.hashtags.search` | $0.0200 |
| [Douyin music search](https://dataxapi.com/apis/douyin/music/search/) | `douyin.music.search` | $0.0200 |
| [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/) | `douyin.shop.products.search` | $0.0250 |
| [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/) | `douyin.shop.products.get` | $0.0250 |
| [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/) | `douyin.shop.products.reviews.list` | $0.0250 |
| [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/) | `douyin.videos.media.get` | $0.0020 |
| [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/) | `douyin.music.get` | $0.0020 |
| [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/) | `douyin.live.rooms.get` | $0.0020 |
| [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/) | `douyin.tracks.videos.list` | $0.0020 |
| [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/) | `douyin.ai_search.get` | from $0.03036 |
| [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/) | `douyin.trends.history.list` | $0.0020 |
| [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/) | `douyin.videos.comment_keywords.list` | $0.0025 |
| [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/) | `douyin.videos.like_provinces.list` | $0.0030 |
| [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/) | `douyin.videos.batch.get` | $0.00115 per item, at least $0.0015 a call |
| [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/) | `douyin.users.batch.get` | $0.00115 per item, at least $0.0015 a call |
| [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/) | `douyin.backup.users.videos.list` | $0.0300 |
| [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/) | `douyin.backup.videos.search` | $0.0300 |
| [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/) | `douyin.xingtu.backup.creators.audience.get` | $0.0400 |

[Every Douyin price, and what is charged →](https://dataxapi.com/pricing/douyin/) · [Douyin API](https://dataxapi.com/apis/douyin/) · [MCP](https://dataxapi.com/mcp/)

## Questions

### What does it cost to ask about Douyin?

Finding endpoints, reading their parameters and reading on in a result are free. A call costs from $0.0015, each Douyin endpoint at its own price. A call that fails is never charged.

### Do I need a Douyin account?

No. There is no Douyin login and no cookie to hand over: your AI uses your DataXAPI key and nothing else.

### Which AI clients work?

Any client that speaks MCP. Pasting the prompt sets up Claude Code, Cursor, Codex by itself; it holds your key, so send it only to your own AI. Connectors on the web sign in through the browser, and other clients take the server's address and your key by hand.

### Do I need the skill package as well as MCP?

No, either is enough. MCP gives your AI the tools; the skill tells an agent that reads skills which endpoint to use and what it costs, before it calls anything.

### Can my AI spend more than I want?

Every key can carry a daily or monthly budget, and every call a `max_price`. When the balance runs out, calls stop; nothing is charged on credit.

## The same in your AI for other platforms

[Bilibili](https://dataxapi.com/mcp/bilibili/) · [Kuaishou](https://dataxapi.com/mcp/kuaishou/) · [Telegram](https://dataxapi.com/mcp/telegram/) · [X (Twitter)](https://dataxapi.com/mcp/x/) · [Facebook](https://dataxapi.com/mcp/facebook/) · [Google Ads](https://dataxapi.com/mcp/google/) · [LinkedIn](https://dataxapi.com/mcp/linkedin/) · [Meta Ad Library](https://dataxapi.com/mcp/meta/) · [Threads](https://dataxapi.com/mcp/threads/) · [Instagram](https://dataxapi.com/mcp/instagram/) · [TikTok](https://dataxapi.com/mcp/tiktok/) · [Weibo](https://dataxapi.com/mcp/weibo/) · [Xiaohongshu (RedNote)](https://dataxapi.com/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/mcp/youtube/) · [WeChat Channels](https://dataxapi.com/mcp/wechat_channels/) · [WeChat Search](https://dataxapi.com/mcp/wechat/) · [WeChat Official Accounts](https://dataxapi.com/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/mcp/reddit/) · [Zhihu](https://dataxapi.com/mcp/zhihu/) · [Pinterest](https://dataxapi.com/mcp/pinterest/) · [Pinduoduo](https://dataxapi.com/mcp/pinduoduo/)

---

Generated from catalog revision 25282316053e765a, price book 196. [Page](https://dataxapi.com/mcp/douyin/)
