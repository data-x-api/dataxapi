# Meta 广告库 API：按关键词搜广告、查一个 Facebook 主页投的全部广告

1 次调用一页 30 条：meta.ads.search 按关键词搜 Meta 广告库里正在投放的广告，meta.advertisers.ads.list 按广告主编号取一个主页投的广告，各 $0.002 一页，带文案、标题、图片和视频素材、落地页和投放起止时间；主页的广告主编号是 facebook.pages.get 的 ext.ad_library_id。DataXAPI 有 7 个Meta 广告库接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜 Meta 广告库（Facebook、Instagram 等）里正在投放的广告：广告主、文案、标题等 | [`meta.ads.search`](../apis/meta/ads/search.md) | $0.002 / 次 |
| 按广告主（Facebook 主页）的编号取它在 Meta 广告库里正在投放的广告：文案、标题、图片和视频素材、落地页等 | [`meta.advertisers.ads.list`](../apis/meta/advertisers/ads/list.md) | $0.002 / 次 |
| 按主页的账号名、编号或链接取 Facebook 公共主页资料：名称、简介、粉丝数、点赞数、类别、网站、创建日期等 | [`facebook.pages.get`](../apis/facebook/pages/get.md) | $0.002 / 次 |
| 按名称在 Meta 广告库里找广告主（Facebook 主页）：编号、名称、头像、类别、主页点赞数等 | [`meta.advertisers.search`](../apis/meta/advertisers/search.md) | $0.002 / 次 |
| 按广告库编号或链接取 Meta 广告库里的一条广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间等 | [`meta.ads.get`](../apis/meta/ads/get.md) | $0.002 / 次 |
| 按广告库编号或链接取 Meta 广告库里一条视频广告说的话，全文 | [`meta.ads.transcript.get`](../apis/meta/ads/transcript/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 查一个主页的全部广告分几步？

| 步骤 | 接口 | 拿到什么 |
| --- | --- | --- |
| 1 找广告主编号 | `facebook.pages.get` 传主页账号名或链接，取 `ext.ad_library_id`；或 `meta.advertisers.search` 按名称搜 | 广告库里的广告主编号（不是主页的 `id`） |
| 2 取广告 | `meta.advertisers.ads.list`：`id`，可加 `region`、`type=image\|video`、`sort=popular\|latest` | 一页 30 条广告 |
| 3 视频广告说了什么 | `meta.ads.transcript.get`：广告库编号或链接 | 视频里说的话，全文 |

## 按关键词搜呢？

`meta.ads.search` 传 `query`，可限定国家（`region`，两个字母）、只要图片或视频、按展示量或最新排；每条带广告主、文案、素材、落地页、是否还在投（`ext.active`）和投放平台（`ext.platforms`）。单条广告用 `meta.ads.get` 传广告库编号。

## 一个竞品要多少次调用？

1 次主页资料、3 页广告（约 90 条）、10 条视频的字幕，共 14 次，每次 $0.002。不用 Meta 开发者账号，失败不扣费。

Instagram 的帖子、评论、用户和 Reels 怎么采，官方 API 能取什么、不能取什么，见[Instagram 数据怎么采集](how-to-collect-instagram-data.md)。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取这 5 个品牌的 Facebook 主页（贴链接）在美国正在投的视频广告，各取最新 30 条，总结它们的卖点和行动号召”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Meta 广告库搜索，$0.002 / 次
npx dataxapi call meta.ads.search 'query=running shoes'

# Meta 广告主的广告，$0.002 / 次
npx dataxapi call meta.advertisers.ads.list 'id=182162001806727'

# Facebook 主页资料，$0.002 / 次
npx dataxapi call facebook.pages.get 'id=100044561550831'

# Meta 广告库搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call meta.ads.search 'query=running shoes' --pages 5 --max-spend 0.01 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/meta-ad-library-api/
