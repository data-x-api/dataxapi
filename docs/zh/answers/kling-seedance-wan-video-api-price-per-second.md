# 可灵、即梦、万相、海螺视频 API 每秒多少钱？

DataXAPI 都按秒收费，同一个 Key 换着用：即梦 Seedance $0.03402 起，PixVerse $0.035556 起，万相 $0.05 起，海螺 $0.08，可灵 $0.084 起。5 秒 720p 的视频，便宜的一条约 $0.36，贵的约 $1.26。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用可灵 4.5、4.0、4.0 Flash 或 3.0 按提示词或首尾帧生成视频等 | [`kling.videos.generate`](../apis/kling/videos/generate.md) | $0.084 到 $0.246 / 秒 |
| 用即梦 Seedance 2.0 到 2.6 按提示词或首尾帧生成视频，清晰度按版本从 480p 到 4K，按秒计费等 | [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | $0.03402 到 $1.01088 / 秒 |
| 用通义万相 3.0、3.0 Prime、HappyWan、HappyWan Prime 按提示词或首尾帧生成视频等 | [`wan.videos.generate`](../apis/wan/videos/generate.md) | $0.05 到 $0.28 / 秒 |
| 用 MiniMax 海螺 H3 按提示词或首尾帧生成 768p 视频，按秒计费，按任务号取文件 | [`hailuo.videos.generate`](../apis/hailuo/videos/generate.md) | $0.08 / 秒 |
| 用 PixVerse V7 按提示词或首尾帧生成视频，480p 到 2K，按秒计费，按任务号取文件 | [`pixverse.videos.generate`](../apis/pixverse/videos/generate.md) | $0.035555555555555556 到 $0.26666666666666666 / 秒 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在 DataXAPI 上，即梦、可灵和其他模型哪个便宜？

看档位：出 480p 草稿，即梦 Seedance 2.0 mini 最便宜，$0.03402 一秒；720p 是 PixVerse V7，$0.07111；即梦和可灵比，720p 即梦 2.0 mini 便宜，1080p 可灵 4.0（$0.235）比即梦 2.6（$0.62208）便宜一半多。

下表是美元每秒，2026 年 12 月 22 日。最后一列是一条 5 秒 720p 视频的价格；海螺只有 768p，可灵 4.5 只有 1080p。Seedance 还有 2.0、2.5 和 4K 档，提交前报价会列出单价。

| DataXAPI 上的模型和版本 | 480p | 720p | 1080p | 5 秒一条 |
| --- | --- | --- | --- | --- |
| PixVerse V7 | $0.03556 | $0.07111 | $0.14222 | $0.36 |
| 即梦 Seedance 2.0 mini | $0.03402 | $0.0756 | — | $0.38 |
| 海螺 H3 | — | $0.08（768p） | — | $0.4 |
| 可灵 4.0 Flash | — | $0.094 | — | $0.47 |
| 万相 3.0 | $0.05 | $0.1 | $0.2 | $0.5 |
| 即梦 Seedance 2.6 Flash | — | $0.10152 | $0.20412 | $0.51 |
| 可灵 4.0 | — | $0.157 | $0.235 | $0.79 |
| 即梦 Seedance 2.6 | — | $0.25272 | $0.62208 | $1.26 |
| 可灵 4.5 | — | — | $0.246 | $1.23（1080p） |

## 先出草稿再出成片，能省多少？

一条 5 秒的广告要试 6 个版本：用即梦 Seedance 2.0 mini 的 720p 出 6 条，约 $2.27；选中的那条再用 Seedance 2.6 出 1080p，约 $3.11，合计 $5.38。6 条全用 2.6 的 1080p，是 $18.66。提示词两边通用，成片那条改三个参数：`version=2_6`、`resolution=1080p`、`seconds=5`。

## 提交后怎么拿到视频？

先报价，看到这一条最多多少钱；提交后立刻拿到任务号；生成好了用任务号取下载链接，链接会过期，拿到就存下来。要固定画面从哪里开始、到哪里结束，就在 `image_urls` 里传一张首帧图，或首尾两张图；万相的 Prime 版只收文字。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 可灵视频生成，$0.084 到 $0.246 / 秒
npx dataxapi call kling.videos.generate 'version=4_0' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=720p' 'seconds=3'

# 即梦 Seedance 视频生成，$0.03402 到 $1.01088 / 秒
npx dataxapi call seedance.videos.generate 'version=2_6' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=720p' 'seconds=4'

# 通义万相视频生成，$0.05 到 $0.28 / 秒
npx dataxapi call wan.videos.generate 'version=3_0' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=480p' 'seconds=5'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`kling.videos.generate` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "1bf08e38-3ec8-4170-bfbc-eed6027f7ae4",
  "data": {
    "item": {
      "id": "1061387249232209",
      "media_type": "video",
      "version": "4_0",
      "mime_type": "video/mp4",
      "url": "https://www.dataxapi.com/examples/1061387249232209",
      "expires_at": "2026-12-26T18:21:11.284Z",
      "bytes": 1524569,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 1280,
      "height": 720,
      "seconds": 3.042
    }
  },
  "warnings": [],
  "meta": {
    "capability": "kling.videos.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-19T18:21:11.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.471",
      "currency": "USD",
      "balance_after": "9.529"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [有没有一个 API 能同时调多个生图和生视频模型？](one-api-for-image-and-video-generation-models.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/kling-seedance-wan-video-api-price-per-second/
