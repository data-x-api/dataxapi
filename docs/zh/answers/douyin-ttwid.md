# 抖音 ttwid 是什么

截至 2026 年，ttwid 是抖音网页版上的一个 Cookie。我们没有查到抖音的公开说明，开源项目 f2 说它是请求必带的，并和 msToken 放在一起管理。用数据接口不用取、也不用存它：给链接或关键词就行，一条视频详情 $0.002。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么会遇到

在抖音请求的 Cookie 头里，或者配置自己跑的工具时，会看到它。DouyinLiveRecorder 的抖音请求就带着它；f2 是从返回的 Cookie 里读它，检查不通过时提示你更新配置。它常和 `msToken`、`a_bogus` 一起出现，那是另外两样东西。它怎么取，这里不讲。

## 不想管它怎么办

带上 Key 和接口列出的参数：`douyin.videos.get` 传 `url`，每次 $0.002；`douyin.videos.comments.list` 传 `url`，一页 $0.002；`douyin.videos.search` 传 `query`，一页 $0.02。不用你的 Cookie。按链接读 500 条视频是 $1，失败不收费。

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

- f2（开源项目）：抖音工具代码
- DouyinLiveRecorder：请求头

## 接着看

- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音评论怎么批量导出，挖用户需求](export-douyin-comments-user-needs.md)
- [抖音数据怎么导出？](export-douyin-data.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-ttwid/
