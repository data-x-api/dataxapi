# DataXAPI MCP 服务：一句话把市场数据接进你的 AI

让 ChatGPT、Claude 等 AI 直接查社媒、电商和广告数据，如小红书评论。无需登录目标平台，接入免费，每次调用 $0.0003 起，失败不收费。

更新于 2026-12-29

## 复制这段提示词

> 读 https://dataxapi.com/zh/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

贴给你的 AI. 它会去读提示词指向的那一页，自己接好。 WorkBuddy、Claude Code、Cursor、Codex、n8n、Cherry Studio、Trae、扣子 Coze、Dify、ChatGPT、Claude、飞书 都有接入步骤.

现在问点什么：

- 现在抖音、微博、B站上什么在涨？
- @trailbrew 这周在 TikTok 上发了什么，哪条起来了？
- 这条视频下面，大家在夸什么、骂什么？
- 抖音和 TikTok 上，咖啡这个品类该找哪些达人？
- 现在 Meta 和 TikTok 上，“running shoes”都有哪些广告在投？

## Mac 和 Windows 用同一条命令接入

先打开一次 WorkBuddy、Claude Code、Codex 或 Cursor，再完全退出。安装 Node.js 20 或更新版。Windows 按 Win + R 输入 cmd 并回车，Mac 打开终端。运行下面的命令，核对文件列表和浏览器验证码后点同意。无需复制 Key。

`npx -y dataxapi connect`

命令免费验证授权并查目录，备份旧文件后只添加缺少的 DataXAPI 项。新 Key 保存在终端列出的客户端文件里，仅本人可读。默认不限额，可在控制台的 API Key 里为 Command line 设置上限。重启客户端，如有提示请启用 DataXAPI。如果旧版不识别 connect，请运行 npx -y dataxapi@latest connect。撤销时在这条命令末尾加 --undo。

撤销本机接入 · `npx -y dataxapi connect --undo`

### Windows 手动接入

[打开控制台接入页](https://dataxapi.com/zh/console/connect/)

- 如果没有识别到客户端或重启后仍未连接，登录控制台接入页，选你用的客户端，复制专用配置。里面有 Key，请勿分享。
- WorkBuddy 打开「插件 → MCP 服务器 → 配置 MCP」粘贴。已有 mcpServers 时，只合并 dataxapi 这一项。
- 其他客户端在资源管理器地址栏输入 %USERPROFILE%，用记事本打开对应文件并先备份。Claude Code 用 .claude.json，Cursor 用 .cursor\mcp.json。新文件可粘贴整份 JSON，已有 mcpServers 时只加 dataxapi。Codex 用 .codex\config.toml，只追加一次 [mcp_servers.dataxapi] 段。
- 用 UTF-8 保存，在文件属性的“安全”里检查谁能读取。重启客户端并启用 DataXAPI，发一句“用 DataXAPI 免费查余额”。

## 可以这样问

| 可以问 AI | 接口 | 单次价格 |
| --- | --- | --- |
| 抖音热搜榜现在前几名是什么？ | [抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list/) | $0.0020 |
| 搜小红书上测评防晒霜的笔记。 | [小红书笔记搜索](https://dataxapi.com/zh/apis/xiaohongshu/notes/search/) | $0.0200 |
| 找 TikTok 上讲露营咖啡的视频。 | [TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/) | $0.0020 |
| 把这个 YouTube 视频的字幕取下来，总结一下。 | [YouTube 视频字幕](https://dataxapi.com/zh/apis/youtube/videos/transcript/get/) | $0.0020 |
| 今天 X（推特）日本的趋势是什么？ | [X 趋势榜](https://dataxapi.com/zh/apis/x/trends/list/) | $0.0090 |
| Reddit 上大家怎么评价升降桌？ | [Reddit 帖子搜索](https://dataxapi.com/zh/apis/reddit/posts/search/) | $0.0020 |
| 读这篇公众号文章，提取标题和正文。 | [微信公众号文章详情](https://dataxapi.com/zh/apis/wechat_mp/articles/get/) | $0.0200 |
| 在 TikTok Shop 美国站搜瑜伽垫，对比价格和销量。 | [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/) | $0.0020 |
| 在 Meta 广告库搜跑鞋，列出广告主和文案。 | [Meta 广告库搜索](https://dataxapi.com/zh/apis/meta/ads/search/) | $0.0020 |

[小红书 MCP 免登录读取](https://dataxapi.com/zh/answers/xiaohongshu-mcp-without-login/) · [用 Cursor 读公众号文章](https://dataxapi.com/zh/answers/wechat-mcp/) · [社媒数据 MCP 怎么选](https://dataxapi.com/zh/compare/social-media-data-mcp-servers/) · [AI 助手能用哪些社媒 MCP](https://dataxapi.com/zh/answers/social-media-data-mcp-for-ai-agents/)

## 数据覆盖

94 个平台 · 546 个接口，统一返回格式

[抖音](https://dataxapi.com/zh/mcp/douyin/) · [B站](https://dataxapi.com/zh/mcp/bilibili/) · [快手](https://dataxapi.com/zh/mcp/kuaishou/) · [Telegram](https://dataxapi.com/zh/mcp/telegram/) · [X（推特）](https://dataxapi.com/zh/mcp/x/) · [Facebook](https://dataxapi.com/zh/mcp/facebook/) · [Google 广告](https://dataxapi.com/zh/mcp/google/) · [LinkedIn](https://dataxapi.com/zh/mcp/linkedin/) · [Meta 广告库](https://dataxapi.com/zh/mcp/meta/) · [Threads](https://dataxapi.com/zh/mcp/threads/) · [Instagram](https://dataxapi.com/zh/mcp/instagram/) · [TikTok](https://dataxapi.com/zh/mcp/tiktok/) · [微博](https://dataxapi.com/zh/mcp/weibo/) · [小红书](https://dataxapi.com/zh/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/zh/mcp/youtube/) · [微信视频号](https://dataxapi.com/zh/mcp/wechat_channels/) · [微信搜一搜](https://dataxapi.com/zh/mcp/wechat/) · [微信公众号](https://dataxapi.com/zh/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/zh/mcp/reddit/) · [知乎](https://dataxapi.com/zh/mcp/zhihu/) · [Pinterest](https://dataxapi.com/zh/mcp/pinterest/) · [Google 地图](https://dataxapi.com/zh/apis/#p-google_maps) · [百度贴吧](https://dataxapi.com/zh/apis/#p-tieba) · [今日头条](https://dataxapi.com/zh/apis/#p-toutiao) · [阿里巴巴国际站](https://dataxapi.com/zh/apis/#p-alibaba) · [1688](https://dataxapi.com/zh/apis/#p-alibaba_1688) · [速卖通](https://dataxapi.com/zh/apis/#p-aliexpress) · [亚马逊](https://dataxapi.com/zh/apis/#p-amazon) · [eBay](https://dataxapi.com/zh/apis/#p-ebay) · [得物](https://dataxapi.com/zh/apis/#p-dewu) · [闲鱼](https://dataxapi.com/zh/apis/#p-xianyu) · [Etsy](https://dataxapi.com/zh/apis/#p-etsy) · [京东](https://dataxapi.com/zh/apis/#p-jd) · [Shopee](https://dataxapi.com/zh/apis/#p-shopee) · [Shopify](https://dataxapi.com/zh/apis/#p-shopify) · [淘宝](https://dataxapi.com/zh/apis/#p-taobao) · [Temu](https://dataxapi.com/zh/apis/#p-temu) · [沃尔玛](https://dataxapi.com/zh/apis/#p-walmart) · [豆瓣](https://dataxapi.com/zh/apis/#p-douban) · [红果短剧](https://dataxapi.com/zh/apis/#p-hongguo) · [网页](https://dataxapi.com/zh/apis/#p-web) · [DuckDuckGo](https://dataxapi.com/zh/apis/#p-duckduckgo) · [Brave](https://dataxapi.com/zh/apis/#p-brave) · [Google 搜索](https://dataxapi.com/zh/apis/#p-google_search) · [百度](https://dataxapi.com/zh/apis/#p-baidu) · [App Store](https://dataxapi.com/zh/apis/#p-app_store) · [Google Play](https://dataxapi.com/zh/apis/#p-google_play) · [Trustpilot](https://dataxapi.com/zh/apis/#p-trustpilot) · [Airbnb](https://dataxapi.com/zh/apis/#p-airbnb) · [Tripadvisor](https://dataxapi.com/zh/apis/#p-tripadvisor) · [企业数据](https://dataxapi.com/zh/apis/#p-company) · [Similarweb](https://dataxapi.com/zh/mcp/similarweb/) · [Ahrefs](https://dataxapi.com/zh/mcp/ahrefs/) · [SEO 数据](https://dataxapi.com/zh/mcp/seo/) · [Indeed](https://dataxapi.com/zh/apis/#p-indeed) · [Glassdoor](https://dataxapi.com/zh/apis/#p-glassdoor) · [Yelp](https://dataxapi.com/zh/apis/#p-yelp) · [Zillow](https://dataxapi.com/zh/apis/#p-zillow) · [ChatGPT](https://dataxapi.com/zh/apis/#p-chatgpt) · [Gemini](https://dataxapi.com/zh/apis/#p-gemini) · [Perplexity](https://dataxapi.com/zh/apis/#p-perplexity) · [DeepSeek](https://dataxapi.com/zh/apis/#p-deepseek) · [千问](https://dataxapi.com/zh/apis/#p-qwen) · [文心](https://dataxapi.com/zh/apis/#p-ernie) · [豆包](https://dataxapi.com/zh/apis/#p-doubao) · [Copilot](https://dataxapi.com/zh/apis/#p-copilot) · [Claude](https://dataxapi.com/zh/apis/#p-claude) · [元宝](https://dataxapi.com/zh/apis/#p-yuanbao) · [Meta AI](https://dataxapi.com/zh/apis/#p-meta_ai) · [必应](https://dataxapi.com/zh/apis/#p-bing) · [Naver](https://dataxapi.com/zh/apis/#p-naver) · [智谱](https://dataxapi.com/zh/apis/#p-zhipu) · [秘塔](https://dataxapi.com/zh/apis/#p-metaso) · [蚂蚁阿福](https://dataxapi.com/zh/apis/#p-afu) · [夸克](https://dataxapi.com/zh/apis/#p-quark) · [Grok](https://dataxapi.com/zh/apis/#p-grok) · [Kimi](https://dataxapi.com/zh/apis/#p-kimi) · [讯飞星火](https://dataxapi.com/zh/apis/#p-spark) · [必应国内版](https://dataxapi.com/zh/apis/#p-bing_cn) · [雅虎](https://dataxapi.com/zh/apis/#p-yahoo) · [AI 提问量](https://dataxapi.com/zh/apis/#p-ai_search) · [GPT Image](https://dataxapi.com/zh/apis/#p-gpt_image) · [Nano Banana](https://dataxapi.com/zh/apis/#p-nano_banana) · [Upwork](https://dataxapi.com/zh/apis/#p-upwork) · [拼多多](https://dataxapi.com/zh/mcp/pinduoduo/) · [即梦图片](https://dataxapi.com/zh/apis/#p-seedream) · [即梦视频](https://dataxapi.com/zh/apis/#p-seedance) · [万相](https://dataxapi.com/zh/apis/#p-wan) · [海螺](https://dataxapi.com/zh/apis/#p-hailuo) · [MAGI](https://dataxapi.com/zh/apis/#p-magi) · [PixVerse](https://dataxapi.com/zh/apis/#p-pixverse) · [可灵](https://dataxapi.com/zh/apis/#p-kling) · [Semrush](https://dataxapi.com/zh/mcp/semrush/) · [G2](https://dataxapi.com/zh/apis/#p-g2)

## 你的 AI 拿到的 5 个工具

还没注册，你的 AI 就能先搜、先看全部接口。只有 `call` 扣费，而且拿到数据才扣。

| 工具 | 做什么 | Key | 费用 |
| --- | --- | --- | --- |
| `find` | 按一句需求找到该用的接口。 最多 5 个，每个带单价和一条填好参数的调用。 | 不用 Key | 免费 |
| `describe` | 一次看最多 5 个接口的全部：参数、字段、价格。 还有它给不了什么、单次最高扣多少。 | 不用 Key | 免费 |
| `call` | 调用一个接口，返回一页数据。 返回里带这次扣了多少、余额，以及怎么取下一页。 | 要 Key | $0.0003 起, 按接口标价; 失败不收费 |
| `read_more` | 24 小时内重读一份结果。 长结果剩下的部分，或者换一种详略再读。 | 要 Key | 免费 |
| `account` | 余额、用量和每次调用的扣费。 还有这把 Key 的预算，以及哪些接口现在可用（这一项不用 Key）。 | 要 Key | 免费 |

## 一次对话是什么样

你用一句话问，剩下的 AI 自己做完，并告诉你花了多少。

- **需要时先找接口。** 不用记接口名：`find` 免费；从清单里一眼看得出该用哪个时，直接调。
- **先看到价格。** 还可以给这次调用设一个最高价。
- **拿到的结果放得下。** 默认精简，约 20 KB 处截断；剩下的用 `read_more` 读，不扣费。
- **会给出账单。** 两次工具调用，只有一次扣费。

> 在小红书搜「咖啡」，前 3 篇笔记里哪篇评论最多？

|  |  |  |
| --- | --- | --- |
| `find({ query: "按关键词搜索小红书笔记" })` | 找到 xiaohongshu.notes.search · 一次 $0.0200 | 免费 |
| `call({ capability: "xiaohongshu.notes.search", query: "咖啡", max_price: "0.02" })` | 15 条 · 精简档 | $0.0200 |

2 次工具调用 · 1 次扣费 · $0.0200

第 1 篇笔记评论最多，共 21 条。 (录制于 2026-10-12)

| 笔记节选 | 点赞 | 评论 |
| --- | --- | --- |
| 1. 谁再说小黄油美式是瑞幸仙品试… | 48 | 21 |
| 2. 茉莉花香… | 234 | 6 |
| 3. 生椰拿铁🥥… | 18 | 1 |

## 花多少，你说了算

能花钱的 AI 需要上限。这里有三道，都由服务端把关。

- **每把 Key 都能设预算.** 给 AI 单独一把 Key，设好每天、每月或总共能花多少。用完就停，账户里别的不受影响。
- **每次调用都能设最高价.** 带上 `max_price`，可能超过这个价的调用在扣费前就被拒绝。同一个 `idempotency_key` 的调用重发，只扣一次。
- **只读公开数据.** DataXAPI 读的是平台上人人看得到的内容。它不能发帖、发私信、登录账号，也改不了任何东西。
- 5 个工具里 4 个标为 readOnly.

## 想自己动手配？

每个客户端的接入步骤，最后连的都是同一个地址： `https://api.dataxapi.com/mcp`

- [WorkBuddy 的接入步骤](https://dataxapi.com/zh/integrations/workbuddy/) (4 项)
- [Claude Code 的接入步骤](https://dataxapi.com/zh/integrations/claude-code/) (1 条命令)
- [Cursor 的接入步骤](https://dataxapi.com/zh/integrations/cursor/) (1 条命令)
- [Codex 的接入步骤](https://dataxapi.com/zh/integrations/codex/) (1 条命令)
- [n8n 的接入步骤](https://dataxapi.com/zh/integrations/n8n/) (4 项)
- [Cherry Studio 的接入步骤](https://dataxapi.com/zh/integrations/cherry-studio/) (4 项)
- [Trae 的接入步骤](https://dataxapi.com/zh/integrations/trae/) (1 项)
- [扣子 Coze 的接入步骤](https://dataxapi.com/zh/integrations/coze/) (5 项)
- [Dify 的接入步骤](https://dataxapi.com/zh/integrations/dify/) (4 项)
- [ChatGPT 的接入步骤](https://dataxapi.com/zh/integrations/chatgpt/) (登录授权，不用 Key)
- [Claude 的接入步骤](https://dataxapi.com/zh/integrations/claude/) (登录授权，不用 Key)
- [飞书 的接入步骤](https://dataxapi.com/zh/integrations/feishu/) (3 项)

手动配置 Bearer Token：一个地址，一个请求头。能读环境变量的客户端从那里取 Key，不用把 Key 写进任何文件。 地址：`https://api.dataxapi.com/mcp`; 请求头：`Authorization: Bearer <key>`.

使用 setup 命令前，在 Node.js 20 或更高版本下运行 npm install -g dataxapi，也可以用 npx dataxapi 代替 dataxapi。客户端进程要能读到 DATAXAPI_API_KEY。

如用命令行配置 Claude Code、Cursor、Codex，这条命令写入配置并安装基础技能： `dataxapi setup`

[agent 自己接入时读的那一页](https://dataxapi.com/zh/agents/) · [Skills 广场](https://dataxapi.com/zh/skills/)

## 常见问题

### 多少钱？

接入不收费。找接口、看接口、续读结果、查账户都不收费。调用按接口的标价扣，$0.0003 起，失败不扣。

### 要装什么吗？

ChatGPT 和 Claude 网页版连接器不用安装命令行工具。Claude Code、Cursor、Codex 如果选用 dataxapi setup 方式，先安装命令行工具，并让客户端进程能读到密钥变量。

### AI 会不问我就花钱吗？

`call` 没有标成只读，所以会在运行这类工具前询问的客户端，会先问你。不管问不问，Key 上的预算是硬上限。

### 加了新平台要重新接吗？

不用。5 个工具不变，新接口上线当天就能在 `find` 里搜到。

### 结果太长放不进上下文怎么办？

返回在约 20 KB 处按条目截断，并写明怎么往下读。24 小时内用 `read_more` 读剩下的，不扣费。

### ChatGPT、Claude 能用吗？

能，网页版和桌面版都行：用地址 https://api.dataxapi.com/mcp 添加一个自定义连接器。不用填 Key：它会让你登录 DataXAPI 并点同意，同意时选它通过哪把 Key 扣费、这把 Key 的花费上限是多少。ChatGPT: 网页版 ChatGPT：Plugins（插件）→ + → Add custom MCP server，填名称和 MCP 地址，认证选 OAuth，勾选风险提示后点 Create as a plugin。Claude: 网页版或桌面版：Customize → Connectors → + Add → Add custom connector，填名称和 MCP 地址，认证选 Sign in now（团队版和企业版由所有者在 Organization settings → Connectors 里先加）。

---

按目录修订号 d47997e3f68b38b0、价目版本 197生成。 [网页版](https://dataxapi.com/zh/mcp/)
