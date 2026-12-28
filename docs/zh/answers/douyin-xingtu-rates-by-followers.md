# 100 万粉丝的星图报价怎么查？按粉丝段批量查抖音达人报价

1 次搜索一页 20 位：报价每个达人都不一样，没有固定价，按粉丝段拉一批看分布最准。douyin.xingtu.creators.search 传昵称里的词和 followers_min=900000、followers_max=1100000，$0.004 一页，完整档带植入和定制视频报价、预期 CPM。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别 | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 具体怎么查？

1）搜索：`query` 填品类词（如“美食”“母婴”），按粉丝段填 `followers_min`、`followers_max`，加 `view=full`。每位的 `ext.rate_integrated`（植入视频）和 `ext.rate_custom`（定制视频）是星图上的报价，人民币元。

2）要每种合作形式的报价和结算方式，对挑中的达人用 `douyin.xingtu.creators.rates.get`，$0.04 一次。

3）把一批人的报价排一排，看中位数和高低两头，比任何一个“行情价”都准；同样粉丝的达人，报价会因类目、播放和互动差很多。

## 报价之外还该看什么？

预期 CPM（`ext.cpm_integrated`）是报价除以预期播放的千次成本，越低越划算；近 30 天播放中位数、互动率、完播率也在搜索的完整档里。要按 CPM 从低到高排，用 `sort=lowest_cpm`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在星图上搜昵称带‘美食’、粉丝 90 万到 110 万的达人，取 60 位，列出植入视频报价的中位数、最高和最低，再挑出预期 CPM 最低的 10 位”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人资料，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.get 'id=6763236383382306828'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [小红书蒲公英和星图的区别？两边的达人数据怎么对着看](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [抖音 MCP：在 Claude、Cursor 里查抖音视频和评论](douyin-mcp.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xingtu-rates-by-followers/
