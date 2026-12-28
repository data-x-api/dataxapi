# 抖音 sec_uid 是什么？和 uid、抖音号有什么区别？

sec_uid 是抖音主页链接里 MS4wLjABAAAA 开头的那一长串，DataXAPI 的账号接口要的就是它。uid 是账号的数字编号，巨量算数的接口要它。抖音号是用户自己定、可以改的那个号。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 按抖音账号的数字编号取巨量算数给的达人核心指标：最近一周和最近一个月平均每天新增的点赞、分享、评论数和平台口径的涨粉数等 | [`douyin.index.creators.metrics`](../apis/douyin/index/creators/metrics.md) | $0.002 / 次 |
| 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别 | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一个账号的三种编号

主页的网页链接是 `https://www.douyin.com/user/<sec_uid>`。据公开的开源项目说明，`sec_uid` 是稳定的作者主键；抖音号（字段 `unique_id`）用户可以改，所以从不拿它当键。

| 编号 | 样子（虚构） | 在 DataXAPI 里 |
| --- | --- | --- |
| `sec_uid` | `MS4wLjABAAAAexampleexampleexample` | `douyin.users.get`、`douyin.users.videos.list` 的 `id`；返回里账号的 `id` |
| `uid` | 一串数字 | `douyin.index.creators.metrics`、`douyin.users.history` 的 `id`；星图达人的 `ext.uid` |
| 抖音号 | 用户自己定的字母和数字 | 返回在 `username` 里；不作为参数 |

## 怎么从一种换到另一种

有主页链接，就把它填进 `douyin.users.get` 的 `url`：返回的 `id` 是 `sec_uid`，`username` 是抖音号。用户没设抖音号时，`username` 是抖音分配的那串数字。

如果是星图达人，用一个星图达人编号调 `douyin.xingtu.creators.get`，三种都能拿到：`account_id` 是 `sec_uid`，`username` 是抖音号，`ext.uid` 是数字编号（`view=full`）。星图达人编号本身又是另一串数字，不是抖音账号的编号。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音用户资料，$0.002 / 次
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音巨量算数达人核心指标，$0.002 / 次
npx dataxapi call douyin.index.creators.metrics 'id=66598046050'

# 抖音用户视频连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.users.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 名称 | 衡… |
| 粉丝 | 4,022 |
| 作品 | 1,094 |
| 关注 | 115 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- MediaCrawler（开源项目）：解析抖音主页链接
- Douyin_TikTok_Download_API（开源项目）：常见问题和术语表

## 接着看

- [怎么用 AI 给账号做诊断和复盘](ai-account-audit-and-review.md)
- [怎么查一个抖音号有没有商品橱窗、能不能直播带货、是不是蓝 V？](douyin-account-showcase-live-selling.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-sec-uid/
