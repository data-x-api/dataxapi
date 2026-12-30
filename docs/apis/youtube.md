# YouTube API

13 endpoints read YouTube: videos, posts, channels, comments. From $0.0010 a call. No YouTube login and no cookie; a failed call is free.

> 13 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision 25282316053e765a, price book 196.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| YouTube channel search | Keyword · `GET /v1/youtube/channels/search` | Account list | $0.0020/call |
| YouTube video search | Keyword · `GET /v1/youtube/videos/search` | Post list | $0.0010/call |
| YouTube video transcript | Video ID or URL · `GET /v1/youtube/videos/transcript/get` | Transcript | $0.0020/call |
| YouTube video and audio files | Video ID · `GET /v1/youtube/videos/media/get` | Media files | $0.0015/call |

## youtube.channels.get

Get a YouTube channel by ID or handle: name, description, subscriber count, video count, total views, and the links its About section lists (its website, its other social accounts). One object a call; $0.0010 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: YouTube channel profile API
- Request: `GET /v1/youtube/channels/get`
- Parameters: `id`, `username`, `view`, `fields`; give exactly one of id, username
- Whole contract: https://dataxapi.com/apis/youtube/channels/get.md

## youtube.channels.search

Find YouTube channels by search terms: name, handle, description, subscriber count, verification. About 20 items a call, 40 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: YouTube channel search API
- Request: `GET /v1/youtube/channels/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/youtube/channels/search.md

## youtube.channels.videos.list

Get a page of a YouTube channel's videos or Shorts by channel ID or handle, newest or most viewed first: title, description, time published, views, likes, length. About 30 items a call, 60 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: YouTube channel videos API
- Request: `GET /v1/youtube/channels/videos/list`
- Parameters: `id`, `username`, `type`, `sort`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, username
- Whole contract: https://dataxapi.com/apis/youtube/channels/videos/list.md

## youtube.comments.replies.list

Get a page of the replies to a YouTube comment, by the replies token the comment list gives: text, replier, likes. About 10 items a call, 50 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: YouTube comment replies API
- Request: `GET /v1/youtube/comments/replies/list`
- Parameters: `id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/youtube/comments/replies/list.md

## youtube.videos.comments.list

Get a page of comments on a YouTube video by ID or link, top or newest first: text, commenter, likes, reply count, and the token that gets a comment's replies. Up to 20 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: YouTube video comments API
- Request: `GET /v1/youtube/videos/comments/list`
- Parameters: `id`, `url`, `sort`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/youtube/videos/comments/list.md

## youtube.videos.get

Get one YouTube video by ID or link: title, description, channel, time published, view, like and comment counts, length, and the tags its author set and its category. One object a call; $0.0010 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: YouTube video detail API
- Request: `GET /v1/youtube/videos/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/youtube/videos/get.md

## youtube.videos.search

Find YouTube videos by search terms, by relevance or by views, within a time window: title, channel, views, length. About 20 items a call, 100 at most; $0.0010 per call. Errors and timeouts are not charged.

- Name: YouTube video search API
- Request: `GET /v1/youtube/videos/search`
- Parameters: `query` (required), `sort`, `published_within`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/youtube/videos/search.md

## youtube.videos.transcript.get

Get the transcript of a YouTube video by ID or link: the whole text and timed segments. lang chooses the language of the captions. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: YouTube video transcript API
- Request: `GET /v1/youtube/videos/transcript/get`
- Parameters: `id`, `url`, `lang`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/youtube/videos/transcript/get.md

## youtube.channels.posts.list

Get a page of the posts on a YouTube channel's Posts tab (once Community) by channel ID or handle, newest first: text, pictures, likes, the video a post carries. About 10 items a call, 20 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: YouTube channel posts API
- Request: `GET /v1/youtube/channels/posts/list`
- Parameters: `id`, `username`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, username
- Whole contract: https://dataxapi.com/apis/youtube/channels/posts/list.md

## youtube.posts.get

Get one YouTube channel post (once a Community post) by ID or link: text, channel, pictures, likes, the video it carries. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: YouTube post detail API
- Request: `GET /v1/youtube/posts/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/youtube/posts/get.md

## youtube.shorts.search

Search only YouTube Shorts by keyword: title, views and link, up to 50 a call. About 25 items a call, 50 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: YouTube Shorts search API
- Request: `GET /v1/youtube/shorts/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/youtube/shorts/search.md

## youtube.videos.media.get

Get the file of every video and audio quality of a YouTube video by ID: address, resolution, bitrate, size and expiry. One object a call; $0.0015 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: YouTube video and audio files API
- Request: `GET /v1/youtube/videos/media/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/youtube/videos/media/get.md

## youtube.videos.replays.list

Get about 100 replay intervals with relative intensity, start and duration in milliseconds, from $0.0030 per call with no charge for failures.

- Name: YouTube most replayed segments API
- Request: `GET /v1/youtube/videos/replays/list`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/youtube/videos/replays/list.md

## Open-source tools on GitHub

- [Example code](https://github.com/data-x-api/youtube-api)
- [A fallback for youtube-transcript-api](https://github.com/data-x-api/youtube-transcript-fallback)
- [Export posts and comments by keyword](https://github.com/data-x-api/social-media-export)
- [Daily report on competitors' posts](https://github.com/data-x-api/social-media-monitor)
- [Bulk video transcripts](https://github.com/data-x-api/bulk-video-transcripts)
- [Find viral videos from small creators](https://github.com/data-x-api/viral-video-finder)
