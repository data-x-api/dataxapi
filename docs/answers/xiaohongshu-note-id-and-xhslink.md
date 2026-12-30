# What is a Xiaohongshu note ID, and what is an xhslink link?

A note ID is the 24 hexadecimal characters at the end of a note's link; a user ID has the same form. An xhslink.com link is the short link the app copies, which leads to a note's or a profile's full link once opened. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a Xiaohongshu account by user ID or profile link: name, handle, bio, follower, following and note counts, verification | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where you see them

A note's ID is the last part of `/explore/<id>` in the browser's address bar, or of `/discovery/item/<id>` in a link the website shares. A user's ID is the last part of `/user/profile/<id>`. Both look like `0123456789abcdef01234567` (made up): digits and the letters a to f.

The user ID is not the handle a profile shows (小红书号, the Xiaohongshu ID the user picks); DataXAPI returns the handle as `username`. Xiaohongshu has not documented either format; as public open-source tools describe it, a bare ID is 24 hexadecimal characters, and an xhslink.com link is read as a note link like the other two forms.

## Short links

What the app copies is a share text with `http://xhslink.com/<code>` in it. The code does not contain the note ID: only opening the link shows where it leads.

DataXAPI's `url` parameter takes it as it is, alone or in its share text: it opens the short link once, sees which note or profile it leads to, and reads the ID from there. Where it cannot be opened, paste the full link or the ID.

## Which endpoints take them

`xiaohongshu.notes.get` and `xiaohongshu.notes.comments.list` take a note ID as `id`, or a link as `url`. `xiaohongshu.users.get` and `xiaohongshu.users.notes.list` take a user ID as `id`, or a profile link as `url`. An ID from a search result goes into these unchanged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu user profile, $0.02 a call
npx dataxapi call xiaohongshu.users.get 'id=63bed214000000002702b862'

# Xiaohongshu note comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.get` returned, recorded on 2026-10-10. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 这画风，很 J-Hope… |
| Author | N… |
| Likes | 927 |
| Comments | 122 |
| Shares | 256 |
| Favorites | 59 |
| Posted (UTC) | 2026-10-09 01:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- MediaCrawler (open-source project): reading a note ID
- MediaCrawler (open-source project): link forms

## Read next

- [MediaCrawler gets blocked on Xiaohongshu with status 461: what do I switch to?](mediacrawler-alternative.md)
- [Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper](best-xiaohongshu-data-api.md)
- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- [My Xiaohongshu scraper keeps getting blocked: what does keeping it up cost against paying per call?](xiaohongshu-scraper-blocked-cost.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-note-id-and-xhslink/
