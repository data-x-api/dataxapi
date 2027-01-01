# 给 AI agent 用的社媒数据 MCP 有哪些？WorkBuddy、豆包、千问办公、扣子、Dify 都能接的那种

1 个远程地址就能接：DataXAPI 的 MCP 服务是 https://api.dataxapi.com/mcp，请求头带上你的 Key，不用部署，也不用登录任何平台账号；接上后 AI 能读抖音、小红书、公众号、视频号、微博、B 站、知乎和海外平台的公开数据，按次付费，搜一次小红书 $0.02。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 国内常用的客户端在哪里加？

每个客户端都填同一个地址和同一个请求头，只是入口不同。下面是各家文档里写的位置；每个客户端在“接入你的 AI”里有一页逐项的步骤。

| 客户端 | 在哪里加 |
| --- | --- |
| WorkBuddy | 插件 → MCP 服务器 → 配置 MCP，或者编辑 `~/.workbuddy/mcp.json` |
| 豆包桌面客户端 | 左侧“插件·技能·伙伴”（有的版本叫“技能·连接器·伙伴”）→ 右上角 + → 新建自定义插件 |
| 千问办公 | 左侧“扩展”→“连接器”→ 右上角 + 添加 → 手动填写配置 |
| 扣子（coze.cn，现名 TRAE 轻量版） | TRAE 编程轻量版首页“回到旧版”→ 资源库 → +资源 → 插件，类型选 MCP，发布后加到智能体或工作流 |
| Dify | 工具 → MCP → 添加 MCP 服务（HTTP），在自定义请求头里放 Key |
| Cherry Studio | 设置 → MCP 服务器 → 添加服务器 |
| Trae | 设置 → MCP → 添加 → 手动创建，填 JSON |
| DeepSeek Harness | 在配置文件里加一条 MCP 客户端（开发者预览） |
| Claude Code、Cursor、Codex | 一条命令 `dataxapi setup --client <名字>`，或写进各自的 MCP 配置文件 |

## 几个社媒数据 MCP 放在一起看

选之前拿同一句话各试一次：“找小红书上最近讨论‘露营灯’的 20 篇笔记，列出点赞和链接。”看三件事：能不能不改配置就找到对的工具，返回里有没有链接可以核对，跑完告不告诉你花了多少。

DataXAPI 适合国内和海外平台都要、希望只接一个地址的人。

下表 2026 年 12 月 24 日核对自各家文档，不排名次：

| MCP | 地址和登录 | 社媒能读什么 | 怎么收费 |
| --- | --- | --- | --- |
| DataXAPI | `https://api.dataxapi.com/mcp`，请求头带 Key，或 OAuth | 抖音、小红书、公众号、视频号、微博、B 站、知乎、快手，和 X、TikTok、Instagram、YouTube、Reddit 等 | 按次，$0.0003 起；找接口、看参数不收费 |
| Apify | `https://mcp.apify.com`，OAuth，或请求头带 Token | 商店里的采集程序，按平台各选一个 | 看所选程序：按结果，或按运行用量 |
| Bright Data | `https://mcp.brightdata.com/mcp`，Token 写在地址里；也能本地 `npx` 运行 | LinkedIn、Instagram、TikTok、YouTube、X、Reddit、Facebook 的现成采集 | 每月 5,000 次请求免费，之后搜索和抓取每 1,000 条 $1.5 |

## 接上以后 AI 能做什么？

AI 先用 `find` 按一句话找到要用的接口，再用 `call` 取数据。每个平台的内容、评论、账号都用同一种返回格式，所以跨平台对比时 AI 不用每家重学一遍字段；返回去掉了平台原始 JSON 里和数据无关的部分，占的 token 少。

## 让助手把三条出处一起交回来

接好 DataXAPI 后直接问：“搜露营装备。用 `xiaohongshu.notes.search`、`douyin.videos.search`、`wechat.posts.search` 各取近一周第一页，前两家按最新排。每家只交第一条的标题和原链。没有结果就把平台名留下，链接留空，不翻页。”三次合计 $0.06。

2026 年 11 月 25 日这三页分别有 19 篇笔记、7 条视频、36 篇文章。各取首行的 `title` 和 `url`，三行都有链接。要在 Python 里做同一张表，可用 `pip install -U langchain-dataxapi`，配置 `DATAXAPI_API_KEY`，把 `DataXAPIToolkit().get_tools()` 交给 LangChain 智能体，再发上面那段话。已有 MCP 的助手不用再装包。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“用 DataXAPI 搜小红书上‘露营’最多点赞的笔记，再看前 5 篇的评论在抱怨什么”。

## 助手只能发 HTTP 请求，怎么做同一份选题表？

用 [三平台 REST 示例](../integrations/workbuddy.md) 取第一页，不需要安装 MCP。只让助手写脚本，运行时从本机环境变量读取 Key。若已有 MCP 却反复要求登录，先按 [四类方案](../compare/social-media-data-mcp-servers.md) 区分平台登录和接口授权。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- WorkBuddy：MCP 使用指南
- [WorkBuddy 配置文件位置（2026-12-31 核对）](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide)
- DeepSeek Harness：MCP 客户端
- Apify：MCP 服务（2026-12-24 读）
- Apify：价格页（2026-12-24 读）
- Bright Data：MCP 的 README（2026-12-24 读）

## 接着看

- [千问办公怎么查小红书、抖音、公众号的数据？加一个连接器](qwenwork-social-media-data.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- [DataXAPI 可靠吗、靠谱吗？能自己核对的事实](is-dataxapi-reliable.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/social-media-data-mcp-for-ai-agents/
