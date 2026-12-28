# 竞品广告查询接口：Meta（Facebook、Instagram）、Google、TikTok、LinkedIn 广告库

按关键词或广告主查公开的广告库：DataXAPI 有 13 个这样的接口，覆盖 4 个平台，一次 $0.002 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来看竞品在投什么素材、投了多久、投在哪些国家。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| Meta 广告库 | [Meta 广告详情](../apis/meta/ads/get.md) | `meta.ads.get` | $0.002 / 次 |
| Meta 广告库 | [Meta 广告库搜索](../apis/meta/ads/search.md) | `meta.ads.search` | $0.002 / 次 |
| Meta 广告库 | [Meta 广告主的广告](../apis/meta/advertisers/ads/list.md) | `meta.advertisers.ads.list` | $0.002 / 次 |
| Meta 广告库 | [Meta 广告主搜索](../apis/meta/advertisers/search.md) | `meta.advertisers.search` | $0.002 / 次 |
| TikTok | [TikTok 广告库搜索](../apis/tiktok/ads/search.md) | `tiktok.ads.search` | $0.002 / 次 |
| TikTok | [TikTok 广告库广告详情](../apis/tiktok/ads/get.md) | `tiktok.ads.get` | $0.002 / 次 |
| TikTok | [TikTok 创意中心热门广告详情](../apis/tiktok/creative_center/ads/get.md) | `tiktok.creative_center.ads.get` | $0.002 / 次 |
| TikTok | [TikTok 创意中心热门广告搜索](../apis/tiktok/creative_center/ads/search.md) | `tiktok.creative_center.ads.search` | $0.002 / 次 |
| Google 广告 | [Google 广告详情](../apis/google/ads/get.md) | `google.ads.get` | $0.002 / 次 |
| Google 广告 | [Google 广告主的广告](../apis/google/advertisers/ads/list.md) | `google.advertisers.ads.list` | $0.002 / 次 |
| Google 广告 | [Google 广告主搜索](../apis/google/advertisers/search.md) | `google.advertisers.search` | $0.002 / 次 |
| LinkedIn | [LinkedIn 广告详情](../apis/linkedin/ads/get.md) | `linkedin.ads.get` | $0.002 / 次 |
| LinkedIn | [LinkedIn 广告库搜索](../apis/linkedin/ads/search.md) | `linkedin.ads.search` | $0.002 / 次 |

## 每个接口给什么

- **Google 广告详情**：按编号或链接取 Google 广告透明度中心里的一条广告：形态、标题、描述、落地页、图片和视频素材、首次和最近一次展示的时间、展示过的国家或地区、总展示量区间（平台公布时）。
- **Google 广告主的广告**：按广告主编号取它在 Google 广告透明度中心里的广告：形态（文字、图片、视频）、首次和最近一次展示的时间、广告截图。
- **Google 广告主搜索**：按名称在 Google 广告透明度中心找广告主：编号、名称、登记的国家或地区、平台估计的广告数。
- **LinkedIn 广告详情**：按编号或链接取 LinkedIn 广告库里的一条广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间、展示量档位、定向的语言和地区。
- **LinkedIn 广告库搜索**：按关键词或公司名搜 LinkedIn 广告库里的广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间、展示量档位、定向的语言和地区。
- **Meta 广告详情**：按广告库编号或链接取 Meta 广告库里的一条广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间、投放到哪些平台、是否还在投。
- **Meta 广告库搜索**：按关键词搜 Meta 广告库（Facebook、Instagram 等）里正在投放的广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间。
- **Meta 广告主的广告**：按广告主（Facebook 主页）的编号取它在 Meta 广告库里正在投放的广告：文案、标题、图片和视频素材、落地页、投放起止时间。
- **Meta 广告主搜索**：按名称在 Meta 广告库里找广告主（Facebook 主页）：编号、名称、头像、类别、主页点赞数、关联的 Instagram 账号。
- **TikTok 广告库搜索**：按关键词或广告主名字搜 TikTok 公开广告库（欧洲地区投放的广告）：广告主、标题、视频和图片素材、首次和最近一次展示的时间、触达人数档位。
- **TikTok 广告库广告详情**：按编号或链接取 TikTok 公开广告库里的一条广告：广告主、标题、视频和图片素材、落地页、首次和最近一次展示的时间、投放的国家、投放目标。
- **TikTok 创意中心热门广告详情**：按编号取 TikTok 创意中心的一条热门广告（Top Ads）：广告视频、文案、品牌名、落地页、点赞数、评论数、分享数、时长、投放目标、行业代号、投放的国家。
- **TikTok 创意中心热门广告搜索**：按关键词搜 TikTok 创意中心的热门广告（Top Ads）：广告视频、文案、品牌名、点赞数、时长、投放目标。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google 广告主搜索，$0.002 / 次
npx dataxapi call google.advertisers.search 'query=nike'

# LinkedIn 广告库搜索，$0.002 / 次
npx dataxapi call linkedin.ads.search 'query=cloud security'

# Meta 广告主搜索，$0.002 / 次
npx dataxapi call meta.advertisers.search 'query=puma'

# LinkedIn 广告库搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call linkedin.ads.search 'query=cloud security' --pages 5 --max-spend 0.01 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
