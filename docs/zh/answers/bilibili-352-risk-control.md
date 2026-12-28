# B 站 -352 风控校验失败是什么意思

-352 是 B 站网页接口返回的代码，提示语是“风控校验失败”。我们没有查到 B 站的公开说明，开源工具反馈是取账号投稿时遇到，和出口 IP、会话有关。用数据接口不用处理它：账号投稿一页 $0.002，你只带 Key 和用户编号。DataXAPI 有十几个B站接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按用户编号取一页 B 站用户投稿的视频，新的在前：标题、简介、播放数、评论数、弹幕数、时长、发布时间 | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 / 次 |
| 按用户编号取 B 站用户资料：昵称、签名、头像、是否认证和认证说明、粉丝数、关注数、投稿视频数、累计获赞、账号等级等 | [`bilibili.users.get`](../apis/bilibili/users/get.md) | $0.002 / 次 |
| 按 BV 号或链接取一个 B 站视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、标签、分区、IP 属地等 | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 / 次 |
| 按 BV 号取一页 B 站视频评论，可按热门或最新排：正文、评论者和他的等级、点赞数、回复数、发布时间 | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么会遇到

自己写程序读 B 站时会遇到。yutto issue 876 里，`/x/space/wbi/arc/search` 间歇性返回 `-352`，返回里带 `v_voucher`，频率稍高就变成 HTTP 412；报告说这和出口 IP、会话有关，和查的是谁无关。RSSHub issue 16979 里，取账号投稿的路由也是这句提示。所以签名对了也可能遇到。怎么绕过，这里不讲。

## 不想管它怎么办

每件事一次调用，每次 $0.002：`bilibili.users.videos.list` 取账号投稿，一页约 30 条，`id` 是用户编号（mid）；`bilibili.users.get` 取账号；`bilibili.videos.get` 和 `bilibili.videos.comments.list` 取视频和评论。不用你的签名、Cookie 和代理。100 个账号每周查一次，一个月 400 次，$0.8。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# B站用户投稿，$0.002 / 次
npx dataxapi call bilibili.users.videos.list 'id=8047632'

# B站用户资料，$0.002 / 次
npx dataxapi call bilibili.users.get 'id=8047632'

# B站视频详情，$0.002 / 次
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# B站用户投稿连取 5 页，花到上限就停，存成文件
npx dataxapi call bilibili.users.videos.list 'id=8047632' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/bilibili/users/videos/list" \
  --data-urlencode "id=8047632" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`bilibili.users.videos.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 评论 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 影视飓风的直升机？怪东西分享9… | 影… | 2,707 | 2,166,840 | 2026-10-09 09:00 |
| 面具比命还重要？墨西哥摔跤手的生活，有多疯… | 影… | 3,700 | 4,974,461 | 2026-09-29 09:00 |
| 三个两亿像素？OPPO Find X10 Pro Max… | 影… | 1,544 | 1,266,614 | 2026-09-28 09:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- yutto issue 876：账号投稿返回 -352 和 412
- RSSHub issue 16979：错误码 -352

## 接着看

- [B站 API 有哪些？视频、评论、UP 主数据怎么取](bilibili-data-apis.md)
- [B 站评论怎么批量导出](export-bilibili-comments.md)
- [B 站视频评论怎么按最新时间取？](bilibili-comments-newest-first.md)
- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](bilibili-mcp.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- 教程：[导出 B 站视频弹幕：给 BV 号，存成 CSV](../guides/export-bilibili-danmaku.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/bilibili-352-risk-control/
