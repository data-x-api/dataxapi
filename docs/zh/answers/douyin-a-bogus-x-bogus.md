# 抖音 a_bogus 和 x-bogus 是什么

它们是抖音网页版请求上带的签名参数。我们没有查到抖音的公开说明，开源项目把它们当作请求要带的值。用数据接口两个都不用管：你给视频链接、关键词或账号就行，取一条视频详情 $0.002。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么会遇到

在浏览器的网络面板里看抖音请求，或者自己的工具突然取不到数据时，会碰到它们。MediaCrawler 现在的抖音请求带的是 `a_bogus`，f2 项目里两个都有相关代码，所以教程里哪个名字都可能见到。它们怎么算，这里不讲。

## 不想管它们怎么办

每件事一次调用。按链接取视频：`douyin.videos.get`，$0.002。取评论：`douyin.videos.comments.list`，一页 $0.002。搜索：`douyin.videos.search`，一页 $0.02。取账号的视频：`douyin.users.videos.list`，一页 $0.002。这些都不要你提供签名、账号或 Cookie。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频详情，$0.002 / 次
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/douyin/videos/get" \
  --data-urlencode "id=7694940173372575014" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`douyin.videos.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 女孩平移灯光扫过模型，那些身影也似“活”了过来……网友：不知不觉… |
| 作者 | 央… |
| 赞 | 171,024 |
| 评论 | 111 |
| 分享 | 6,934 |
| 发布时间 (UTC) | 2026-10-10 07:37 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- MediaCrawler：抖音请求参数
- MediaCrawler：抖音辅助函数
- f2（开源项目）：抖音工具代码

## 接着看

- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音评论怎么批量导出，挖用户需求](export-douyin-comments-user-needs.md)
- [抖音数据怎么导出？](export-douyin-data.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-a-bogus-x-bogus/
