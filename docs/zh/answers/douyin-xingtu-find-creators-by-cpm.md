# 星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人

1 次搜索就能筛：douyin.xingtu.creators.search 传昵称里的词，加 cpm_max（预期 CPM 不高于多少元）和 sort=lowest_cpm（CPM 从低到高），还可以按粉丝数和性别筛，每页 20 位、$0.004。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 参数怎么填？

注意：`sort=lowest_cpm` 是平台按推广口径的 CPM（`ext.cpm_promoted`）排的，和 `ext.cpm_integrated` 的顺序不一定一样；要严格按植入 CPM 排，拿到结果后按 `ext.cpm_integrated` 再排一次。

| 参数 | 意思 |
| --- | --- |
| `query` | 必填，按达人昵称里的词匹配 |
| `cpm_min`、`cpm_max` | 植入视频预期 CPM 的上下限，人民币元，比的是 `ext.cpm_integrated` |
| `followers_min`、`followers_max` | 粉丝数上下限 |
| `gender` | `female` 或 `male` |
| `sort` | `relevance`（默认）或 `lowest_cpm` |

## CPM 低就一定划算吗？

预期 CPM 用的是平台预估的播放数。加 `view=full` 还能看到近 30 天的互动率 `ext.interaction_rate_30d`、完播率 `ext.completion_rate_30d` 和播放中位数 `ext.views_median_30d`，CPM 低但完播率、互动率也低的，实际效果未必好。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在星图搜昵称带‘健身’、粉丝 5 万以上、CPM 不超过 30 元的达人，按 CPM 从低到高列 20 个，附完播率”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人传播数据，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [100 万粉丝的星图报价怎么查？按粉丝段批量查抖音达人报价](douyin-xingtu-rates-by-followers.md)
- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [小红书蒲公英 CPE 和抖音星图 CPE 有什么不同？](xiaohongshu-pgy-cpe-vs-xingtu-cpe.md)
- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xingtu-find-creators-by-cpm/
