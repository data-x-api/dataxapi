# 小红书视频怎么用 API 拿到视频地址和字幕？

用小红书视频笔记接口 xiaohongshu.videos.get，传笔记编号或链接，一次 $0.02：返回视频文件地址（H.264 的 MP4）、时长、封面，以及平台给这条视频生成的中文字幕（SRT 文件，带时间轴）。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一篇小红书视频笔记：标题、正文、作者、互动数，加上视频文件地址、时长、封面、平台生成的中文字幕等 | [`xiaohongshu.videos.get`](../apis/xiaohongshu/videos/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 给一篇小红书视频笔记的编号、链接或分享文字，返回无水印视频的全部文件地址：每种编码等 | [`xiaohongshu.videos.media.get`](../apis/xiaohongshu/videos/media/get.md) | $0.02 / 次 |
| 给一篇小红书图文笔记的编号、链接或分享文字，返回每张图片的无水印原图地址（平台保存的最大尺寸，带宽高和格式）等 | [`xiaohongshu.notes.media.get`](../apis/xiaohongshu/notes/media/get.md) | $0.02 / 次 |
| 给一篇小红书视频笔记的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题等 | [`xiaohongshu.videos.transcript.get`](../apis/xiaohongshu/videos/transcript/get.md) | $0.02 / 次，另加 $0.0038 / 分钟 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回什么？

笔记本身的标题、正文、作者、点赞收藏评论数，加上这些（在完整档里，请求时加 `view: "full"`）：

| 字段 | 是什么 |
| --- | --- |
| `ext.video_url` | 视频文件地址，H.264 的 MP4，平台播放用的那一份 |
| `ext.subtitle_url` | 平台生成的中文字幕，SRT 文件，带时间轴；平台没生成时为空 |
| `ext.duration` | 视频时长，秒 |
| `ext.cover_url` | 视频封面 |

## 图文笔记能用吗？

不能，这个接口只取视频笔记。传图文笔记的编号会返回“不存在”；图文笔记用笔记详情 `xiaohongshu.notes.get`，它也能读视频笔记的文字和互动数，只是不带视频地址和字幕。下架或不可见的笔记会返回“已不可见”。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“把这条小红书视频的字幕取下来，整理成文字稿并总结要点（贴链接）”。用这些视频和文字时请遵守平台规则和作者的版权。

## 要无水印的每档文件，或者平台没给字幕的视频的文字，怎么拿？

文件用 `xiaohongshu.videos.media.get`，传视频笔记的编号、链接或分享文字，一次 $0.02：返回无水印视频每种编码（H.264、H.265 等）的每一档，带宽高、码率和大小，另有备用地址，以及封面和平台生成的字幕文件（SRT，按语言给）。图文笔记的无水印原图和实况图用 `xiaohongshu.notes.media.get`，一次 $0.02。

地址打不开（403）或过期了：小红书的地址原样取就行，不用带请求头；别的平台的文件带了 `headers` 的（比如 B 站要带 Referer），取文件时把这些请求头一起带上。主地址打不开就换 `backup_urls` 里的备用地址，都打不开了再调一次拿新地址。

平台没给字幕的视频，用 `xiaohongshu.videos.transcript.get`：传链接、分享文案或编号，有平台字幕的直接用字幕，没有的识别语音，都返回全文、每一句的起止时间和现成的 SRT 字幕。每次 $0.02，识别语音的另按视频时长每分钟 $0.0038，用平台字幕的不另收；没人说话、失败不收费。

5 分钟以内的视频当场返回文字。5 分钟到 2 小时的先回一个 `job`，`status` 是 `processing`：过 `retry_after_seconds` 秒后带着 `job` 再调同一个接口取文字，提交后 24 小时内有效，价格一样，只在取到文字时收。

一个博主的视频批量转：先用 `xiaohongshu.users.notes.list` 翻页拿到他的笔记（一页 $0.02），再把其中视频笔记的编号或链接逐条传给 `xiaohongshu.videos.transcript.get`。不写代码也行：装上现成的 Skill [博主视频转文字](../skills/creator-transcripts.md)，跟你的 AI 说是哪个博主，它取最近的作品，把 5 分钟以内的逐条转成文字，排成一张表。

`xiaohongshu.videos.media.get` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书视频笔记详情（视频地址和字幕），$0.02 / 次
npx dataxapi call xiaohongshu.videos.get 'id=6ac7701f000000001800508c'

# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/videos/media/get" \
  --data-urlencode "id=6ac7701f000000001800508c" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`xiaohongshu.videos.media.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "3ec4992d-dda6-42cb-9ef4-dc7747932788",
  "data": {
    "item": {
      "post_id": "6611b329000000001a2828ff",
      "type": "video",
      "title": "关于周末露营，我踩过的五个坑",
      "author": { "id": "6d819c8a00000000b2088b38", "name": "小林的周末" },
      "duration": 85,
      "files": [
        {
          "kind": "video",
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "h264",
          "bitrate": 2336329,
          "size": 24901764,
          "format": "mp4",
          "duration": 85.268,
          "lang": null,
          "watermark": false,
          "url": "https://www.xiaohongshu.com/explore/6b6461f800000000777633d7",
          "backup_urls": [
            "https://www.xiaohongshu.com/explore/6593898400000000e555c826",
            "https://www.xiaohongshu.com/explore/664aafcc00000000cc397d5b"
          ]
        },
        {
          "kind": "video",
          "quality": "720p",
          "width": 720,
          "height": 1280,
          "codec": "h265",
          "bitrate": 956555,
          "size": 10195443,
          "format": "mp4",
          "duration": 85.268,
          "lang": null,
          "watermark": false,
          "url": "https://www.xiaohongshu.com/explore/62954f2900000000862c7fec",
          "backup_urls": [
            "https://www.xiaohongshu.com/explore/6525f4d100000000ecd3a15a",
            "https://www.xiaohongshu.com/explore/6ba7148d00000000dd92957b"
          ]
        },
        // … 另有 4 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.videos.media.get",
    "result_status": "complete",
    "fetched_at": "2026-11-06T16:42:10.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "files.index": "platform",
      "files.title": "platform",
      "files.expires_at": "capability",
      "files.headers": "platform",
      "files.stable_url": "platform",
      "files.live": "platform",
      "decrypt": "platform"
    },
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书笔记搜索排名怎么批量查](xiaohongshu-search-rank-tracking.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [怎么监控小红书博主更新并自动提醒：博主和关键词每天查，有新笔记推到群里](xiaohongshu-creator-keyword-monitor.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [飞书多维表格怎么同步小红书笔记数据](xiaohongshu-feishu-base.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-video-url-subtitles-api/
