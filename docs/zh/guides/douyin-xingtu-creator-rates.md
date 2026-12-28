# 如何查询抖音星图达人报价

用 2 个接口：抖音星图达人搜索 → 抖音星图达人商业报价。下面的示例一共 6 次调用，合计 $0.204；失败的调用不收费。

按昵称在星图上搜到达人，再取他的商业报价：每种合作形式的价格、结算方式、现在接不接。投放前比价、筛达人都用得上。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：抖音星图达人搜索

按昵称里的词搜星图达人，一页 20 位。每条的 `id` 是星图达人编号，下一步要的就是它。加 `view=full` 还能先看到植入视频、定制视频两档报价（`ext.rate_integrated`、`ext.rate_custom`）和预估播放数（`ext.expected_views`），用来粗筛。（[抖音星图达人搜索](../apis/douyin/xingtu/creators/search.md)，$0.004 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.xingtu.creators.search(query="美食")
print(result["data"]["items"])
```

### 第 2 步：抖音星图达人商业报价

把星图达人编号放进 `id`，返回这位达人每种合作形式的报价。`rates` 里每条有合作形式 `name`、报价 `amount`、结算方式 `settlement`，`open` 说明现在接不接这种合作。（[抖音星图达人商业报价](../apis/douyin/xingtu/creators/rates/get.md)，$0.04 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.xingtu.creators.rates.get(id="6629656444889202692")
print(result["data"]["item"])
```

## 示例花多少钱

搜一页星图达人（20 位），挑 5 位取完整报价

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [抖音星图达人搜索](../apis/douyin/xingtu/creators/search.md) | 1 | $0.004 | $0.004 |
| [抖音星图达人商业报价](../apis/douyin/xingtu/creators/rates/get.md) | 5 | $0.04 | $0.2 |
| 合计 | 6 |  | $0.204 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 星图达人编号是一串数字，和抖音账号编号不是一回事，其他星图接口要的也是它。搜索结果里没有抖音账号编号和抖音号（`account_id`、`username`），要的话用星图达人资料接口按编号取。
- 谈好报价，拿到抖音 sec_uid 后，用[抖音投放周表](../apis/douyin/videos/batch/get.md)复查每号最近三条作品的赞评及其较上周的变化。
- 报价的货币看 `currency`。没有固定价的合作形式（比如按播放量结算的），`amount` 是 `null`。
- 搜索按达人昵称匹配，不按内容；`page.next_cursor` 一小时内有效。报价接口取不到报价时不扣费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在抖音星图搜“美食”相关的达人，挑粉丝最多的 5 位，把他们每种合作形式的报价和结算方式列成一张表。

## 接着看

- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](../answers/douyin-xingtu-find-creators-by-cpm.md)
- [100 万粉丝的星图报价怎么查？按粉丝段批量查抖音达人报价](../answers/douyin-xingtu-rates-by-followers.md)
- [星图怎么批量筛达人、看报价](../answers/douyin-xingtu-creators-bulk-filter.md)
- [怎么查一个抖音号有没有商品橱窗、能不能直播带货、是不是蓝 V？](../answers/douyin-account-showcase-live-selling.md)
- [抖音 MCP：在 Claude、Cursor 里查抖音视频和评论](../answers/douyin-mcp.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/douyin-xingtu-creator-rates/
