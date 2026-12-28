# 如何批量获取一条推文的回复

用 2 个接口：X 帖子详情 → X 帖子回复列表。下面的示例一共 4 次调用，合计 $0.0063；失败的调用不收费。

拿到一条 X（推特）帖子下面的回复，按 X 自己的相关度一页一页往下翻：正文、作者、发布时间和互动数，再加上这条帖子本身的数据。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按帖子编号或链接取一条 X 帖子：正文、作者、发布时间、点赞、回复、转推、引用、书签和浏览数 | [`x.posts.get`](../apis/x/posts/get.md) | $0.0003 / 次 |
| 按帖子编号取一页这条 X 帖子下面的回复，按平台的相关度排 | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：X 帖子详情

按帖子编号，或按链接（传 `url`，x.com 或 twitter.com 上带 /status/ 的链接）取这条帖子。`metrics.comments` 是回复数，下一步用它的 `id`。（[X 帖子详情](../apis/x/posts/get.md)，$0.0003 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.get(id="2108198226532708497")
print(result["data"]["item"])
```

### 第 2 步：X 帖子回复列表

按帖子 `id` 取回复。X 的回复本身就是帖子，按帖子返回。翻页时把 `page.next_cursor` 作为 `cursor` 传进去，最后一页不带游标。（[X 帖子回复列表](../apis/x/posts/replies/list.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.replies.list(id="2108198226532708497")
print(result["data"]["items"])
```

## 示例花多少钱

取一次帖子本身，再翻三页回复

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [X 帖子详情](../apis/x/posts/get.md) | 1 | $0.0003 | $0.0003 |
| [X 帖子回复列表](../apis/x/posts/replies/list.md) | 3 | $0.002 | $0.006 |
| 合计 | 4 |  | $0.0063 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 每页约 35 条，最多 60 条；游标一小时内有效。
- 每条回复的 `post_id` 是这段对话的主帖编号。它直接回复的是哪一条（`parent_id`）、回复者的粉丝数和图片地址都不返回。
- 顺序是 X 的相关度，不是时间；要按时间看，自己按 `published_at` 排。
- 不存在的帖子按出错返回，可以重试一次，不计费；。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# X 帖子详情，$0.0003 / 次
npx dataxapi call x.posts.get 'id=2108198226532708497'

# X 帖子回复列表，$0.002 / 次
npx dataxapi call x.posts.replies.list 'id=2108198226532708497'

# X 帖子回复列表连取 5 页，花到上限就停，存成文件
npx dataxapi call x.posts.replies.list 'id=2108198226532708497' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`x.posts.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | Human eyes and brains 🤝 Satellit… |
| 作者 | N… |
| 赞 | 155 |
| 评论 | 7 |
| 浏览 | 10,638 |
| 发布时间 (UTC) | 2026-10-08 14:10 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 取 X 帖子 2108198226532708497 下面三页回复，按赞同、反对、提问分成三类。

## 接着看

- [盯推特账号，X 官方 API 太贵怎么办](../answers/watch-x-accounts-official-api-too-expensive.md)
- [推特（X）API 替代方案（2026）：每 1,000 条推文多少钱，逐家对比](../answers/x-twitter-api-alternatives-price-per-1000-tweets.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/x-post-replies/
