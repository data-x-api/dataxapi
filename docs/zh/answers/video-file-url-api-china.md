# 有没有能提取视频链接的接口？抖音、小红书、视频号拿视频文件地址

3 个平台各 1 次调用：抖音 douyin.videos.get 返回 ext.video_url（$0.002），小红书视频笔记 xiaohongshu.videos.get 返回 ext.video_url 和平台的中文字幕（$0.02），视频号 wechat_channels.videos.get 返回 ext.video_url 和解密用的 ext.decode_key（$0.02）；地址会过期，拿到就用。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取一条抖音视频或图文：文案、作者、互动数、发布时间 | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 / 次 |
| 按笔记编号或链接取一篇小红书视频笔记：标题、正文、作者、互动数，加上视频文件地址、时长、封面、平台生成的中文字幕等 | [`xiaohongshu.videos.get`](../apis/xiaohongshu/videos/get.md) | $0.02 / 次 |
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |
| 给一条抖音视频或图文的编号、链接或分享口令，返回它的全部文件地址：无水印视频的各档清晰度（另给一个平台的播放跳转地址）等 | [`douyin.videos.media.get`](../apis/douyin/videos/media/get.md) | $0.002 / 次 |
| 给一篇小红书视频笔记的编号、链接或分享文字，返回无水印视频的全部文件地址：每种编码等 | [`xiaohongshu.videos.media.get`](../apis/xiaohongshu/videos/media/get.md) | $0.02 / 次 |
| 给一条视频号作品的编号、分享链接或搜索结果的 export/ 编号，返回视频文件地址（带宽高、大小、时长）、封面等 | [`wechat_channels.videos.media.get`](../apis/wechat_channels/videos/media/get.md) | $0.02 / 次 |
| 给一条抖音视频的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题等 | [`douyin.videos.transcript.get`](../apis/douyin/videos/transcript/get.md) | $0.002 / 次，另加 $0.0038 / 分钟 |
| 给一篇小红书视频笔记的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题等 | [`xiaohongshu.videos.transcript.get`](../apis/xiaohongshu/videos/transcript/get.md) | $0.02 / 次，另加 $0.0038 / 分钟 |
| 给一条视频号作品的分享链接、编号或搜索结果的 export/ 编号，返回视频里说的话：全文等 | [`wechat_channels.videos.transcript.get`](../apis/wechat_channels/videos/transcript/get.md) | $0.02 / 次，另加 $0.0038 / 分钟 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三个平台有什么不同？

地址和密钥每次返回都不同，要用同一次返回的那一对。这些地址是平台自己的，下载时注意版权和平台规则。

| 平台 | 传什么 | 拿到什么 |
| --- | --- | --- |
| 抖音 | 视频编号、链接或整段分享口令 | 签过名的视频地址、时长、封面；每次返回的地址都是新签的，旧地址过几周会打不开 |
| 小红书 | 视频笔记的编号或链接（图文笔记用笔记详情） | 视频文件地址、时长、封面、平台生成的中文字幕（SRT，可当文字稿） |
| 视频号 | 作品编号、搜索结果的 export/ 编号或分享链接 | 加密的视频文件地址和解密密钥：只有开头 131072 字节加了密，用 `ext.decode_key` 作种子跑 ISAAC64 生成密钥流异或回去，就是能播放的 MP4 |

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取这条抖音视频的视频地址和时长”，或者“取这篇小红书视频笔记的字幕，整理成文字稿”。

## 要一条作品的全部无水印文件，或者视频里说的话，用哪个接口？

每个平台各有一个文件接口和一个转文字接口，都是传链接或分享文案（也可以传编号）就行。文件接口返回无水印视频的各档清晰度、封面和图片，每个文件是 `files` 里的一项，带宽高和大小；转文字接口返回全文、每一句的起止时间和现成的 SRT 字幕，可以区分说话人。B 站、快手、微博也有这两种接口。

地址打不开（403）：文件带了 `headers` 的（比如 B 站要带 Referer），取文件时把这些请求头一起带上；抖音、小红书、视频号的地址原样取，不用带请求头。地址过期了（`expires_at` 是签名里写的过期时间）或打不开了，再调一次拿新地址。视频号的地址和密钥要用同一次返回的那一对。

转文字时，5 分钟以内的视频当场返回文字。5 分钟到 2 小时的先回一个 `job`，`status` 是 `processing`：过 `retry_after_seconds` 秒后带着 `job` 再调同一个接口取文字，提交后 24 小时内有效，价格一样，只在取到文字时收。没人说话、失败不收费。

一个博主的视频批量转：先用账号作品列表拿到他的作品，抖音 `douyin.users.videos.list`（一页 $0.002）、小红书 `xiaohongshu.users.notes.list`（一页 $0.02）、视频号 `wechat_channels.users.videos.list`（一页 $0.02），再把每条的编号或链接逐条传给转文字接口。不写代码也行：装上现成的 Skill [博主视频转文字](../skills/creator-transcripts.md)，跟你的 AI 说是哪个博主，它取最近的作品，把 5 分钟以内的逐条转成文字，排成一张表。

`wechat_channels.videos.media.get` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”：`files` 里是视频和封面的地址，`decrypt` 里是解密方法、密钥和加了密的字节数。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读。

| 平台 | 全部文件 | 视频里说的话 |
| --- | --- | --- |
| 抖音 | `douyin.videos.media.get`，$0.002 一次；另给平台的播放跳转地址 `stable_url` | `douyin.videos.transcript.get`，每次 $0.002，另按视频时长每分钟 $0.0038 |
| 小红书 | 视频笔记 `xiaohongshu.videos.media.get`，$0.02 一次，带平台字幕文件；图文笔记的原图和实况图 `xiaohongshu.notes.media.get`，$0.02 一次 | `xiaohongshu.videos.transcript.get`，每次 $0.02，识别语音的另按每分钟 $0.0038，用平台字幕的不另收 |
| 视频号 | `wechat_channels.videos.media.get`，$0.02 一次；另给解密方法和密钥 `decrypt` | `wechat_channels.videos.transcript.get`，每次 $0.02，另按视频时长每分钟 $0.0038；解密由我们完成 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频详情，$0.002 / 次
npx dataxapi call douyin.videos.get 'id=7694940173372575014'

# 小红书视频笔记详情（视频地址和字幕），$0.02 / 次
npx dataxapi call xiaohongshu.videos.get 'id=6ac7701f000000001800508c'

# 微信视频号作品详情，$0.02 / 次
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/wechat_channels/videos/media/get" \
  --data-urlencode "id=14559898883113486609" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`wechat_channels.videos.media.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "d3eaa234-4ceb-45a8-a6ab-c9b37fd52ca7",
  "data": {
    "item": {
      "post_id": "14833772479643579233",
      "type": "video",
      "title": "实测一个月周末露营，结论有点意外",
      "author": {
        "id": "v2_060000231003b20f64765bfb093d8f881405da47994648edacfebae30a3cee9664717acdb4@finder",
        "name": "认真生活的阿雅"
      },
      "duration": 30,
      "files": [
        {
          "kind": "video",
          "quality": "1080p",
          "width": 1080,
          "height": 1920,
          "size": 23054585,
          "format": "mp4",
          "duration": 30,
          "url": "https://www.dataxapi.com/examples/14008566095158451105"
        },
        {
          "kind": "cover",
          "quality": null,
          "width": null,
          "height": null,
          "size": null,
          "format": null,
          "duration": null,
          "url": "https://www.dataxapi.com/examples/14875544654647004266"
        }
      ],
      "decrypt": {
        "method": "isaac64_xor_head",
        "key": "441143331",
        "bytes": 131072
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_channels.videos.media.get",
    "result_status": "complete",
    "fetched_at": "2026-10-12T19:04:01.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "files.index": "platform",
      "files.codec": "capability",
      "files.bitrate": "capability",
      "files.title": "platform",
      "files.lang": "platform",
      "files.watermark": "capability",
      "files.backup_urls": "capability",
      "files.expires_at": "capability",
      "files.headers": "platform",
      "files.stable_url": "platform",
      "files.live": "platform"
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

- [抖音视频的播放地址（下载链接）怎么用 API 拿到？](douyin-video-play-url-api.md)
- [小红书视频怎么用 API 拿到视频地址和字幕？](xiaohongshu-video-url-subtitles-api.md)
- [怎么把一个抖音博主所有视频的口播文案批量提取出来：四种做法和 50 条的总价](douyin-creator-videos-transcripts-bulk.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音视频的完播率和播放量怎么查？（星图视频报告 API）](douyin-video-completion-rate.md)
- 教程：[小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案](../guides/video-to-text-xiaohongshu-bilibili-douyin.md)
- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/video-file-url-api-china/
