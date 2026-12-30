# 小红书视频怎么转文字？用平台字幕直接拿文字稿

1 个接口就够，不用自己做语音识别：小红书会给视频生成中文字幕，xiaohongshu.videos.get 一次 $0.02 把字幕文件地址（ext.subtitle_url，SRT 格式）连同视频一起返回，下载后去掉时间轴就是文字稿。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一篇小红书视频笔记：标题、正文、作者、互动数，加上视频文件地址、时长、封面、平台生成的中文字幕等 | [`xiaohongshu.videos.get`](../apis/xiaohongshu/videos/get.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |
| 给一篇小红书视频笔记的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题等 | [`xiaohongshu.videos.transcript.get`](../apis/xiaohongshu/videos/transcript/get.md) | $0.02 / 次，另加 $0.0038 / 分钟 |
| 给一篇小红书视频笔记的编号、链接或分享文字，返回无水印视频的全部文件地址：每种编码等 | [`xiaohongshu.videos.media.get`](../apis/xiaohongshu/videos/media/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三步拿到文字稿

1. 调 `xiaohongshu.videos.get`，传笔记链接，加 `view: "full"`。

2. 下载 `ext.subtitle_url` 指向的 SRT 文件：一段一行，带起止时间。

3. 去掉序号和时间轴，把各段连起来，就是全文；要按时间引用时保留时间轴。

## 要知道的

字幕是平台自动生成的，口音重、背景音乐大的视频可能有错字。平台没给这条视频生成字幕时，`ext.subtitle_url` 为空，这时改调 `xiaohongshu.videos.transcript.get`：它先用平台字幕，没有字幕就识别视频里的语音，返回带时间的全文。

批量做：先用 `xiaohongshu.notes.search` 按关键词找视频笔记，或用 `xiaohongshu.users.notes.list` 列出一个博主的笔记，再逐条取字幕。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“把这个博主最近 10 条视频笔记的字幕都取下来，每条用三句话总结”。

## 一批小红书视频，怎么一次全转成文字？

用一个现成的开源工具：贴一批笔记链接，或者给一个博主的主页取最近几条，每条出一份带时间的文字稿，另有一张总表，写明标题、时长、字数，没有稿的写原因。B 站、抖音、快手、视频号的链接也能混在一起。

工具是我们开源的 [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)，一个 Python 文件，不用装别的包。先加 `--plan` 看最多花多少，再转；`--max-spend` 是上限。中途断了，用同一条命令再跑，转过的不再花钱。2026 年 12 月 24 日真跑，36氪 一条 3 分 33 秒的视频转出 1,081 字，$0.0352。

批量转，两种给法：

```bash
git clone https://github.com/data-x-api/bulk-video-transcripts && cd bulk-video-transcripts
export DATAXAPI_API_KEY=dx_...
python3 transcripts.py --plan --file links.txt
python3 transcripts.py --file links.txt
python3 transcripts.py --creator https://www.xiaohongshu.com/user/profile/60963da8000000000100b971 --latest 10
```

装了 uv 的不用下载代码，把 `python3 transcripts.py` 换成 `uvx bulk-video-transcripts`，后面照写。

## 平台没给字幕的视频怎么转文字？

用转文字接口 `xiaohongshu.videos.transcript.get`，传笔记链接、分享文案或编号：有平台字幕的直接用字幕，没有的识别语音，都返回全文、每一句的起止时间和现成的 SRT 字幕，要区分说话人就加 `speakers: "yes"`。每次 $0.02，识别语音的另按视频时长每分钟 $0.0038，不足一分钟按一分钟，用平台字幕的不另收；没人说话、失败不收费。

文字是哪来的，看完整档（加 `view: "full"`）的 `ext.source`：`platform_subtitle` 是平台字幕，`speech_recognition` 是识别的语音；`ext.srt` 是现成的 SRT 文本，可以直接存成 .srt 文件。

5 分钟以内的视频当场返回文字。5 分钟到 2 小时的先回一个 `job`，`status` 是 `processing`：过 `retry_after_seconds` 秒后带着 `job` 再调同一个接口取文字，提交后 24 小时内有效，价格一样，只在取到文字时收。

一个博主的视频批量转：先用 `xiaohongshu.users.notes.list` 翻页拿到他的笔记（一页 $0.02），再把其中视频笔记的编号或链接逐条传给 `xiaohongshu.videos.transcript.get`。不写代码也行：装上现成的 Skill [博主视频转文字](../skills/creator-transcripts.md)，跟你的 AI 说是哪个博主，它取最近的作品，把 5 分钟以内的逐条转成文字，排成一张表。

要视频文件本身，用 `xiaohongshu.videos.media.get`（一次 $0.02），给每档无水印文件和备用地址，地址不用带请求头；打不开（403）或过期了就换 `backup_urls`，都打不开了再调一次拿新地址。别的平台的文件带了 `headers` 的（比如 B 站要带 Referer），取文件时把这些请求头一起带上。

`xiaohongshu.videos.transcript.get` 的请求在“直接跑”，一份录制的真实返回在“返回长什么样”。代码里的 Key 从环境变量 `DATAXAPI_API_KEY` 读。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书视频笔记详情（视频地址和字幕），$0.02 / 次
npx dataxapi call xiaohongshu.videos.get 'id=6ac7701f000000001800508c'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书用户笔记，$0.02 / 次
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/videos/transcript/get" \
  --data-urlencode "id=6ac7701f000000001800508c" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`xiaohongshu.videos.transcript.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "99eeaa23-bff9-4cdf-909f-a936b10a46aa",
  "data": {
    "item": {
      "post_id": "6a5178d600000000903e4fc9",
      "status": "done",
      "text": "大家好，今天带大家看一下我这次周末露营带的东西。先说结论：轻、能装进一个包、不怕摔。下面一件一件说。",
      "segments": [
        {
          "start": 0.06,
          "end": 4.155,
          "text": "大家好，今天带大家看一下我这次周末露营带的东西。",
          "speaker": null
        },
        {
          "start": 4.155,
          "end": 5.565,
          "text": "先说结论：轻、能装进一个包、不怕摔。",
          "speaker": null
        },
        // … 另有 25 条
      ],
      "duration": 85,
      "post": {
        "title": "周末露营装备清单，新手照着买就行",
        "text": "大家好，今天带大家看一下我这次周末露营带的东西。先说结论：轻、能装进一个包、不怕摔。下面一件一件说。",
        "url": "https://www.xiaohongshu.com/explore/6d8f5eeb00000000c912b62e",
        "published_at": "2026-10-08T12:01:43.000Z",
        "duration": 85,
        "author": { "id": "6d96544c000000000dda5560", "name": "山野咖啡馆" },
        "metrics": { "likes": 1370, "comments": 10 }
      }
    }
  },
  "warnings": [
    {
      "code": "fields_unparsed",
      "item": 0,
      "fields": ["job", "retry_after_seconds", "ext.charged_in"]
    }
  ],
  "meta": {
    "capability": "xiaohongshu.videos.transcript.get",
    "result_status": "complete",
    "fetched_at": "2026-11-21T10:00:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "lang": "capability" },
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

- [小红书视频怎么用 API 拿到视频地址和字幕？](xiaohongshu-video-url-subtitles-api.md)
- [怎么监控小红书博主更新并自动提醒：博主和关键词每天查，有新笔记推到群里](xiaohongshu-creator-keyword-monitor.md)
- [小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选](best-xiaohongshu-data-api.md)
- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](xiaohongshu-mcp-without-login.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-video-to-text/
