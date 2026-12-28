# 如何批量导出抖音视频评论

用 3 个接口：抖音视频搜索 → 抖音视频评论 → 抖音评论回复。下面的示例一共 12 次调用，合计 $0.042；失败的调用不收费。

按关键词搜出一批抖音视频，把每条视频下的评论一页页取下来，再展开回复多的评论。最后得到一张评论表：正文、评论者、点赞数、回复数、发布时间。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在的视频编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间 | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：抖音视频搜索

按搜索词取一页视频。`sort` 可以按最新或最多点赞排，`published_within` 可以只要最近一天、一周或半年的。每条的 `id` 是视频编号，下一步要的就是它；`metrics.comments` 是评论数，可以先挑评论多的。（[抖音视频搜索](../apis/douyin/videos/search.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.search(query="露营")
print(result["data"]["items"])
```

### 第 2 步：抖音视频评论

把视频编号放进 `id`，一页最多 20 条评论。要下一页，就把返回的 `page.next_cursor` 作为 `cursor` 再调一次。每条评论的 `id` 和 `post_id`，加上回复数 `metrics.comments`，下一步用。（[抖音视频评论](../apis/douyin/videos/comments/list.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.comments.list(id="7694940173372575014")
print(result["data"]["items"])
```

### 第 3 步：抖音评论回复

挑回复多的评论，把它的 `id` 放进 `id`、`post_id` 放进 `post_id`，取这条评论下的回复，一页最多 20 条，翻页方法和评论一样。（[抖音评论回复](../apis/douyin/comments/replies/list.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.comments.replies.list(id="7655660369926603557", post_id="7655283400210664719")
print(result["data"]["items"])
```

## 示例花多少钱

一页搜索结果（8 条视频），每条视频取第一页评论，再展开其中 3 条评论的回复

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [抖音视频搜索](../apis/douyin/videos/search.md) | 1 | $0.02 | $0.02 |
| [抖音视频评论](../apis/douyin/videos/comments/list.md) | 8 | $0.002 | $0.016 |
| [抖音评论回复](../apis/douyin/comments/replies/list.md) | 3 | $0.002 | $0.006 |
| 合计 | 12 |  | $0.042 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 已经有视频链接、只要表格的，用我们开源的命令行工具 [douyin-comments-export](https://github.com/data-x-api/douyin-comments-export)：装了 uv 的直接 `uvx douyin-comments-export 视频链接`，评论存成 CSV，加 `--replies` 连回复一起，先报价再取。
- 评论和回复一页最多 20 条。`page.next_cursor` 一小时内有效，要接着翻就在这之内用。
- 搜索结果里没有播放数（`metrics.views`），评论没有单独的链接（`url`），这些字段会写在 `meta.unavailable` 里。要评论者的 IP 属地，加 `view=full`，在 `ext.ip_location` 里。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音评论回复，$0.002 / 次
npx dataxapi call douyin.comments.replies.list 'id=7655660369926603557' 'post_id=7655283400210664719'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`douyin.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在抖音搜“露营”，取前 8 条视频下面的第一页评论，再把回复最多的 3 条评论的回复也取出来，整理成一张表。

## 接着看

- [抖音评论怎么批量导出，挖用户需求](../answers/export-douyin-comments-user-needs.md)
- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](../answers/douyin-comment-ip-location-stats.md)
- [抖音开放平台能查别人的视频和评论吗](../answers/douyin-open-platform-api.md)
- [抖音数据怎么导出？](../answers/export-douyin-data.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](../answers/api-response-too-many-tokens.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/douyin-video-comments/
