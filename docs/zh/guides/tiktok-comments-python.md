# 如何用 Python 批量获取 TikTok 评论

用 2 个接口：TikTok 视频搜索 → TikTok 视频评论。下面的示例一共 11 次调用，合计 $0.022；失败的调用不收费。

按一个话题拿到相关 TikTok 视频下面的评论：正文、评论者、点赞数、回复数、发布时间，每页 50 条。下面每一步都有 Python 写法，也有 cURL、TypeScript 和命令行。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按视频编号或链接取一页 TikTok 评论，每页 50 条：正文、评论者和评论者账号的国家或地区、点赞数、回复数等 | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：TikTok 视频搜索

先按关键词搜视频。每条结果有 `id` 和评论数 `metrics.comments`，下一步用 `id`。手上已经有视频链接的可以跳过这一步，下一步也能直接传 `url`。（[TikTok 视频搜索](../apis/tiktok/videos/search.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.search(query="space station")
print(result["data"]["items"])
```

### 第 2 步：TikTok 视频评论

按视频 `id` 取评论。在 Python 里写个循环：把 `page.next_cursor` 作为 `cursor` 传进去，直到 `page.has_more` 为 false，每一轮把 `data.items` 追加到你的表里。（[TikTok 视频评论](../apis/tiktok/videos/comments/list.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.comments.list(id="7665840565958872333")
print(result["data"]["items"])
```

## 示例花多少钱

搜一页视频，再给前 5 条视频各取两页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [TikTok 视频搜索](../apis/tiktok/videos/search.md) | 1 | $0.002 | $0.002 |
| [TikTok 视频评论](../apis/tiktok/videos/comments/list.md) | 10 | $0.002 | $0.02 |
| 合计 | 11 |  | $0.022 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 评论每页 50 条，视频搜索每页 30 条；游标一小时内有效。
- 评论下面的回复不在这个列表里。评论上的 `metrics.comments` 是它的回复数，回复要用评论回复接口，按评论编号和所在视频编号取。
- 评论没有单独的链接，不返回 `url`。
- 这里和其他几家每 1,000 条视频、评论多少钱，见[TikTok 数据 API 替代方案：每 1,000 条视频、评论多少钱](../answers/tiktok-data-api-alternatives-price-per-1000-videos.md)。
- 分不清“视频不存在”和“视频下没有评论”：两种都返回空页。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok 视频评论，$0.002 / 次
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok 视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`tiktok.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| What if the stars you're watchin… | C… | 353 | 11 | 19 | 7,561 | 2026-10-11 23:17 |
| Into the Eye of a Dying Star 🌌 J… | C… | 1,511 | 30 | 33 | 36,055 | 2026-09-29 16:12 |
| Zooming Into a Young Star’s Cosm… | C… | 3,202 | 54 | 95 | 70,498 | 2026-09-14 14:23 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 在 TikTok 搜“space station”，给排在前面的 5 条视频各取两页评论，整理成一张表。

## 接着看

- [ChatGPT 能读 TikTok 吗？](../answers/can-chatgpt-read-tiktok.md)
- [TikTok 评论怎么导出 CSV](../answers/export-tiktok-comments-csv.md)
- [TikTok 数据 API 替代方案（2026）：每 1,000 条视频、评论多少钱，逐家对比](../answers/tiktok-data-api-alternatives-price-per-1000-videos.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](../answers/api-response-too-many-tokens.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](../answers/social-media-data-api-price-per-1000-posts.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/tiktok-comments-python/
