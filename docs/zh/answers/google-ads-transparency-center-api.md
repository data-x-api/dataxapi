# Google 广告透明度中心 API：查一个广告主的广告、文案和投放地区

3 个接口：google.advertisers.search 按名称找广告主编号，google.advertisers.ads.list 取他的广告（一页 40 条，带形态、首次和最近展示时间、截图），google.ads.get 取单条的标题、描述、落地页、展示过的地区和展示量区间，每次 $0.002。DataXAPI 有 5 个Google 广告接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按名称在 Google 广告透明度中心找广告主：编号、名称、登记的国家或地区、平台估计的广告数 | [`google.advertisers.search`](../apis/google/advertisers/search.md) | $0.002 / 次 |
| 按广告主编号取它在 Google 广告透明度中心里的广告：形态（文字、图片、视频）、首次和最近一次展示的时间、广告截图 | [`google.advertisers.ads.list`](../apis/google/advertisers/ads/list.md) | $0.002 / 次 |
| 按编号或链接取 Google 广告透明度中心里的一条广告：形态、标题、描述、落地页、图片和视频素材等 | [`google.ads.get`](../apis/google/ads/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每一步传什么？

广告列表不带文案和落地页，要这些再用 `google.ads.get` 逐条取。失败不扣费。

| 接口 | 传什么 | 返回什么 |
| --- | --- | --- |
| `google.advertisers.search` | 广告主或品牌名，`region` 默认美国 | 编号（AR 开头）、名称、登记国家、估计广告数 |
| `google.advertisers.ads.list` | 广告主编号，可加 `region`、`type=text\|image\|video` | 广告形态、首次和最近展示时间、截图，一页 40 条 |
| `google.ads.get` | 广告编号（AR…/CR…）或透明度中心链接 | 标题、描述、落地页、素材、展示过的地区、总展示量区间（平台公布时） |

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“查 nike 在 Google 广告透明度中心里最近在英国展示的视频广告，取 40 条，再挑 10 条看文案和落地页”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google 广告主搜索，$0.002 / 次
npx dataxapi call google.advertisers.search 'query=nike'

# Google 广告主的广告，$0.002 / 次
npx dataxapi call google.advertisers.ads.list 'id=AR16735076323512287233'

# Google 广告详情，$0.002 / 次
npx dataxapi call google.ads.get 'id=AR16735076323512287233/CR13384474926044413953'

# Google 广告主的广告连取 5 页，花到上限就停，存成文件
npx dataxapi call google.advertisers.ads.list 'id=AR16735076323512287233' --pages 5 --max-spend 0.01 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- 各平台一张表：[竞品广告查询接口：Meta（Facebook、Instagram）、Google、TikTok、LinkedIn 广告库](../data-types/ads.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/google-ads-transparency-center-api/
