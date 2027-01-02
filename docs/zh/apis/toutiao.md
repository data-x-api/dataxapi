# 今日头条 API

7 个接口读今日头条：帖子、用户、评论、热榜。一次 $0.0020 起。不用登录今日头条，不用 Cookie；失败不收费。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条内容搜索](https://dataxapi.com/zh/apis/toutiao/posts/search.md) | 关键词 · `GET /v1/toutiao/posts/search` | 内容列表 | $0.0300/次 |
| [今日头条账号资料](https://dataxapi.com/zh/apis/toutiao/users/get.md) | 用户编号 · `GET /v1/toutiao/users/get` | 账号 | $0.0300/次 |
| [今日头条评论](https://dataxapi.com/zh/apis/toutiao/posts/comments/list.md) | 帖子编号 · `GET /v1/toutiao/posts/comments/list` | 评论列表 | $0.0020/次 |
| [今日头条热榜](https://dataxapi.com/zh/apis/toutiao/trends/list.md) | 无需参数 · `GET /v1/toutiao/trends/list` | 热点列表 | $0.0300/次 |

也叫：Toutiao、头条号、今日头条号

## 今日头条的 7 个接口，各取什么

- [今日头条内容搜索](https://dataxapi.com/zh/apis/toutiao/posts/search.md)：按关键词搜今日头条上的文章和视频：标题、摘要、发布时间、阅读数、点赞数、评论数、作者和封面；编号可直接取详情和评论。
- [今日头条内容详情](https://dataxapi.com/zh/apis/toutiao/posts/get.md)：按编号取一篇今日头条文章、视频或微头条：全文、图片、封面、作者、发布时间，阅读、点赞、评论、分享和收藏数；视频另给播放地址和时长。
- [今日头条评论](https://dataxapi.com/zh/apis/toutiao/posts/comments/list.md)：按内容编号取一页今日头条文章、视频或微头条下的评论，按评论区的顺序：正文、评论者、点赞数、回复数、发布时间和 IP 属地；评论编号可接着取回复。
- [今日头条评论回复](https://dataxapi.com/zh/apis/toutiao/comments/replies/list.md)：按评论编号取一页今日头条评论下的回复：正文、回复者、点赞数、发布时间和 IP 属地。
- [今日头条账号资料](https://dataxapi.com/zh/apis/toutiao/users/get.md)：按账号编号取今日头条账号资料：名字、简介、头像、是否认证和认证说明、IP 属地、粉丝数、关注数、获赞总数。
- [今日头条账号作品](https://dataxapi.com/zh/apis/toutiao/users/posts/list.md)：按账号编号取一页这个账号发的文章、视频和微头条，按主页上的顺序（置顶的可能排在最前），可只看一种：全文、图片、封面、阅读、点赞、评论数、是否置顶；视频另给播放地址和时长。
- [今日头条热榜](https://dataxapi.com/zh/apis/toutiao/trends/list.md)：取今日头条热榜，一次 50 条，按榜上顺序：名次、标题、热度值、分类、标签（如解读、辟谣）、配图和链接。

## 接口

### 帖子 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条内容搜索](https://dataxapi.com/zh/apis/toutiao/posts/search.md) | 关键词 · `GET /v1/toutiao/posts/search` | 内容列表 | $0.0300/次 |
| [今日头条内容详情](https://dataxapi.com/zh/apis/toutiao/posts/get.md) | 帖子编号 · `GET /v1/toutiao/posts/get` | 内容 | $0.0300/次 |
| [今日头条评论](https://dataxapi.com/zh/apis/toutiao/posts/comments/list.md) | 帖子编号 · `GET /v1/toutiao/posts/comments/list` | 评论列表 | $0.0020/次 |

### 用户 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条账号资料](https://dataxapi.com/zh/apis/toutiao/users/get.md) | 用户编号 · `GET /v1/toutiao/users/get` | 账号 | $0.0300/次 |
| [今日头条账号作品](https://dataxapi.com/zh/apis/toutiao/users/posts/list.md) | 用户编号 · `GET /v1/toutiao/users/posts/list` | 内容列表 | $0.0300/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条评论回复](https://dataxapi.com/zh/apis/toutiao/comments/replies/list.md) | 评论编号 · `GET /v1/toutiao/comments/replies/list` | 评论列表 | $0.0300/次 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条热榜](https://dataxapi.com/zh/apis/toutiao/trends/list.md) | 无需参数 · `GET /v1/toutiao/trends/list` | 热点列表 | $0.0300/次 |

## 调用前要知道的

- **每页条数**：列表每页 5 到 50 条，各接口不同。5 个列表里有 4 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：7 个接口里有 6 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。
- **对象不存在时读起来像空结果**：今日头条评论、今日头条评论回复：对象不存在和对象下面没有东西分不出来，所以返回空结果而不是 404。
- **快照**：今日头条热榜：榜单是每 10 分钟刷新一次的快照，`meta.fetched_at` 写明是什么时候取的。

## 调用结果不对时先看这里

- **文章、视频、微头条用同一种编号**：文章、视频、微头条各有一个页面，地址是 toutiao.com/article/、/video/、/w/ 后面跟一串数字，这串数字就是编号。内容详情和评论都收这个编号，不用分是哪一种。
- **账号编号是主页链接里的数字**：账号用主页链接 toutiao.com/c/user/ 后面的那串数字。有的主页链接里是 MS4w 开头的一长串，这种不收；作者的编号从搜索结果、内容详情或评论里拿。
- **搜索给的是摘要**：搜索结果里的 text 是搜索页显示的摘要，每页约 8 条；要全文，拿结果的 id 去调内容详情。
- **账号 1 万以上的数是约数**：账号的粉丝、关注、获赞在 1 万以上时是主页显示的约数（“2537万”给 25,370,000），会标在 approximate 里。内容的阅读、点赞、评论数照平台给的数，不是约数；账号作品列表里的微头条不给阅读数。
- **评论和回复分两步取**：评论接口给一级评论，每页 20 条，每条带回复数；某条评论下的回复，用评论回复接口按这条评论的 id 取。

## 常见问题

### 通过 API 能拿到今日头条的哪些数据？

7 个接口：帖子、用户、评论、热榜。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用今日头条 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/toutiao/posts/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 今日头条 API 怎么收费？

按次收费，没有订阅。一次 $0.0020 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

### 需要今日头条账号或 Cookie 吗？

不需要。你只拿一把 DataXAPI 的 Key：不用登录今日头条，不用 Cookie，也不用养设备。接口只返回公开可见的数据。

### 数据是实时的吗？

每次调用都当场去今日头条取，`meta.fetched_at` 写明取到的时间。今日头条热榜：榜单是每 10 分钟刷新一次的快照。结果保留 24 小时，带同一个 `Idempotency-Key` 重试不会再扣一次。

### 今日头条改版了怎么办？

调用失败不管什么原因都不扣费。被暂停的接口返回 `capability_paused`，同样不扣费；`GET /v1/catalog/status` 写着现在哪些能用。

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/toutiao/)
