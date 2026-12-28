# LinkedIn 广告库 API：按关键词或公司名查广告

1 次调用一页约 24 条：linkedin.ads.search 传关键词（query）或公司名（advertiser），可加国家 region，$0.002 一页，每条带广告主、文案、标题、图片和视频素材、落地页、投放起止时间、展示量档位、定向的语言和地区。DataXAPI 有十几个LinkedIn接口，一次 $0.0008 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词或公司名搜 LinkedIn 广告库里的广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间等 | [`linkedin.ads.search`](../apis/linkedin/ads/search.md) | $0.002 / 次 |
| 按编号或链接取 LinkedIn 广告库里的一条广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间等 | [`linkedin.ads.get`](../apis/linkedin/ads/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 按公司查要注意什么？

`advertiser` 按公司名查，不和 `query` 一起用；这家公司自己的其他主页（例如开发者主页）投的广告也可能在里面，看每条的广告主区分。单条广告用 `linkedin.ads.get` 传广告编号或广告库链接。

## 展示量和定向给到什么程度？

展示量是平台给的档位（`ext.impressions_range`），不是精确数；定向给语言（`ext.targeting_language`）和地区（`ext.targeting_location`），平台公开多少给多少。翻页把 `page.next_cursor` 作为 `cursor` 传回，失败不扣费。

LinkedIn 官方 API 能取什么，DataXAPI 的个人资料、职位、公司和帖子每次、每千条多少钱，见[LinkedIn API 价格](linkedin-api-pricing.md)。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“查这 3 家公司在 LinkedIn 广告库里最近投的广告，各取 2 页，比较它们的标题、行动号召和定向地区”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# LinkedIn 广告库搜索，$0.002 / 次
npx dataxapi call linkedin.ads.search 'query=cloud security'

# LinkedIn 广告详情，$0.002 / 次
npx dataxapi call linkedin.ads.get 'id=1588761774'

# LinkedIn 广告库搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call linkedin.ads.search 'query=cloud security' --pages 5 --max-spend 0.01 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [LinkedIn API 价格（2026）：官方接口能取什么，个人资料、职位、公司、帖子每千条多少钱](linkedin-api-pricing.md)
- 各平台一张表：[竞品广告查询接口：Meta（Facebook、Instagram）、Google、TikTok、LinkedIn 广告库](../data-types/ads.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/linkedin-ad-library-api/
