# 如何把 TikTok 视频转成文字

用 2 个接口：TikTok 用户作品 → TikTok 视频字幕。下面的示例一共 11 次调用，合计 $0.022；失败的调用不收费。

拿到 TikTok 视频里说的话：完整文字和带起止时间的分段。可以按链接取一条，也可以把一个账号的视频挨个取。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号名取一页 TikTok 用户发布的视频，每页 10 条：文案、互动数、发布时间、封面和播放地址，可按最新或最热排 | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 / 次 |
| 按视频编号或链接取 TikTok 视频里说的话：全文和带时间的分段，可用 lang 指定字幕语言 | [`tiktok.videos.transcript.get`](../apis/tiktok/videos/transcript/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：TikTok 用户作品

要整个账号一起转，先按账号名取作品列表，每页 10 条，默认从新到旧（`sort=popular` 按最热）。下一步用每条的 `id`。只转手上这一条的，直接看下一步。（[TikTok 用户作品](../apis/tiktok/users/videos/list.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.users.videos.list(username="nasa")
print(result["data"]["items"])
```

### 第 2 步：TikTok 视频字幕

按视频 `id` 或链接（传 `url`）取字幕。`text` 是全文，`segments` 是一句一句的分段，`start`、`end` 是起止秒数。（[TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.transcript.get(id="7665840565958872333")
print(result["data"]["item"])
```

## 示例花多少钱

取一页账号作品，再逐条取这 10 条视频的字幕

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [TikTok 用户作品](../apis/tiktok/users/videos/list.md) | 1 | $0.002 | $0.002 |
| [TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) | 10 | $0.002 | $0.02 |
| 合计 | 11 |  | $0.022 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 只有 TikTok 上带字幕的视频才取得到，不少视频没有。没有字幕的返回 `not_found`，不存在的视频也是同样的返回。上面的账单是最多花这么多。
- 返回里不说明字幕是什么语言，不返回 `lang`。
- 作品列表每页 10 条，游标一小时内有效。
- 要一次转很多条，用我们开源的 [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)：贴一批链接或给一个账号主页，每条出一份 Markdown，另有一张总表写明哪条没有、为什么。2026 年 12 月 24 日取 @nasa 最近 5 条，一共 $0.012，其中 3 条有字幕。
- 返回的只是原话。要摘要或翻译，让你自己的 AI 拿 `text` 去写。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 用户作品，$0.002 / 次
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# TikTok 视频字幕，$0.002 / 次
npx dataxapi call tiktok.videos.transcript.get 'id=7665840565958872333'

# TikTok 用户作品连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.users.videos.list 'username=nasa' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`tiktok.users.videos.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| Something big just landed on Tik… | N… | 103,312 | 3,021 | 3,253 | 1,592,522 | 2026-07-21 20:09 |
| NASA’s mission reached across th… | N… | 5,555 | 183 | 89 | 74,442 | 2026-10-10 17:21 |
| We just released hundreds of new… | N… | 21,710 | 1,382 | 924 | 225,067 | 2026-10-10 15:26 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 取 TikTok 账号 @nasa 最新 10 条视频的字幕，每条用一句话总结。

## 接着看

- [ChatGPT 能读 TikTok 吗？](../answers/can-chatgpt-read-tiktok.md)
- [TikTok 达人的粉丝数和视频数据怎么批量查？一批账号的粉丝、获赞、近期播放和互动率](../answers/tiktok-creators-followers-video-stats-bulk.md)
- [TikTok 评论怎么导出 CSV](../answers/export-tiktok-comments-csv.md)
- [TikTok 数据 API 替代方案（2026）：每 1,000 条视频、评论多少钱，逐家对比](../answers/tiktok-data-api-alternatives-price-per-1000-videos.md)
- 教程：[小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案](../guides/video-to-text-xiaohongshu-bilibili-douyin.md)
- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/tiktok-video-transcript/
