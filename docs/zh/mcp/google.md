# 在 AI 里用 Google 广告数据

问 AI Google 广告上的事，它用实时数据回答：5 个接口，通过 5 个 MCP 工具或一个技能包（Skill），一次 $0.0020 起。贴一段带 Key 的提示词就接好，失败的调用不收费。

更新于 2026-12-08

- 接口：5 (Google 广告，同一种返回格式)
- 价格：$0.0020 起 (按接口各自的标价；失败不收费)
- MCP 工具：`find`, `describe`, `call`, `read_more`, `account` (其中 4 个免费，不用 Key)
- 技能包：[dataxapi-google](https://dataxapi.com/skills/dataxapi-google.zip)

## 复制这段提示词

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

贴给你的 AI. 它会去读提示词指向的那一页，自己接好。

问 Google 广告上的事：

- 这个广告主在 Google 上投了哪些广告？
- 在 Google 广告透明度中心里找这个品牌的广告主。
- 看这条 Google 广告的详情。

## 问 Google 广告什么，由哪个接口回答

你的 AI 会自己挑接口，拿不准时用 `find` 找。下面是它会找到的那个，和一次调用的价格。

| 你问 | 接口 | 价格 |
| --- | --- | --- |
| 这个广告主在 Google 上投了哪些广告？ | [Google 广告主的广告](https://dataxapi.com/zh/apis/google/advertisers/ads/list/) `google.advertisers.ads.list` | $0.0020 |
| 在 Google 广告透明度中心里找这个品牌的广告主。 | [Google 广告主搜索](https://dataxapi.com/zh/apis/google/advertisers/search/) `google.advertisers.search` | $0.0020 |
| 看这条 Google 广告的详情。 | [Google 广告详情](https://dataxapi.com/zh/apis/google/ads/get/) `google.ads.get` | $0.0020 |

## 一句问话，两次工具调用

问一句 Google 广告上的事时发生了什么：AI 免费找到接口，只为一次调用付钱。从清单里一眼看得出该用哪个接口时，连找都省了。

> 这个广告主在 Google 上投了哪些广告？

|  |  |  |
| --- | --- | --- |
| `find({ query: "这个广告主在 Google 上投了哪些广告？", platform: "google" })` | 找到 google.advertisers.ads.list · 一次 $0.0020 | 免费 |
| `call({ capability: "google.advertisers.ads.list", id: "AR16735076323512287233", max_price: "0.002" })` | 最多 40 条广告 · 精简档 | $0.0020 |

2 次工具调用 · 1 次扣费 · $0.0020. 拿到最多 40 条广告，都是标准格式。AI 据此回答，并说明这次花了多少。

## Google 广告技能包

给会读技能的 agent（Claude Code、Codex、Cursor）：一个 SKILL.md，列出 Google 广告的 5 个接口和价格，怎么用 MCP、命令行或 REST 调用，怎么翻页，以及哪个接口回答哪类问题。

对你的 AI 说：帮我从 https://dataxapi.com/skills/dataxapi-google.zip 装上 DataXAPI 技能 dataxapi-google。

## AI 能调的 Google 广告接口，全部 5 个

每一个都是 AI 传给 `call` 的接口编号。点名字进接口页：参数、字段和一份录好的返回。

| 接口 | 接口编号 | 价格 |
| --- | --- | --- |
| [Google 广告详情](https://dataxapi.com/zh/apis/google/ads/get/) | `google.ads.get` | $0.0020 |
| [Google 广告透明度中心视频原片链接](https://dataxapi.com/zh/apis/google/ads/media/get/) | `google.ads.media.get` | $0.0030 |
| [Google 广告主的广告](https://dataxapi.com/zh/apis/google/advertisers/ads/list/) | `google.advertisers.ads.list` | $0.0020 |
| [Google 官网域名广告查询](https://dataxapi.com/zh/apis/google/domains/ads/list/) | `google.domains.ads.list` | $0.0020 |
| [Google 广告主搜索](https://dataxapi.com/zh/apis/google/advertisers/search/) | `google.advertisers.search` | $0.0020 |

[Google 广告的全部价格和扣费规则 →](https://dataxapi.com/zh/pricing/google/) · [Google 广告 API](https://dataxapi.com/zh/apis/google/) · [MCP 服务](https://dataxapi.com/zh/mcp/)

## 常见问题

### 在 AI 里问 Google 广告要花多少钱？

找接口、看参数、接着读已有结果都免费。一次调用 $0.0020 起，Google 广告的每个接口各有标价。失败的调用不收费。

### 需要 Google 广告账号吗？

不需要。不用登录 Google 广告，也不用交 Cookie：AI 只用你的 DataXAPI Key。

### 哪些 AI 客户端能用？

支持 MCP 的都能用。贴上那段提示词，Claude Code、Cursor、Codex 会自己接好；提示词里有你的 Key，只发给你自己的 AI。网页版的连接器在浏览器里授权，其他客户端手动填服务地址和 Key。

### 有了 MCP 还要装技能包吗？

二选一就够。MCP 给 AI 工具；技能包告诉会读技能的 agent 该用哪个接口、花多少钱，在它调用之前。

### AI 会不会花超？

每把 Key 可以设每天或每月的预算，每次调用可以带 `max_price`。余额用完调用就停，不会赊账。

## 其他平台也能这样接进 AI

[抖音](https://dataxapi.com/zh/mcp/douyin/) · [B站](https://dataxapi.com/zh/mcp/bilibili/) · [快手](https://dataxapi.com/zh/mcp/kuaishou/) · [Telegram](https://dataxapi.com/zh/mcp/telegram/) · [X（推特）](https://dataxapi.com/zh/mcp/x/) · [Facebook](https://dataxapi.com/zh/mcp/facebook/) · [LinkedIn](https://dataxapi.com/zh/mcp/linkedin/) · [Meta 广告库](https://dataxapi.com/zh/mcp/meta/) · [Threads](https://dataxapi.com/zh/mcp/threads/) · [Instagram](https://dataxapi.com/zh/mcp/instagram/) · [TikTok](https://dataxapi.com/zh/mcp/tiktok/) · [微博](https://dataxapi.com/zh/mcp/weibo/) · [小红书](https://dataxapi.com/zh/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/zh/mcp/youtube/) · [微信视频号](https://dataxapi.com/zh/mcp/wechat_channels/) · [微信搜一搜](https://dataxapi.com/zh/mcp/wechat/) · [微信公众号](https://dataxapi.com/zh/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/zh/mcp/reddit/) · [知乎](https://dataxapi.com/zh/mcp/zhihu/) · [Pinterest](https://dataxapi.com/zh/mcp/pinterest/) · [拼多多](https://dataxapi.com/zh/mcp/pinduoduo/)

---

按目录修订号 b69f90945cac4a0f、价目版本 202生成。 [网页版](https://dataxapi.com/zh/mcp/google/)
