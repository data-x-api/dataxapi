# Data API catalog

Browse 546 endpoints on 94 platforms for social media, e-commerce, web search, SEO, AI search and GEO, ads, creators, AI images and video and more. Use one key and pay as you go, from $0.0003 a call. Each endpoint lists its inputs, results and price.

## [Douyin API](https://dataxapi.com/apis/douyin.md)

56 endpoints · from $0.0015

### Videos (11)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin video search](https://dataxapi.com/apis/douyin/videos/search.md) | Keyword · `GET /v1/douyin/videos/search` | Post list | $0.0200/call |
| [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get.md) | Several IDs in one request · `POST /v1/douyin/videos/batch/get` | Post | $0.00115/item, min. $0.0015 per call |
| [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get.md) | Video ID or URL · `GET /v1/douyin/videos/get` | Post | $0.0020/call |
| [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get.md) | Video ID or URL · `GET /v1/douyin/videos/media/get` | Media files | $0.0020/call |
| [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get.md) | Video ID or URL · `GET /v1/douyin/videos/transcript/get` | Transcript | $0.0020 / call + $0.0038 / minute recognised |
| [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list.md) | Video ID · `GET /v1/douyin/videos/comment_keywords/list` | Comment keyword list | $0.0025/call |
| [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list.md) | Video ID or URL · `GET /v1/douyin/videos/comments/list` | Comment list | $0.0020/call |
| [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list.md) | Video ID · `GET /v1/douyin/videos/like_provinces/list` | Province of likers list | $0.0030/call |
| [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics.md) | Video ID or URL · `GET /v1/douyin/videos/metrics` | Post | $0.0020/call |
| [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related.md) | Video ID · `GET /v1/douyin/videos/related` | Post list | $0.0020/call |
| [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending.md) | No input · `GET /v1/douyin/videos/trending` | Post list | $0.0020/call |

### Hashtags (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search.md) | Keyword · `GET /v1/douyin/hashtags/search` | Topic list | $0.0200/call |
| [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list.md) | ID · `GET /v1/douyin/hashtags/videos/list` | Post list | $0.0020/call |

### Users (5)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin user search](https://dataxapi.com/apis/douyin/users/search.md) | Keyword · `GET /v1/douyin/users/search` | Account list | $0.0020/call |
| [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get.md) | Several IDs in one request · `POST /v1/douyin/users/batch/get` | Account | $0.00115/item, min. $0.0015 per call |
| [Douyin user profile](https://dataxapi.com/apis/douyin/users/get.md) | User ID or URL · `GET /v1/douyin/users/get` | Account | $0.0020/call |
| [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history.md) | User ID · `GET/POST /v1/douyin/users/history` | Account recent change | $0.0020/call |
| [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list.md) | User ID or URL · `GET /v1/douyin/users/videos/list` | Post list | $0.0020/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/douyin/comments/replies/list` | Comment list | $0.0020/call |

### Trends (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list.md) | No input · `GET /v1/douyin/trends/history/list` | Trend history list | $0.0020/call |
| [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list.md) | No input · `GET /v1/douyin/trends/list` | Trend list | $0.0020/call |

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related.md) | The keyword asked about · `GET /v1/douyin/keywords/related` | Related keyword list | $0.0200/call |

### Music (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin music search](https://dataxapi.com/apis/douyin/music/search.md) | Keyword · `GET /v1/douyin/music/search` | Music list | $0.0200/call |
| [Douyin music detail](https://dataxapi.com/apis/douyin/music/get.md) | ID · `GET /v1/douyin/music/get` | Music | $0.0020/call |
| [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list.md) | ID · `GET /v1/douyin/tracks/videos/list` | Post list | $0.0020/call |

### Live streams (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin live search](https://dataxapi.com/apis/douyin/lives/search.md) | Keyword · `GET /v1/douyin/lives/search` | Account list | $0.0200/call |
| [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get.md) | ID · `GET /v1/douyin/live/rooms/get` | Live room | $0.0020/call |

### Shop (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search.md) | Keyword · `GET /v1/douyin/shop/products/search` | Product list | $0.0250/call |
| [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get.md) | Product ID or URL · `GET /v1/douyin/shop/products/get` | Product | $0.0250/call |
| [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list.md) | Product ID or URL · `GET /v1/douyin/shop/products/reviews/list` | Review list | $0.0250/call |

### AI search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get.md) | Question · `POST /v1/douyin/ai_search/get` | AI answer and sources | $0.03036/call |

### [Douyin Index](https://dataxapi.com/apis/douyin/index.md) (10)

Douyin's official index tool (巨量算数, Juliang Suanshu): day-by-day keyword and brand indexes, who searches a keyword, related keywords, live hot topics and creator figures.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search.md) | Keyword · `GET /v1/douyin/index/videos/search` | Post list | $0.0020/call |
| [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get.md) | ID · `GET /v1/douyin/index/creators/audience/get` | Audience | $0.0020/call |
| [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get.md) | The keyword asked about · `GET /v1/douyin/index/keywords/audience/get` | Keyword audience | $0.0020/call |
| [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history.md) | Name of the brand asked about · `GET /v1/douyin/index/brands/history` | Brand index history | $0.0020/call |
| [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics.md) | Name of the brand asked about · `GET /v1/douyin/index/brands/metrics` | Brand index averages | $0.0020/call |
| [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics.md) | ID · `GET /v1/douyin/index/creators/metrics` | Douyin trend-index creator metrics | $0.0020/call |
| [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list.md) | ID · `GET /v1/douyin/index/creators/videos/list` | Post list | $0.0020/call |
| [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history.md) | Published at or after · `GET/POST /v1/douyin/index/keywords/history` | Keyword index history list | $0.0060/call |
| [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related.md) | The keyword asked about · `GET /v1/douyin/index/keywords/related` | Related keyword list | $0.0020/call |
| [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list.md) | No input · `GET /v1/douyin/index/trends/list` | Trend list | $0.0020/call |

### [Xingtu](https://dataxapi.com/apis/douyin/xingtu.md) (13)

Douyin's official creator marketplace (星图): creator search, rate cards, audience profiles, reach and conversion figures.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search.md) | Keyword · `GET /v1/douyin/xingtu/creators/search` | Creator list | $0.0040/call |
| [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get.md) | ID · `GET /v1/douyin/xingtu/backup/creators/audience/get` | Audience | $0.0400/call |
| [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get.md) | ID · `GET /v1/douyin/xingtu/creators/audience/get` | Audience | $0.0040/call |
| [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get.md) | ID · `GET /v1/douyin/xingtu/creators/content_mix/get` | Xingtu creator content mix | $0.0040/call |
| [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get.md) | ID · `GET /v1/douyin/xingtu/creators/conversion/get` | Xingtu creator conversion | $0.0040/call |
| [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get.md) | ID · `GET/POST /v1/douyin/xingtu/creators/get` | Creator | $0.0040/call |
| [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get.md) | ID · `GET /v1/douyin/xingtu/creators/keywords/get` | Xingtu creator content keywords | $0.0020/call |
| [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get.md) | ID · `GET /v1/douyin/xingtu/creators/rates/get` | Creator rates | $0.0400/call |
| [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get.md) | ID · `GET /v1/douyin/xingtu/creators/scores/get` | Xingtu creator scores | $0.0080/call |
| [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get.md) | ID or URL · `GET /v1/douyin/xingtu/videos/get` | Post | $0.0040/call |
| [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list.md) | Published at or after + Published at or before · `GET /v1/douyin/xingtu/campaigns/list` | Xingtu campaign list | $0.0040/call |
| [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics.md) | ID · `GET /v1/douyin/xingtu/creators/metrics` | Xingtu creator metrics | $0.0040/call |
| [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list.md) | ID · `GET /v1/douyin/xingtu/creators/videos/list` | Xingtu creator video list | $0.0040/call |

### Backup versions (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search.md) | Keyword · `GET /v1/douyin/backup/videos/search` | Post list | $0.0300/call |
| [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list.md) | ID or URL · `GET /v1/douyin/backup/users/videos/list` | Post list | $0.0300/call |

## [Bilibili API](https://dataxapi.com/apis/bilibili.md)

14 endpoints · from $0.0020

### Videos (7)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bilibili video search](https://dataxapi.com/apis/bilibili/videos/search.md) | Keyword · `GET /v1/bilibili/videos/search` | Post list | $0.0020/call |
| [Bilibili video detail](https://dataxapi.com/apis/bilibili/videos/get.md) | Video ID or URL · `GET /v1/bilibili/videos/get` | Post | $0.0020/call |
| [Bilibili video downloader](https://dataxapi.com/apis/bilibili/videos/media/get.md) | Video ID or URL · `GET /v1/bilibili/videos/media/get` | Media files | $0.0020/call |
| [Bilibili video transcript (video to text)](https://dataxapi.com/apis/bilibili/videos/transcript/get.md) | Video ID or URL · `GET /v1/bilibili/videos/transcript/get` | Transcript | $0.0040 / call + $0.0038 / minute recognised |
| [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list.md) | Video ID · `GET /v1/bilibili/videos/comments/list` | Comment list | $0.0020/call |
| [Bilibili video danmaku](https://dataxapi.com/apis/bilibili/videos/danmaku/list.md) | Number of a part of a video (cid) · `GET /v1/bilibili/videos/danmaku/list` | Danmaku list | $0.0020/call |
| [Bilibili popular videos](https://dataxapi.com/apis/bilibili/videos/trending.md) | No input · `GET /v1/bilibili/videos/trending` | Post list | $0.0020/call |

### Users (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bilibili user search](https://dataxapi.com/apis/bilibili/users/search.md) | Keyword · `GET /v1/bilibili/users/search` | Account list | $0.0020/call |
| [Bilibili user profile](https://dataxapi.com/apis/bilibili/users/get.md) | User ID · `GET /v1/bilibili/users/get` | Account | $0.0020/call |
| [Bilibili user posts](https://dataxapi.com/apis/bilibili/users/posts/list.md) | User ID · `GET /v1/bilibili/users/posts/list` | Post list | $0.0020/call |
| [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list.md) | User ID · `GET /v1/bilibili/users/videos/list` | Post list | $0.0020/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/bilibili/comments/replies/list` | Comment list | $0.0020/call |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bilibili hot searches](https://dataxapi.com/apis/bilibili/trends/list.md) | No input · `GET /v1/bilibili/trends/list` | Trend list | $0.0020/call |

### Backup versions (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bilibili user videos (backup)](https://dataxapi.com/apis/bilibili/backup/users/videos/list.md) | ID · `GET /v1/bilibili/backup/users/videos/list` | Post list | $0.0300/call |

## [Kuaishou API](https://dataxapi.com/apis/kuaishou.md)

11 endpoints · from $0.0020

### Videos (5)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Kuaishou video search](https://dataxapi.com/apis/kuaishou/videos/search.md) | Keyword · `GET /v1/kuaishou/videos/search` | Post list | $0.0200/call |
| [Kuaishou video detail](https://dataxapi.com/apis/kuaishou/videos/get.md) | Video ID or URL · `GET /v1/kuaishou/videos/get` | Post | $0.0020/call |
| [Kuaishou video downloader](https://dataxapi.com/apis/kuaishou/videos/media/get.md) | Video ID or URL · `GET /v1/kuaishou/videos/media/get` | Media files | $0.0020/call |
| [Kuaishou video transcript (video to text)](https://dataxapi.com/apis/kuaishou/videos/transcript/get.md) | Video ID or URL · `GET /v1/kuaishou/videos/transcript/get` | Transcript | $0.0020 / call + $0.0038 / minute recognised |
| [Kuaishou video comments](https://dataxapi.com/apis/kuaishou/videos/comments/list.md) | Video ID or URL · `GET /v1/kuaishou/videos/comments/list` | Comment list | $0.0020/call |

### Users (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Kuaishou user search](https://dataxapi.com/apis/kuaishou/users/search.md) | Keyword · `GET /v1/kuaishou/users/search` | Account list | $0.0200/call |
| [Kuaishou user profile](https://dataxapi.com/apis/kuaishou/users/get.md) | User ID · `GET /v1/kuaishou/users/get` | Account | $0.0200/call |
| [Kuaishou user videos](https://dataxapi.com/apis/kuaishou/users/videos/list.md) | User ID · `GET /v1/kuaishou/users/videos/list` | Post list | $0.0200/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Kuaishou comment replies](https://dataxapi.com/apis/kuaishou/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/kuaishou/comments/replies/list` | Comment list | $0.0020/call |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Kuaishou hot list](https://dataxapi.com/apis/kuaishou/trends/list.md) | No input · `GET /v1/kuaishou/trends/list` | Trend list | $0.0020/call |

### Shop (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Kuaishou shop best sellers](https://dataxapi.com/apis/kuaishou/shop/products/trending.md) | No input · `GET /v1/kuaishou/shop/products/trending` | Product list | $0.0020/call |

## [Telegram API](https://dataxapi.com/apis/telegram.md)

3 endpoints · from $0.0020

### Channels (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Telegram channel profile](https://dataxapi.com/apis/telegram/channels/get.md) | Username · `GET /v1/telegram/channels/get` | Account | $0.0020/call |
| [Telegram channel messages](https://dataxapi.com/apis/telegram/channels/messages/list.md) | Username · `GET /v1/telegram/channels/messages/list` | Post list | $0.0020/call |

### Messages (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Telegram message detail](https://dataxapi.com/apis/telegram/messages/get.md) | ID or URL · `GET /v1/telegram/messages/get` | Post | $0.0020/call |

## [X (Twitter) API](https://dataxapi.com/apis/x.md)

21 endpoints · from $0.0003

### Posts (7)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [X post search](https://dataxapi.com/apis/x/posts/search.md) | Keyword · `GET /v1/x/posts/search` | Post list | $0.0020/call |
| [X article detail](https://dataxapi.com/apis/x/posts/article/get.md) | Post ID · `GET /v1/x/posts/article/get` | Post | $0.0020/call |
| [X post detail](https://dataxapi.com/apis/x/posts/get.md) | Post ID or URL · `GET /v1/x/posts/get` | Post | $0.0003/call |
| [X video transcript](https://dataxapi.com/apis/x/posts/transcript/get.md) | Post ID or URL · `GET /v1/x/posts/transcript/get` | Transcript | $0.0020/call |
| [X post quotes](https://dataxapi.com/apis/x/posts/quotes/list.md) | Post ID · `GET /v1/x/posts/quotes/list` | Post list | $0.0003/item |
| [X post replies](https://dataxapi.com/apis/x/posts/replies/list.md) | Post ID · `GET /v1/x/posts/replies/list` | Post list | $0.0020/call |
| [X post retweeters](https://dataxapi.com/apis/x/posts/retweeters/list.md) | Post ID · `GET /v1/x/posts/retweeters/list` | Account list | $0.0020/call |

### Users (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [X user search](https://dataxapi.com/apis/x/users/search.md) | Keyword · `GET /v1/x/users/search` | Account list | $0.0004/item |
| [X user profile](https://dataxapi.com/apis/x/users/get.md) | User ID or Username · `GET/POST /v1/x/users/get` | Account | $0.0004/item |
| [X user followers](https://dataxapi.com/apis/x/users/followers/list.md) | Username · `GET /v1/x/users/followers/list` | Account list | $0.0001/item, min. $0.0004 per call |
| [X user following](https://dataxapi.com/apis/x/users/following/list.md) | Username · `GET /v1/x/users/following/list` | Account list | $0.0001/item, min. $0.0004 per call |
| [X user mentions](https://dataxapi.com/apis/x/users/mentions/list.md) | Username · `GET /v1/x/users/mentions/list` | Post list | $0.0003/item |
| [X user posts](https://dataxapi.com/apis/x/users/posts/list.md) | Username · `GET /v1/x/users/posts/list` | Post list | $0.0020/call |

### Threads (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [X thread context](https://dataxapi.com/apis/x/threads/posts/list.md) | ID · `GET /v1/x/threads/posts/list` | Post list | $0.0003/item |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [X trends](https://dataxapi.com/apis/x/trends/list.md) | No input · `GET /v1/x/trends/list` | Trend list | $0.0090/call |

### [X Communities](https://dataxapi.com/apis/x/communities.md) (3)

Communities on X: a community's profile, its posts and its members.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [X community profile](https://dataxapi.com/apis/x/communities/get.md) | ID · `GET /v1/x/communities/get` | Community | $0.0004/call |
| [X community members](https://dataxapi.com/apis/x/communities/members/list.md) | ID · `GET /v1/x/communities/members/list` | Account list | $0.0004/item |
| [X community posts](https://dataxapi.com/apis/x/communities/posts/list.md) | ID · `GET /v1/x/communities/posts/list` | Post list | $0.0003/item |

### [X Lists](https://dataxapi.com/apis/x/lists.md) (3)

Lists on X: the posts of a list, its members and its followers.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [X list followers](https://dataxapi.com/apis/x/lists/followers/list.md) | ID · `GET /v1/x/lists/followers/list` | Account list | $0.0004/item |
| [X list members](https://dataxapi.com/apis/x/lists/members/list.md) | ID · `GET /v1/x/lists/members/list` | Account list | $0.0004/item |
| [X list posts](https://dataxapi.com/apis/x/lists/posts/list.md) | ID · `GET /v1/x/lists/posts/list` | Post list | $0.0020/call |

## [Facebook API](https://dataxapi.com/apis/facebook.md)

12 endpoints · from $0.0007

### Posts (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Facebook post search](https://dataxapi.com/apis/facebook/posts/search.md) | Keyword · `GET /v1/facebook/posts/search` | Post list | $0.0250/call |
| [Facebook post detail](https://dataxapi.com/apis/facebook/posts/get.md) | URL · `GET /v1/facebook/posts/get` | Post | $0.0020/call |
| [Facebook video transcript](https://dataxapi.com/apis/facebook/posts/transcript/get.md) | Post ID · `GET /v1/facebook/posts/transcript/get` | Transcript | $0.0020/call |
| [Facebook post comments](https://dataxapi.com/apis/facebook/posts/comments/list.md) | Post ID · `GET /v1/facebook/posts/comments/list` | Comment list | $0.0020/call |

### Pages (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Facebook page search](https://dataxapi.com/apis/facebook/pages/search.md) | Keyword · `GET /v1/facebook/pages/search` | Account list | $0.0035/call |
| [Facebook page profile](https://dataxapi.com/apis/facebook/pages/get.md) | ID or Username or URL · `GET /v1/facebook/pages/get` | Account | $0.0020/call |
| [Facebook page posts](https://dataxapi.com/apis/facebook/pages/posts/list.md) | ID or Username or URL · `GET /v1/facebook/pages/posts/list` | Post list | $0.0020/call |
| [Facebook page reels](https://dataxapi.com/apis/facebook/pages/reels/list.md) | Username or URL · `GET /v1/facebook/pages/reels/list` | Post list | $0.0020/call |

### Groups (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Facebook group posts](https://dataxapi.com/apis/facebook/groups/posts/list.md) | ID or URL · `GET /v1/facebook/groups/posts/list` | Post list | $0.0020/call |

### Events (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Facebook event search](https://dataxapi.com/apis/facebook/events/search.md) | Keyword · `GET /v1/facebook/events/search` | Event list | $0.0020/call |
| [Facebook event detail](https://dataxapi.com/apis/facebook/events/get.md) | ID or URL · `GET /v1/facebook/events/get` | Event | $0.0007/call |

### Marketplace (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Facebook Marketplace listing details](https://dataxapi.com/apis/facebook/marketplace/products/get.md) | Product ID · `GET /v1/facebook/marketplace/products/get` | Marketplace listing | $0.0020/call |

## [Google Ads API](https://dataxapi.com/apis/google.md)

5 endpoints · from $0.0020

### Ad library (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google ad detail](https://dataxapi.com/apis/google/ads/get.md) | Ad ID or URL · `GET /v1/google/ads/get` | Ad | $0.0020/call |
| [Google Ads Transparency Center video links](https://dataxapi.com/apis/google/ads/media/get.md) | Ad ID or URL · `GET /v1/google/ads/media/get` | Ad | $0.0030/call |

### Advertisers (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google advertiser search](https://dataxapi.com/apis/google/advertisers/search.md) | Keyword · `GET /v1/google/advertisers/search` | Advertiser list | $0.0020/call |
| [Google advertiser's ads](https://dataxapi.com/apis/google/advertisers/ads/list.md) | ID · `GET /v1/google/advertisers/ads/list` | Ad list | $0.0020/call |

### Domains (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google ads by website domain](https://dataxapi.com/apis/google/domains/ads/list.md) | A website's domain, such as example.com · `GET /v1/google/domains/ads/list` | Ad list | $0.0020/call |

## [LinkedIn API](https://dataxapi.com/apis/linkedin.md)

13 endpoints · from $0.0008

### Posts (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [LinkedIn post search](https://dataxapi.com/apis/linkedin/posts/search.md) | Keyword · `GET /v1/linkedin/posts/search` | Post list | $0.0020/call |
| [LinkedIn post detail](https://dataxapi.com/apis/linkedin/posts/get.md) | Post ID or URL · `GET /v1/linkedin/posts/get` | Post | $0.0020/call |
| [LinkedIn video transcript](https://dataxapi.com/apis/linkedin/posts/transcript/get.md) | Post ID or URL · `GET /v1/linkedin/posts/transcript/get` | Transcript | $0.0020/call |
| [LinkedIn post comments](https://dataxapi.com/apis/linkedin/posts/comments/list.md) | URL · `GET /v1/linkedin/posts/comments/list` | Comment list | $0.0050/call |

### Users (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [LinkedIn profile](https://dataxapi.com/apis/linkedin/users/get.md) | Username or URL · `GET /v1/linkedin/users/get` | Account | $0.0040/call |
| [LinkedIn profile posts](https://dataxapi.com/apis/linkedin/users/posts/list.md) | Username or URL · `GET /v1/linkedin/users/posts/list` | Post list | $0.0080/call |

### Companies (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [LinkedIn company search](https://dataxapi.com/apis/linkedin/companies/search.md) | Keyword · `GET /v1/linkedin/companies/search` | Account list | $0.0080/call |
| [LinkedIn company page](https://dataxapi.com/apis/linkedin/companies/get.md) | Username or URL · `GET /v1/linkedin/companies/get` | Account | $0.0020/call |
| [LinkedIn company posts](https://dataxapi.com/apis/linkedin/companies/posts/list.md) | Username or URL · `GET /v1/linkedin/companies/posts/list` | Post list | $0.0020/call |

### Ad library (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [LinkedIn Ad Library search](https://dataxapi.com/apis/linkedin/ads/search.md) | Keyword · `GET /v1/linkedin/ads/search` | Ad list | $0.0020/call |
| [LinkedIn ad detail](https://dataxapi.com/apis/linkedin/ads/get.md) | Ad ID or URL · `GET /v1/linkedin/ads/get` | Ad | $0.0020/call |

### Jobs (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [LinkedIn job search](https://dataxapi.com/apis/linkedin/jobs/search.md) | Keyword · `GET /v1/linkedin/jobs/search` | Job list | $0.0008/call |
| [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get.md) | ID · `GET /v1/linkedin/jobs/get` | Job vacancy | $0.0030/call |

## [Meta Ad Library API](https://dataxapi.com/apis/meta.md)

7 endpoints · from $0.0020

### Ad library (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Meta Ad Library history search](https://dataxapi.com/apis/meta/ads/history/search.md) | Keyword · `GET /v1/meta/ads/history/search` | Ad list | $0.0020/call |
| [Meta Ad Library search](https://dataxapi.com/apis/meta/ads/search.md) | Keyword · `GET /v1/meta/ads/search` | Ad list | $0.0020/call |
| [Meta ad detail](https://dataxapi.com/apis/meta/ads/get.md) | Ad ID or URL · `GET /v1/meta/ads/get` | Ad | $0.0020/call |
| [Meta ad video transcript](https://dataxapi.com/apis/meta/ads/transcript/get.md) | Ad ID or URL · `GET /v1/meta/ads/transcript/get` | Transcript | $0.0020/call |

### Advertisers (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Meta advertiser search](https://dataxapi.com/apis/meta/advertisers/search.md) | Keyword · `GET /v1/meta/advertisers/search` | Advertiser list | $0.0020/call |
| [Meta advertiser ad history](https://dataxapi.com/apis/meta/advertisers/ads/history/list.md) | ID · `GET /v1/meta/advertisers/ads/history/list` | Ad list | $0.0020/call |
| [Meta advertiser's ads](https://dataxapi.com/apis/meta/advertisers/ads/list.md) | ID · `GET /v1/meta/advertisers/ads/list` | Ad list | $0.0020/call |

## [Threads API](https://dataxapi.com/apis/threads.md)

5 endpoints · from $0.0020

### Posts (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Threads post search](https://dataxapi.com/apis/threads/posts/search.md) | Keyword · `GET /v1/threads/posts/search` | Post list | $0.0020/call |
| [Threads post detail](https://dataxapi.com/apis/threads/posts/get.md) | Post ID or URL · `GET /v1/threads/posts/get` | Post | $0.0020/call |

### Users (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Threads user search](https://dataxapi.com/apis/threads/users/search.md) | Keyword · `GET /v1/threads/users/search` | Account list | $0.0020/call |
| [Threads user profile](https://dataxapi.com/apis/threads/users/get.md) | Username · `GET /v1/threads/users/get` | Account | $0.0020/call |
| [Threads user posts](https://dataxapi.com/apis/threads/users/posts/list.md) | Username · `GET /v1/threads/users/posts/list` | Post list | $0.0020/call |

## [Instagram API](https://dataxapi.com/apis/instagram.md)

21 endpoints · from $0.0011

### Posts (5)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Instagram post detail](https://dataxapi.com/apis/instagram/posts/get.md) | Post ID or URL · `GET /v1/instagram/posts/get` | Post | $0.0020/call |
| [Instagram video and photo downloader](https://dataxapi.com/apis/instagram/posts/media/get.md) | Post ID or URL · `GET /v1/instagram/posts/media/get` | Media files | $0.0020/call |
| [Instagram video transcript](https://dataxapi.com/apis/instagram/posts/transcript/get.md) | Post ID or URL · `GET /v1/instagram/posts/transcript/get` | Transcript | $0.0020/call |
| [Instagram post comments](https://dataxapi.com/apis/instagram/posts/comments/list.md) | Post ID or URL · `GET /v1/instagram/posts/comments/list` | Comment list | $0.0020/call |
| [Instagram post likers](https://dataxapi.com/apis/instagram/posts/likers/list.md) | Post ID or URL · `GET /v1/instagram/posts/likers/list` | Account list | $0.0020/call |

### Hashtags (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Instagram hashtag posts by date](https://dataxapi.com/apis/instagram/hashtags/search.md) | Keyword · `GET /v1/instagram/hashtags/search` | Post list | $0.0025/call |
| [Instagram hashtag posts](https://dataxapi.com/apis/instagram/hashtags/posts/list.md) | ID · `GET /v1/instagram/hashtags/posts/list` | Post list | $0.0020/call |

### Users (10)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Instagram user search](https://dataxapi.com/apis/instagram/users/search.md) | Keyword · `GET /v1/instagram/users/search` | Account list | $0.0040/call |
| [Instagram profiles in bulk](https://dataxapi.com/apis/instagram/users/batch/get.md) | Several IDs in one request · `POST /v1/instagram/users/batch/get` | Account | $0.00115/item, min. $0.0015 per call |
| [Instagram user profile](https://dataxapi.com/apis/instagram/users/get.md) | Username · `GET /v1/instagram/users/get` | Account | $0.0011/call |
| [Instagram account history](https://dataxapi.com/apis/instagram/users/history/get.md) | Username · `GET /v1/instagram/users/history/get` | Account history | $0.0015/call |
| [Instagram followers](https://dataxapi.com/apis/instagram/users/followers/list.md) | Username · `GET /v1/instagram/users/followers/list` | Account list | $0.0030/call |
| [Instagram following](https://dataxapi.com/apis/instagram/users/following/list.md) | Username · `GET /v1/instagram/users/following/list` | Account list | $0.0030/call |
| [Instagram user posts](https://dataxapi.com/apis/instagram/users/posts/list.md) | Username · `GET /v1/instagram/users/posts/list` | Post list | $0.0020/call |
| [Instagram similar accounts](https://dataxapi.com/apis/instagram/users/related.md) | Username · `GET /v1/instagram/users/related` | Account list | $0.0030/call |
| [Instagram user stories](https://dataxapi.com/apis/instagram/users/stories/list.md) | Username · `GET /v1/instagram/users/stories/list` | Post list | $0.0040/call |
| [Instagram tagged posts](https://dataxapi.com/apis/instagram/users/tagged_posts/list.md) | Username · `GET /v1/instagram/users/tagged_posts/list` | Post list | $0.0030/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Instagram comment replies](https://dataxapi.com/apis/instagram/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/instagram/comments/replies/list` | Comment list | $0.0020/call |

### Reels (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Instagram reels search](https://dataxapi.com/apis/instagram/reels/search.md) | Keyword · `GET /v1/instagram/reels/search` | Post list | $0.0020/call |

### Locations (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Instagram location](https://dataxapi.com/apis/instagram/locations/get.md) | ID or URL · `GET /v1/instagram/locations/get` | Topic | $0.0020/call |
| [Instagram location posts](https://dataxapi.com/apis/instagram/locations/posts/list.md) | ID or URL · `GET /v1/instagram/locations/posts/list` | Post list | $0.0020/call |

## [TikTok API](https://dataxapi.com/apis/tiktok.md)

39 endpoints · from $0.0010

### Videos (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok video search](https://dataxapi.com/apis/tiktok/videos/search.md) | Keyword · `GET /v1/tiktok/videos/search` | Post list | $0.0020/call |
| [TikTok video detail](https://dataxapi.com/apis/tiktok/videos/get.md) | Video ID or URL · `GET /v1/tiktok/videos/get` | Post | $0.0020/call |
| [TikTok video downloader, no watermark](https://dataxapi.com/apis/tiktok/videos/media/get.md) | Video ID or URL · `GET /v1/tiktok/videos/media/get` | Media files | $0.0020/call |
| [TikTok video transcript](https://dataxapi.com/apis/tiktok/videos/transcript/get.md) | Video ID or URL · `GET /v1/tiktok/videos/transcript/get` | Transcript | $0.0020/call |
| [TikTok video comments](https://dataxapi.com/apis/tiktok/videos/comments/list.md) | Video ID or URL · `GET /v1/tiktok/videos/comments/list` | Comment list | $0.0020/call |
| [TikTok For You feed sample](https://dataxapi.com/apis/tiktok/videos/trending.md) | No input · `GET /v1/tiktok/videos/trending` | Post list | $0.0015/call |

### Hashtags (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok hashtag videos](https://dataxapi.com/apis/tiktok/hashtags/videos/list.md) | ID · `GET /v1/tiktok/hashtags/videos/list` | Post list | $0.0020/call |

### Users (7)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok user search](https://dataxapi.com/apis/tiktok/users/search.md) | Keyword · `GET /v1/tiktok/users/search` | Account list | $0.0020/call |
| [TikTok user profile](https://dataxapi.com/apis/tiktok/users/get.md) | User ID or Username · `GET /v1/tiktok/users/get` | Account | $0.0020/call |
| [TikTok account region](https://dataxapi.com/apis/tiktok/users/region/get.md) | Username · `GET /v1/tiktok/users/region/get` | Account region | $0.0025/call |
| [TikTok audience by country](https://dataxapi.com/apis/tiktok/users/audience/metrics.md) | Username · `GET /v1/tiktok/users/audience/metrics` | Audience by country | $0.0350/call |
| [TikTok user followers](https://dataxapi.com/apis/tiktok/users/followers/list.md) | Username · `GET /v1/tiktok/users/followers/list` | Account list | $0.0020/call |
| [TikTok user following](https://dataxapi.com/apis/tiktok/users/following/list.md) | Username · `GET /v1/tiktok/users/following/list` | Account list | $0.0020/call |
| [TikTok user videos](https://dataxapi.com/apis/tiktok/users/videos/list.md) | Username · `GET /v1/tiktok/users/videos/list` | Post list | $0.0020/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok comment replies](https://dataxapi.com/apis/tiktok/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/tiktok/comments/replies/list` | Comment list | $0.0020/call |

### Trends (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok hashtag ranking snapshots](https://dataxapi.com/apis/tiktok/trends/history/list.md) | No input · `GET /v1/tiktok/trends/history/list` | Hashtag snapshot list | $0.0020/call |
| [TikTok trending hashtags](https://dataxapi.com/apis/tiktok/trends/list.md) | No input · `GET /v1/tiktok/trends/list` | Trend list | $0.0020/call |

### Ad library (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search.md) | Country or region code · `GET /v1/tiktok/ads/region/search` | Ad list | $0.0020/call |
| [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search.md) | Keyword · `GET /v1/tiktok/ads/search` | Ad list | $0.0020/call |
| [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get.md) | Ad ID or URL · `GET /v1/tiktok/ads/get` | Ad | $0.0020/call |

### Music (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok sound detail](https://dataxapi.com/apis/tiktok/music/get.md) | ID or URL · `GET /v1/tiktok/music/get` | Music | $0.0010/call |
| [TikTok sound videos](https://dataxapi.com/apis/tiktok/music/videos/list.md) | ID or URL · `GET /v1/tiktok/music/videos/list` | Post list | $0.0010/call |

### [Creative Center](https://dataxapi.com/apis/tiktok/creative_center.md) (6)

The Top Ads of TikTok's Creative Center: search the ads running on the list and read one ad with its performance figures.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search.md) | Keyword · `GET /v1/tiktok/creative_center/ads/search` | Ad list | $0.0020/call |
| [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search.md) | Keyword + Country or region code · `GET /v1/tiktok/creative_center/ads/top/search` | Ad list | $0.12/call |
| [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get.md) | ID · `GET /v1/tiktok/creative_center/ads/get` | Ad | $0.0020/call |
| [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get.md) | ID · `GET /v1/tiktok/creative_center/ads/top/get` | Ad | $0.0020/call |
| [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics.md) | ID · `GET /v1/tiktok/creative_center/ads/metrics` | Ad time analysis | $0.0020/call |
| [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list.md) | Country or region code · `GET /v1/tiktok/creative_center/ads/top/list` | Ad list | $0.0700/call |

### [TikTok Shop](https://dataxapi.com/apis/tiktok/shop.md) (11)

Public product data of TikTok Shop: product search, product details, buyer reviews and a seller's products.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search.md) | Keyword · `GET /v1/tiktok/shop/products/search` | Product list | $0.0020/call |
| [TikTok Shop creator sales](https://dataxapi.com/apis/tiktok/shop/creators/get.md) | Username · `GET /v1/tiktok/shop/creators/get` | Shop creator | $0.0015/call |
| [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get.md) | Product ID · `GET /v1/tiktok/shop/products/get` | Product | $0.0020/call |
| [TikTok Shop categories](https://dataxapi.com/apis/tiktok/shop/categories/list.md) | Country or region code · `GET /v1/tiktok/shop/categories/list` | Product category list | $0.0020/call |
| [TikTok Shop category products](https://dataxapi.com/apis/tiktok/shop/categories/products/list.md) | Country or region code + Product category ID · `GET /v1/tiktok/shop/categories/products/list` | Product list | $0.0020/call |
| [TikTok Shop creator showcase](https://dataxapi.com/apis/tiktok/shop/creators/products/list.md) | Username · `GET /v1/tiktok/shop/creators/products/list` | Product list | $0.0025/call |
| [TikTok Shop keyword suggestions](https://dataxapi.com/apis/tiktok/shop/keywords/related.md) | Keyword · `GET /v1/tiktok/shop/keywords/related` | Shopping search term list | $0.0020/call |
| [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list.md) | Product ID · `GET /v1/tiktok/shop/products/reviews/list` | Review list | $0.0020/call |
| [TikTok Shop variant prices](https://dataxapi.com/apis/tiktok/shop/products/skus/list.md) | Product ID · `GET /v1/tiktok/shop/products/skus/list` | Product variant price list | $0.0020/call |
| [TikTok Shop best sellers](https://dataxapi.com/apis/tiktok/shop/products/trending.md) | Country or region code · `GET /v1/tiktok/shop/products/trending` | Product list | $0.0020/call |
| [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list.md) | Shop ID · `GET /v1/tiktok/shop/sellers/products/list` | Product list | $0.0020/call |

## [Weibo API](https://dataxapi.com/apis/weibo.md)

19 endpoints · from $0.0020

### Posts (8)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Weibo realtime search](https://dataxapi.com/apis/weibo/posts/search.md) | Keyword · `GET /v1/weibo/posts/search` | Post list | $0.0020/call |
| [Weibo search by date](https://dataxapi.com/apis/weibo/posts/timerange/search.md) | Keyword + Published at or after + Published at or before · `GET /v1/weibo/posts/timerange/search` | Post list | $0.0300/call |
| [Weibo post detail](https://dataxapi.com/apis/weibo/posts/get.md) | Post ID or URL · `GET /v1/weibo/posts/get` | Post | $0.0020/call |
| [Weibo video and image downloader](https://dataxapi.com/apis/weibo/posts/media/get.md) | Post ID or URL · `GET /v1/weibo/posts/media/get` | Media files | $0.0020/call |
| [Weibo video transcript (video to text)](https://dataxapi.com/apis/weibo/posts/transcript/get.md) | Post ID or URL · `GET /v1/weibo/posts/transcript/get` | Transcript | $0.0020 / call + $0.0038 / minute recognised |
| [Weibo post comments](https://dataxapi.com/apis/weibo/posts/comments/list.md) | Post ID or URL · `GET /v1/weibo/posts/comments/list` | Comment list | $0.0020/call |
| [Weibo post likers](https://dataxapi.com/apis/weibo/posts/likers/list.md) | Post ID or URL · `GET /v1/weibo/posts/likers/list` | Account list | $0.0020/call |
| [Weibo post reposts](https://dataxapi.com/apis/weibo/posts/reposts/list.md) | Post ID or URL · `GET /v1/weibo/posts/reposts/list` | Post list | $0.0020/call |

### Topics (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Weibo topic search](https://dataxapi.com/apis/weibo/topics/search.md) | Keyword · `GET /v1/weibo/topics/search` | Topic list | $0.0020/call |

### Users (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Weibo user search](https://dataxapi.com/apis/weibo/users/search.md) | Keyword · `GET /v1/weibo/users/search` | Account list | $0.0020/call |
| [Weibo user profile](https://dataxapi.com/apis/weibo/users/get.md) | User ID · `GET /v1/weibo/users/get` | Account | $0.0020/call |
| [Weibo user followers](https://dataxapi.com/apis/weibo/users/followers/list.md) | User ID · `GET /v1/weibo/users/followers/list` | Account list | $0.0020/call |
| [Weibo user posts](https://dataxapi.com/apis/weibo/users/posts/list.md) | User ID · `GET /v1/weibo/users/posts/list` | Post list | $0.0020/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Weibo comment replies](https://dataxapi.com/apis/weibo/comments/replies/list.md) | Comment ID · `GET /v1/weibo/comments/replies/list` | Comment list | $0.0020/call |

### Trends (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Weibo daily hot search history](https://dataxapi.com/apis/weibo/trends/daily/list.md) | The day, such as 2026-12-24 · `GET /v1/weibo/trends/daily/list` | Daily trend list | $0.0040/call |
| [Weibo hot search board](https://dataxapi.com/apis/weibo/trends/list.md) | No input · `GET /v1/weibo/trends/list` | Trend list | $0.0020/call |
| [Weibo historical hot search snapshot](https://dataxapi.com/apis/weibo/trends/snapshot/list.md) | Instant including time zone · `GET /v1/weibo/trends/snapshot/list` | Trend snapshot list | $0.0030/call |

### AI search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Weibo AI Search answers and videos](https://dataxapi.com/apis/weibo/ai_search/get.md) | Question · `POST /v1/weibo/ai_search/get` | AI answer and sources | $0.02292/call |

### Backup versions (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Weibo hot search board (backup)](https://dataxapi.com/apis/weibo/backup/trends/list.md) | No input · `GET /v1/weibo/backup/trends/list` | Trend list | $0.0300/call |

## [Xiaohongshu (RedNote) API](https://dataxapi.com/apis/xiaohongshu.md)

42 endpoints · from $0.0150

### Videos (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu video note with its video and subtitles](https://dataxapi.com/apis/xiaohongshu/videos/get.md) | Video ID or URL · `GET /v1/xiaohongshu/videos/get` | Post | $0.0200/call |
| [RedNote (Xiaohongshu) video downloader](https://dataxapi.com/apis/xiaohongshu/videos/media/get.md) | Video ID or URL · `GET /v1/xiaohongshu/videos/media/get` | Media files | $0.0200/call |
| [Xiaohongshu video transcript (video to text)](https://dataxapi.com/apis/xiaohongshu/videos/transcript/get.md) | Video ID or URL · `GET /v1/xiaohongshu/videos/transcript/get` | Transcript | $0.0200 / call + $0.0038 / minute recognised |

### Notes (5)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu note search](https://dataxapi.com/apis/xiaohongshu/notes/search.md) | Keyword · `GET /v1/xiaohongshu/notes/search` | Post list | $0.0200/call |
| [Xiaohongshu note detail](https://dataxapi.com/apis/xiaohongshu/notes/get.md) | Note ID or URL · `GET /v1/xiaohongshu/notes/get` | Post | $0.0200/call |
| [RedNote (Xiaohongshu) image downloader, originals and live photos](https://dataxapi.com/apis/xiaohongshu/notes/media/get.md) | Note ID or URL · `GET /v1/xiaohongshu/notes/media/get` | Media files | $0.0200/call |
| [Xiaohongshu breakout notes by small creators](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list.md) | The day, such as 2026-12-24 + Content category · `GET /v1/xiaohongshu/notes/breakout/list` | Breakout note list | $0.0150/call |
| [Xiaohongshu note comments](https://dataxapi.com/apis/xiaohongshu/notes/comments/list.md) | Note ID or URL · `GET /v1/xiaohongshu/notes/comments/list` | Comment list | $0.0200/call |

### Images (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu image search](https://dataxapi.com/apis/xiaohongshu/images/search.md) | Keyword · `GET /v1/xiaohongshu/images/search` | Post list | $0.0200/call |

### Topics (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu topic detail](https://dataxapi.com/apis/xiaohongshu/topics/get.md) | ID · `GET /v1/xiaohongshu/topics/get` | Topic | $0.0200/call |
| [Xiaohongshu topic notes](https://dataxapi.com/apis/xiaohongshu/topics/notes/list.md) | ID · `GET /v1/xiaohongshu/topics/notes/list` | Post list | $0.0200/call |

### Users (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu user search](https://dataxapi.com/apis/xiaohongshu/users/search.md) | Keyword · `GET /v1/xiaohongshu/users/search` | Account list | $0.0200/call |
| [Xiaohongshu user profile](https://dataxapi.com/apis/xiaohongshu/users/get.md) | User ID or URL · `GET /v1/xiaohongshu/users/get` | Account | $0.0200/call |
| [Xiaohongshu user notes](https://dataxapi.com/apis/xiaohongshu/users/notes/list.md) | User ID or URL · `GET /v1/xiaohongshu/users/notes/list` | Post list | $0.0200/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu comment replies](https://dataxapi.com/apis/xiaohongshu/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/xiaohongshu/comments/replies/list` | Comment list | $0.0200/call |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu trends](https://dataxapi.com/apis/xiaohongshu/trends/list.md) | No input · `GET /v1/xiaohongshu/trends/list` | Trend list | $0.0200/call |

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu search suggestions](https://dataxapi.com/apis/xiaohongshu/keywords/related.md) | The keyword asked about · `GET /v1/xiaohongshu/keywords/related` | Related keyword list | $0.0200/call |

### Diandian (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get.md) | Question · `POST /v1/xiaohongshu/diandian/get` | AI answer and sources | $0.12684/call |
| [Xiaohongshu Diandian app answers](https://dataxapi.com/apis/xiaohongshu/app/diandian/get.md) | Question · `POST /v1/xiaohongshu/app/diandian/get` | AI answer and sources | $0.25356/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu Diandian web answers with screenshots](https://dataxapi.com/apis/xiaohongshu/web/diandian/get.md) | Question · `POST /v1/xiaohongshu/web/diandian/get` | AI answer and sources | $0.25356/call |

### [PGY](https://dataxapi.com/apis/xiaohongshu/pgy.md) (17)

Xiaohongshu's official creator marketplace (蒲公英, PGY): creator search, rate cards, audience profiles and performance figures, plus keyword search indexes.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu PGY creator search](https://dataxapi.com/apis/xiaohongshu/pgy/creators/search.md) | No input · `GET /v1/xiaohongshu/pgy/creators/search` | Creator list | $0.0400/call |
| [Xiaohongshu livestream buyer search](https://dataxapi.com/apis/xiaohongshu/pgy/live_creators/search.md) | No input · `GET /v1/xiaohongshu/pgy/live_creators/search` | Livestream buyer list | $0.0450/call |
| [Xiaohongshu PGY content search](https://dataxapi.com/apis/xiaohongshu/pgy/posts/search.md) | Keyword · `GET /v1/xiaohongshu/pgy/posts/search` | PGY creator note list | $0.0350/call |
| [Xiaohongshu PGY creator audience profile](https://dataxapi.com/apis/xiaohongshu/pgy/creators/audience/get.md) | ID · `GET /v1/xiaohongshu/pgy/creators/audience/get` | Audience | $0.0400/call |
| [Xiaohongshu PGY creator detail](https://dataxapi.com/apis/xiaohongshu/pgy/creators/get.md) | ID · `GET /v1/xiaohongshu/pgy/creators/get` | Creator | $0.0400/call |
| [Xiaohongshu PGY note metrics](https://dataxapi.com/apis/xiaohongshu/pgy/notes/get.md) | ID · `GET /v1/xiaohongshu/pgy/notes/get` | PGY note detail | $0.0400/call |
| [Xiaohongshu PGY creator core figures history](https://dataxapi.com/apis/xiaohongshu/pgy/creators/costs/history.md) | ID · `GET /v1/xiaohongshu/pgy/creators/costs/history` | PGY creator core figures history | $0.0400/call |
| [Xiaohongshu PGY creator costs and data summary](https://dataxapi.com/apis/xiaohongshu/pgy/creators/costs/metrics.md) | ID · `GET /v1/xiaohongshu/pgy/creators/costs/metrics` | PGY creator costs and summary | $0.0400/call |
| [Xiaohongshu PGY creator follower history](https://dataxapi.com/apis/xiaohongshu/pgy/creators/followers/history.md) | ID · `GET /v1/xiaohongshu/pgy/creators/followers/history` | Follower history | $0.0400/call |
| [Xiaohongshu PGY creator follower summary](https://dataxapi.com/apis/xiaohongshu/pgy/creators/followers/metrics.md) | ID · `GET /v1/xiaohongshu/pgy/creators/followers/metrics` | PGY creator follower summary | $0.0400/call |
| [Xiaohongshu PGY creator metrics](https://dataxapi.com/apis/xiaohongshu/pgy/creators/metrics.md) | ID · `GET /v1/xiaohongshu/pgy/creators/metrics` | PGY creator metrics | $0.0400/call |
| [Xiaohongshu PGY creator notes](https://dataxapi.com/apis/xiaohongshu/pgy/creators/notes/list.md) | ID · `GET /v1/xiaohongshu/pgy/creators/notes/list` | PGY creator note list | $0.0400/call |
| [Xiaohongshu PGY similar creators](https://dataxapi.com/apis/xiaohongshu/pgy/creators/related.md) | ID · `GET /v1/xiaohongshu/pgy/creators/related` | Creator list | $0.0400/call |
| [Xiaohongshu PGY keyword search index](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/history.md) | The keyword asked about · `GET /v1/xiaohongshu/pgy/keywords/history` | Keyword index history | $0.0400/call |
| [Xiaohongshu PGY keyword overview](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/metrics.md) | The keyword asked about · `GET /v1/xiaohongshu/pgy/keywords/metrics` | PGY keyword overview | $0.0450/call |
| [Xiaohongshu PGY related keywords](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/related.md) | The keyword asked about · `GET /v1/xiaohongshu/pgy/keywords/related` | Related keyword list | $0.0400/call |
| [Xiaohongshu PGY trending notes](https://dataxapi.com/apis/xiaohongshu/pgy/notes/trending.md) | No input · `GET /v1/xiaohongshu/pgy/notes/trending` | Post list | $0.0400/call |

### [Xiaohongshu Shop](https://dataxapi.com/apis/xiaohongshu/shop.md) (5)

Public product data of Xiaohongshu's shop: product search, product details and buyer reviews.

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search.md) | Keyword · `GET /v1/xiaohongshu/shop/products/search` | Product list | $0.0200/call |
| [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get.md) | Product ID · `GET /v1/xiaohongshu/shop/products/get` | Product | $0.0200/call |
| [Xiaohongshu storefront profile](https://dataxapi.com/apis/xiaohongshu/shop/sellers/get.md) | Shop ID · `GET /v1/xiaohongshu/shop/sellers/get` | Shop overview | $0.0450/call |
| [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list.md) | Product ID · `GET /v1/xiaohongshu/shop/products/reviews/list` | Review list | $0.0200/call |
| [Xiaohongshu shop inventory](https://dataxapi.com/apis/xiaohongshu/shop/sellers/products/list.md) | Shop ID · `GET /v1/xiaohongshu/shop/sellers/products/list` | Shop listing list | $0.0450/call |

## [YouTube API](https://dataxapi.com/apis/youtube.md)

13 endpoints · from $0.0010

### Videos (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [YouTube video search](https://dataxapi.com/apis/youtube/videos/search.md) | Keyword · `GET /v1/youtube/videos/search` | Post list | $0.0010/call |
| [YouTube video detail](https://dataxapi.com/apis/youtube/videos/get.md) | Video ID or URL · `GET /v1/youtube/videos/get` | Post | $0.0010/call |
| [YouTube video and audio files](https://dataxapi.com/apis/youtube/videos/media/get.md) | Video ID · `GET /v1/youtube/videos/media/get` | Media files | $0.0015/call |
| [YouTube video transcript](https://dataxapi.com/apis/youtube/videos/transcript/get.md) | Video ID or URL · `GET /v1/youtube/videos/transcript/get` | Transcript | $0.0020/call |
| [YouTube video comments](https://dataxapi.com/apis/youtube/videos/comments/list.md) | Video ID or URL · `GET /v1/youtube/videos/comments/list` | Comment list | $0.0020/call |
| [YouTube most replayed segments](https://dataxapi.com/apis/youtube/videos/replays/list.md) | Video ID · `GET /v1/youtube/videos/replays/list` | Replay interval list | $0.0030/call |

### Posts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [YouTube post detail](https://dataxapi.com/apis/youtube/posts/get.md) | Post ID or URL · `GET /v1/youtube/posts/get` | Post | $0.0020/call |

### Channels (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [YouTube channel search](https://dataxapi.com/apis/youtube/channels/search.md) | Keyword · `GET /v1/youtube/channels/search` | Account list | $0.0020/call |
| [YouTube channel profile](https://dataxapi.com/apis/youtube/channels/get.md) | Channel ID or Username · `GET /v1/youtube/channels/get` | Account | $0.0010/call |
| [YouTube channel posts](https://dataxapi.com/apis/youtube/channels/posts/list.md) | Channel ID or Username · `GET /v1/youtube/channels/posts/list` | Post list | $0.0020/call |
| [YouTube channel videos](https://dataxapi.com/apis/youtube/channels/videos/list.md) | Channel ID or Username · `GET /v1/youtube/channels/videos/list` | Post list | $0.0020/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [YouTube comment replies](https://dataxapi.com/apis/youtube/comments/replies/list.md) | Comment ID · `GET /v1/youtube/comments/replies/list` | Comment list | $0.0020/call |

### Shorts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [YouTube Shorts search](https://dataxapi.com/apis/youtube/shorts/search.md) | Keyword · `GET /v1/youtube/shorts/search` | Post list | $0.0020/call |

## [WeChat Channels API](https://dataxapi.com/apis/wechat_channels.md)

17 endpoints · from $0.0150

### Videos (7)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Channels video search](https://dataxapi.com/apis/wechat_channels/videos/search.md) | Keyword · `GET /v1/wechat_channels/videos/search` | Post list | $0.0200/call |
| [WeChat Channels video detail](https://dataxapi.com/apis/wechat_channels/videos/get.md) | Video ID or URL · `GET /v1/wechat_channels/videos/get` | Post | $0.0200/call |
| [WeChat Channels video download](https://dataxapi.com/apis/wechat_channels/videos/media/get.md) | Video ID or URL · `GET /v1/wechat_channels/videos/media/get` | Media files | $0.0200/call |
| [WeChat Channels video share link](https://dataxapi.com/apis/wechat_channels/videos/share_link/get.md) | Video ID · `GET /v1/wechat_channels/videos/share_link/get` | Channels share link | $0.0200/call |
| [WeChat Channels video transcript](https://dataxapi.com/apis/wechat_channels/videos/transcript/get.md) | Video ID or URL · `GET /v1/wechat_channels/videos/transcript/get` | Transcript | $0.0200 / call + $0.0038 / minute recognised |
| [WeChat Channels video comments](https://dataxapi.com/apis/wechat_channels/videos/comments/list.md) | Video ID · `GET /v1/wechat_channels/videos/comments/list` | Comment list | $0.0200/call |
| [WeChat Channels video stats](https://dataxapi.com/apis/wechat_channels/videos/metrics.md) | Video ID · `GET /v1/wechat_channels/videos/metrics` | Post | $0.0150/call |

### Users (5)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Channels account search](https://dataxapi.com/apis/wechat_channels/users/search.md) | Keyword · `GET /v1/wechat_channels/users/search` | Account list | $0.0600/call |
| [WeChat Channels account profile](https://dataxapi.com/apis/wechat_channels/users/get.md) | User ID · `GET /v1/wechat_channels/users/get` | Account | $0.0200/call |
| [WeChat Channels account collections](https://dataxapi.com/apis/wechat_channels/users/collections/list.md) | User ID · `GET /v1/wechat_channels/users/collections/list` | Channels collection list | $0.0200/call |
| [WeChat Channels live replays](https://dataxapi.com/apis/wechat_channels/users/live_replays/list.md) | User ID · `GET /v1/wechat_channels/users/live_replays/list` | Post list | $0.0200/call |
| [WeChat Channels account videos](https://dataxapi.com/apis/wechat_channels/users/videos/list.md) | User ID · `GET /v1/wechat_channels/users/videos/list` | Post list | $0.0200/call |

### Collections (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Channels collection videos](https://dataxapi.com/apis/wechat_channels/collections/videos/list.md) | ID · `GET /v1/wechat_channels/collections/videos/list` | Post list | $0.0200/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Channels comment replies](https://dataxapi.com/apis/wechat_channels/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/wechat_channels/comments/replies/list` | Comment list | $0.0150/call |

### Backup versions (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Channels video search (backup)](https://dataxapi.com/apis/wechat_channels/backup/videos/search.md) | Keyword · `GET /v1/wechat_channels/backup/videos/search` | Post list | $0.1/call |
| [WeChat Channels account profile (backup)](https://dataxapi.com/apis/wechat_channels/backup/users/get.md) | ID · `GET /v1/wechat_channels/backup/users/get` | Account | $0.0300/call |
| [WeChat Channels account videos (backup)](https://dataxapi.com/apis/wechat_channels/backup/users/videos/list.md) | ID · `GET /v1/wechat_channels/backup/users/videos/list` | Post list | $0.0600/call |

## [WeChat Search API](https://dataxapi.com/apis/wechat.md)

7 endpoints · from $0.0200

### Posts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Search articles and videos](https://dataxapi.com/apis/wechat/posts/search.md) | Keyword · `GET /v1/wechat/posts/search` | Post list | $0.0200/call |

### Accounts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Official Account live search](https://dataxapi.com/apis/wechat/accounts/search.md) | Keyword · `GET /v1/wechat/accounts/search` | Account list | $0.0200/call |

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Search suggestions](https://dataxapi.com/apis/wechat/keywords/related.md) | The keyword asked about · `GET /v1/wechat/keywords/related` | Related keyword list | $0.1/call |

### WeChat Index (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Index](https://dataxapi.com/apis/wechat/index/keywords/history.md) | The keyword asked about · `GET /v1/wechat/index/keywords/history` | Keyword index history list | $0.1/call |

### Mini Programs (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat mini program search](https://dataxapi.com/apis/wechat/miniprograms/search.md) | Keyword · `GET /v1/wechat/miniprograms/search` | Mini program list | $0.1/call |

### AI search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat AI Search answers (beta)](https://dataxapi.com/apis/wechat/ai_search/get.md) | Question · `POST /v1/wechat/ai_search/get` | AI answer and sources | $0.25356/call |

### Backup versions (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Search articles and videos (backup)](https://dataxapi.com/apis/wechat/backup/posts/search.md) | Keyword · `GET /v1/wechat/backup/posts/search` | Post list | $0.1/call |

## [WeChat Official Accounts API](https://dataxapi.com/apis/wechat_mp.md)

11 endpoints · from $0.0120

### Articles (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Official Account article with its stats](https://dataxapi.com/apis/wechat_mp/articles/full/get.md) | URL · `GET /v1/wechat_mp/articles/full/get` | Post | $0.0400/call |
| [WeChat Official Account article detail](https://dataxapi.com/apis/wechat_mp/articles/get.md) | URL · `GET /v1/wechat_mp/articles/get` | Post | $0.0200/call |
| [WeChat Official Account article comments](https://dataxapi.com/apis/wechat_mp/articles/comments/list.md) | URL · `GET /v1/wechat_mp/articles/comments/list` | Comment list | $0.0200/call |
| [WeChat Official Account article stats](https://dataxapi.com/apis/wechat_mp/articles/metrics.md) | URL · `GET /v1/wechat_mp/articles/metrics` | Post | $0.0200/call |
| [WeChat Official Account 100k+ article ranking](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list.md) | The day, such as 2026-12-24 + Content category · `GET /v1/wechat_mp/articles/top_reads/list` | 100k+ article list | $0.0120/call |
| [WeChat Official Account low-follower viral articles](https://dataxapi.com/apis/wechat_mp/articles/trending.md) | Published at or before · `GET /v1/wechat_mp/articles/trending` | Post list | $0.0600/call |

### Accounts (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Official Account name search](https://dataxapi.com/apis/wechat_mp/accounts/search.md) | Keyword · `GET /v1/wechat_mp/accounts/search` | Account list | $0.05635/item, min. $0.0600 per call |
| [WeChat Official Account profile](https://dataxapi.com/apis/wechat_mp/accounts/get.md) | Account ID · `GET /v1/wechat_mp/accounts/get` | Account | $0.0200/call |
| [WeChat Official Account owner](https://dataxapi.com/apis/wechat_mp/accounts/owner/get.md) | Account ID · `GET /v1/wechat_mp/accounts/owner/get` | Account owner | $0.1/call |
| [WeChat Official Account articles](https://dataxapi.com/apis/wechat_mp/accounts/articles/list.md) | Account ID · `GET /v1/wechat_mp/accounts/articles/list` | Post list | $0.0200/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Official Account comment replies](https://dataxapi.com/apis/wechat_mp/comments/replies/list.md) | Comment ID + ID of the post it belongs to · `GET /v1/wechat_mp/comments/replies/list` | Comment list | $0.0200/call |

## [Reddit API](https://dataxapi.com/apis/reddit.md)

13 endpoints · from $0.0008

### Posts (5)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Reddit post search](https://dataxapi.com/apis/reddit/posts/search.md) | Keyword · `GET /v1/reddit/posts/search` | Post list | $0.0020/call |
| [Reddit post detail](https://dataxapi.com/apis/reddit/posts/get.md) | Post ID or URL · `GET /v1/reddit/posts/get` | Post | $0.0020/call |
| [Reddit video transcript](https://dataxapi.com/apis/reddit/posts/transcript/get.md) | Post ID or URL · `GET /v1/reddit/posts/transcript/get` | Transcript | $0.0020/call |
| [Reddit post comments](https://dataxapi.com/apis/reddit/posts/comments/list.md) | Post ID or URL · `GET /v1/reddit/posts/comments/list` | Comment list | $0.0020/call |
| [Reddit popular posts](https://dataxapi.com/apis/reddit/posts/trending.md) | No input · `GET /v1/reddit/posts/trending` | Post list | $0.0020/call |

### Users (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Reddit user profile](https://dataxapi.com/apis/reddit/users/get.md) | Username · `GET /v1/reddit/users/get` | Account | $0.0020/call |
| [Reddit user comments](https://dataxapi.com/apis/reddit/users/comments/list.md) | Username · `GET /v1/reddit/users/comments/list` | Comment list | $0.0020/call |
| [Reddit user posts](https://dataxapi.com/apis/reddit/users/posts/list.md) | Username · `GET /v1/reddit/users/posts/list` | Post list | $0.0020/call |
| [Reddit user active communities](https://dataxapi.com/apis/reddit/users/subreddits/list.md) | Username · `GET /v1/reddit/users/subreddits/list` | Community list | $0.0020/call |

### Communities (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Reddit community search](https://dataxapi.com/apis/reddit/subreddits/posts/search.md) | ID + Keyword · `GET /v1/reddit/subreddits/posts/search` | Post list | $0.0008/call |
| [Reddit community profile](https://dataxapi.com/apis/reddit/subreddits/get.md) | ID · `GET /v1/reddit/subreddits/get` | Community | $0.0020/call |
| [Reddit community posts](https://dataxapi.com/apis/reddit/subreddits/posts/list.md) | ID · `GET /v1/reddit/subreddits/posts/list` | Post list | $0.0020/call |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Reddit trending searches](https://dataxapi.com/apis/reddit/trends/list.md) | No input · `GET /v1/reddit/trends/list` | Trend list | $0.0020/call |

## [Zhihu API](https://dataxapi.com/apis/zhihu.md)

19 endpoints · from $0.0020

### Posts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu content search](https://dataxapi.com/apis/zhihu/posts/search.md) | Keyword · `GET /v1/zhihu/posts/search` | Post list | $0.0020/call |

### Articles (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu article detail](https://dataxapi.com/apis/zhihu/articles/get.md) | ID or URL · `GET /v1/zhihu/articles/get` | Post | $0.0020/call |

### Short posts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu pin detail](https://dataxapi.com/apis/zhihu/pins/get.md) | ID or URL · `GET /v1/zhihu/pins/get` | Post | $0.0020/call |

### Questions (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu question detail](https://dataxapi.com/apis/zhihu/questions/get.md) | ID or URL · `GET /v1/zhihu/questions/get` | Post | $0.0020/call |
| [Zhihu question answers](https://dataxapi.com/apis/zhihu/questions/answers/list.md) | ID or URL · `GET /v1/zhihu/questions/answers/list` | Post list | $0.0020/call |

### Answers (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu answer detail](https://dataxapi.com/apis/zhihu/answers/get.md) | ID or URL · `GET /v1/zhihu/answers/get` | Post | $0.0020/call |
| [Zhihu answer comments](https://dataxapi.com/apis/zhihu/answers/comments/list.md) | ID · `GET /v1/zhihu/answers/comments/list` | Comment list | $0.0020/call |

### Topics (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu topic search](https://dataxapi.com/apis/zhihu/topics/search.md) | Keyword · `GET /v1/zhihu/topics/search` | Topic list | $0.0020/call |

### Users (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu user search](https://dataxapi.com/apis/zhihu/users/search.md) | Keyword · `GET /v1/zhihu/users/search` | Account list | $0.0020/call |
| [Zhihu user profile](https://dataxapi.com/apis/zhihu/users/get.md) | Username · `GET /v1/zhihu/users/get` | Account | $0.0020/call |
| [Zhihu user answers](https://dataxapi.com/apis/zhihu/users/answers/list.md) | Username · `GET /v1/zhihu/users/answers/list` | Post list | $0.0020/call |
| [Zhihu user articles](https://dataxapi.com/apis/zhihu/users/articles/list.md) | Username · `GET /v1/zhihu/users/articles/list` | Post list | $0.0020/call |
| [Zhihu user followers](https://dataxapi.com/apis/zhihu/users/followers/list.md) | Username · `GET /v1/zhihu/users/followers/list` | Account list | $0.0020/call |
| [Zhihu user pins](https://dataxapi.com/apis/zhihu/users/pins/list.md) | Username · `GET /v1/zhihu/users/pins/list` | Post list | $0.0020/call |

### Columns (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu column articles](https://dataxapi.com/apis/zhihu/columns/articles/list.md) | ID · `GET /v1/zhihu/columns/articles/list` | Post list | $0.0020/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu comment replies](https://dataxapi.com/apis/zhihu/comments/replies/list.md) | Comment ID · `GET /v1/zhihu/comments/replies/list` | Comment list | $0.0020/call |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu hot list](https://dataxapi.com/apis/zhihu/trends/list.md) | No input · `GET /v1/zhihu/trends/list` | Trend list | $0.0020/call |

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu search suggestions](https://dataxapi.com/apis/zhihu/keywords/related.md) | The keyword asked about · `GET /v1/zhihu/keywords/related` | Related keyword list | $0.0020/call |

### Zhida (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu Zhida answers and quotes](https://dataxapi.com/apis/zhihu/zhida/get.md) | Question · `POST /v1/zhihu/zhida/get` | AI answer and sources | $0.00918/call |

## [Pinterest API](https://dataxapi.com/apis/pinterest.md)

2 endpoints · from $0.0020

### Pins (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Pinterest pin search](https://dataxapi.com/apis/pinterest/pins/search.md) | Keyword · `GET /v1/pinterest/pins/search` | Post list | $0.0020/call |
| [Pinterest pin detail](https://dataxapi.com/apis/pinterest/pins/get.md) | ID or URL · `GET /v1/pinterest/pins/get` | Post | $0.0020/call |

## Google Maps API

5 endpoints · from $0.0012

### Places (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search.md) | Keyword + A point on the map: latitude and longitude in decimal degrees, separated by a comma · `GET /v1/google_maps/places/nearby/search` | Place list | $0.0020/call |
| [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search.md) | Keyword + Where the account or creator is, as the platform writes it · `GET /v1/google_maps/places/search` | Place list | $0.0020/call |
| [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get.md) | Keyword · `GET /v1/google_maps/places/get` | Place | $0.0020/call |
| [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list.md) | ID · `GET /v1/google_maps/places/reviews/list` | Place review list | $0.0012/call |

### Contacts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Maps business contacts](https://dataxapi.com/apis/google_maps/contacts/search.md) | Keyword + Where the account or creator is, as the platform writes it · `GET /v1/google_maps/contacts/search` | Business contact list | $0.0050/call |

## [Baidu Tieba API](https://dataxapi.com/apis/tieba.md)

1 endpoint · from $0.0210

### Posts (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu Tieba post search](https://dataxapi.com/apis/tieba/posts/search.md) | Keyword · `GET /v1/tieba/posts/search` | Post list | $0.0210/call |

## Toutiao API

7 endpoints · from $0.0020

### Posts (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao post search](https://dataxapi.com/apis/toutiao/posts/search.md) | Keyword · `GET /v1/toutiao/posts/search` | Post list | $0.0300/call |
| [Toutiao post details](https://dataxapi.com/apis/toutiao/posts/get.md) | Post ID · `GET /v1/toutiao/posts/get` | Post | $0.0300/call |
| [Toutiao comments](https://dataxapi.com/apis/toutiao/posts/comments/list.md) | Post ID · `GET /v1/toutiao/posts/comments/list` | Comment list | $0.0020/call |

### Users (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao account profile](https://dataxapi.com/apis/toutiao/users/get.md) | User ID · `GET /v1/toutiao/users/get` | Account | $0.0300/call |
| [Toutiao account posts](https://dataxapi.com/apis/toutiao/users/posts/list.md) | User ID · `GET /v1/toutiao/users/posts/list` | Post list | $0.0300/call |

### Comments (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao comment replies](https://dataxapi.com/apis/toutiao/comments/replies/list.md) | Comment ID · `GET /v1/toutiao/comments/replies/list` | Comment list | $0.0300/call |

### Trends (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Toutiao hot list](https://dataxapi.com/apis/toutiao/trends/list.md) | No input · `GET /v1/toutiao/trends/list` | Trend list | $0.0300/call |

## Alibaba.com API

2 endpoints · from $0.0020

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search.md) | Keyword · `GET /v1/alibaba/products/search` | Product list | $0.0020/call |
| [Alibaba.com product details](https://dataxapi.com/apis/alibaba/products/get.md) | Product ID or URL · `GET /v1/alibaba/products/get` | Alibaba.com offer | $0.0020/call |

## [1688 API](https://dataxapi.com/apis/alibaba_1688.md)

7 endpoints · from $0.0020

### Products (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search.md) | Image URL · `POST /v1/alibaba_1688/products/image/search` | Product list | $0.0150/call |
| [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search.md) | Keyword · `GET /v1/alibaba_1688/products/search` | Product list | $0.0020/call |
| [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get.md) | Product ID or URL · `GET /v1/alibaba_1688/products/get` | Product | $0.0050/call |
| [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list.md) | Product ID or URL · `GET /v1/alibaba_1688/products/reviews/list` | Review list | $0.0150/call |

### Factories (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search.md) | Keyword · `GET /v1/alibaba_1688/factories/search` | Factory listing list | $0.0200/call |
| [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get.md) | ID · `GET /v1/alibaba_1688/factories/get` | Factory profile | $0.0030/call |
| [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list.md) | Product ID · `GET /v1/alibaba_1688/factories/products/list` | Factory offer list | $0.0150/call |

## [AliExpress API](https://dataxapi.com/apis/aliexpress.md)

3 endpoints · from $0.0020

### Products (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search.md) | Keyword · `GET /v1/aliexpress/products/search` | Product list | $0.0020/call |
| [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get.md) | Product ID · `GET /v1/aliexpress/products/get` | Product | $0.0030/call |
| [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list.md) | Product ID · `GET /v1/aliexpress/products/reviews/list` | Review list | $0.0030/call |

## [Amazon API](https://dataxapi.com/apis/amazon.md)

8 endpoints · from $0.0003

### Products (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Amazon product search](https://dataxapi.com/apis/amazon/products/search.md) | Keyword · `GET /v1/amazon/products/search` | Product list | $0.0003/call |
| [Amazon product details](https://dataxapi.com/apis/amazon/products/get.md) | Product ID · `GET /v1/amazon/products/get` | Product | $0.0030/call |
| [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get.md) | Product ID · `GET /v1/amazon/products/stock/get` | Stock reading | $0.0150/call |
| [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list.md) | Product ID · `GET /v1/amazon/products/offers/list` | Seller offer list | $0.0020/call |
| [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list.md) | Product ID · `GET /v1/amazon/products/reviews/list` | Review list | $0.0030/call |
| [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending.md) | Keyword · `GET /v1/amazon/products/trending` | Product list | $0.0030/call |

### Shopping assistant (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get.md) | Question · `POST /v1/amazon/assistant/get` | AI answer and sources | $0.01356/call |

### Enhanced search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Amazon search results with sponsored slots](https://dataxapi.com/apis/amazon/enhanced/products/search.md) | Keyword · `GET /v1/amazon/enhanced/products/search` | Product and placement list | $0.00594/call |

## [eBay API](https://dataxapi.com/apis/ebay.md)

2 endpoints · from $0.0003

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [eBay product search](https://dataxapi.com/apis/ebay/products/search.md) | Keyword · `GET /v1/ebay/products/search` | Product list | $0.0003/call |

### Sold items (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list.md) | Keyword · `GET /v1/ebay/sold/list` | Product list | $0.0060/call |

## Dewu API

1 endpoint · from $0.0150

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Dewu (POIZON) product price](https://dataxapi.com/apis/dewu/products/get.md) | Product ID · `GET /v1/dewu/products/get` | Product | $0.0150/call |

## [Xianyu API](https://dataxapi.com/apis/xianyu.md)

4 endpoints · from $0.0020

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xianyu trending searches](https://dataxapi.com/apis/xianyu/keywords/trending.md) | No input · `GET /v1/xianyu/keywords/trending` | Shopping search term list | $0.0020/call |

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xianyu product search](https://dataxapi.com/apis/xianyu/products/search.md) | Keyword · `GET /v1/xianyu/products/search` | Product list | $0.0200/call |
| [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get.md) | Product ID · `GET /v1/xianyu/products/get` | Product | $0.0150/call |

### Sellers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Xianyu seller listings](https://dataxapi.com/apis/xianyu/sellers/products/list.md) | Seller ID · `GET /v1/xianyu/sellers/products/list` | Product list | $0.0040/call |

## [Etsy API](https://dataxapi.com/apis/etsy.md)

2 endpoints · from $0.0003

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Etsy product search](https://dataxapi.com/apis/etsy/products/search.md) | Keyword · `GET /v1/etsy/products/search` | Product list | $0.0020/call |
| [Etsy listing details](https://dataxapi.com/apis/etsy/products/get.md) | Product ID · `GET /v1/etsy/products/get` | Product | $0.0003/call |

## [JD.com API](https://dataxapi.com/apis/jd.md)

4 endpoints · from $0.0050

### Products (4)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [JD.com product search](https://dataxapi.com/apis/jd/products/search.md) | Keyword · `GET /v1/jd/products/search` | Product list | $0.0200/call |
| [JD.com product details](https://dataxapi.com/apis/jd/products/get.md) | Product ID · `GET /v1/jd/products/get` | Product | $0.0050/call |
| [JD.com product reviews](https://dataxapi.com/apis/jd/products/reviews/list.md) | Product ID · `GET /v1/jd/products/reviews/list` | Review list | $0.0200/call |
| [JD.com variant prices and stock](https://dataxapi.com/apis/jd/products/skus/list.md) | Product ID · `GET /v1/jd/products/skus/list` | Product variant list | $0.0250/call |

## [Shopee API](https://dataxapi.com/apis/shopee.md)

2 endpoints · from $0.0015

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Shopee product search](https://dataxapi.com/apis/shopee/products/search.md) | Keyword · `GET /v1/shopee/products/search` | Product list | $0.0150/call |
| [Shopee product variants](https://dataxapi.com/apis/shopee/products/skus/list.md) | Product ID + Shop ID · `GET /v1/shopee/products/skus/list` | Product variant list | $0.0015/call |

## Shopify API

1 endpoint · from $0.0020

### Sellers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Shopify store products](https://dataxapi.com/apis/shopify/sellers/products/list.md) | Store domain · `GET /v1/shopify/sellers/products/list` | Product list | $0.0020/call |

## [Taobao API](https://dataxapi.com/apis/taobao.md)

2 endpoints · from $0.0150

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Taobao product search](https://dataxapi.com/apis/taobao/products/search.md) | Keyword · `GET /v1/taobao/products/search` | Product list | $0.0300/call |

### Sellers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Taobao shop products](https://dataxapi.com/apis/taobao/sellers/products/list.md) | Shop ID · `GET /v1/taobao/sellers/products/list` | Product list | $0.0150/call |

## [Temu API](https://dataxapi.com/apis/temu.md)

2 endpoints · from $0.0030

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Temu product search](https://dataxapi.com/apis/temu/products/search.md) | Keyword · `GET /v1/temu/products/search` | Product list | $0.0030/call |
| [Temu product details](https://dataxapi.com/apis/temu/products/get.md) | Product ID · `GET /v1/temu/products/get` | Product | $0.0050/call |

## Walmart API

1 endpoint · from $0.0030

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Walmart product search](https://dataxapi.com/apis/walmart/products/search.md) | Keyword · `GET /v1/walmart/products/search` | Product list | $0.0030/call |

## Douban API

2 endpoints · from $0.0030

### Topics (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douban group topic replies](https://dataxapi.com/apis/douban/topics/comments/list.md) | URL · `GET /v1/douban/topics/comments/list` | Comment list | $0.0030/call |

### Books, films and music (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Douban book and music reviews](https://dataxapi.com/apis/douban/subjects/comments/list.md) | URL · `GET /v1/douban/subjects/comments/list` | Short review list | $0.0030/call |

## Hongguo API

1 endpoint · from $0.0035

### Short dramas (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Hongguo short drama details](https://dataxapi.com/apis/hongguo/series/get.md) | ID · `GET /v1/hongguo/series/get` | Short drama | $0.0035/call |

## [Web API](https://dataxapi.com/apis/web.md)

10 endpoints · from $0.0010

### Pages (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get.md) | URL · `GET /v1/web/pages/audit/get` | Page SEO audit | $0.0010/call |
| [URL to Markdown](https://dataxapi.com/apis/web/pages/get.md) | URL · `GET /v1/web/pages/get` | Web page | $0.0010/call |
| [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get.md) | URL · `POST /v1/web/pages/speed/get` | Page speed and Lighthouse report | $0.0100/call |
| [Site crawl](https://dataxapi.com/apis/web/pages/list.md) | URL · `GET /v1/web/pages/list` | Site page list | $0.0015/call |
| [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list.md) | URLs + Keyword · `POST /v1/web/pages/passages/list` | Relevant passages of a page list | $0.0015/item |
| [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list.md) | URL + Names of the fields to extract · `POST /v1/web/pages/records/list` | Record read from a page list | $0.0020/call |

### HTML (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Web page HTML](https://dataxapi.com/apis/web/html/get.md) | URL · `GET /v1/web/html/get` | Web page | $0.0015/call |

### URLs (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Site URL discovery](https://dataxapi.com/apis/web/urls/list.md) | URL · `GET /v1/web/urls/list` | Site link list | $0.0015/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Web search](https://dataxapi.com/apis/web/results/search.md) | Keyword · `GET /v1/web/results/search` | Web search result list | $0.0015/call |

### Screenshots (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get.md) | URL · `GET /v1/web/screenshots/get` | Full-page screenshot | $0.00234/call |

## DuckDuckGo API

1 endpoint · from $0.0015

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search.md) | Keyword · `GET /v1/duckduckgo/results/search` | Web search result list | $0.0015/call |

## Brave API

1 endpoint · from $0.0013

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Brave search results](https://dataxapi.com/apis/brave/results/search.md) | Keyword · `GET /v1/brave/results/search` | Web search result list | $0.0013/call |

## [Google Search API](https://dataxapi.com/apis/google_search.md)

27 endpoints · from $0.0003

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Videos search](https://dataxapi.com/apis/google_search/videos/search.md) | Keyword · `GET /v1/google_search/videos/search` | Web search result list | $0.0015/call |

### Images (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Images search](https://dataxapi.com/apis/google_search/images/search.md) | Keyword · `GET /v1/google_search/images/search` | Web image list | $0.0009/call |

### Keywords (7)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list.md) | Several terms in one request + Country or region code · `POST /v1/google_search/keywords/comparison/list` | Search interest series list | $0.0040/call |
| [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history.md) | The keyword asked about + Country or region code · `GET /v1/google_search/keywords/history` | Search interest series | $0.0040/call |
| [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list.md) | Several terms in one request · `POST /v1/google_search/keywords/regions/list` | Search interest by region list | $0.0040/call |
| [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related.md) | Keyword · `GET /v1/google_search/keywords/related` | Search suggestion list | $0.0009/call |
| [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list.md) | The keyword asked about + Country or region code · `GET /v1/google_search/keywords/rising/list` | Related search list | $0.0040/call |
| [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list.md) | Country or region code · `GET /v1/google_search/keywords/trending/list` | Trending search list | $0.0040/call |
| [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get.md) | Several terms in one request · `POST /v1/google_search/keywords/volume/get` | Monthly keyword metrics list | $0.162/call |

### Products (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Shopping search](https://dataxapi.com/apis/google_search/products/search.md) | Keyword · `GET /v1/google_search/products/search` | Product list | $0.0010/call |

### Search and read (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google search with page text](https://dataxapi.com/apis/google_search/sources/search.md) | Keyword · `GET /v1/google_search/sources/search` | Result with page text list | $0.0075/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google search results](https://dataxapi.com/apis/google_search/results/search.md) | Keyword · `GET /v1/google_search/results/search` | Web search result list | $0.0009/call |

### Scholar (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search.md) | Keyword · `GET /v1/google_search/scholar/search` | Scholarly work list | $0.0020/call |

### Patents (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Patents search](https://dataxapi.com/apis/google_search/patents/search.md) | Keyword · `GET /v1/google_search/patents/search` | Patent publication list | $0.0009/call |

### Local results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google local results](https://dataxapi.com/apis/google_search/local_results/search.md) | Keyword + Where the account or creator is, as the platform writes it · `GET /v1/google_search/local_results/search` | Local business list | $0.0003/call |

### News (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google News search](https://dataxapi.com/apis/google_search/news/search.md) | Keyword · `GET /v1/google_search/news/search` | News result list | $0.0007/call |

### Flights (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Flights search](https://dataxapi.com/apis/google_search/flights/search.md) | Three-letter code of the departure airport + Three-letter code of the arrival airport + Departure date, such as 2027-03-10 · `GET /v1/google_search/flights/search` | Flight list | $0.0030/call |
| [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list.md) | Three-letter code of the departure airport + Three-letter code of the arrival airport + First snapshot date + Last snapshot date · `GET /v1/google_search/flights/calendar/list` | Lowest fare by day list | $0.0030/call |

### Hotels (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search.md) | Keyword + Check-in date, such as 2027-03-10 + Check-out date, after the check-in · `GET /v1/google_search/hotels/search` | Hotel list | $0.0030/call |
| [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get.md) | ID + Check-in date, such as 2027-03-10 + Check-out date, after the check-in · `GET /v1/google_search/hotels/get` | Hotel | $0.0030/call |

### Jobs (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search.md) | Keyword + Country or region code + Language code + Where the account or creator is, as the platform writes it · `GET /v1/google_search/jobs/search` | Job vacancy list | $0.0020/call |

### AI Overviews (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get.md) | Question · `POST /v1/google_search/ai_overviews/get` | AI answer and sources | $0.00192/call |

### AI Mode (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get.md) | Question · `POST /v1/google_search/ai_mode/get` | AI answer and sources | $0.00372/call |

### Full results (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google SERP](https://dataxapi.com/apis/google_search/full/results/search.md) | Keyword · `GET /v1/google_search/full/results/search` | Search results page | $0.00138/call |
| [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get.md) | Question · `POST /v1/google_search/full/ai_overviews/get` | AI answer and sources | $0.00564/call |

### Link resolution (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list.md) | Redirect links to resolve · `POST /v1/google_search/links/list` | Redirect target list | $0.00018/call |

### Image search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search.md) | Image URL · `GET /v1/google_search/lens/search` | Web image list | $0.0015/call |

## [Baidu API](https://dataxapi.com/apis/baidu.md)

3 endpoints · from $0.0050

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get.md) | Question · `POST /v1/baidu/answers/get` | AI answer and sources | $0.0075/call |

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get.md) | The keyword asked about · `GET /v1/baidu/keywords/index/get` | Search index of one day | $0.0650/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Baidu search results](https://dataxapi.com/apis/baidu/results/search.md) | Keyword · `GET/POST /v1/baidu/results/search` | Search result with its position list | $0.0050/call |

## [App Store API](https://dataxapi.com/apis/app_store.md)

3 endpoints · from $0.0009

### Apps (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [App Store search](https://dataxapi.com/apis/app_store/apps/search.md) | Keyword + Country or region code · `GET /v1/app_store/apps/search` | Store app list | $0.0009/call |
| [App Store app details](https://dataxapi.com/apis/app_store/apps/get.md) | ID + Country or region code · `GET /v1/app_store/apps/get` | Store app | $0.0009/call |
| [App Store reviews](https://dataxapi.com/apis/app_store/apps/reviews/list.md) | ID + Country or region code · `GET /v1/app_store/apps/reviews/list` | App or business review list | $0.0030/call |

## [Google Play API](https://dataxapi.com/apis/google_play.md)

3 endpoints · from $0.0009

### Apps (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Google Play search](https://dataxapi.com/apis/google_play/apps/search.md) | Keyword + Country or region code · `GET /v1/google_play/apps/search` | Store app list | $0.0009/call |
| [Google Play app details](https://dataxapi.com/apis/google_play/apps/get.md) | ID + Country or region code · `GET /v1/google_play/apps/get` | Store app | $0.0009/call |
| [Google Play reviews](https://dataxapi.com/apis/google_play/apps/reviews/list.md) | ID + Country or region code + Language code · `GET /v1/google_play/apps/reviews/list` | App or business review list | $0.0030/call |

## Trustpilot API

1 endpoint · from $0.0020

### Companies (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Trustpilot reviews](https://dataxapi.com/apis/trustpilot/companies/reviews/list.md) | A website's domain, such as example.com · `GET /v1/trustpilot/companies/reviews/list` | App or business review list | $0.0020/call |

## [Airbnb API](https://dataxapi.com/apis/airbnb.md)

2 endpoints · from $0.0030

### Properties (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Airbnb listings search](https://dataxapi.com/apis/airbnb/listings/search.md) | Keyword · `GET /v1/airbnb/listings/search` | Short stay list | $0.0030/call |
| [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list.md) | ID · `GET /v1/airbnb/listings/reviews/list` | App or business review list | $0.0030/call |

## Tripadvisor API

1 endpoint · from $0.0009

### Places (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Tripadvisor reviews](https://dataxapi.com/apis/tripadvisor/places/reviews/list.md) | URL · `GET /v1/tripadvisor/places/reviews/list` | App or business review list | $0.0009/call |

## Company data API

2 endpoints · from $0.0065

### Company profiles (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Company search](https://dataxapi.com/apis/company/profiles/search.md) | Keyword · `GET /v1/company/profiles/search` | Company profile list | $0.0065/call |
| [Company data by domain](https://dataxapi.com/apis/company/profiles/get.md) | A website's domain, such as example.com · `GET /v1/company/profiles/get` | Company profile | $0.0250/call |

## [Similarweb API](https://dataxapi.com/apis/similarweb.md)

3 endpoints · from $0.0020

### Websites (3)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get.md) | A website's domain, such as example.com · `POST /v1/similarweb/sites/audience/get` | Website audience | $0.0020/call |
| [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics.md) | A website's domain, such as example.com · `GET /v1/similarweb/sites/metrics` | Estimated site visits | $0.0020/call |
| [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related.md) | A website's domain, such as example.com · `GET /v1/similarweb/sites/related` | Similar website list | $0.0020/call |

## [Ahrefs API](https://dataxapi.com/apis/ahrefs.md)

4 endpoints · from $0.0055

### Keywords (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics.md) | The keyword asked about · `GET /v1/ahrefs/keywords/metrics` | Keyword metrics | $0.0080/call |
| [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related.md) | The keyword asked about + Country or region code · `GET /v1/ahrefs/keywords/related` | Keyword idea list | $0.0055/call |

### Domains (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list.md) | A website's domain, such as example.com · `GET /v1/ahrefs/domains/backlinks/list` | Backlink list | $0.0150/call |
| [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics.md) | A website's domain, such as example.com · `GET /v1/ahrefs/domains/metrics` | Domain rating and traffic | $0.0075/call |

## [SEO data API](https://dataxapi.com/apis/seo.md)

9 endpoints · from $0.0300

### Keywords (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list.md) | Several terms in one request · `POST /v1/seo/keywords/metrics/list` | Keyword metrics list | $0.0450/call |
| [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list.md) | The keyword asked about · `GET /v1/seo/keywords/suggestions/list` | Keyword metrics list | $0.0450/call |

### Domains (6)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/anchors/list` | Backlink anchor text list | $0.0400/call |
| [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/competitors/list` | Search competitor list | $0.0300/call |
| [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list.md) | A website's domain, such as example.com + The competitor's domain · `GET /v1/seo/domains/keyword_gap/list` | Keyword compared between two sites list | $0.0350/call |
| [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/pages/list` | Page with search traffic list | $0.0450/call |
| [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/ranked_keywords/list` | Ranked organic keyword list | $0.0650/call |
| [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list.md) | A website's domain, such as example.com · `GET /v1/seo/domains/referring_domains/list` | Referring domain list | $0.0400/call |

### Backlinks (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list.md) | URL · `GET /v1/seo/backlinks/list` | Backlink list | $0.0500/call |

## [Indeed API](https://dataxapi.com/apis/indeed.md)

2 endpoints · from $0.0003

### Jobs (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search.md) | Keyword + Where the account or creator is, as the platform writes it · `GET /v1/indeed/jobs/search` | Job vacancy list | $0.0003/call |
| [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get.md) | ID · `GET /v1/indeed/jobs/get` | Job vacancy | $0.0020/call |

## Glassdoor API

1 endpoint · from $0.0030

### Jobs (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Glassdoor jobs by company](https://dataxapi.com/apis/glassdoor/jobs/search.md) | URL · `GET /v1/glassdoor/jobs/search` | Job vacancy list | $0.0030/call |

## Yelp API

1 endpoint · from $0.0003

### Places (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Yelp reviews](https://dataxapi.com/apis/yelp/places/reviews/list.md) | ID · `GET /v1/yelp/places/reviews/list` | App or business review list | $0.0003/call |

## [Zillow API](https://dataxapi.com/apis/zillow.md)

2 endpoints · from $0.0020

### Properties (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zillow property search](https://dataxapi.com/apis/zillow/listings/search.md) | Keyword · `GET /v1/zillow/listings/search` | Property listing list | $0.0030/call |
| [Zillow property details and Zestimate](https://dataxapi.com/apis/zillow/listings/get.md) | URL · `GET /v1/zillow/listings/get` | Property listing | $0.0020/call |

## [ChatGPT API](https://dataxapi.com/apis/chatgpt.md)

2 endpoints · from $0.00216

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get.md) | Question · `POST /v1/chatgpt/answers/get` | AI answer and sources | $0.00216/call |

### Full results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get.md) | Question · `POST /v1/chatgpt/full/answers/get` | AI answer and sources | $0.0027/call |

## [Gemini API](https://dataxapi.com/apis/gemini.md)

1 endpoint · from $0.0027

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Gemini answers with citations](https://dataxapi.com/apis/gemini/answers/get.md) | Question · `POST /v1/gemini/answers/get` | AI answer and sources | $0.0027/call |

## [Perplexity API](https://dataxapi.com/apis/perplexity.md)

2 endpoints · from $0.00384

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get.md) | Question · `POST /v1/perplexity/answers/get` | AI answer and sources | $0.00384/call |

### Official API (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get.md) | Question · `POST /v1/perplexity/api/answers/get` | AI answer and sources | $0.01104/call |

## [DeepSeek API](https://dataxapi.com/apis/deepseek.md)

3 endpoints · from $0.00768

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get.md) | Question · `POST /v1/deepseek/answers/get` | AI answer and sources | $0.00768/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get.md) | Question · `POST /v1/deepseek/app/answers/get` | AI answer and sources | $0.02652/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get.md) | Question · `POST /v1/deepseek/web/answers/get` | AI answer and sources | $0.02292/call |

## [Qwen API](https://dataxapi.com/apis/qwen.md)

4 endpoints · from $0.0075

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get.md) | Question · `POST /v1/qwen/answers/get` | AI answer and sources | $0.0075/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get.md) | Question · `POST /v1/qwen/app/answers/get` | AI answer and sources | $0.02292/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get.md) | Question · `POST /v1/qwen/web/answers/get` | AI answer and sources | $0.02292/call |

### Shopping (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Qwen shopping answers with product cards](https://dataxapi.com/apis/qwen/shopping/get.md) | Question · `POST /v1/qwen/shopping/get` | Shopping answer | $0.0600/call |

## [ERNIE API](https://dataxapi.com/apis/ernie.md)

4 endpoints · from $0.00252

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ERNIE web answers](https://dataxapi.com/apis/ernie/answers/get.md) | Question · `POST /v1/ernie/answers/get` | AI answer and sources | $0.00252/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ERNIE app answers](https://dataxapi.com/apis/ernie/app/answers/get.md) | Question · `POST /v1/ernie/app/answers/get` | AI answer and sources | $0.02652/call |

### Full results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ERNIE web answers (full)](https://dataxapi.com/apis/ernie/full/answers/get.md) | Question · `POST /v1/ernie/full/answers/get` | AI answer and sources | $0.0075/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [ERNIE web answers with optional screenshots](https://dataxapi.com/apis/ernie/web/answers/get.md) | Question · `POST /v1/ernie/web/answers/get` | AI answer and sources | $0.02292/call |

## [Doubao API](https://dataxapi.com/apis/doubao.md)

3 endpoints · from $0.0075

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get.md) | Question · `POST /v1/doubao/answers/get` | AI answer and sources | $0.0075/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get.md) | Question · `POST /v1/doubao/web/answers/get` | AI answer and sources | $0.02292/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get.md) | Question · `POST /v1/doubao/app/answers/get` | AI answer and sources | $0.02292/call |

## [Copilot API](https://dataxapi.com/apis/copilot.md)

1 endpoint · from $0.00498

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get.md) | Question · `POST /v1/copilot/answers/get` | AI answer and sources | $0.00498/call |

## Claude API

2 endpoints · from $0.00936

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Claude answers with web search](https://dataxapi.com/apis/claude/answers/get.md) | Question · `POST /v1/claude/answers/get` | AI answer and sources | $0.02268/call |

### Web (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Claude web answers](https://dataxapi.com/apis/claude/web/answers/get.md) | Question · `POST /v1/claude/web/answers/get` | AI answer and sources | $0.00936/call |

## [Yuanbao API](https://dataxapi.com/apis/yuanbao.md)

2 endpoints · from $0.02292

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get.md) | Question · `POST /v1/yuanbao/answers/get` | AI answer and sources | $0.02292/call |

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get.md) | Question · `POST /v1/yuanbao/app/answers/get` | AI answer and sources | $0.02292/call |

## Meta AI API

2 endpoints · from $0.0045

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Meta AI answers](https://dataxapi.com/apis/meta_ai/answers/get.md) | Question · `POST /v1/meta_ai/answers/get` | AI answer and sources | $0.0045/call |

### Full results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Meta AI web answers (full)](https://dataxapi.com/apis/meta_ai/full/answers/get.md) | Question · `POST /v1/meta_ai/full/answers/get` | AI answer and sources | $0.0045/call |

## Bing API

4 endpoints · from $0.0013

### Copilot Search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bing Copilot Search answers](https://dataxapi.com/apis/bing/copilot_search/get.md) | Question · `POST /v1/bing/copilot_search/get` | AI answer and sources | $0.00156/call |

### Full results (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bing SERP](https://dataxapi.com/apis/bing/full/results/search.md) | Keyword · `GET /v1/bing/full/results/search` | Search results page | $0.0045/call |
| [Bing Copilot Search answers (full)](https://dataxapi.com/apis/bing/full/copilot_search/get.md) | Question · `POST /v1/bing/full/copilot_search/get` | AI answer and sources | $0.00564/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bing web results](https://dataxapi.com/apis/bing/results/search.md) | Keyword · `GET /v1/bing/results/search` | Web search result list | $0.0013/call |

## Naver API

5 endpoints · from $0.00108

### AI Briefing (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Naver AI Briefing](https://dataxapi.com/apis/naver/ai_briefing/get.md) | Question · `POST /v1/naver/ai_briefing/get` | AI answer and sources | $0.00252/call |

### AI Tab (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Naver AI Tab answers](https://dataxapi.com/apis/naver/ai_tab/get.md) | Question · `POST /v1/naver/ai_tab/get` | AI answer and sources | $0.00252/call |

### Full results (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Naver AI Briefing (full)](https://dataxapi.com/apis/naver/full/ai_briefing/get.md) | Question · `POST /v1/naver/full/ai_briefing/get` | AI answer and sources | $0.00564/call |
| [Naver AI Tab answers (full)](https://dataxapi.com/apis/naver/full/ai_tab/get.md) | Question · `POST /v1/naver/full/ai_tab/get` | AI answer and sources | $0.00564/call |

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Naver search results](https://dataxapi.com/apis/naver/results/search.md) | Keyword · `GET /v1/naver/results/search` | Search results page | $0.00108/call |

## Zhipu API

1 endpoint · from $0.07608

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Zhipu AI answers](https://dataxapi.com/apis/zhipu/answers/get.md) | Question · `POST /v1/zhipu/answers/get` | AI answer and sources | $0.07608/call |

## Metaso API

1 endpoint · from $0.07608

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Metaso AI search answers](https://dataxapi.com/apis/metaso/answers/get.md) | Question · `POST /v1/metaso/answers/get` | AI answer and sources | $0.07608/call |

## Ant Afu API

1 endpoint · from $0.02652

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Ant Afu answers](https://dataxapi.com/apis/afu/answers/get.md) | Question · `POST /v1/afu/answers/get` | AI answer and sources | $0.02652/call |

## Quark API

2 endpoints · from $0.02292

### Search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Quark AI search answers](https://dataxapi.com/apis/quark/search/get.md) | Question · `POST /v1/quark/search/get` | AI answer and sources | $0.02292/call |

### Chat (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Quark chat answers](https://dataxapi.com/apis/quark/chat/get.md) | Question · `POST /v1/quark/chat/get` | AI answer and sources | $0.02292/call |

## Grok API

2 endpoints · from $0.00522

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Grok Video 1.5 Lite API](https://dataxapi.com/apis/grok/videos/generate.md) | Prompt + Reference image URLs + Aspect ratio · `POST /v1/grok/videos/generate` | Generated file | From $0.0300/second |

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Grok web answers](https://dataxapi.com/apis/grok/answers/get.md) | Question · `POST /v1/grok/answers/get` | AI answer and sources | $0.00522/call |

## Kimi API

1 endpoint · from $0.02292

### App (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Kimi app answers](https://dataxapi.com/apis/kimi/app/answers/get.md) | Question · `POST /v1/kimi/app/answers/get` | AI answer and sources | $0.02292/call |

## iFLYTEK Spark API

1 endpoint · from $0.07608

### Answers (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [iFLYTEK Spark web answers](https://dataxapi.com/apis/spark/answers/get.md) | Question · `POST /v1/spark/answers/get` | AI answer and sources | $0.07608/call |

## Bing China API

1 endpoint · from $0.02292

### AI search (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Bing China AI Search answers](https://dataxapi.com/apis/bing_cn/ai_search/get.md) | Question · `POST /v1/bing_cn/ai_search/get` | AI answer and sources | $0.02292/call |

## Yahoo API

1 endpoint · from $0.0036

### Search results (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search.md) | Keyword · `GET /v1/yahoo/results/search` | Search results page | $0.0036/call |

## AI prompt volume API

1 endpoint · from $0.0180

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get.md) | Several terms in one request · `POST /v1/ai_search/keywords/volume/get` | Monthly keyword metrics list | $0.0180/call + $0.00018/keyword |

## GPT Image API

1 endpoint · from $0.00474

### Images (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [GPT Image API](https://dataxapi.com/apis/gpt_image/images/generate.md) | Model version + Prompt · `POST /v1/gpt_image/images/generate` | Generated file | From $0.00474/image |

## Nano Banana API

1 endpoint · from $0.0336

### Images (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Nano Banana API](https://dataxapi.com/apis/nano_banana/images/generate.md) | Prompt · `POST /v1/nano_banana/images/generate` | Generated file | From $0.0336/image |

## Upwork API

1 endpoint · from $0.0030

### Jobs (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Upwork freelance project search](https://dataxapi.com/apis/upwork/jobs/search.md) | Keyword · `GET /v1/upwork/jobs/search` | Freelance project list | $0.0030/call |

## [Pinduoduo API](https://dataxapi.com/apis/pinduoduo.md)

2 endpoints · from $0.0120

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Pinduoduo product search](https://dataxapi.com/apis/pinduoduo/products/search.md) | Keyword · `GET /v1/pinduoduo/products/search` | Group-buy offer list | $0.0120/call |
| [Pinduoduo subsidy batch check](https://dataxapi.com/apis/pinduoduo/products/subsidy/list.md) | Product IDs · `POST /v1/pinduoduo/products/subsidy/list` | Subsidy status list | $0.0120/call |

## Seedream API

1 endpoint · from $0.0180

### Images (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Seedream API](https://dataxapi.com/apis/seedream/images/generate.md) | Model version + Prompt · `POST /v1/seedream/images/generate` | Generated file | From $0.0180/image |

## Seedance API

1 endpoint · from $0.03402

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Seedance API](https://dataxapi.com/apis/seedance/videos/generate.md) | Model version + Prompt · `POST /v1/seedance/videos/generate` | Generated file | From $0.03402/second |

## Wan API

1 endpoint · from $0.0500

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Wan video API](https://dataxapi.com/apis/wan/videos/generate.md) | Model version + Prompt · `POST /v1/wan/videos/generate` | Generated file | From $0.0500/second |

## Hailuo API

1 endpoint · from $0.0800

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Hailuo video API](https://dataxapi.com/apis/hailuo/videos/generate.md) | Prompt · `POST /v1/hailuo/videos/generate` | Generated file | From $0.0800/second |

## MAGI API

1 endpoint · from $0.0800

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [MAGI-2 video API](https://dataxapi.com/apis/magi/videos/generate.md) | Prompt · `POST /v1/magi/videos/generate` | Generated file | From $0.0800/second |

## PixVerse API

1 endpoint · from $0.035556

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [PixVerse API](https://dataxapi.com/apis/pixverse/videos/generate.md) | Prompt · `POST /v1/pixverse/videos/generate` | Generated file | From $0.035556/second |

## Kling API

1 endpoint · from $0.0840

### Videos (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Kling API](https://dataxapi.com/apis/kling/videos/generate.md) | Model version + Prompt · `POST /v1/kling/videos/generate` | Generated file | From $0.0840/second |

## [Semrush API](https://dataxapi.com/apis/semrush.md)

2 endpoints · from $0.0080

### Keywords (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics.md) | The keyword asked about · `GET /v1/semrush/keywords/metrics` | Keyword metrics | $0.0080/call |

### Domains (1)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics.md) | A website's domain, such as example.com · `GET /v1/semrush/domains/metrics` | Domain SEO overview | $0.0080/call |

## G2 API

2 endpoints · from $0.0020

### Products (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [G2 software alternatives](https://dataxapi.com/apis/g2/products/alternatives/list.md) | Product ID or URL · `GET /v1/g2/products/alternatives/list` | Alternative software list | $0.0020/call |
| [G2 software reviews](https://dataxapi.com/apis/g2/products/reviews/list.md) | Product ID or URL · `GET /v1/g2/products/reviews/list` | Software review list | $0.0030/call |

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/)
