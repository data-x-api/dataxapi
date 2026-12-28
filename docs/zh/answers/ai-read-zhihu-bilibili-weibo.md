# 怎么让 AI 读知乎、B 站、微博

1 句带 Key 的话接好三个平台：贴进 Claude Code、Cursor 或 Codex，agent 自己接上 DataXAPI 的 MCP，之后你一问，它就去搜知乎、B 站、微博，每次 $0.002，不用你的账号和 Cookie。DataXAPI 有十几个知乎接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排 | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 / 次 |
| 按问题编号或链接取该知乎问题下排在最前的 20 条回答：正文、作者、赞同数、评论数、收藏数 | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 / 次 |
| 按回答编号取一页知乎评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按微博编号取一条微博：全文（长微博也是全文）、作者、点赞、评论、转发、阅读数（视频微博是播放数）、图片、话题、IP 属地 | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 用 MCP 接

把这句贴给 agent：“读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。”

或者在终端跑 `npx dataxapi setup`，它替这几个客户端写好配置，并装上基础技能。它不写入 Key，Key 放进环境变量 `DATAXAPI_API_KEY`。

## 或者装 Skill

每个平台有一个 Skill，列出接口、价格和调用方法：“帮我从 https://dataxapi.com/skills/dataxapi-zhihu.zip 装上 DataXAPI 技能 dataxapi-zhihu。”另外两个平台，两处都换成 `dataxapi-bilibili`、`dataxapi-weibo`。Skill 本身不收费，调用按次付费，要先接好上面这一步，要一把 Key。

## 可以这样问，大概多少钱

找接口、看参数都不花钱，只有 `call` 扣费，agent 调用前能看到价格。给它单独一把设了上限的 Key。

| 问 | 调用 | 合计 |
| --- | --- | --- |
| “在知乎搜咖啡机推荐，读其中 3 个问题的回答，告诉我大家的共识是什么。” | 4 × $0.002 | $0.008 |
| “找 B 站播放高的机械键盘视频，告诉我前 5 条的评论区在吐槽什么。” | 6 × $0.002 | $0.012 |
| “在微博搜这个品牌，翻 3 页，读 5 条长微博的全文，把大家说的归类。” | 8 × $0.002 | $0.016 |

## 知乎自己的 MCP

知乎数据开放平台有自己的 MCP。它的文档（2026-11-04 读取）写着，在 Codex、WorkBuddy、Claude Code、Cursor 等客户端里能搜知乎和全网、看热榜、用知乎直答，要用平台个人中心生成的 Access Secret。DataXAPI 给回答全文、评论和作者，同一把 Key 还能读 B 站、微博。

## 能读什么，不能读什么

知乎：`zhihu.posts.search` 搜回答和文章，`zhihu.questions.answers.list` 取问题前 20 条回答，`zhihu.answers.comments.list` 取评论。回答往往很长，`view=compact` 把每条正文截到 500 字符，AI 只是筛选时可以用。

B 站：`bilibili.videos.search` 给标题、UP 主、播放、点赞、收藏和评论数，`bilibili.videos.comments.list` 取评论。加 `view=full` 还有弹幕数 `ext.danmaku`。

微博：`weibo.posts.search` 新的在前，长微博是截短的；全文用 `weibo.posts.get`。三个平台都只读公开数据，不能发布、点赞、评论。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 知乎内容搜索，$0.002 / 次
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# 知乎问题回答，$0.002 / 次
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# 知乎回答评论，$0.002 / 次
npx dataxapi call zhihu.answers.comments.list 'id=2509154330'

# 知乎内容搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`zhihu.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 2026家用全自动咖啡机横测：咖博士H3、飞利浦新5系Ultra… | 搬… | 224 | 3 | 2026-03-03 08:11 |
| 2026年（10月）咖啡机选购指南：附上闭眼入手的TOP10推荐… | 胡… | 420 | 1 | 2025-01-11 03:24 |
| 2026年（10月）公认最建议买的10咖啡机推荐（3000元、4… | 胡… | 107 | 2 | 2026-01-13 06:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [知乎数据开放平台：首页](https://developer.zhihu.com/)
- [知乎数据开放平台：知乎 MCP](https://developer.zhihu.com/docs?key=unified_mcp)

## 接着看

- [知乎 MCP：在 Claude、Cursor 里查知乎问答](zhihu-mcp.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](social-listening-api-china.md)
- [知乎数据接口有哪些？问题、回答、评论怎么取](zhihu-data-apis.md)
- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](one-key-china-social-data-api.md)
- [知乎爬虫爬不了了怎么办](zhihu-scraper-not-working.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/ai-read-zhihu-bilibili-weibo/
