# 抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计

1 页 20 条一次 $0.002：douyin.videos.comments.list 传视频编号或链接，加 view=full，每条评论带 ext.ip_location（省份，海外为国家）；一直翻页取完，按省份数一数就是评论区的地域分布，回复用 douyin.comments.replies.list 同样带属地。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按评论编号和它所在的视频编号取一页这条评论下的回复：正文、回复者、点赞数、发布时间 | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 / 次 |
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 要多少次调用？

一页最多 20 条，1,000 条评论约 50 页，就是 50 次调用，每次 $0.002。热门视频评论多，可以只取前几页做抽样。翻页把 `page.next_cursor` 作为 `cursor` 传回，失败不扣费。

## IP 属地能精确到城市吗？

不能，平台只显示到省份，海外显示国家；没显示的评论为 null。统计时把 null 单列一类。账号主页的属地用 `douyin.users.get` 的 `ext.ip_location`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取这条抖音视频（贴链接）的前 500 条评论和带属地的回复，按省份统计人数，列出前 10 个省和各自最常说的话”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音评论回复，$0.002 / 次
npx dataxapi call douyin.comments.replies.list 'id=7655660369926603557' 'post_id=7655283400210664719'

# 抖音用户资料，$0.002 / 次
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.videos.comments.list` 在 2026-10-16 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| …终于有人能懂我设计的意义 | 酒… | 11,209 | 1 | 2026-10-10 07:45 |
| 好聪明呀，瞬间赋予了灵魂… | 🎻… | 2,656 | 1 | 2026-10-10 07:43 |
| 此时的设计师：你看，终于有人能懂… | 浩… | 2,937 | 1 | 2026-10-10 07:44 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音评论怎么批量导出，挖用户需求](export-douyin-comments-user-needs.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [怎么查一个抖音号有没有商品橱窗、能不能直播带货、是不是蓝 V？](douyin-account-showcase-live-selling.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-comment-ip-location-stats/
