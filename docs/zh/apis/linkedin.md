# LinkedIn API

13 个接口读 LinkedIn：帖子、公司、广告库。一次 $0.0008 起。不用登录 LinkedIn，不用 Cookie；失败不收费。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 广告库搜索](https://dataxapi.com/zh/apis/linkedin/ads/search.md) | 关键词 · `GET /v1/linkedin/ads/search` | 广告列表 | $0.0020/次 |
| [LinkedIn 帖子搜索](https://dataxapi.com/zh/apis/linkedin/posts/search.md) | 关键词 · `GET /v1/linkedin/posts/search` | 内容列表 | $0.0020/次 |
| [LinkedIn 职位搜索](https://dataxapi.com/zh/apis/linkedin/jobs/search.md) | 关键词 · `GET /v1/linkedin/jobs/search` | 职位列表 | $0.0008/次 |
| [LinkedIn 公司搜索](https://dataxapi.com/zh/apis/linkedin/companies/search.md) | 关键词 · `GET /v1/linkedin/companies/search` | 账号列表 | $0.0080/次 |

也叫：领英

## LinkedIn 的 13 个接口，各取什么

- [LinkedIn 广告详情](https://dataxapi.com/zh/apis/linkedin/ads/get.md)：按编号或链接取 LinkedIn 广告库里的一条广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间、展示量档位、定向的语言和地区。
- [LinkedIn 广告库搜索](https://dataxapi.com/zh/apis/linkedin/ads/search.md)：按关键词或公司名搜 LinkedIn 广告库里的广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间、展示量档位、定向的语言和地区；可限定国家。
- [LinkedIn 公司主页](https://dataxapi.com/zh/apis/linkedin/companies/get.md)：按公司的账号名或链接取 LinkedIn 公司主页：名称、简介、关注者数、员工数、行业、规模、公司类型、总部、网站。
- [LinkedIn 公司帖子](https://dataxapi.com/zh/apis/linkedin/companies/posts/list.md)：按公司的账号名或链接取 LinkedIn 公司主页上公开展示的最近帖子（最多 10 条）：编号、链接、正文、发布时间。不带作者和互动数，互动数用帖子详情取；只有这一页，不能往前翻。
- [LinkedIn 帖子详情](https://dataxapi.com/zh/apis/linkedin/posts/get.md)：按帖子编号或链接取一条 LinkedIn 帖子：正文、作者、发布时间、点赞（全部心情）数、评论数、图片。
- [LinkedIn 帖子搜索](https://dataxapi.com/zh/apis/linkedin/posts/search.md)：按搜索词找公开的 LinkedIn 帖子：正文、作者、发布时间、点赞（全部心情）数、评论数；可限定最近多久之内发布。结果来自网页搜索引擎对 LinkedIn 的收录，不是 LinkedIn 站内搜索，不保证全。
- [LinkedIn 视频字幕](https://dataxapi.com/zh/apis/linkedin/posts/transcript/get.md)：按帖子编号或链接取 LinkedIn 帖子里的视频说的话，全文。只有平台自己为视频公开了文字稿的帖子才有，多数视频没有。
- [LinkedIn 个人主页](https://dataxapi.com/zh/apis/linkedin/users/get.md)：按个人主页链接里的账号名取一个人公开的 LinkedIn 主页：姓名、头衔、简介、所在地、关注者数、人脉数、工作经历、教育经历、技能。只有主页上公开的内容，不含邮箱、电话等联系方式。
- [LinkedIn 个人帖子](https://dataxapi.com/zh/apis/linkedin/users/posts/list.md)：按个人主页链接里的账号名取这个人在 LinkedIn 上发的帖子，从新到旧：正文、发布时间、心情数、评论数、转发数、图片。一页最多 50 条，可往后翻。只给本人发的，不给他转发的别人的帖子。
- [LinkedIn 职位搜索](https://dataxapi.com/zh/apis/linkedin/jobs/search.md)：按关键词（可加地点）搜 LinkedIn 上公开的职位：职位名称、招聘公司及其主页和标志、工作地点、职位链接。一页 10 个，可往后翻。不带职位描述、薪资和发布日期。
- [LinkedIn 公司搜索](https://dataxapi.com/zh/apis/linkedin/companies/search.md)：按关键词搜 LinkedIn 公司主页，一次最多 20 家，不翻页：公司编号、账号名、名称、标志、行业、所在地。账号名可直接传给公司主页和公司帖子接口。
- [LinkedIn 帖子评论](https://dataxapi.com/zh/apis/linkedin/posts/comments/list.md)：按 LinkedIn 帖子链接取一条帖子下的评论，最多 10 条，按时间从新到旧排，不翻页。返回正文、发布时间、点赞数、回复数、是否置顶或编辑过，评论者的名字、账号名、头像和主页上的头衔。
- [领英职位详情](https://dataxapi.com/zh/apis/linkedin/jobs/get.md)：用职位编号查领英（LinkedIn）职位的公司、地点、职位说明、发布时间和申请链接。

## 接口

### 帖子 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 帖子搜索](https://dataxapi.com/zh/apis/linkedin/posts/search.md) | 关键词 · `GET /v1/linkedin/posts/search` | 内容列表 | $0.0020/次 |
| [LinkedIn 帖子详情](https://dataxapi.com/zh/apis/linkedin/posts/get.md) | 帖子编号 或 链接 · `GET /v1/linkedin/posts/get` | 内容 | $0.0020/次 |
| [LinkedIn 视频字幕](https://dataxapi.com/zh/apis/linkedin/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/linkedin/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [LinkedIn 帖子评论](https://dataxapi.com/zh/apis/linkedin/posts/comments/list.md) | 链接 · `GET /v1/linkedin/posts/comments/list` | 评论列表 | $0.0050/次 |

### 用户 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 个人主页](https://dataxapi.com/zh/apis/linkedin/users/get.md) | 用户名 或 链接 · `GET /v1/linkedin/users/get` | 账号 | $0.0040/次 |
| [LinkedIn 个人帖子](https://dataxapi.com/zh/apis/linkedin/users/posts/list.md) | 用户名 或 链接 · `GET /v1/linkedin/users/posts/list` | 内容列表 | $0.0080/次 |

### 公司 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 公司搜索](https://dataxapi.com/zh/apis/linkedin/companies/search.md) | 关键词 · `GET /v1/linkedin/companies/search` | 账号列表 | $0.0080/次 |
| [LinkedIn 公司主页](https://dataxapi.com/zh/apis/linkedin/companies/get.md) | 用户名 或 链接 · `GET /v1/linkedin/companies/get` | 账号 | $0.0020/次 |
| [LinkedIn 公司帖子](https://dataxapi.com/zh/apis/linkedin/companies/posts/list.md) | 用户名 或 链接 · `GET /v1/linkedin/companies/posts/list` | 内容列表 | $0.0020/次 |

### 广告库 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 广告库搜索](https://dataxapi.com/zh/apis/linkedin/ads/search.md) | 关键词 · `GET /v1/linkedin/ads/search` | 广告列表 | $0.0020/次 |
| [LinkedIn 广告详情](https://dataxapi.com/zh/apis/linkedin/ads/get.md) | 广告编号 或 链接 · `GET /v1/linkedin/ads/get` | 广告 | $0.0020/次 |

### 职位 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 职位搜索](https://dataxapi.com/zh/apis/linkedin/jobs/search.md) | 关键词 · `GET /v1/linkedin/jobs/search` | 职位列表 | $0.0008/次 |
| [领英职位详情](https://dataxapi.com/zh/apis/linkedin/jobs/get.md) | 编号 · `GET /v1/linkedin/jobs/get` | 招聘职位 | $0.0030/次 |

## 调用前要知道的

- **每页条数**：列表每页 8 到 50 条，各接口不同。7 个列表里有 4 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：13 个接口里有 10 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。
- **预览结构**：有 4 个接口返回的是预览结构，字段还可能调整；其余返回统一的结构，所有平台都一样。

## 调用结果不对时先看这里

- **帖子编号是 activity 编号**：linkedin.com/posts/…-activity-编号-… 和 /feed/update/urn:li:activity:编号 两种链接里都有它，都能直接传。
- **公司用账号名**：公司用主页链接里 /company/ 后面那一段。不给关注人数。
- **公司帖子：10 条，不带数**：公司帖子是它公开展示的最近几条，最多 10 条，不带作者、不带数，也没有更早的页。要心情数和评论数，按帖子再取一次详情。
- **帖子搜索搜不全**：帖子搜索走的是网页搜索引擎收录的 LinkedIn 内容，不是 LinkedIn 自己的搜索，会漏。什么都没搜到的不扣费。
- **多数视频没有文字稿**：只有 LinkedIn 随视频发布了文字稿的才取得到；其余按不存在返回，不扣费。

## 常见问题

### 通过 API 能拿到 LinkedIn 的哪些数据？

13 个接口：帖子、公司、广告库。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 LinkedIn API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/linkedin/ads/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### LinkedIn 接口的返回给 AI 用，占多少 token？

LinkedIn 的 7 个接口各取一份录制的真实返回，平台原始 JSON 合计 3.7 万 token，AI 通过 DataXAPI 的 MCP 读到的只有 8,290 token，少 77%；直接调接口拿到的 JSON 也少 41%（2026-11-06 统计）。所有平台同一套字段名，用 fields 还能只取你要的字段。

### LinkedIn API 怎么收费？

按次收费，没有订阅。一次 $0.0008 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

### 需要 LinkedIn 账号或 Cookie 吗？

不需要。你只拿一把 DataXAPI 的 Key：不用登录 LinkedIn，不用 Cookie，也不用养设备。接口只返回公开可见的数据。

### 数据是实时的吗？

每次调用都当场去 LinkedIn 取，`meta.fetched_at` 写明取到的时间。结果保留 24 小时，带同一个 `Idempotency-Key` 重试不会再扣一次。

### LinkedIn 改版了怎么办？

调用失败不管什么原因都不扣费。被暂停的接口返回 `capability_paused`，同样不扣费；`GET /v1/catalog/status` 写着现在哪些能用。

## 怎么做和常见问题

- [LinkedIn 广告库 API：按关键词或公司名查广告（2026）](https://dataxapi.com/zh/answers/linkedin-ad-library-api.md)

## 开源工具（GitHub）

- [广告库接口示例代码](https://github.com/data-x-api/ad-library-api)
- [查竞品在投什么广告](https://github.com/data-x-api/competitor-ads-finder)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/linkedin/)
