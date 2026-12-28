# Instagram API

21 个接口读 Instagram：帖子、话题、用户、评论。一次 $0.0011 起。不用登录 Instagram，不用 Cookie；失败不收费。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 用户搜索](https://dataxapi.com/zh/apis/instagram/users/search.md) | 关键词 · `GET /v1/instagram/users/search` | 账号列表 | $0.0040/次 |
| [Instagram Reels 搜索](https://dataxapi.com/zh/apis/instagram/reels/search.md) | 关键词 · `GET /v1/instagram/reels/search` | 内容列表 | $0.0020/次 |
| [Instagram 视频字幕](https://dataxapi.com/zh/apis/instagram/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [Instagram 地点详情](https://dataxapi.com/zh/apis/instagram/locations/get.md) | 编号 或 链接 · `GET /v1/instagram/locations/get` | 话题 | $0.0020/次 |

## Instagram 的 21 个接口，各取什么

- [Instagram 评论回复](https://dataxapi.com/zh/apis/instagram/comments/replies/list.md)：按评论编号和它所在的帖子短码取一页回复：正文、回复者、发布时间。
- [Instagram 话题帖子](https://dataxapi.com/zh/apis/instagram/hashtags/posts/list.md)：按话题名取一页带这个话题的 Instagram 帖子，每页约 15 条，新帖和较早的热帖都有：文案、作者编号、点赞评论数、发布时间、图片。
- [Instagram 帖子评论](https://dataxapi.com/zh/apis/instagram/posts/comments/list.md)：按帖子短码或链接取一页 Instagram 评论，每页约 15 条，最新在前：正文、评论者、点赞数、发布时间。
- [Instagram 帖子详情](https://dataxapi.com/zh/apis/instagram/posts/get.md)：按帖子短码或链接取一条 Instagram 帖子或 Reel：文案、作者、点赞评论播放数、图片和视频地址。
- [Instagram 视频字幕](https://dataxapi.com/zh/apis/instagram/posts/transcript/get.md)：按帖子短码或链接取 Instagram Reel 或视频帖里说的话，全文；只支持两分钟以内的视频。
- [Instagram 用户资料](https://dataxapi.com/zh/apis/instagram/users/get.md)：按账号名取 Instagram 用户资料：显示名、简介、粉丝数、关注数、是否认证、是否私密，主页上的网站和链接。
- [Instagram 用户帖子](https://dataxapi.com/zh/apis/instagram/users/posts/list.md)：按账号名取一页 Instagram 用户发布的帖子，每页 12 条，可只要 Reels：文案、点赞评论播放数、发布时间、图片和视频地址，联名帖的其他作者。
- [Instagram 用户搜索](https://dataxapi.com/zh/apis/instagram/users/search.md)：按关键词搜索 Instagram 账号，一次约 50 个，不翻页：账号名、显示名、头像、是否认证、是否私密。
- [Instagram Reels 搜索](https://dataxapi.com/zh/apis/instagram/reels/search.md)：按关键词搜 Instagram Reels 短视频，一次约 10 条，不翻页：文案、点赞数、评论数、发布时间、时长、封面、话题标签和作者账号名。
- [Instagram 用户被标记的帖子](https://dataxapi.com/zh/apis/instagram/users/tagged_posts/list.md)：按账号名取一页别人发的、标记（@ 圈出）了这个 Instagram 账号的帖子，即主页上“被标记”一栏：文案、发帖人、点赞评论数、Reels 的播放数和时长、发布时间、话题标签。一页约 20 条，可往后翻。
- [Instagram 用户快拍](https://dataxapi.com/zh/apis/instagram/users/stories/list.md)：按账号名取一个 Instagram 账号现在挂着的全部快拍（Stories），一次给全：发布时间、图片、视频地址和时长。快拍 24 小时后消失，没有文案和互动数。
- [Instagram 帖子点赞用户](https://dataxapi.com/zh/apis/instagram/posts/likers/list.md)：按帖子短码或链接取给一条 Instagram 帖子点过赞的账号，一次最多约 2000 个，不翻页：账号名、显示名、头像、是否认证、是否私密。
- [Instagram 相似账号](https://dataxapi.com/zh/apis/instagram/users/related.md)：按账号名取 Instagram 推荐的相似账号，一次约 50 个，不翻页：账号名、显示名、头像、是否认证、是否私密。
- [Instagram 粉丝列表](https://dataxapi.com/zh/apis/instagram/users/followers/list.md)：按账号名取关注这个 Instagram 账号的一部分账号，一次约 50 个，不翻页，取不到全部粉丝：账号名、显示名、头像、是否认证、是否私密。给哪些粉丝由 Instagram 决定。
- [Instagram 关注列表](https://dataxapi.com/zh/apis/instagram/users/following/list.md)：按账号名取这个 Instagram 账号关注的账号，一次给出，不翻页（实测关注 91 个的给全了 91 个，另一个给了 196 个）：账号名、显示名、头像、是否认证、是否私密。
- [Instagram 地点详情](https://dataxapi.com/zh/apis/instagram/locations/get.md)：按地点编号或地点页链接取一个 Instagram 地点（地点页，汇集了标记在这里的帖子）：名称、类别、经纬度、标记在这里的帖子数。
- [Instagram 地点下的帖子](https://dataxapi.com/zh/apis/instagram/locations/posts/list.md)：按地点编号或地点页链接取一页标记在这个 Instagram 地点的帖子，可按热门或最新排：文案、发帖人、点赞评论数、发布时间、图片、Reels 视频地址、话题标签、帖子标记的具体地点。最新排一页约 60 条，热门约 25 条，可往后翻。
- [Instagram 视频和图片下载地址](https://dataxapi.com/zh/apis/instagram/posts/media/get.md)：给一条 Instagram 帖子或 Reel 的短码或链接，返回它的全部文件地址：视频和它的封面图，多图帖里的每张图片和每段视频（按顺序编号），带宽高和过期时间；过期了再调一次即可。
- [Instagram 话题帖子搜索（按时间）](https://dataxapi.com/zh/apis/instagram/hashtags/search.md)：按话题搜 Instagram 帖子和 Reels，可只看最近一天、一周、一月或一年：文案、作者、点赞和评论数。
- [Instagram 账号注册时间和改名次数](https://dataxapi.com/zh/apis/instagram/users/history/get.md)：用用户名查 Instagram 账号是哪年哪月注册的、所在国家，以及改过几次名。
- [Instagram 批量账号资料](https://dataxapi.com/zh/apis/instagram/users/batch/get.md)：一次查最多 20 个账号，逐个标明结果。只按成功的不同账号收费，有单次最低价。部分资料可能沿用两小时内的记录。

## 接口

### 帖子 (5)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 帖子详情](https://dataxapi.com/zh/apis/instagram/posts/get.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/get` | 内容 | $0.0020/次 |
| [Instagram 视频和图片下载地址](https://dataxapi.com/zh/apis/instagram/posts/media/get.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/media/get` | 视频和图片文件 | $0.0020/次 |
| [Instagram 视频字幕](https://dataxapi.com/zh/apis/instagram/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [Instagram 帖子评论](https://dataxapi.com/zh/apis/instagram/posts/comments/list.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/comments/list` | 评论列表 | $0.0020/次 |
| [Instagram 帖子点赞用户](https://dataxapi.com/zh/apis/instagram/posts/likers/list.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/likers/list` | 账号列表 | $0.0020/次 |

### 话题 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 话题帖子搜索（按时间）](https://dataxapi.com/zh/apis/instagram/hashtags/search.md) | 关键词 · `GET /v1/instagram/hashtags/search` | 内容列表 | $0.0025/次 |
| [Instagram 话题帖子](https://dataxapi.com/zh/apis/instagram/hashtags/posts/list.md) | 编号 · `GET /v1/instagram/hashtags/posts/list` | 内容列表 | $0.0020/次 |

### 用户 (10)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 用户搜索](https://dataxapi.com/zh/apis/instagram/users/search.md) | 关键词 · `GET /v1/instagram/users/search` | 账号列表 | $0.0040/次 |
| [Instagram 批量账号资料](https://dataxapi.com/zh/apis/instagram/users/batch/get.md) | 一次查多个编号 · `POST /v1/instagram/users/batch/get` | 账号 | $0.00115/条，每次最低 $0.0015 |
| [Instagram 用户资料](https://dataxapi.com/zh/apis/instagram/users/get.md) | 用户名 · `GET /v1/instagram/users/get` | 账号 | $0.0011/次 |
| [Instagram 账号注册时间和改名次数](https://dataxapi.com/zh/apis/instagram/users/history/get.md) | 用户名 · `GET /v1/instagram/users/history/get` | 账号注册与改名信息 | $0.0015/次 |
| [Instagram 粉丝列表](https://dataxapi.com/zh/apis/instagram/users/followers/list.md) | 用户名 · `GET /v1/instagram/users/followers/list` | 账号列表 | $0.0030/次 |
| [Instagram 关注列表](https://dataxapi.com/zh/apis/instagram/users/following/list.md) | 用户名 · `GET /v1/instagram/users/following/list` | 账号列表 | $0.0030/次 |
| [Instagram 用户帖子](https://dataxapi.com/zh/apis/instagram/users/posts/list.md) | 用户名 · `GET /v1/instagram/users/posts/list` | 内容列表 | $0.0020/次 |
| [Instagram 相似账号](https://dataxapi.com/zh/apis/instagram/users/related.md) | 用户名 · `GET /v1/instagram/users/related` | 账号列表 | $0.0030/次 |
| [Instagram 用户快拍](https://dataxapi.com/zh/apis/instagram/users/stories/list.md) | 用户名 · `GET /v1/instagram/users/stories/list` | 内容列表 | $0.0040/次 |
| [Instagram 用户被标记的帖子](https://dataxapi.com/zh/apis/instagram/users/tagged_posts/list.md) | 用户名 · `GET /v1/instagram/users/tagged_posts/list` | 内容列表 | $0.0030/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 评论回复](https://dataxapi.com/zh/apis/instagram/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/instagram/comments/replies/list` | 评论列表 | $0.0020/次 |

### 短视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram Reels 搜索](https://dataxapi.com/zh/apis/instagram/reels/search.md) | 关键词 · `GET /v1/instagram/reels/search` | 内容列表 | $0.0020/次 |

### 地点 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 地点详情](https://dataxapi.com/zh/apis/instagram/locations/get.md) | 编号 或 链接 · `GET /v1/instagram/locations/get` | 话题 | $0.0020/次 |
| [Instagram 地点下的帖子](https://dataxapi.com/zh/apis/instagram/locations/posts/list.md) | 编号 或 链接 · `GET /v1/instagram/locations/posts/list` | 内容列表 | $0.0020/次 |

## 调用前要知道的

- **每页条数**：列表每页 1 到 2000 条，各接口不同。14 个列表里有 7 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：21 个接口里有 20 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。
- **对象不存在时读起来像空结果**：Instagram 用户帖子：对象不存在和对象下面没有东西分不出来，所以返回空结果而不是 404。

## 调用结果不对时先看这里

- **帖子用短码**：帖子和 Reel 用短码，就是链接里 /p/ 或 /reel/ 后面那一段。取评论回复要带评论编号和这个短码。
- **账号用账号名**：用户资料和用户帖子用不带 @ 的账号名。用户资料不给帖子数。
- **账号名不存在时**：取全部帖子时，不存在的账号名返回空列表；只取 Reels 时返回出错，不扣费。
- **评论的字段少**：评论和回复不带评论者的昵称，也不写在哪条帖子下；回复没有点赞数。
- **转文字限两分钟**：超过两分钟的视频按参数不合法拒绝；没人说话的 Reel 按不存在返回。两种都不扣费。

## 常见问题

### 通过 API 能拿到 Instagram 的哪些数据？

21 个接口：帖子、话题、用户、评论。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Instagram API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/instagram/comments/replies/list`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Instagram 接口的返回给 AI 用，占多少 token？

Instagram 的 8 个接口各取一份录制的真实返回，平台原始 JSON 合计 54.4 万 token，AI 通过 DataXAPI 的 MCP 读到的只有 1.3 万 token，少 98%；直接调接口拿到的 JSON 也少 89%（2026-11-06 统计）。所有平台同一套字段名，用 fields 还能只取你要的字段。

### Instagram API 怎么收费？

按次收费，没有订阅。一次 $0.0011 起，每个接口的页面写明自己的价格。有 1 个接口按返回的条数计费，每次有最低和最高。拿到数据才扣费，失败不收。

### 需要 Instagram 账号或 Cookie 吗？

不需要。你只拿一把 DataXAPI 的 Key：不用登录 Instagram，不用 Cookie，也不用养设备。接口只返回公开可见的数据。

### 数据是实时的吗？

每次调用都当场去 Instagram 取，`meta.fetched_at` 写明取到的时间。结果保留 24 小时，带同一个 `Idempotency-Key` 重试不会再扣一次。

### Instagram 改版了怎么办？

调用失败不管什么原因都不扣费。被暂停的接口返回 `capability_paused`，同样不扣费；`GET /v1/catalog/status` 写着现在哪些能用。

## 开源工具（GitHub）

- [接口示例代码](https://github.com/data-x-api/instagram-api)
- [按关键词批量导出帖子和评论](https://github.com/data-x-api/social-media-export)
- [同行早报：每天盯账号和关键词](https://github.com/data-x-api/social-media-monitor)
- [找低粉爆款](https://github.com/data-x-api/viral-video-finder)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/instagram/)
