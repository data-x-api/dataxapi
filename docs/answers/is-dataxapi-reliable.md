# Is DataXAPI legit and reliable? What you can check yourself

Five things you can check and control: a failed call is not charged, the status page is public, each key can have a spending limit, X-Max-Price caps what one call may spend, and Idempotency-Key keeps a call from being charged twice. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What you can check and control

Use the trial credit before you top up. The [status page](https://dataxapi.com/status/?ref=gh-answers) measures the time endpoints accept calls over 30 days. The [terms](https://dataxapi.com/terms/?ref=gh-answers) provide no uptime SLA or automatic compensation for outages.

| What | How it works |
| --- | --- |
| A failed call is not charged | An error on our side or the platform's, or a timeout, costs nothing. An error's `charged` says whether it cost anything, and a good answer's `meta.billing` says how much. |
| The status page | Public, and it needs no key. Over MCP, the `account` tool's `status` tells an agent the same |
| A limit on each key | By day, by month or in total, in US dollars, with an expiry date and a list of endpoints it may call. A call the limit does not cover is refused before it runs |
| `X-Max-Price` | The most one call may cost, as a request header; `max_price` over MCP. A call that could cost more is refused before it runs |
| `Idempotency-Key` | Send the same key with the same request within 24 hours and it is the same call, not charged twice |

## What you can check outside this site

These are public records you can read without an account.

| Where | What you will find |
| --- | --- |
| The official MCP registry | The server is listed as `com.dataxapi/mcp` |
| PyPI and npm | The packages `dataxapi` and `@dataxapi/sdk`, with their version history |
| GitHub | The organization `data-x-api`, with the public SDK and skills |
| The terms and privacy policy | The company behind the service, Aurevant LLC |

## How fresh, and how much

**How fresh**: data is fetched from the platform at the moment of the call, not from a store updated a day later; only charts and trending lists are a snapshot of up to 5–10 minutes. `meta.fetched_at` in every answer says when it was fetched.

**How much**: the rate is per account, 1 request a second on the free trial and 5 a second from the first top-up on. For large volumes and companies it can be raised, and endpoints made to order: write to support@dataxapi.com.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](doubao-social-media-data.md)
- [Will using a data API get my Xiaohongshu or Douyin account banned?](will-data-api-get-my-account-banned.md)
- [How does QwenWork get Xiaohongshu, Douyin and WeChat data? Add one connector](qwenwork-social-media-data.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/is-dataxapi-reliable/
