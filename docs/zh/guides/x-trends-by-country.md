# 如何获取 X（推特）各国热门话题

用 2 个接口：X 趋势榜 → X 帖子搜索。下面的示例一共 3 次调用，合计 $0.02；失败的调用不收费。

拿到 X（推特）趋势榜前 30 个话题和名次，可以是全球的，也可以是 10 个国家里任意一个的；再看某个话题下大家在发什么。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 取 X 当前的趋势榜前 30 条，带名次 | [`x.trends.list`](../apis/x/trends/list.md) | $0.009 / 次 |
| 按搜索词找 X 帖子，可按热门或最新排 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：X 趋势榜

不传 `region` 是全球榜；要某个国家的，传两个字母的国家代码：US、GB、CA、AU、IN、JP、DE、FR、BR、MX。每条有话题名 `name` 和名次 `rank`，下一步用 `name`。（[X 趋势榜](../apis/x/trends/list.md)，$0.009 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.trends.list()
print(result["data"]["items"])
```

### 第 2 步：X 帖子搜索

把某个话题的 `name` 作为 `query` 搜帖子，看大家在说什么。（[X 帖子搜索](../apis/x/posts/search.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.search(query="weather forecast")
print(result["data"]["items"])
```

## 示例花多少钱

取全球榜和美国榜各一次，再搜一页某个话题下的帖子

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [X 趋势榜](../apis/x/trends/list.md) | 2 | $0.009 | $0.018 |
| [X 帖子搜索](../apis/x/posts/search.md) | 1 | $0.002 | $0.002 |
| 合计 | 3 |  | $0.02 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 趋势榜是每 5 分钟刷新一次的快照，`meta.fetched_at` 写明是什么时候取的。
- 每个话题只有名字和名次，没有帖子数、热度，也没有编号。
- 只有这 10 个国家和全球榜；传别的代码会按参数错误拒绝，不会执行。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# X 趋势榜，$0.009 / 次
npx dataxapi call x.trends.list

# X 帖子搜索，$0.002 / 次
npx dataxapi call x.posts.search 'query=weather forecast'

# X 帖子搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call x.posts.search 'query=weather forecast' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`x.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| Our Earth Atmosphere 🌐🌏 50 websi… | T… | 238 | 37 | 8,357 | 2026-10-12 00:44 |
| There is a… | 🆅… | 74 | 7 | 1,041 | 2026-10-05 14:02 |
| Today’s weather forecast … Extre… | 🏛… | 24,819 | 819 | 1,645,722 | 2026-03-18 19:03 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 取 X 当前的美国榜和全球榜，告诉我哪些话题两个榜上都有。

## 接着看

- [怎么查某个国家的 X 热搜？](../answers/how-to-get-x-trends-for-a-country.md)
- [盯推特账号，X 官方 API 太贵怎么办](../answers/watch-x-accounts-official-api-too-expensive.md)
- [推特（X）API 替代方案（2026）：每 1,000 条推文多少钱，逐家对比](../answers/x-twitter-api-alternatives-price-per-1000-tweets.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](../answers/social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](../answers/overseas-social-media-data-api-how-to-choose.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/x-trends-by-country/
