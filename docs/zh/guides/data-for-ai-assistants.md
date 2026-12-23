# 给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少

四个都能接，接一次，以后用中文说要什么就行。它们连的是同一个地址 `https://api.dataxapi.com/mcp`，任务那段话也一字不用改，只有配置写法不同。下面这份“便携咖啡机竞品日报”取小红书一页、抖音一页、公众号一页，数据部分 $0.06，在哪个助手里都一样；模型的钱由各家另算。每个工作日做一份，一个月（22 天）的数据费 $1.32。

核对日期：2026-12-23。Claude Code 和 Cursor 里整段任务真跑过，结果在下面；DeepSeek Harness 只验证了插件能连上、能列出 5 个工具；WorkBuddy 的步骤照 2026 年 11 月读到的官方文档写，整段任务没有在它里面跑。

## 第一步：把数据接进去

先在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-ai-assistants)建一把 Key，给它设每日上限。新账户免费试用最多 333 次、共 $0.10，不用绑卡，够做一份日报。

然后挑你在用的那个：

**Claude Code**：项目目录里放 `.mcp.json`，Key 从环境变量读，不写进文件：

```json
{
  "mcpServers": {
    "dataxapi": {
      "type": "http",
      "url": "https://api.dataxapi.com/mcp",
      "headers": { "Authorization": "Bearer ${DATAXAPI_API_KEY}" }
    }
  }
}
```

**Cursor**：项目目录里放 `.cursor/mcp.json`，注意变量写法多一个 `env:`：

```json
{
  "mcpServers": {
    "dataxapi": {
      "url": "https://api.dataxapi.com/mcp",
      "headers": { "Authorization": "Bearer ${env:DATAXAPI_API_KEY}" }
    }
  }
}
```

两个都要先设好环境变量，再从同一个终端启动：`export DATAXAPI_API_KEY=你的Key`。

**DeepSeek Harness**：装插件，`web` 换成你在用的配置名：

```bash
dsh plugin --profile web add @dataxapi/dsh
export DATAXAPI_API_KEY=你的Key
dsh web
```

**WorkBuddy**：插件 → MCP 服务器 → 配置 MCP，在 `mcpServers` 下面加一项。一直连不上就把 `type` 改成 `http` 再试：

```json
{
  "mcpServers": {
    "dataxapi": {
      "type": "streamableHttp",
      "url": "https://api.dataxapi.com/mcp",
      "headers": { "Authorization": "Bearer 你的Key" }
    }
  }
}
```

接好后先说一句：“列出 DataXAPI 的工具，再查一下我的余额。”应该看到 `find`、`describe`、`call`、`read_more`、`account` 五个。只有 `call` 会扣费。

## 第二步：把这段话发给它

```text
用 DataXAPI 做一份「便携咖啡机」竞品日报：
1. 小红书搜「便携咖啡机」，按点赞最多排，取一页；抖音搜同一个词，按点赞最多排，取一页；再取公众号「36氪」（gh_240fbf8b33e4）最近一页文章。
2. 先用免费的 describe 核对参数和单价，报出总价上限；总价不超过 0.06 美元就直接做，每个接口只调一次，不翻页，出错不重试。
3. 写成 日报.md：小红书和抖音各列点赞前 5（标题、点赞、链接），公众号列最近 5 篇（标题、日期、链接），最后用三句话说大家在夸什么、抱怨什么。
4. 文末列出每次调用的实际扣费和合计。
```

换成你自己的事，只改四处：关键词、公众号、总价上限、文件名。这几句不要删，它们管住花费：

- “先用 `describe` 报出总价上限”：查价不收费，先知道要花多少。
- “每个接口只调一次，不翻页，出错不重试”：不写这句，助手可能自己多翻几页。
- “文末列出每次调用的实际扣费”：和控制台的调用记录对得上。

## 实际跑出来的结果

2026-12-23，同一段话：

| | Claude Code 2.1.354 | Cursor（命令行版） |
|---|---|---|
| 用时 | 66 秒 | 107 秒 |
| 数据调用 | 3 次，每次 $0.02 | 3 次，每次 $0.02 |
| 数据扣费 | $0.06 | $0.06 |
| 模型费用 | 按 API 价折合 $0.44；用订阅的走套餐额度 | 走 Cursor 套餐，这次没有单独显示 |
| 产出 | `日报.md`，三张表加小结 | `日报.md`，三张表加小结 |

Claude Code 写出的日报，节选：

| # | 小红书标题 | 点赞 |
|---|---|---:|
| 1 | 可可兰顿Cliton咖啡机终于调试成功 | 1,157 |
| 2 | 盘点一下我认为值得推荐的便携咖啡机 | 731 |

| # | 抖音标题 | 点赞 |
|---|---|---:|
| 1 | 令咖啡爱好者狂喜的好东西，拥有这款便携咖啡机，你就是办公室最靓的仔！ | 31,028 |
| 2 | 别再说百元机都是玩具机了，一镜到底来看看！ | 26,547 |

> 夸得最多的是小巧不占地，办公室、户外都能随时喝上现磨咖啡，研磨、萃取、杯子一体的款式还省去一堆器具。其次是夸便宜和好上手，比如百元机“不是玩具机”、新手也能随手做拿铁美式。

它还自己注明了两点：抖音第 3 条其实是车载咖啡机；小结只看了标题和文案，没看评论，会偏向好评。两份日报的小红书前 5 不完全一样，因为两次搜索返回的内容有出入。

## 一共花多少

| 用量 | 数据费 |
|---|---:|
| 一份日报 | $0.06 |
| 每个工作日一份，一个月 22 天 | $1.32 |
| 5 个关键词 × 小红书、抖音，加 5 个公众号，每个工作日一份 | $6.60 |
| 只在每周一做，一个月 4 份（1 个关键词） | $0.24 |

模型的费用看你用哪个助手：Claude Code、Cursor 走各自的订阅或 API 用量；DeepSeek Harness 走你配置的模型 Key；WorkBuddy 扣它自己的积分。想压低模型费用，就让它只取一页、只列前 5，返回越少，读得越少。

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`xiaohongshu.notes.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/notes/search.md) | 按词搜小红书笔记 | $0.02 |
| [`douyin.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/search.md) | 按词搜抖音视频 | $0.02 |
| [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md) | 一个公众号最近一页文章 | $0.02 |

## 四个助手怎么选

| 助手 | 适合 |
|---|---|
| WorkBuddy | 不写代码，在图形界面里填一次配置就用 |
| Claude Code | 在终端里干活，要把结果写进项目文件，或配合 cron 定时跑 |
| Cursor | 本来就在里面写代码，边查边改 |
| DeepSeek Harness | 想用 DeepSeek 的模型；它还在开发者预览阶段，配置方式可能会变 |

## 别的办法，分别适合谁

| 办法 | 花费 | 适合 |
|---|---|---|
| 助手自带的联网搜索 | 含在模型费用里 | 查新闻、查官网。小红书、抖音、公众号站内的内容和点赞数，常常搜不到或不全 |
| 平台官方的接口 | 免费为主，要资质和授权 | 只看自己的号，见[官方开放平台各能拿到什么](../answers/official-open-platforms.md) |
| 用浏览器插件让助手操作你登录的网页 | 免费 | 偶尔看几条；用的是你自己的账号，操作太快有被限制的可能 |
| 本篇的接法 | 一次 $0.0003 起，常用的 $0.002~$0.04 | 要天天做、要数字准确、不想用自己的账号 |

## 接着可以让它做这些

- “把下面 20 个公众号今天的新文章列成表，挑 3 篇值得读的，说明理由。”（$0.40）
- “取抖音、微博、知乎今天的热榜，挑 5 个和咖啡有关、能写的选题。”（$0.006）
- “按这 50 个星图编号查报价和粉丝数，按视频报价从低到高排。”（$0.004）

对应的脚本版：[公众号更新推飞书](wechat-to-rss-and-feishu.md)、[热榜存成表](hot-lists-to-one-table.md)、[批量查达人报价](creator-rates-xingtu-pgy.md)。

## 出处

[Cursor 的 MCP 文档](https://cursor.com/docs/context/mcp)、[dsh-dataxapi 插件](https://github.com/data-x-api/dsh-dataxapi)，2026-12-23 读取；其他助手的接法见 [agents.md](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/agents.md)。

更多：[按任务找教程](README.md) · 官网的分步说明：[WorkBuddy](https://dataxapi.com/zh/integrations/workbuddy/?ref=gh-guide-ai-assistants)、[Claude Code](https://dataxapi.com/zh/integrations/claude-code/?ref=gh-guide-ai-assistants)、[Cursor](https://dataxapi.com/zh/integrations/cursor/?ref=gh-guide-ai-assistants)、[DeepSeek Harness](https://dataxapi.com/zh/integrations/deepseek-harness/?ref=gh-guide-ai-assistants)

DataXAPI 团队
