# 抖音热门视频的评论热词和点赞者省份怎么一起查？

把同一个视频编号分别交给评论关键词和点赞省份接口，每次 $0.0025 起，两次合计 $0.0055，失败不扣费。结果可以并排看，不能据此判断某个省的人说了哪句话。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 查一条热门视频的评论分词与权重，用权重比较话题热度，不把它当作评论条数 | [`douyin.videos.comment_keywords.list`](../apis/douyin/videos/comment_keywords/list.md) | $0.0025 / 次 |
| 查一条热门视频的点赞者省份分布，按 0 到 1 的比率返回，0.099876 约为 9.99% | [`douyin.videos.like_provinces.list`](../apis/douyin/videos/like_provinces/list.md) | $0.003 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 取抖音最近一天的视频榜：低粉爆款、高点赞率、高完播率或高涨粉率，带播放数、点赞数、作者粉丝数 | [`douyin.videos.trending`](../apis/douyin/videos/trending.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 从热门榜拿一个视频号，两个请求都用它

先从热门榜选视频，把长编号当字符串保存。12 月 30 日用 `7723961837167214312` 实测，第一份结果有 80 个词，第二份有 34 行地区数据。做多条视频的表，用视频号和采集时间关联，不用标题配对。

这条视频里“妈妈”的权重为 17，“人格”为 12。权重可以排出先回看哪个词，不能还原有多少人提过。要判断语气，回到原评论，找带这个词的完整句子和回复。

## 省份一列如何放进表格

在表格中把 `share` 直接设置为百分比，保留两位小数。如果先乘 100 再设置百分比，广东一行会被放大到约 999%。这组数据只描述点赞者，不能代替播放地区或成交地区。

| 省份 | 原始比率（截取） | 显示值 |
| --- | --- | --- |
| 广东 | 0.09987598 | 9.99% |
| 山东 | 0.07809074 | 7.81% |

## 给投放团队的交付表

保留一个视频主表，再分两张表存 `word`、`weight` 和 `province`、`share`。把 80 个词和 34 个地区逐行配对会凭空制造 2720 个组合。只在主表汇总前三个词、前三个地区和原视频链接。

已知 100 个视频号，逐条做这两项共 $0.55，不含另取热门榜和原评论的调用。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音热门视频评论关键词，$0.0025 / 次
npx dataxapi call douyin.videos.comment_keywords.list 'id=7723961837167214312'

# 抖音热门视频点赞者省份分布，$0.003 / 次
npx dataxapi call douyin.videos.like_provinces.list 'id=7723961837167214312'

# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/douyin/videos/comment_keywords/list" \
  --data-urlencode "id=7723961837167214312" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`douyin.videos.comment_keywords.list` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "d224df8f-0516-43fd-a420-6e047988be83",
  "data": {
    "items": [
      { "video_id": "7905044737140178743", "word": "妈妈", "weight": 17 },
      // … 另有 79 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 80
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.videos.comment_keywords.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:35.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音评论怎么批量导出，挖用户需求](export-douyin-comments-user-needs.md)
- [抖音数据怎么导出？](export-douyin-data.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-hot-video-comment-words-liker-provinces/
