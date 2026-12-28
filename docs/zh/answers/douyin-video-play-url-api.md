# 抖音视频的播放地址（下载链接）怎么用 API 拿到？

用抖音视频详情接口 douyin.videos.get，传视频编号或链接，返回的 ext.video_url 就是视频的播放地址，一次 $0.002；视频搜索和账号作品列表返回的每条视频也带这个地址。地址会过期，拿到后尽快用。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 给一条抖音视频或图文的编号、链接或分享口令，返回它的全部文件地址：无水印视频的各档清晰度（另给一个平台的播放跳转地址）等 | [`douyin.videos.media.get`](../apis/douyin/videos/media/get.md) | $0.002 / 次 |
| 按音乐编号取一首抖音音乐：名字、作者、时长、音频文件地址（多为 MP3）、封面等 | [`douyin.music.get`](../apis/douyin/music/get.md) | $0.002 / 次 |
| 给一条抖音视频的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题等 | [`douyin.videos.transcript.get`](../apis/douyin/videos/transcript/get.md) | $0.002 / 次，另加 $0.0038 / 分钟 |

出错、超时不收费。参数和返回字段点接口编号看。

## 哪些接口带播放地址？

三个接口返回的每条视频都带 `ext.video_url`，还有时长 `ext.duration`（秒）和封面 `ext.cover_url`。这几个字段在完整档里，请求时加 `view: "full"`。图文作品没有视频，就没有这几项。

| 手里有什么 | 接口 | 价格 |
| --- | --- | --- |
| 一条视频的编号、链接或分享口令 | `douyin.videos.get` | $0.002 |
| 一个关键词 | `douyin.videos.search` | $0.02 一页 |
| 一个账号 | `douyin.users.videos.list` | $0.002 一页 |

## 地址能用多久？

这是平台签过名的地址，会过期：我们实测 10 月录下的地址，到 11 月已经打不开。拿到后尽快下载或播放；过期了就再调一次接口拿新的。我们只返回地址，不存视频。

用这些视频时请遵守平台规则和作者的版权。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“把这条抖音视频的播放地址给我（贴链接）”，或者“把这个账号最近 20 条视频的播放地址和时长做成表”。

## 无水印的各档文件、背景音乐和视频里说的话怎么拿？

文件用 `douyin.videos.media.get`，传视频编号、链接或整段分享口令，一次 $0.002：返回无水印视频的各档清晰度（每档带宽高、编码和码率）、封面、背景音乐，图文作品给每张图的 JPEG 和实况图视频，每个文件是 `files` 里的一项。`codec` 是 bytevc2 的那档很多播放器放不了，要通用格式就挑 h264 或 h265。

地址打不开（403）或过期了：抖音的地址原样取就行，不用带请求头；别的平台的文件带了 `headers` 的（比如 B 站要带 Referer），取文件时把这些请求头一起带上。`expires_at` 是地址签名里写的过期时间，过了或打不开了，再调一次拿新地址；每个视频文件另给一个 `stable_url`，是平台的播放跳转地址，比 `url` 用得久。

背景音乐的名字、作者、时长、音频文件（多为 MP3）、是不是商用音乐和用它发过作品的人数，用 `douyin.music.get` 按音乐编号取，一次 $0.002。

视频里说的话用 `douyin.videos.transcript.get`，传链接或分享文案，返回全文、每一句的起止时间和现成的 SRT 字幕，可以区分说话人。每次 $0.002，另按视频时长每分钟 $0.0038，不足一分钟按一分钟；没人说话、失败不收费。

5 分钟以内的视频当场返回文字。5 分钟到 2 小时的先回一个 `job`，`status` 是 `processing`：过 `retry_after_seconds` 秒后带着 `job` 再调同一个接口取文字，提交后 24 小时内有效，价格一样，只在取到文字时收。

一个博主的视频批量转：先用 `douyin.users.videos.list` 翻页拿到他的作品（一页 $0.002），再把每条的编号或链接逐条传给 `douyin.videos.transcript.get`。不写代码也行：装上现成的 Skill [博主视频转文字](../skills/creator-transcripts.md)，跟你的 AI 说是哪个博主，它取最近的作品，把 5 分钟以内的逐条转成文字，排成一张表。

`douyin.videos.media.get` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频详情，$0.002 / 次
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/douyin/videos/media/get" \
  --data-urlencode "id=7694940173372575014" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`douyin.videos.media.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "91269756-7751-463e-983d-46d8da516a46",
  "data": {
    "item": {
      "post_id": "7833109286609086520",
      "type": "video",
      "title": "关于周末露营，我踩过的五个坑",
      "author": {
        "id": "MS4wLjABAAAAym-ezULCocGd6O4LOtyemCC70xSavR-Fz9TkEy9fr5y",
        "name": "一颗柠檬糖"
      },
      "duration": 17.62,
      "files": [
        {
          "kind": "video",
          "index": null,
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "bytevc2",
          "bitrate": 660528,
          "size": 1454980,
          "format": "mp4",
          "duration": 17.62,
          "title": null,
          "watermark": false,
          "url": "https://www.douyin.com/video/7532013836158439430",
          "backup_urls": [
            "https://www.douyin.com/video/7103843412149753325"
          ],
          "expires_at": "2026-10-12T23:42:12.000Z",
          "stable_url": "https://www.douyin.com/video/7379017266167968009",
          "live": null
        },
        {
          "kind": "video",
          "index": null,
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "bytevc2",
          "bitrate": 560639,
          "size": 1234949,
          "format": "mp4",
          "duration": 17.62,
          "title": null,
          "watermark": false,
          "url": "https://www.douyin.com/video/7218692493584648804",
          "backup_urls": [
            "https://www.douyin.com/video/7806649436349130471"
          ],
          "expires_at": "2026-10-12T23:42:12.000Z",
          "stable_url": "https://www.douyin.com/video/7069581524645027774",
          "live": null
        },
        // … 另有 6 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.videos.media.get",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:41:55.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "files.lang": "platform",
      "files.headers": "platform",
      "decrypt": "platform"
    },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么把一个抖音博主所有视频的口播文案批量提取出来：四种做法和 50 条的总价](douyin-creator-videos-transcripts-bulk.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](douyin-competitor-monitor-daily.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音评论怎么批量导出，挖用户需求](export-douyin-comments-user-needs.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-video-play-url-api/
