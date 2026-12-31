# 在 AI 里用 B站数据

问 AI B站上的事，它用实时数据回答：14 个接口，通过 5 个 MCP 工具或一个技能包（Skill），一次 $0.0020 起。贴一段带 Key 的提示词就接好，失败的调用不收费。

更新于 2026-12-17

- 接口：14 (B站，同一种返回格式)
- 价格：$0.0020 起 (按接口各自的标价；失败不收费)
- MCP 工具：`find`, `describe`, `call`, `read_more`, `account` (其中 4 个免费，不用 Key)
- 技能包：[dataxapi-bilibili](https://dataxapi.com/skills/dataxapi-bilibili.zip)

## 复制这段提示词

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

贴给你的 AI. 它会去读提示词指向的那一页，自己接好。

问 B站上的事：

- 在 B站搜测评新手机的视频。
- B站热搜现在有什么？
- 这个 B站视频的评论区在聊什么？

## 问 B站什么，由哪个接口回答

你的 AI 会自己挑接口，拿不准时用 `find` 找。下面是它会找到的那个，和一次调用的价格。

| 你问 | 接口 | 价格 |
| --- | --- | --- |
| 在 B站搜测评新手机的视频。 | [B站视频搜索](https://dataxapi.com/zh/apis/bilibili/videos/search/) `bilibili.videos.search` | $0.0020 |
| B站热搜现在有什么？ | [B站热搜榜](https://dataxapi.com/zh/apis/bilibili/trends/list/) `bilibili.trends.list` | $0.0020 |
| 这个 B站视频的评论区在聊什么？ | [B站视频评论](https://dataxapi.com/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list` | $0.0020 |

## 一句问话，两次工具调用

问一句 B站上的事时发生了什么：AI 免费找到接口，只为一次调用付钱。从清单里一眼看得出该用哪个接口时，连找都省了。

> 在 B站搜测评新手机的视频。

|  |  |  |
| --- | --- | --- |
| `find({ query: "在 B站搜测评新手机的视频。", platform: "bilibili" })` | 找到 bilibili.videos.search · 一次 $0.0020 | 免费 |
| `call({ capability: "bilibili.videos.search", query: "机械键盘", max_price: "0.002" })` | 最多 20 条内容 · 精简档 | $0.0020 |

2 次工具调用 · 1 次扣费 · $0.0020. 拿到最多 20 条内容，都是标准格式。AI 据此回答，并说明这次花了多少。

## B站技能包

给会读技能的 agent（Claude Code、Codex、Cursor）：一个 SKILL.md，列出 B站的 14 个接口和价格，怎么用 MCP、命令行或 REST 调用，怎么翻页，以及哪个接口回答哪类问题。

对你的 AI 说：帮我从 https://dataxapi.com/skills/dataxapi-bilibili.zip 装上 DataXAPI 技能 dataxapi-bilibili。

## AI 能调的 B站接口，全部 14 个

每一个都是 AI 传给 `call` 的接口编号。点名字进接口页：参数、字段和一份录好的返回。

| 接口 | 接口编号 | 价格 |
| --- | --- | --- |
| [B站评论回复](https://dataxapi.com/zh/apis/bilibili/comments/replies/list/) | `bilibili.comments.replies.list` | $0.0020 |
| [B站热搜榜](https://dataxapi.com/zh/apis/bilibili/trends/list/) | `bilibili.trends.list` | $0.0020 |
| [B站用户资料](https://dataxapi.com/zh/apis/bilibili/users/get/) | `bilibili.users.get` | $0.0020 |
| [B站用户投稿](https://dataxapi.com/zh/apis/bilibili/users/videos/list/) | `bilibili.users.videos.list` | $0.0020 |
| [B站视频评论](https://dataxapi.com/zh/apis/bilibili/videos/comments/list/) | `bilibili.videos.comments.list` | $0.0020 |
| [B站视频详情](https://dataxapi.com/zh/apis/bilibili/videos/get/) | `bilibili.videos.get` | $0.0020 |
| [B站视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/bilibili/videos/transcript/get/) | `bilibili.videos.transcript.get` | 每次 $0.0040，识别的视频另加每分钟 $0.0038 |
| [B站视频搜索](https://dataxapi.com/zh/apis/bilibili/videos/search/) | `bilibili.videos.search` | $0.0020 |
| [B站综合热门](https://dataxapi.com/zh/apis/bilibili/videos/trending/) | `bilibili.videos.trending` | $0.0020 |
| [B站UP主搜索](https://dataxapi.com/zh/apis/bilibili/users/search/) | `bilibili.users.search` | $0.0020 |
| [B站视频弹幕](https://dataxapi.com/zh/apis/bilibili/videos/danmaku/list/) | `bilibili.videos.danmaku.list` | $0.0020 |
| [B 站视频和音频下载地址](https://dataxapi.com/zh/apis/bilibili/videos/media/get/) | `bilibili.videos.media.get` | $0.0020 |
| [B站用户动态](https://dataxapi.com/zh/apis/bilibili/users/posts/list/) | `bilibili.users.posts.list` | $0.0020 |
| [B站用户投稿（备用版）](https://dataxapi.com/zh/apis/bilibili/backup/users/videos/list/) | `bilibili.backup.users.videos.list` | $0.0300 |

[B站的全部价格和扣费规则 →](https://dataxapi.com/zh/pricing/bilibili/) · [B站 API](https://dataxapi.com/zh/apis/bilibili/) · [MCP 服务](https://dataxapi.com/zh/mcp/)

## 常见问题

### 在 AI 里问 B站要花多少钱？

找接口、看参数、接着读已有结果都免费。一次调用 $0.0020 起，B站的每个接口各有标价。失败的调用不收费。

### 需要 B站账号吗？

不需要。不用登录 B站，也不用交 Cookie：AI 只用你的 DataXAPI Key。

### 哪些 AI 客户端能用？

支持 MCP 的都能用。贴上那段提示词，Claude Code、Cursor、Codex 会自己接好；提示词里有你的 Key，只发给你自己的 AI。网页版的连接器在浏览器里授权，其他客户端手动填服务地址和 Key。

### 有了 MCP 还要装技能包吗？

二选一就够。MCP 给 AI 工具；技能包告诉会读技能的 agent 该用哪个接口、花多少钱，在它调用之前。

### AI 会不会花超？

每把 Key 可以设每天或每月的预算，每次调用可以带 `max_price`。余额用完调用就停，不会赊账。

## 其他平台也能这样接进 AI

[抖音](https://dataxapi.com/zh/mcp/douyin/) · [快手](https://dataxapi.com/zh/mcp/kuaishou/) · [Telegram](https://dataxapi.com/zh/mcp/telegram/) · [X（推特）](https://dataxapi.com/zh/mcp/x/) · [Facebook](https://dataxapi.com/zh/mcp/facebook/) · [Google 广告](https://dataxapi.com/zh/mcp/google/) · [LinkedIn](https://dataxapi.com/zh/mcp/linkedin/) · [Meta 广告库](https://dataxapi.com/zh/mcp/meta/) · [Threads](https://dataxapi.com/zh/mcp/threads/) · [Instagram](https://dataxapi.com/zh/mcp/instagram/) · [TikTok](https://dataxapi.com/zh/mcp/tiktok/) · [微博](https://dataxapi.com/zh/mcp/weibo/) · [小红书](https://dataxapi.com/zh/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/zh/mcp/youtube/) · [微信视频号](https://dataxapi.com/zh/mcp/wechat_channels/) · [微信搜一搜](https://dataxapi.com/zh/mcp/wechat/) · [微信公众号](https://dataxapi.com/zh/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/zh/mcp/reddit/) · [知乎](https://dataxapi.com/zh/mcp/zhihu/) · [Pinterest](https://dataxapi.com/zh/mcp/pinterest/) · [拼多多](https://dataxapi.com/zh/mcp/pinduoduo/)

---

按目录修订号 d47997e3f68b38b0、价目版本 197生成。 [网页版](https://dataxapi.com/zh/mcp/bilibili/)
