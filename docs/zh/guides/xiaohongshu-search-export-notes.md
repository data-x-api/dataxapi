# 如何按关键词搜索并导出小红书笔记

用 2 个接口：小红书笔记搜索 → 小红书笔记详情。下面的示例一共 13 次调用，合计 $0.26；失败的调用不收费。

按关键词一页页搜小红书笔记，再按编号取完整正文和话题标签。最后得到一张笔记表：标题、正文、作者、点赞收藏评论分享数、图片。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：小红书笔记搜索

按搜索词取一页笔记，`sort` 选综合、最新或最热。要更多，就把 `page.next_cursor` 作为 `cursor` 接着翻。这里的 `text` 只是搜索卡片上的摘录，标题也去掉了表情；每条的 `id` 拿去下一步取全文。（[小红书笔记搜索](../apis/xiaohongshu/notes/search.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.notes.search(query="咖啡")
print(result["data"]["items"])
```

### 第 2 步：小红书笔记详情

把笔记编号放进 `id`（也可以传笔记的网页长链接 `url`），返回完整正文、话题标签 `hashtags`、提到的账号 `mentions` 和图片 `images`。（[小红书笔记详情](../apis/xiaohongshu/notes/get.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.notes.get(id="6ac76250000000000a021233")
print(result["data"]["item"])
```

## 示例花多少钱

翻 3 页搜索结果，再取其中 10 篇笔记的完整内容

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [小红书笔记搜索](../apis/xiaohongshu/notes/search.md) | 3 | $0.02 | $0.06 |
| [小红书笔记详情](../apis/xiaohongshu/notes/get.md) | 10 | $0.02 | $0.2 |
| 合计 | 13 |  | $0.26 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 搜索一页最多 20 条。平台夹在结果里的广告不是笔记，会被去掉，所以一页可能不满 20 条。`page.next_cursor` 一小时内有效。
- 搜索结果里没有作者粉丝数和话题标签；两个接口都没有浏览数（`metrics.views`），这类字段写在 `meta.unavailable` 里。
- 取笔记详情时，编号填到 `id`。网页长链接、xhslink.com 短链或含链接的分享文字填到 `url`。
- 用命令行导出最省事：`dataxapi call` 加 `--pages` 连翻几页（每页单独计费，`--max-spend` 限定总花费），加 `--out` 把结果写成 JSON 文件。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在小红书搜“咖啡”，翻 3 页，再取前 10 篇笔记的完整正文和话题标签，整理成一张表。

## 接着看

- [小红书笔记搜索排名怎么批量查](../answers/xiaohongshu-search-rank-tracking.md)
- [扣子怎么接小红书数据](../answers/xiaohongshu-coze.md)
- [怎么监控小红书博主更新并自动提醒：博主和关键词每天查，有新笔记推到群里](../answers/xiaohongshu-creator-keyword-monitor.md)
- [Dify 怎么接小红书数据（MCP）](../answers/xiaohongshu-dify.md)
- [飞书多维表格怎么同步小红书笔记数据](../answers/xiaohongshu-feishu-base.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/xiaohongshu-search-export-notes/
