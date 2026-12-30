# DataXAPI MCP server: market data in your AI, connected with one prompt

Ask ChatGPT or Claude for social media, e-commerce and ad data, including Xiaohongshu comments. No platform login required. Free setup. Calls from $0.0003. Failed calls are free.

Updated 2026-12-29

## Copy this prompt

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.

Paste it into your agent. It reads the page the prompt points to and connects itself. Setup steps for Claude Code, Cursor, Codex, n8n, Cherry Studio, Trae, 扣子 Coze, Dify, ChatGPT, Claude, Feishu (Lark).

Now ask something:

- What is trending on Douyin, Weibo and Bilibili right now?
- What did @trailbrew post on TikTok this week, and which video took off?
- What are people praising and complaining about under this video?
- Which coffee creators on Douyin and TikTok are worth a brief?
- What ads are running for “running shoes” on Meta and TikTok?

## One command for Mac and Windows

Open WorkBuddy, Claude Code, Codex or Cursor once, then quit the client. Install Node.js 20 or later. On Windows press Win + R, type cmd and press Enter to open Command Prompt. On Mac open Terminal. Run the command below. Check the file list and the matching code in your browser, then approve. No key to copy.

`npx -y dataxapi connect`

The command checks access and searches the catalog for free. It backs up existing files and skips existing entries. Only you can read the listed files where it saves the new key. To set an optional spending cap, edit Command line under API Keys in the console. Restart the client and enable DataXAPI if prompted. If an older version does not recognize connect, run npx -y dataxapi@latest connect. To undo, add --undo to that command.

Remove local entries · `npx -y dataxapi connect --undo`

### Manual setup on Windows

[Open Connect in the console](https://dataxapi.com/console/connect/)

- If your client was not detected or still cannot connect after restarting, sign in to the console and copy its configuration. Keep the included key private.
- In WorkBuddy open Plugins → MCP servers → Configure MCP. Paste the configuration or merge only dataxapi into an existing mcpServers object.
- For other clients enter %USERPROFILE% in File Explorer. Back up the file and open it in Notepad. Use .claude.json for Claude Code or .cursor\mcp.json for Cursor. Paste the JSON into a new file or merge only dataxapi into mcpServers. For Codex append the [mcp_servers.dataxapi] section once in .codex\config.toml.
- Save as UTF-8 and check read access in Properties → Security. Restart the client, enable DataXAPI and ask it to check your balance for free.

## What you can ask

| Ask your AI | Endpoint | Price per call |
| --- | --- | --- |
| What is on Douyin's hot search board right now? | [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/) | $0.0020 |
| Find Xiaohongshu (RedNote) notes that review sunscreen. | [Xiaohongshu note search](https://dataxapi.com/apis/xiaohongshu/notes/search/) | $0.0200 |
| Find TikTok videos about camping coffee. | [TikTok video search](https://dataxapi.com/apis/tiktok/videos/search/) | $0.0020 |
| Get the transcript of this YouTube video and sum it up. | [YouTube video transcript](https://dataxapi.com/apis/youtube/videos/transcript/get/) | $0.0020 |
| What is trending on X (Twitter) in Japan today? | [X trends](https://dataxapi.com/apis/x/trends/list/) | $0.0090 |
| What do people on Reddit say about standing desks? | [Reddit post search](https://dataxapi.com/apis/reddit/posts/search/) | $0.0020 |
| Get the title and text of this WeChat article. | [WeChat Official Account article detail](https://dataxapi.com/apis/wechat_mp/articles/get/) | $0.0200 |
| Compare prices and units sold for yoga mats on TikTok Shop US. | [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/) | $0.0020 |
| Find running shoe ads on Meta and list advertisers and ad copy. | [Meta Ad Library search](https://dataxapi.com/apis/meta/ads/search/) | $0.0020 |

[Read Xiaohongshu without a platform login](https://dataxapi.com/answers/xiaohongshu-mcp-without-login/) · [Read WeChat articles in Cursor](https://dataxapi.com/answers/wechat-mcp/) · [Compare social media MCP servers](https://dataxapi.com/compare/social-media-data-mcp-servers/) · [Social media MCPs for AI agents](https://dataxapi.com/answers/social-media-data-mcp-for-ai-agents/)

## Coverage

94 platforms · 546 endpoints, one response format

[Douyin](https://dataxapi.com/mcp/douyin/) · [Bilibili](https://dataxapi.com/mcp/bilibili/) · [Kuaishou](https://dataxapi.com/mcp/kuaishou/) · [Telegram](https://dataxapi.com/mcp/telegram/) · [X (Twitter)](https://dataxapi.com/mcp/x/) · [Facebook](https://dataxapi.com/mcp/facebook/) · [Google Ads](https://dataxapi.com/mcp/google/) · [LinkedIn](https://dataxapi.com/mcp/linkedin/) · [Meta Ad Library](https://dataxapi.com/mcp/meta/) · [Threads](https://dataxapi.com/mcp/threads/) · [Instagram](https://dataxapi.com/mcp/instagram/) · [TikTok](https://dataxapi.com/mcp/tiktok/) · [Weibo](https://dataxapi.com/mcp/weibo/) · [Xiaohongshu (RedNote)](https://dataxapi.com/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/mcp/youtube/) · [WeChat Channels](https://dataxapi.com/mcp/wechat_channels/) · [WeChat Search](https://dataxapi.com/mcp/wechat/) · [WeChat Official Accounts](https://dataxapi.com/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/mcp/reddit/) · [Zhihu](https://dataxapi.com/mcp/zhihu/) · [Pinterest](https://dataxapi.com/mcp/pinterest/) · [Google Maps](https://dataxapi.com/apis/#p-google_maps) · [Baidu Tieba](https://dataxapi.com/apis/#p-tieba) · [Toutiao](https://dataxapi.com/apis/#p-toutiao) · [Alibaba.com](https://dataxapi.com/apis/#p-alibaba) · [1688](https://dataxapi.com/apis/#p-alibaba_1688) · [AliExpress](https://dataxapi.com/apis/#p-aliexpress) · [Amazon](https://dataxapi.com/apis/#p-amazon) · [eBay](https://dataxapi.com/apis/#p-ebay) · [Dewu](https://dataxapi.com/apis/#p-dewu) · [Xianyu](https://dataxapi.com/apis/#p-xianyu) · [Etsy](https://dataxapi.com/apis/#p-etsy) · [JD.com](https://dataxapi.com/apis/#p-jd) · [Shopee](https://dataxapi.com/apis/#p-shopee) · [Shopify](https://dataxapi.com/apis/#p-shopify) · [Taobao](https://dataxapi.com/apis/#p-taobao) · [Temu](https://dataxapi.com/apis/#p-temu) · [Walmart](https://dataxapi.com/apis/#p-walmart) · [Douban](https://dataxapi.com/apis/#p-douban) · [Hongguo](https://dataxapi.com/apis/#p-hongguo) · [Web](https://dataxapi.com/apis/#p-web) · [DuckDuckGo](https://dataxapi.com/apis/#p-duckduckgo) · [Brave](https://dataxapi.com/apis/#p-brave) · [Google Search](https://dataxapi.com/apis/#p-google_search) · [Baidu](https://dataxapi.com/apis/#p-baidu) · [App Store](https://dataxapi.com/apis/#p-app_store) · [Google Play](https://dataxapi.com/apis/#p-google_play) · [Trustpilot](https://dataxapi.com/apis/#p-trustpilot) · [Airbnb](https://dataxapi.com/apis/#p-airbnb) · [Tripadvisor](https://dataxapi.com/apis/#p-tripadvisor) · [Company data](https://dataxapi.com/apis/#p-company) · [Similarweb](https://dataxapi.com/mcp/similarweb/) · [Ahrefs](https://dataxapi.com/mcp/ahrefs/) · [SEO data](https://dataxapi.com/mcp/seo/) · [Indeed](https://dataxapi.com/apis/#p-indeed) · [Glassdoor](https://dataxapi.com/apis/#p-glassdoor) · [Yelp](https://dataxapi.com/apis/#p-yelp) · [Zillow](https://dataxapi.com/apis/#p-zillow) · [ChatGPT](https://dataxapi.com/apis/#p-chatgpt) · [Gemini](https://dataxapi.com/apis/#p-gemini) · [Perplexity](https://dataxapi.com/apis/#p-perplexity) · [DeepSeek](https://dataxapi.com/apis/#p-deepseek) · [Qwen](https://dataxapi.com/apis/#p-qwen) · [ERNIE](https://dataxapi.com/apis/#p-ernie) · [Doubao](https://dataxapi.com/apis/#p-doubao) · [Copilot](https://dataxapi.com/apis/#p-copilot) · [Claude](https://dataxapi.com/apis/#p-claude) · [Yuanbao](https://dataxapi.com/apis/#p-yuanbao) · [Meta AI](https://dataxapi.com/apis/#p-meta_ai) · [Bing](https://dataxapi.com/apis/#p-bing) · [Naver](https://dataxapi.com/apis/#p-naver) · [Zhipu](https://dataxapi.com/apis/#p-zhipu) · [Metaso](https://dataxapi.com/apis/#p-metaso) · [Ant Afu](https://dataxapi.com/apis/#p-afu) · [Quark](https://dataxapi.com/apis/#p-quark) · [Grok](https://dataxapi.com/apis/#p-grok) · [Kimi](https://dataxapi.com/apis/#p-kimi) · [iFLYTEK Spark](https://dataxapi.com/apis/#p-spark) · [Bing China](https://dataxapi.com/apis/#p-bing_cn) · [Yahoo](https://dataxapi.com/apis/#p-yahoo) · [AI prompt volume](https://dataxapi.com/apis/#p-ai_search) · [GPT Image](https://dataxapi.com/apis/#p-gpt_image) · [Nano Banana](https://dataxapi.com/apis/#p-nano_banana) · [Upwork](https://dataxapi.com/apis/#p-upwork) · [Pinduoduo](https://dataxapi.com/mcp/pinduoduo/) · [Seedream](https://dataxapi.com/apis/#p-seedream) · [Seedance](https://dataxapi.com/apis/#p-seedance) · [Wan](https://dataxapi.com/apis/#p-wan) · [Hailuo](https://dataxapi.com/apis/#p-hailuo) · [MAGI](https://dataxapi.com/apis/#p-magi) · [PixVerse](https://dataxapi.com/apis/#p-pixverse) · [Kling](https://dataxapi.com/apis/#p-kling) · [Semrush](https://dataxapi.com/mcp/semrush/) · [G2](https://dataxapi.com/apis/#p-g2)

## The 5 tools your AI gets

Your AI can search and read the whole catalog before you have an account. Only `call` is charged, and only when data comes back.

| Tool | What it does | Key | Cost |
| --- | --- | --- | --- |
| `find` | Finds the endpoint for a question. Up to 5 matches, each with its price and a ready-made call. | no key | Free |
| `describe` | Reads up to 5 endpoints in full: parameters, fields, price. Also what an endpoint cannot return, and the most one call can cost. | no key | Free |
| `call` | Runs one endpoint and returns one page of data. The answer carries the charge, your balance and how to get the next page. | needs a key | from $0.0003, at the endpoint's own price; nothing if the call fails |
| `read_more` | Re-reads a result for 24 hours. The rest of a long answer, or the same result in another view. | needs a key | Free |
| `account` | Balance, usage and receipts. Also this key's budget, and which endpoints are up (that part needs no key). | needs a key | Free |

## What a session looks like

You ask in plain words. The AI does the rest by itself, and tells you what it spent.

- **It looks the endpoint up when it has to.** No endpoint names to remember: `find` is free, and when the endpoint is plain from the list it calls it directly.
- **It sees the price first.** And can set the most it will pay for the call.
- **It gets an answer that fits.** Compact by default and cut at about 20 KB; `read_more` reads the rest at no charge.
- **It shows the bill.** Two tool calls, one charged.

> Search TikTok for “james webb telescope”. Which of the first three videos has the most likes?

|  |  |  |
| --- | --- | --- |
| `find({ query: "search tiktok videos by keyword" })` | Found tiktok.videos.search · $0.0020 a call | Free |
| `call({ capability: "tiktok.videos.search", query: "james webb telescope", max_price: "0.002" })` | 30 posts · compact view | $0.0020 |

2 tool calls · 1 charged · $0.0020

Video #3 leads with 3,202 likes. (Recorded 2026-10-12)

| Video excerpt | Views | Likes |
| --- | --- | --- |
| 1. What if the stars you're watchin… | 7,561 | 353 |
| 2. Into the Eye of a Dying Star 🌌 J… | 36,055 | 1,511 |
| 3. Zooming Into a Young Star’s Cosm… | 70,498 | 3,202 |

## You set the limits

An AI that can spend needs a ceiling. There are three, and the server enforces them.

- **A spend limit on every key.** Give your AI its own key with a daily, monthly or total budget. When it is used up, calls stop. Nothing else on your account is touched.
- **A ceiling on every call.** With `max_price`, a call that could cost more is refused before anything is charged. A call that is sent twice with the same `idempotency_key` is charged once.
- **Read-only, public data.** DataXAPI reads what anyone can see on the platform. It cannot post, message, sign in to an account or change anything.
- 4 of 5 tools marked readOnly.

## Prefer to do it by hand?

Setup steps for each client. They all end at the same address: `https://api.dataxapi.com/mcp`

- [Setup steps for Claude Code](https://dataxapi.com/integrations/claude-code/) (1 command)
- [Setup steps for Cursor](https://dataxapi.com/integrations/cursor/) (1 command)
- [Setup steps for Codex](https://dataxapi.com/integrations/codex/) (1 command)
- [Setup steps for n8n](https://dataxapi.com/integrations/n8n/) (4 fields)
- [Setup steps for Cherry Studio](https://dataxapi.com/integrations/cherry-studio/) (4 fields)
- [Setup steps for Trae](https://dataxapi.com/integrations/trae/) (1 fields)
- [Setup steps for 扣子 Coze](https://dataxapi.com/integrations/coze/) (5 fields)
- [Setup steps for Dify](https://dataxapi.com/integrations/dify/) (4 fields)
- [Setup steps for ChatGPT](https://dataxapi.com/integrations/chatgpt/) (sign in, no key)
- [Setup steps for Claude](https://dataxapi.com/integrations/claude/) (sign in, no key)
- [Setup steps for Feishu (Lark)](https://dataxapi.com/integrations/feishu/) (3 fields)

Manual bearer token setup: One address and one header. A client that can read the environment takes the key from there; nothing has to be written into a file. Endpoint: `https://api.dataxapi.com/mcp`; Header: `Authorization: Bearer <key>`.

For the setup command, use Node.js 20 or later and run npm install -g dataxapi. Alternatively, replace dataxapi with npx dataxapi. The client process must have DATAXAPI_API_KEY set.

For Claude Code, Cursor, Codex, this optional command writes the configuration and installs the base skill: `dataxapi setup`

[What an agent reads to set itself up](https://dataxapi.com/agents/) · [Skills](https://dataxapi.com/skills/)

## Questions

### What does it cost?

Connecting is free. Searching the catalog, reading an endpoint, re-reading a result and checking your account are free. A call costs the endpoint's listed price, from $0.0003, and nothing if it fails.

### Do I need to install anything?

ChatGPT and Claude web connectors need no CLI. For the optional dataxapi setup route (Claude Code, Cursor, Codex), install the CLI and make the key available to the client process.

### Can my AI spend money without asking me?

`call` is not marked read-only, so a client that asks before running such tools will ask. Either way, the key's budget is the hard stop.

### Will new platforms need a new server?

No. The 5 tools stay the same; a new endpoint shows up in `find` the day it ships.

### What if an answer is too long for the context?

An answer is cut at about 20 KB, on an item boundary, and says how to read on. `read_more` reads the rest for 24 hours at no charge.

### Does it work in ChatGPT, Claude?

Yes, on the web and in the desktop apps: add a custom connector with the address https://api.dataxapi.com/mcp. No key is typed in: you are asked to sign in to DataXAPI and approve, and there you choose the key its calls are charged through and that key's spending limit. ChatGPT: ChatGPT on the web: Plugins → + → Add custom MCP server; the name, the MCP address and OAuth as its authentication; tick the risk notice and choose Create as a plugin. Claude: On the web or in the desktop app: Customize → Connectors → + Add → Add custom connector, with the name and the MCP address, and Sign in now as its authentication (on Team and Enterprise, an owner adds it first under Organization settings → Connectors).

---

Generated from catalog revision 25282316053e765a, price book 196. [Page](https://dataxapi.com/mcp/)
