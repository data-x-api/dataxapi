# Douyin and Xiaohongshu search box suggestions (autocomplete) by API, in bulk

Douyin's is douyin.keywords.related and Xiaohongshu's xiaohongshu.keywords.related: send 1 keyword and get the about 10 suggestions that platform's search box lists for it, with their places, at $0.02 a call each; WeChat Search's is wechat.keywords.related. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the suggestions Douyin's search box lists as a keyword is typed into it (autocomplete), in the order it lists them, about 10 at a time | [`douyin.keywords.related`](../apis/douyin/keywords/related.md) | $0.02 a call |
| Get the suggestions Xiaohongshu's search box lists as a keyword is typed into it (autocomplete), in the order it lists them | [`xiaohongshu.keywords.related`](../apis/xiaohongshu/keywords/related.md) | $0.02 a call |
| Get the suggestions WeChat Search lists in its search box for a keyword, in the order it lists them, about 10 at a time | [`wechat.keywords.related`](../apis/wechat/keywords/related.md) | $0.10 a call |
| Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 a call |
| Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which endpoint for each platform

All three answer in one shape: `keyword` is the suggestion, `related_to` the word you asked about, `rank` its place in the box (from 1, the word asked about not counted). Words and places only, with no index.

| Platform | Endpoint | Price |
| --- | --- | --- |
| Douyin | `douyin.keywords.related` | $0.02 |
| Xiaohongshu | `xiaohongshu.keywords.related` | $0.02 |
| WeChat Search | `wechat.keywords.related` | $0.10 |

## How do suggestions differ from related keywords?

Suggestions are what the platform completes as people type, which tells what they search. The related keywords of the platforms' tools are another thing: `douyin.index.keywords.related` is Ocean Engine's related words, with relevance and index; `xiaohongshu.pgy.keywords.related` is the words PGY users search before and after a word, with a search index. Both serve finding topics: widen the words with suggestions, then weigh them by index.

## How do I get them in bulk?

In an AI: “Get the Douyin and Xiaohongshu search box suggestions of these 30 words and make one table: platform, word, suggestion, place.” It calls once a word a platform. A script is the same loop.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin search suggestions, $0.02 a call
npx dataxapi call douyin.keywords.related 'keyword=露营'

# Xiaohongshu search suggestions, $0.02 a call
npx dataxapi call xiaohongshu.keywords.related 'keyword=露营'

# WeChat Search suggestions, $0.10 a call
npx dataxapi call wechat.keywords.related 'keyword=咖啡'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [WeChat Search autocomplete suggestions API: getting them in bulk](wechat-search-suggestions-api.md)
- [How do I look up a Xiaohongshu keyword's search index? Can it be done in bulk?](xiaohongshu-keyword-search-index.md)
- [How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?](douyin-xiaohongshu-keyword-heat.md)
- [Who searches a word on Douyin? Keyword audience by age, gender, region and TGI](douyin-keyword-audience.md)
- [How do I check keyword trends in the WeChat Index, in bulk?](wechat-index-keyword-trends.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xiaohongshu-search-suggestions-api/
