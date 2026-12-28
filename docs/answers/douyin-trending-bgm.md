# How to get Douyin's trending background music every day: the Douyin music chart API

1 call for the whole chart: douyin.trends.list with board=music, at $0.002, gives the songs on Douyin's music chart, each with its title and heat, and in the full view its performer (ext.artist). The chart gives no rank: the order is the chart's. Called once a day, it makes a daily record of trending background music. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What comes back?

One entry a song: `id`, `name` (the title), `heat` and `ext.artist` (the performer, with `view=full`). One call is the whole chart, with no next page. For a song's audio file address and whether Douyin marks it as commercial music, give its `id` to `douyin.music.get`, $0.002 a call.

## How do I find a piece of music by its name?

For a song that is not on the chart and whose ID you do not have, use another endpoint, `douyin.music.search`: `query` is a song, a performer or a style, and a page of about 10 is $0.02. Each has its music ID, author, length, the address of its audio file, how many people have posted with it, and whether Douyin marks it as commercial music (`is_commercial`). That mark is not a licence: check before using it commercially.

Its parameters, a recorded response and its price: [Douyin music search](../apis/douyin/music/search.md).

## Which other boards are there?

The same endpoint with another `board`: `hot_search`, `rising`, `topics` or `searches`, at $0.002 each. Without code, the site's free Douyin music chart page shows it too.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin hot search board, $0.002 a call
npx dataxapi call douyin.trends.list

# Douyin hot search board: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.trends.list --pages 5 --max-spend 0.01 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> take Douyin's music chart at 9 every morning into a table, and every Monday tell me the 10 new songs whose heat rose fastest that week

## Read next

- [Is the Douyin search index a number of searches?](douyin-search-index-vs-search-count.md)
- [How do I pull Douyin's hot-topic data by program?](douyin-hot-topics-by-program.md)
- [Chinese social media marketing data tools: official tools and APIs](chinese-social-media-marketing-data-tools.md)
- [China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists](china-trending-api.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-trending-bgm/
