# DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法

2 种接法：在 DeepSeek Harness 里加一条 MCP 客户端，或者在既能接 MCP、又能把模型选成 DeepSeek 的客户端里，接上 DataXAPI 的 https://api.dataxapi.com/mcp；这样 DeepSeek 取的是平台此刻的公开数据，按次付费，搜一页抖音视频 $0.02。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 接法一：DeepSeek Harness

在 `$DSH_HOME/profiles/<配置名>/cordis.patch.yml` 里加一条 `@deepseek-ai/dsh-mcp-client`：`serverName` 填 `dataxapi`，`transport` 填 `streamable-http`，`url` 填地址，`headers` 里放 `Authorization: Bearer <key>`，再把 `toolCallTimeoutMs` 调到 `300000`（它默认约 60 秒）。重启或重新加载配置后生效。它还在开发者预览阶段，配置可能会变。

## 接法二：能接 MCP 的客户端里用 DeepSeek 模型

你用的客户端如果既能接远程 MCP，又能把对话模型选成 DeepSeek（能不能选、怎么选，以客户端自己的模型列表为准），就在它的 MCP 设置里加上同一个地址和请求头，对话时选 DeepSeek，问题里说“用 DataXAPI”，它就会调接口。模型的费用另算。

## 和直接问 DeepSeek 有什么不一样？

直接问，它答的是搜到的网页里写的东西；接上接口，它拿到的是平台此刻的数字：一条视频的点赞、一篇笔记的评论、一篇文章的阅读，每条带原链接和取数时间，可以核对。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“用 DataXAPI 搜抖音‘露营’最近一周点赞最多的 20 条视频，按点赞从高到低列出来”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- DeepSeek Harness：MCP 客户端

## 接着看

- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- [DataXAPI 可靠吗、靠谱吗？能自己核对的事实](is-dataxapi-reliable.md)
- [用数据接口会封我的小红书、抖音账号吗](will-data-api-get-my-account-banned.md)
- [千问办公怎么查小红书、抖音、公众号的数据？加一个连接器](qwenwork-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/deepseek-social-media-data/
