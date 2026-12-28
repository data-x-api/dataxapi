# B 站 API 校验密匙错误（-3）是什么意思

-3 是 B 站提示“API校验密匙错误”时带的代码。我们没有查到 B 站的公开说明，查到的反馈都来自第三方客户端。只是在用这类客户端，先升级或问作者。要用程序读 B 站数据，数据接口不要 B 站的 appkey：搜索一页 $0.002。DataXAPI 有十几个B站接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按 BV 号或链接取一个 B 站视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、标签、分区、IP 属地等 | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 / 次 |
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |
| 按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间 | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在哪里出现过

看这几例，它更像是和客户端怎么发请求有关，不像是你的账号被封。这是我们的判断，不是 B 站的说明。请求里的 `sign` 怎么算，这里不讲。

| 哪里 | 反馈了什么 |
| --- | --- |
| BiliRoaming-Rust-Server issue 102 | 带 `appkey` 和 `sign` 的请求，返回 `code` 为 -3 |
| downkyicore issue 504 | 扫码登录失败时提示它。有用户说国际版本有这个提示、中国版本正常；作者那边没复现 |
| PiliNara issue 55 | 搜索直播时内容带空格就提示它；作者定位到问题，下个版本修复 |

## 如果你是用程序读数据

每件事一次调用，每次 $0.002：`bilibili.videos.search` 传关键词，一页约 20 条；`bilibili.videos.get` 传视频链接；`bilibili.videos.comments.list` 取评论；`bilibili.users.videos.list` 取账号投稿。你只带 DataXAPI 的 Key，不用 `appkey`、`sign` 和 Cookie。失败不收费，1,000 次是 $2。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站视频搜索，$0.002 / 次
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# B站视频详情，$0.002 / 次
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# B站视频评论，$0.002 / 次
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# B站视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/bilibili/videos/search" \
  --data-urlencode "query=机械键盘" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`bilibili.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 【2026年9月键盘推荐】万字爆肝！开学季千元内性价比键盘自费实… | 超… | 15,676 | 1,537 | 1,490,952 | 2026-09-03 03:15 |
| 谁的机械键盘放我这里了！为电竞而生，雷蛇v3竞技版键盘开箱… | 侵… | 0 | 1 | 0 | 2026-10-11 23:42 |
| — | 让… | 1,651 | 565 | 98,212 | 2026-09-16 07:15 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- BiliRoaming-Rust-Server issue 102：code -3
- downkyicore issue 504
- PiliNara issue 55

## 接着看

- [B 站评论怎么批量导出](export-bilibili-comments.md)
- [B站 API 有哪些？视频、评论、UP 主数据怎么取](bilibili-data-apis.md)
- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](bilibili-mcp.md)
- [B 站视频评论怎么按最新时间取？](bilibili-comments-newest-first.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/bilibili-api-key-error-minus-3/
