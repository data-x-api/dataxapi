# DataXAPI 可靠吗、靠谱吗？能自己核对的事实

能核对、能控制的有 5 项：失败不收费，状态页公开，每把 Key 能设金额上限，X-Max-Price 能限定一次调用最多花多少，Idempotency-Key 防止同一次调用扣两次。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面 | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能核对、能控制的

可以先用试用金核对。[公开状态页](https://dataxapi.com/zh/status/?ref=gh-answers)统计近 30 天接口能接收调用的时间占比。按[服务条款](https://dataxapi.com/zh/terms/?ref=gh-answers)，没有可用性 SLA，服务中断不自动赔付。

| 是什么 | 怎么用 |
| --- | --- |
| 失败不收费 | 我们或平台出错、超时都不扣。报错里的 `charged` 写明扣没扣，成功返回的 `meta.billing` 写明扣了多少 |
| 状态页 | 公开，不用 Key。MCP 里 `account` 工具的 `status` 也能查 |
| 每把 Key 的上限 | 按日、按月或总额，单位美元，还能设到期日和可调用的接口。上限不够的调用在执行前就被拒 |
| `X-Max-Price` | 一次调用最多花多少，放在请求头；MCP 里是 `max_price`。可能超过的调用在执行前就被拒 |
| `Idempotency-Key` | 24 小时内同一个键加同一个请求算同一次调用，不会扣两次 |

## 在这个网站之外能核对的

这些都是公开记录，不用注册就能看。

| 在哪 | 能看到什么 |
| --- | --- |
| MCP 官方登记处 | 服务登记名是 `com.dataxapi/mcp` |
| PyPI 和 npm | `dataxapi`、`@dataxapi/sdk` 这些包和它们的版本记录 |
| GitHub | 组织 `data-x-api`，有公开的 SDK 和技能 |
| 服务条款和隐私政策 | 运营主体 Aurevant LLC |

## 数据多新、量能多大

**数据多新**：调用的那一刻去平台取，不是隔天更新的库；只有榜单、热点是 5–10 分钟内的快照。每次返回的 `meta.fetched_at` 写着取数时间。

**量能多大**：按账户限 QPS，免费试用每秒 1 次，第一次充值后自动提到每秒 5 次；量大或企业客户可以提得更高，也可以定制接口，写信到 support@dataxapi.com。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 微信公众号文章列表，$0.02 / 次
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

## 接着看

- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- [用数据接口会封我的小红书、抖音账号吗](will-data-api-get-my-account-banned.md)
- [千问办公怎么查小红书、抖音、公众号的数据？加一个连接器](qwenwork-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/is-dataxapi-reliable/
