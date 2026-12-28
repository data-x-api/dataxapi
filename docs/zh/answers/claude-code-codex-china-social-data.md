# 在 Claude Code、Codex 里怎么取抖音、公众号、小红书数据？

接上 DataXAPI 的 MCP：把带 Key 的一句话贴给 Claude Code 或 Codex，它自己接好；之后用大白话让它取，500 多个接口一把 Key。抖音视频搜索一页 $0.02，公众号文章列表一页 $0.02。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论 | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么接

把这句贴进 Claude Code 或 Codex：“读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。”

或者在终端跑 `npx dataxapi setup`，它写好配置并装上基础技能。它不写入 Key，Key 放进环境变量 `DATAXAPI_API_KEY`。

| 客户端 | 配置写在哪 |
| --- | --- |
| Claude Code | `~/.claude.json` |
| Codex | `~/.codex/config.toml` |

## 可以这样让它取

直接说要什么，它自己找接口、看价格再调用。

| 你说 | 它调的接口 |
| --- | --- |
| 搜抖音最近一周的“露营”视频，把点赞最多的 20 条写进 CSV | `douyin.videos.search` |
| 这个公众号最近 30 篇文章的标题和阅读数，存成表 | `wechat_mp.accounts.articles.list`、`wechat_mp.articles.metrics` |
| 小红书上测评防晒霜的笔记，前 5 篇的评论区在吐槽什么 | `xiaohongshu.notes.search`、`xiaohongshu.notes.comments.list` |
| 写个脚本，每天把这 10 个抖音号的新视频存进数据库 | `douyin.users.videos.list` |

## 贴两条链接，先判断值不值得读完

把一篇公众号文章和一条小红书笔记的公开链接发给编程助手：“用 DataXAPI 的 `wechat_mp.articles.get` 和 `xiaohongshu.notes.get` 各查一次，链接填 `url`。只显示标题、正文前 80 字和原链，等我选，不查评论。”这两次共 $0.04，缩短显示只节省上下文。

把两份实测返回按这个要求排成两行，公众号那行是 11 月 27 日的“8点1氪”早报，正文 6,633 字。笔记那行是 12 月 24 日的“一平米阳台排四茬”，正文 1,088 字。两行都能从 `url` 回到原文。没有正文时只交标题和链接，先请你核对链接，不续写摘要。

## 为什么不会把上下文塞满？

写代码的 agent 上下文最金贵。AI 通过 DataXAPI 读到的比平台原始 JSON 少 95% 的 token，一页 7 条抖音搜索结果 1,622 token，原始 JSON 是 18.7 万 token。所有平台同一套字段名，它写的解析代码换平台也能用。

## 花钱怎么控制？

找接口、看参数和价格都不花钱，只有 `call` 按次扣费，失败不收费。给 agent 单独一把设了金额上限的 Key；写脚本时用 `X-Max-Price` 限定一次最多花多少，同一个 `Idempotency-Key` 24 小时内不重复扣费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

# 微信公众号文章互动数据，$0.02 / 次
npx dataxapi call wechat_mp.articles.metrics 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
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

## 接着看

- [千问办公怎么查小红书、抖音、公众号的数据？加一个连接器](qwenwork-social-media-data.md)
- [给 AI agent 用的社媒数据 MCP 有哪些？WorkBuddy、豆包、千问办公、扣子、Dify 都能接的那种](social-media-data-mcp-for-ai-agents.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/claude-code-codex-china-social-data/
