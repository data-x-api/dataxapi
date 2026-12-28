# 抖音视频的完播率和播放量怎么查？（星图视频报告 API）

用 douyin.xingtu.videos.get，传视频编号或链接，一次 $0.004：返回星图对这条视频的数据报告，有播放量、完播率、互动率、点赞评论转发收藏和时长。星图收录的视频才有，多是星图达人的视频。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取星图对一条抖音视频的数据报告：播放量和各项互动数，加上完播率、互动率、时长等 | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 / 次 |
| 按星图达人编号取一页这位抖音达人的视频，从新到旧，带星图给的表现数据：播放数、点赞数、完播率、互动率、时长 | [`douyin.xingtu.creators.videos.list`](../apis/douyin/xingtu/creators/videos/list.md) | $0.004 / 次 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回什么？

完播率和互动率在完整档里，请求时加 `view: "full"`。

| 字段 | 是什么 |
| --- | --- |
| `metrics.views` | 播放量 |
| `ext.finish_rate` | 完播率：看完的播放占全部播放的比例，0 到 1 |
| `ext.interaction_rate` | 互动率：互动数除以播放数，0 到 1 |
| `metrics.likes` 等 | 点赞、评论、转发、收藏 |
| `author.followers` | 作者的粉丝数 |

## 哪些视频查得到？

星图收录的视频才有报告，多是星图达人（接商单的创作者）的视频；查不到的视频返回“不存在”。普通视频的点赞评论数用 `douyin.videos.get`，播放量用 `douyin.videos.metrics`。

## 投放前怎么用？

选达人时，先用 `douyin.xingtu.creators.videos.list` 列出达人最近的视频，再逐条取完播率，比只看点赞更能看出内容留不留得住人。接上 DataXAPI 后直接说：“取这个达人最近 10 条视频的完播率和互动率，算平均值”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图视频数据报告（播放量、完播率），$0.004 / 次
npx dataxapi call douyin.xingtu.videos.get 'id=7667629259711844858'

# 抖音星图达人作品表现，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.videos.list 'id=6763236383382306828'

# 抖音视频播放量，$0.002 / 次
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# 抖音星图达人作品表现连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.videos.list 'id=6763236383382306828' --pages 5 --max-spend 0.02 --out 结果.json
```

## 返回长什么样

`douyin.xingtu.videos.get` 在 2026-11-06 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 植物园萌宠开心农场… |
| 作者 | 植… |
| 赞 | 186 |
| 评论 | 2 |
| 分享 | 366 |
| 播放 | 45,902 |
| 发布时间 (UTC) | 2026-07-28 17:17 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音博主所有视频数据怎么导出](export-douyin-creator-videos.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [怎么把一个抖音博主所有视频的口播文案批量提取出来：四种做法和 50 条的总价](douyin-creator-videos-transcripts-bulk.md)
- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](douyin-competitor-monitor-daily.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-video-completion-rate/
