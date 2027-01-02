# Instagram data in your AI

Ask your AI about Instagram and it answers with live data: 21 endpoints through 5 MCP tools or one skill package, from $0.0011 a call. Paste one prompt with your key to connect; a failed call is never charged.

Updated 2026-12-19

- Endpoints: 21 (on Instagram, one response shape)
- Price: from $0.0011 (each endpoint at its own price; a failed call is free)
- MCP tools: `find`, `describe`, `call`, `read_more`, `account` (4 of them free, without a key)
- Skill package: [dataxapi-instagram](https://dataxapi.com/skills/dataxapi-instagram.zip)

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

Paste it into your agent. It reads the page the prompt points to and connects itself.

Ask about Instagram:

- How many followers does this Instagram account have?
- What has this brand posted on Instagram lately?
- Which posts are under #matcha on Instagram?

## What to ask about Instagram, and the endpoint that answers

Your AI picks the endpoint itself, looking it up with `find` when it is not sure. These are the ones it lands on, with what each call costs.

| You ask | Endpoint | Price |
| --- | --- | --- |
| How many followers does this Instagram account have? | [Instagram user profile](https://dataxapi.com/apis/instagram/users/get/) `instagram.users.get` | $0.0011 |
| What has this brand posted on Instagram lately? | [Instagram user posts](https://dataxapi.com/apis/instagram/users/posts/list/) `instagram.users.posts.list` | $0.0020 |
| Which posts are under #matcha on Instagram? | [Instagram hashtag posts](https://dataxapi.com/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list` | $0.0020 |

## One question, two tool calls

What happens when you ask about Instagram: your AI looks the endpoint up for free, then pays for one call. When the endpoint is plain from the list, it skips the lookup.

> How many followers does this Instagram account have?

|  |  |  |
| --- | --- | --- |
| `find({ query: "How many followers does this Instagram account have?", platform: "instagram" })` | Found instagram.users.get · $0.0011 a call | Free |
| `call({ capability: "instagram.users.get", username: "nasa", max_price: "0.0011" })` | One account object · compact view | $0.0011 |

2 tool calls · 1 charged · $0.0011. One account object came back in the standard shape. Your AI answers from it and says what the call cost.

## The Instagram skill package

For agents that read skills (Claude Code, Codex, Cursor): one SKILL.md that lists the 21 Instagram endpoints with their prices, how to call them by MCP, command line or REST, how paging works and which endpoint answers which question.

Tell your AI: Install the DataXAPI skill dataxapi-instagram from https://dataxapi.com/skills/dataxapi-instagram.zip.

## All 21 Instagram endpoints your AI can call

Each one is a capability ID your AI passes to `call`. The name leads to the endpoint's page: its parameters, fields and a recorded response.

| Endpoint | Capability ID | Price |
| --- | --- | --- |
| [Instagram comment replies](https://dataxapi.com/apis/instagram/comments/replies/list/) | `instagram.comments.replies.list` | $0.0020 |
| [Instagram hashtag posts](https://dataxapi.com/apis/instagram/hashtags/posts/list/) | `instagram.hashtags.posts.list` | $0.0020 |
| [Instagram post comments](https://dataxapi.com/apis/instagram/posts/comments/list/) | `instagram.posts.comments.list` | $0.0020 |
| [Instagram post detail](https://dataxapi.com/apis/instagram/posts/get/) | `instagram.posts.get` | $0.0020 |
| [Instagram video transcript](https://dataxapi.com/apis/instagram/posts/transcript/get/) | `instagram.posts.transcript.get` | $0.0020 |
| [Instagram user profile](https://dataxapi.com/apis/instagram/users/get/) | `instagram.users.get` | $0.0011 |
| [Instagram user posts](https://dataxapi.com/apis/instagram/users/posts/list/) | `instagram.users.posts.list` | $0.0020 |
| [Instagram user search](https://dataxapi.com/apis/instagram/users/search/) | `instagram.users.search` | $0.0040 |
| [Instagram reels search](https://dataxapi.com/apis/instagram/reels/search/) | `instagram.reels.search` | $0.0020 |
| [Instagram tagged posts](https://dataxapi.com/apis/instagram/users/tagged_posts/list/) | `instagram.users.tagged_posts.list` | $0.0030 |
| [Instagram user stories](https://dataxapi.com/apis/instagram/users/stories/list/) | `instagram.users.stories.list` | $0.0040 |
| [Instagram post likers](https://dataxapi.com/apis/instagram/posts/likers/list/) | `instagram.posts.likers.list` | $0.0020 |
| [Instagram similar accounts](https://dataxapi.com/apis/instagram/users/related/) | `instagram.users.related` | $0.0030 |
| [Instagram followers](https://dataxapi.com/apis/instagram/users/followers/list/) | `instagram.users.followers.list` | $0.0030 |
| [Instagram following](https://dataxapi.com/apis/instagram/users/following/list/) | `instagram.users.following.list` | $0.0030 |
| [Instagram location](https://dataxapi.com/apis/instagram/locations/get/) | `instagram.locations.get` | $0.0020 |
| [Instagram location posts](https://dataxapi.com/apis/instagram/locations/posts/list/) | `instagram.locations.posts.list` | $0.0020 |
| [Instagram video and photo downloader](https://dataxapi.com/apis/instagram/posts/media/get/) | `instagram.posts.media.get` | $0.0020 |
| [Instagram hashtag posts by date](https://dataxapi.com/apis/instagram/hashtags/search/) | `instagram.hashtags.search` | $0.0025 |
| [Instagram account history](https://dataxapi.com/apis/instagram/users/history/get/) | `instagram.users.history.get` | $0.0015 |
| [Instagram profiles in bulk](https://dataxapi.com/apis/instagram/users/batch/get/) | `instagram.users.batch.get` | $0.00115 per item, at least $0.0015 a call |

[Every Instagram price, and what is charged →](https://dataxapi.com/pricing/instagram/) · [Instagram API](https://dataxapi.com/apis/instagram/) · [MCP](https://dataxapi.com/mcp/)

## Questions

### What does it cost to ask about Instagram?

Finding endpoints, reading their parameters and reading on in a result are free. A call costs from $0.0011, each Instagram endpoint at its own price. A call that fails is never charged.

### Do I need a Instagram account?

No. There is no Instagram login and no cookie to hand over: your AI uses your DataXAPI key and nothing else.

### Which AI clients work?

Any client that speaks MCP. Pasting the prompt sets up Claude Code, Cursor, Codex by itself; it holds your key, so send it only to your own AI. Connectors on the web sign in through the browser, and other clients take the server's address and your key by hand.

### Do I need the skill package as well as MCP?

No, either is enough. MCP gives your AI the tools; the skill tells an agent that reads skills which endpoint to use and what it costs, before it calls anything.

### Can my AI spend more than I want?

Every key can carry a daily or monthly budget, and every call a `max_price`. When the balance runs out, calls stop; nothing is charged on credit.

## The same in your AI for other platforms

[Douyin](https://dataxapi.com/mcp/douyin/) · [Bilibili](https://dataxapi.com/mcp/bilibili/) · [Kuaishou](https://dataxapi.com/mcp/kuaishou/) · [Telegram](https://dataxapi.com/mcp/telegram/) · [X (Twitter)](https://dataxapi.com/mcp/x/) · [Facebook](https://dataxapi.com/mcp/facebook/) · [Google Ads](https://dataxapi.com/mcp/google/) · [LinkedIn](https://dataxapi.com/mcp/linkedin/) · [Meta Ad Library](https://dataxapi.com/mcp/meta/) · [Threads](https://dataxapi.com/mcp/threads/) · [TikTok](https://dataxapi.com/mcp/tiktok/) · [Weibo](https://dataxapi.com/mcp/weibo/) · [Xiaohongshu (RedNote)](https://dataxapi.com/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/mcp/youtube/) · [WeChat Channels](https://dataxapi.com/mcp/wechat_channels/) · [WeChat Search](https://dataxapi.com/mcp/wechat/) · [WeChat Official Accounts](https://dataxapi.com/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/mcp/reddit/) · [Zhihu](https://dataxapi.com/mcp/zhihu/) · [Pinterest](https://dataxapi.com/mcp/pinterest/) · [Pinduoduo](https://dataxapi.com/mcp/pinduoduo/)

---

Generated from catalog revision b69f90945cac4a0f, price book 202. [Page](https://dataxapi.com/mcp/instagram/)
