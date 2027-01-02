# 官方开放平台和第三方数据接口怎么选？抖音、小红书、快手、B站、微博、公众号各能取什么

看你要谁的数据：官方开放平台给的是授权你应用的那个用户自己的数据，适合做给这些用户登录使用的应用；要读别人的公开内容，比如按关键词搜视频和笔记、取任一作品的评论、任一账号的作品，用第三方数据接口。用 DataXAPI，一把 Key 读 90 多个平台，抖音搜一页视频 $0.02，不用平台账号和授权。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-11-20，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两者差在哪？

按能读谁的数据、要不要账号、花费、维护和风险比。

| 比较项 | 官方开放平台 | 第三方数据接口（DataXAPI） |
| --- | --- | --- |
| 能读谁的数据 | 授权你应用的用户自己的 | 公开内容：任一作品、评论、账号，按关键词搜 |
| 账号和登录 | 注册开发者、建应用，有的要企业资质；权限要审核，用户逐个授权 | 一把 Key，不用平台账号，也不用用户授权 |
| 花费 | 按各平台的规则，部分接口收费（如微博的商业数据 API） | 按次付费，每个接口页写着价格，失败不收费 |
| 维护 | 每个平台一套签名、授权和字段，跟着各自的版本调整 | 各平台同一种格式：作者在 `author`，互动数在 `metrics`，翻页用 `page.next_cursor` |
| 风险 | 要守平台的权限和频次规定，超出可能被限制 | 只读公开数据，不能发布，不用你的账号 |

## 各平台的开放平台给什么？

下表是各平台自己的文档在 2026-11-20 写的；DataXAPI 一列是能读别人公开内容的对应接口。

| 平台 | 官方开放平台给什么 | 按关键词搜别人的内容 | DataXAPI |
| --- | --- | --- | --- |
| 抖音 | 授权用户自己的视频、粉丝等数据 | 要单独开通“抖音视频垂搜（对外）”权限 | `douyin.videos.search`，一页 $0.02 |
| 小红书 | 目前只开放 `basic_info`（昵称、头像、性别、地区），读笔记的权限写着规划中 | 没有 | `xiaohongshu.notes.search`，一页 $0.02 |
| 快手 | 资质认证后，读授权用户自己的视频，一页最多 200 条 | 文档里没有 | `kuaishou.videos.search`，一页 $0.02 |
| B 站 | 授权用户自己的资料、视频、专栏、直播间、店铺等 | 权限列表里没有 | `bilibili.videos.search`，一页 $0.002 |
| 微博 | 普通接口围绕授权用户，`comments/show` 只返回授权用户的评论 | 在商业数据 API 里，面向企业、部分收费 | `weibo.posts.search`，一页 $0.002 |
| 公众号 | 只能用你自己运营或授权的号的凭证 | 没有 | `wechat.posts.search`，一页 $0.02 |

## 怎么选？

做给平台用户登录使用的应用，要管理他们自己的内容和数据：用官方开放平台。要读别人的公开内容做研究、监测、选题、竞品分析，或者接给 AI：用数据接口。两者可以一起用：自己的号走官方，别人的公开数据走接口。

## 一次真实调用长什么样？

`douyin.videos.search` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。开放平台要单独开通权限的关键词搜索，这里一把 Key 就能调；每条视频的编号在 `id`，点赞、评论、转发、收藏在 `metrics`。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读，换成你自己的 Key 就能跑。

## 第三方数据接口能读到私密数据吗？

不能。DataXAPI 只读公开数据，不能发布；你自己号的后台数据，在各平台的官方后台看。

## 用数据接口要平台账号或用户授权吗？

不要。只带 DataXAPI 的 Key，放在请求头 `Authorization: Bearer <key>`；接进 Claude、ChatGPT 这类 AI 客户端时用 MCP，地址是 `https://api.dataxapi.com/mcp`。

## 数据是实时的吗？

按编号、关键词、账号的调用都在调用时现取，每个返回带 `meta.fetched_at`，写着这份数据是什么时候取的。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 快手视频搜索，$0.02 / 次
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/douyin/videos/search" \
  --data-urlencode "query=露营" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`douyin.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-20。

- [抖音开放平台：视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)
- [小红书开放平台：授权范围](https://openaccount.xiaohongshu.com/docs/scope)
- [快手开放平台：查询用户视频](https://open.kuaishou.com/platformDocs/openAbility/contentManagement/searchForVideos)
- [B 站开放平台：权限列表](https://member.bilibili.com/arcopen/user/config/scopetype)
- [微博开放平台：comments/show](https://open.weibo.com/wiki/2/comments/show)
- [微博开放平台：商业数据 API](https://open.weibo.com/wiki/%E5%95%86%E4%B8%9A%E6%95%B0%E6%8D%AEAPI)
- [微信公众号官方文档](https://developers.weixin.qq.com/doc/subscription/guide/)

## 接着看

- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](../answers/one-key-china-social-data-api.md)
- [社媒数据接口给 AI 用要多少 token？每个接口逐个实测](../answers/social-media-api-token-benchmark.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](../answers/api-response-too-many-tokens.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](../answers/dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](../answers/deepseek-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/official-open-platform-vs-data-api/
