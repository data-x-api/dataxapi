# 如何按关键词搜索 X（推特）帖子

用 1 个接口：X 帖子搜索。下面的示例一共 5 次调用，合计 $0.01；失败的调用不收费。

拿到符合搜索词的 X（推特）帖子，按热门或最新排：正文、作者、发布时间，以及点赞、回复、转推、书签和浏览数。搜索词里可以用 X 自己的搜索语法，比如 `from:账号名`。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找 X 帖子，可按热门或最新排 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：X 帖子搜索

把搜索词作为 `query` 传进去，`sort` 选 `popular`（默认）或 `latest`。要更多就把这一页的 `page.next_cursor` 作为下一次调用的 `cursor`。（[X 帖子搜索](../apis/x/posts/search.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.search(query="weather forecast")
print(result["data"]["items"])
```

## 示例花多少钱

翻五页搜索结果，最多 100 条帖子

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [X 帖子搜索](../apis/x/posts/search.md) | 5 | $0.002 | $0.01 |
| 合计 | 5 |  | $0.01 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 每页 20 条，游标一小时内有效。
- `metrics.comments` 是回复数，`metrics.favorites` 是书签数，`metrics.reposts` 是转推数；引用数单独放在 `ext.quotes`。
- X 没有分享数，所以不返回 `metrics.shares`；帖子标题和是否置顶也不返回。
- 想看某条帖子下面的回复，把它的 `id` 传给帖子回复接口。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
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

> 用 DataXAPI 在 X 上按最新搜“weather forecast”，取 100 条帖子，告诉我哪些账号发得最多。

## 接着看

- [怎么查某个国家的 X 热搜？](../answers/how-to-get-x-trends-for-a-country.md)
- [盯推特账号，X 官方 API 太贵怎么办](../answers/watch-x-accounts-official-api-too-expensive.md)
- [推特（X）API 替代方案（2026）：每 1,000 条推文多少钱，逐家对比](../answers/x-twitter-api-alternatives-price-per-1000-tweets.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](../answers/social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](../answers/overseas-social-media-data-api-how-to-choose.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/x-search-posts-by-keyword/
