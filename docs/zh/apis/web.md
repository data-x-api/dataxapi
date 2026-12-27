# 网页抓取 API

DataXAPI 的网页抓取 API 给一个网址就返回内容：读成 Markdown 每次 $0.0010，抓整站每 10 页 $0.0015，按字段抽成表格每次 $0.0020，截图每次 $0.00234。不用自己维护浏览器和代理，也能通过 MCP 让 AI 直接用。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [全网搜索](https://dataxapi.com/zh/apis/web/results/search.md) | 关键词 · `GET /v1/web/results/search` | 网页搜索结果列表 | $0.0015/次 |
| [网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get.md) | 链接 · `GET /v1/web/pages/get` | 网页 | $0.0010/次 |
| [网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get.md) | 链接 · `GET /v1/web/pages/audit/get` | 网页 SEO 体检 | $0.0010/次 |
| [网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get.md) | 链接 · `POST /v1/web/pages/speed/get` | 网页速度与 Lighthouse 体检 | $0.0100/次 |

也叫：Web、网页读取

## 网页的 10 个接口，各取什么

- [网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get.md)：给一个网址，返回网页的标题、描述和 Markdown 正文，可以直接交给 AI 读。
- [网页 HTML 抓取](https://dataxapi.com/zh/apis/web/html/get.md)：给一个网址，返回网页的 HTML、标题、描述和跳转后的最终地址。
- [整站网页正文抓取](https://dataxapi.com/zh/apis/web/pages/list.md)：给一个入口网址，一次读出同一网站最多 10 个页面的标题和正文。
- [网站链接发现](https://dataxapi.com/zh/apis/web/urls/list.md)：给一个入口网址，列出同一网站里能找到的页面地址，默认 10 个，一次最多 200 个。
- [全网搜索](https://dataxapi.com/zh/apis/web/results/search.md)：按关键词搜全网，返回最多 10 个网页的标题、链接、摘要和正文节选，适合给 AI 助手联网用。
- [网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get.md)：给一个网址做 SEO 体检：总分、标题和描述、各级标题、字数、内外链数、加载时间，以及三十多项检查里哪些没过。要体检整个网站，先用 web.urls.list 列出网址，再逐页查。
- [网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get.md)：用 Lighthouse 测一个网页：性能、SEO、无障碍、最佳实践四个分，LCP、CLS、TBT 等速度指标，以及没过的检查。默认按手机测，可选电脑。先提交，再用返回的编号取结果，通常半分钟到一分钟。
- [网页整页长截图](https://dataxapi.com/zh/apis/web/screenshots/get.md)：给一个网址，返回从顶到底的整页 PNG 截图和图片尺寸。
- [批量读网页并只取相关段落](https://dataxapi.com/zh/apis/web/pages/passages/list.md)：一次给最多 20 个网址和一个问题，只返回每个网页里和问题相关的段落（Markdown），省掉整页正文，适合给 AI 找资料。按读到的网页数收费。
- [按字段抽取网页数据](https://dataxapi.com/zh/apis/web/pages/records/list.md)：给一个网址和你要的字段名（如标题、价格、库存），返回网页上每一条数据的这些字段，不用写选择器。列表页一次最多 50 条，详情页是 1 条。

## 接口

### 网页正文 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get.md) | 链接 · `GET /v1/web/pages/audit/get` | 网页 SEO 体检 | $0.0010/次 |
| [网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get.md) | 链接 · `GET /v1/web/pages/get` | 网页 | $0.0010/次 |
| [网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get.md) | 链接 · `POST /v1/web/pages/speed/get` | 网页速度与 Lighthouse 体检 | $0.0100/次 |
| [整站网页正文抓取](https://dataxapi.com/zh/apis/web/pages/list.md) | 链接 · `GET /v1/web/pages/list` | 站内页面列表 | $0.0015/次 |
| [批量读网页并只取相关段落](https://dataxapi.com/zh/apis/web/pages/passages/list.md) | 多个网址 + 关键词 · `POST /v1/web/pages/passages/list` | 网页里的相关段落列表 | $0.0015/条 |
| [按字段抽取网页数据](https://dataxapi.com/zh/apis/web/pages/records/list.md) | 链接 + 要抽取的字段名 · `POST /v1/web/pages/records/list` | 网页里的一条数据列表 | $0.0020/次 |

### 网页源码 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页 HTML 抓取](https://dataxapi.com/zh/apis/web/html/get.md) | 链接 · `GET /v1/web/html/get` | 网页 | $0.0015/次 |

### 网址 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站链接发现](https://dataxapi.com/zh/apis/web/urls/list.md) | 链接 · `GET /v1/web/urls/list` | 站内链接列表 | $0.0015/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [全网搜索](https://dataxapi.com/zh/apis/web/results/search.md) | 关键词 · `GET /v1/web/results/search` | 网页搜索结果列表 | $0.0015/次 |

### 网页截图 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页整页长截图](https://dataxapi.com/zh/apis/web/screenshots/get.md) | 链接 · `GET /v1/web/screenshots/get` | 整页截图 | $0.00234/次 |

## 同一个网页，五种拿法差多少

用 Stripe 的频率限制文档各调一次。这页的 HTML 有 86.9 万个字符，转成 Markdown 剩 1.9 万，只取和“正式环境每秒能发多少请求”相关的段落剩 3,000，答案（每秒 100 个）就在第一段。交给模型的字越少，后面的费用越低，所以先想清楚要整页还是只要答案。

| 你要什么 | 接口和每次价格 | 这一页返回 |
| --- | --- | --- |
| 读懂一篇文章或文档 | [网页转 Markdown](/zh/apis/web/pages/get/)，$0.0010 | 18,547 个字符的正文，标题和链接都在 |
| 只要能回答问题的几段 | [读网页取相关段落](/zh/apis/web/pages/passages/list/)，每页 $0.0015 | 2,982 个字符，开头就是限额表 |
| 自己解析页面结构 | [网页 HTML](/zh/apis/web/html/get/)，$0.0015 | 869,361 个字符的完整 HTML |
| 留证据、看版式 | [网页截图](/zh/apis/web/screenshots/get/)，$0.00234 | 1280 像素宽的 PNG |
| 不知道答案在哪一页 | [全网搜索](/zh/apis/web/results/search/)，$0.0015 | 10 条结果带正文片段，第 4 条就是这一页 |

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 抓一整个网站：先抓页面，再把列表页变成表格

拿练习网站 books.toscrape.com 试。`web.pages.list` 从首页往下抓，一次返回 10 页的标题和正文；再对“旅行”分类页调 `web.pages.records.list`，字段写 title、price、availability，返回 11 本书，每本三项都有，第一本是 It's Only the Himalayas，£45.17，In stock。两步合计 $0.0035，不用写选择器，网页改版也不用改代码。

| 抓整站时 | 用哪个 | 多少钱 |
| --- | --- | --- |
| 要每页的正文 | [整站网页正文抓取](/zh/apis/web/pages/list/)，一次最多 10 页，适合小站和先试看 | 10 页 $0.0015 |
| 几百上千页：先列网址，再逐页读 | [网站网址列表](/zh/apis/web/urls/list/)，一次最多 200 个，每次 $0.0015，再逐页读 | 读 1,000 页 $1.00 |
| 要每页同样几个字段 | [按字段抽取网页数据](/zh/apis/web/pages/records/list/)，一次一页 | 1,000 页 $2.00 |

录于 2026-12-26。价格和结果随时在变，再调一次就是当天的。

## 自己写爬虫，还是调接口

只抓一两个结构简单、不常改版的网站，自己写就行。要抓很多不同的网站、页面靠脚本加载，或者想让 AI 临时读一页，调接口更省事：浏览器、代理、解析和重试都在接口里，失败不收费。DataXAPI 只读公开网页，不替你登录。

## 调用前要知道的

- **每页条数**：列表每页 5 到 200 条，各接口不同。每个列表只有一页，没有下一页可取。
- **给不了的字段**：10 个接口里有 3 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 网页抓取 API 和网页爬虫 API 有什么区别？

抓取是给一个网址、拿那一页的内容，用 `web.pages.get`；爬虫是给一个网站、顺着链接一次带回最多 10 页，用 `web.pages.list`。两个都在同一把 Key 下。

### 页面内容是脚本加载出来的，能读到吗？

能读公开的动态页面。先调一次 `web.pages.get` 看正文够不够；要看加载后的样子，再截一张图对照。需要登录才能看的页面读不了。

### 怎么让 Claude、Cursor 直接读网页？

接上 DataXAPI 的 MCP，说“读这个网页，告诉我限额是多少，附原文”，它会自己选整页还是只取段落。一个问题搜一次再读 3 页，约 $0.0045。

### 通过 API 能拿到网页的哪些数据？

10 个接口：网页正文、html、urls、results、screenshots。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用网页 API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/web/pages/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### 网页 API 怎么收费？

按次收费，没有订阅。一次 $0.0010 起，每个接口的页面写明自己的价格。有 1 个接口按返回的条数计费，每次有最低和最高。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [怎么找出 AI 引用了哪些网页，再把原文读下来分析](https://dataxapi.com/zh/guides/read-the-pages-ai-assistants-cite.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](https://dataxapi.com/zh/answers/check-if-ai-recommends-your-brand.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](https://dataxapi.com/zh/answers/track-your-brand-in-chinese-ai-assistants.md)
- [给 AI Agent 用的联网搜索 API 怎么选？](https://dataxapi.com/zh/answers/web-search-api-for-ai-agents.md)
- [网页转 Markdown 用什么 API？给 AI 读网页](https://dataxapi.com/zh/answers/url-to-markdown-api.md)
- [网页整页截图用什么 API？给一个网址就出图](https://dataxapi.com/zh/answers/website-screenshot-api.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-27 06:22 UTC。目录修订号 974cce55a7e1570e。 [网页版](https://dataxapi.com/zh/apis/web/)
