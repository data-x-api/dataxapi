# Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app

4 fields and it reads them: in the Doubao desktop app, 插件·技能·伙伴 on the left → + at the top right → new custom plugin, transport HTTP, server URL https://api.dataxapi.com/mcp, header Authorization set to Bearer and your key; then ask in words in a task, a page of Douyin video search at $0.02. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What goes in the plugin?

In some versions the left item is 技能·连接器·伙伴. Doubao's help page puts custom plugins under its work mode, in the desktop app.

| Field | Value |
| --- | --- |
| Server name | `dataxapi` |
| Transport | HTTP |
| Server URL | `https://api.dataxapi.com/mcp` |
| Custom headers | Header name `Authorization`; the secret is `Bearer`, a space, then your API key |

## Then what?

Save, start a task and ask it to list DataXAPI's tools: there should be 5, at no cost; a 401 means the key or its `Bearer` is wrong. Then ask, for instance “use DataXAPI to find the most-liked Douyin videos on camping this week” or “list this Official Account's latest articles”.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `douyin.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- Doubao: plugins

## Read next

- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Is DataXAPI legit and reliable? What you can check yourself](is-dataxapi-reliable.md)
- [Will using a data API get my Xiaohongshu or Douyin account banned?](will-data-api-get-my-account-banned.md)
- [How does QwenWork get Xiaohongshu, Douyin and WeChat data? Add one connector](qwenwork-social-media-data.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/doubao-social-media-data/
