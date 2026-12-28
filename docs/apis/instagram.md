# Instagram API

21 endpoints read Instagram: posts, hashtags, users, comments. From $0.0011 a call. No Instagram login and no cookie; a failed call is free.

> 21 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision 1de0c4eb5998179e, price book 192.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Instagram user search | Keyword · `GET /v1/instagram/users/search` | Account list | $0.0040/call |
| Instagram reels search | Keyword · `GET /v1/instagram/reels/search` | Post list | $0.0020/call |
| Instagram video transcript | Post ID or URL · `GET /v1/instagram/posts/transcript/get` | Transcript | $0.0020/call |
| Instagram location | ID or URL · `GET /v1/instagram/locations/get` | Topic | $0.0020/call |

## instagram.comments.replies.list

Get a page of the replies to an Instagram comment, by the comment's ID and its post's shortcode: text, replier, time posted. Up to 15 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram comment replies API
- Request: `GET /v1/instagram/comments/replies/list`
- Parameters: `id` (required), `post_id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/comments/replies/list.md

## instagram.hashtags.posts.list

Get a page of the Instagram posts under a hashtag, by its name, about 15 a page, new posts and earlier popular ones together: caption, author's ID, like and comment counts, time posted, image. About 15 items a call, 35 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Instagram hashtag posts API
- Request: `GET /v1/instagram/hashtags/posts/list`
- Parameters: `id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/hashtags/posts/list.md

## instagram.posts.comments.list

Get a page of comments on an Instagram post or reel by shortcode or link, about 15 a page, newest first: text, commenter, likes, time posted. Up to 15 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram post comments API
- Request: `GET /v1/instagram/posts/comments/list`
- Parameters: `id`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/instagram/posts/comments/list.md

## instagram.posts.get

Get one Instagram post or reel by shortcode or link: caption, author, like, comment and play counts, and image and video addresses. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram post detail API
- Request: `GET /v1/instagram/posts/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/instagram/posts/get.md

## instagram.posts.transcript.get

Get what is said in an Instagram reel or video post by shortcode or link, as one text; videos up to two minutes long. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram video transcript API
- Request: `GET /v1/instagram/posts/transcript/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/instagram/posts/transcript/get.md

## instagram.users.get

Get an Instagram user's profile by handle: name, bio, follower and following counts, verification, whether it is private, and the website and links the profile gives. One object a call; $0.0011 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram user profile API
- Request: `GET /v1/instagram/users/get`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/get.md

## instagram.users.posts.list

Get a page of what an Instagram user posted, by handle, 12 a page, or its reels only: caption, like, comment and play counts, time posted, image and video addresses, and the other authors of a collab post. Up to 12 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Instagram user posts API
- Request: `GET /v1/instagram/users/posts/list`
- Parameters: `username` (required), `type`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/posts/list.md

## instagram.users.search

Search Instagram accounts by keyword, about 50 in one answer and no further pages: handle, name, avatar, verification, whether it is private. Up to 50 items a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Instagram user search API
- Request: `GET /v1/instagram/users/search`
- Parameters: `query` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/search.md

## instagram.reels.search

Search Instagram reels by keyword, about ten in one answer and no further pages: caption, likes, comments, time posted, length, still, hashtags and the author's handle. Up to 10 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Instagram reels search API
- Request: `GET /v1/instagram/reels/search`
- Parameters: `query` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/reels/search.md

## instagram.users.tagged_posts.list

Get a page of the posts others published that tag an Instagram account, its profile's Tagged tab, by handle: caption, poster, likes and comments, a reel's plays and length, time posted, hashtags. About 20 a page, with more pages behind a cursor. About 20 items a call, 21 at most; $0.0030 per call. Errors and timeouts are not charged.

- Name: Instagram tagged posts API
- Request: `GET /v1/instagram/users/tagged_posts/list`
- Parameters: `username` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/tagged_posts/list.md

## instagram.users.stories.list

Get every story an Instagram account has up now, by handle, in one answer: time posted, picture, video address and length. Stories go after 24 hours and carry no caption or counts. About 1 item a call, 100 at most; $0.0040 per call. Errors and timeouts are not charged.

- Name: Instagram user stories API
- Request: `GET /v1/instagram/users/stories/list`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/stories/list.md

## instagram.posts.likers.list

Get the accounts that liked an Instagram post, by shortcode or link, up to about 2,000 in one answer and no further pages: handle, name, avatar, verification, whether it is private. About 1000 items a call, 2000 at most; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram post likers API
- Request: `GET /v1/instagram/posts/likers/list`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/instagram/posts/likers/list.md

## instagram.users.related

Get the accounts Instagram suggests as similar to one account, by handle, about 50 in one answer and no further pages: handle, name, avatar, verification, whether it is private. About 49 items a call, 50 at most; $0.0030 per call. Errors and timeouts are not charged.

- Name: Instagram similar accounts API
- Request: `GET /v1/instagram/users/related`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/related.md

## instagram.users.followers.list

Get some of the accounts that follow an Instagram account, by handle, about 50 in one answer and no further pages, never the whole list: handle, name, avatar, verification, whether it is private. Which followers come is Instagram's choice. About 50 items a call, 60 at most; $0.0030 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram followers API
- Request: `GET /v1/instagram/users/followers/list`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/followers/list.md

## instagram.users.following.list

Get the accounts an Instagram account follows, by handle, as many as one answer holds and no further pages (recorded: all 91 of an account following 91, and 196 for another): handle, name, avatar, verification, whether it is private. About 100 items a call, 200 at most; $0.0030 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram following API
- Request: `GET /v1/instagram/users/following/list`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/following/list.md

## instagram.locations.get

Get an Instagram location, the page that gathers the posts tagged at a place, by its ID or the page's link: name, kind of place, latitude and longitude, number of posts tagged there. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram location API
- Request: `GET /v1/instagram/locations/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/instagram/locations/get.md

## instagram.locations.posts.list

Get a page of the posts tagged at an Instagram location, by its ID or the page's link, top or newest first: caption, poster, likes and comments, time posted, picture, a reel's video address, hashtags, and the place each post is tagged at. About 60 a page newest first and about 25 top, with more pages behind a cursor. About 60 items a call, 63 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Instagram location posts API
- Request: `GET /v1/instagram/locations/posts/list`
- Parameters: `id`, `url`, `sort`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/instagram/locations/posts/list.md

## instagram.posts.media.get

Give an Instagram post or reel by shortcode or link and get the address of every file it has: the video and its still, or each picture and video of a carousel, numbered in order, with width, height and when each address expires; once they have, another call gives new ones. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram video and photo downloader API
- Request: `GET /v1/instagram/posts/media/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/instagram/posts/media/get.md

## instagram.hashtags.search

Search Instagram posts and Reels under a hashtag from the last day, week, month or year: caption, author, likes and comments. Up to 10 items a call; $0.0025 per call. Errors and timeouts are not charged.

- Name: Instagram hashtag posts by date API
- Request: `GET /v1/instagram/hashtags/search`
- Parameters: `query` (required), `type`, `published_within`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/hashtags/search.md

## instagram.users.history.get

Check when an Instagram account was created, its country and how many times it changed its username. One object a call; $0.0015 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Instagram account history API
- Request: `GET /v1/instagram/users/history/get`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/history/get.md

## instagram.users.batch.get

Look up up to 20 profiles with an outcome per input. Pay per distinct profile delivered, subject to a minimum. Some profiles may be up to two hours old. One object a call; up to 20 in one request with ids; $0.00115 per item returned, at least $0.0015 and at most $0.0230 a call. Errors and timeouts are not charged.

- Name: Instagram profiles in bulk API
- Request: `POST /v1/instagram/users/batch/get`
- Parameters: `ids` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/instagram/users/batch/get.md

## Open-source tools on GitHub

- [Example code](https://github.com/data-x-api/instagram-api)
- [Export posts and comments by keyword](https://github.com/data-x-api/social-media-export)
- [Daily report on competitors' posts](https://github.com/data-x-api/social-media-monitor)
- [Find viral videos from small creators](https://github.com/data-x-api/viral-video-finder)
