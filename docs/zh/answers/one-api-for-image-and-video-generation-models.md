# 有没有一个 API 能同时调多个生图和生视频模型？

有。DataXAPI 一个 Key 能调 GPT Image、Nano Banana、即梦 Seedream 生图，也能调 Grok、MAGI、即梦 Seedance、可灵、万相、海螺和 PixVerse 生视频。报价、提交、取文件是同一套步骤，换模型只改接口编号和它自己的参数。生图 $0.00474 起一张，视频每秒 $0.03 起，Grok 1.5 Lite 固定生成 5 秒 720p 竖片，整条 $0.15。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用 GPT Image 2.6、2.5（含 Sunburst、Flare） 或 2 按提示词生成图片，可传参考图等 | [`gpt_image.images.generate`](../apis/gpt_image/images/generate.md) | $0.00474 到 $0.21072 / 张 |
| 用 Nano Banana 3、2.1、Pro 按提示词生成或改图，可传参考图，尺寸从 1K 到 8K等 | [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | $0.0336 到 $0.3402 / 张 |
| 用即梦 Seedream 5.5（含竖图）、5.0 Flash 或 5.0 Pro 按提示词生成 1K、2K 图片等 | [`seedream.images.generate`](../apis/seedream/images/generate.md) | $0.018 到 $0.09 / 张 |
| 用即梦 Seedance 2.0 到 2.6 按提示词或首尾帧生成视频，清晰度按版本从 480p 到 4K，按秒计费等 | [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | $0.03402 到 $1.01088 / 秒 |
| 用可灵 4.5、4.0、4.0 Flash 或 3.0 按提示词或首尾帧生成视频等 | [`kling.videos.generate`](../apis/kling/videos/generate.md) | $0.084 到 $0.246 / 秒 |
| 用通义万相 3.0、3.0 Prime、HappyWan、HappyWan Prime 按提示词或首尾帧生成视频等 | [`wan.videos.generate`](../apis/wan/videos/generate.md) | $0.05 到 $0.28 / 秒 |
| 用 MiniMax 海螺 H3 按提示词或首尾帧生成 768p 视频，按秒计费，按任务号取文件 | [`hailuo.videos.generate`](../apis/hailuo/videos/generate.md) | $0.08 / 秒 |
| 用 PixVerse V7 按提示词或首尾帧生成视频，480p 到 2K，按秒计费，按任务号取文件 | [`pixverse.videos.generate`](../apis/pixverse/videos/generate.md) | $0.035555555555555556 到 $0.26666666666666666 / 秒 |
| 上传一张 720×1280 PNG 作首帧，生成 5 秒 720p 竖片 | [`grok.videos.generate`](../apis/grok/videos/generate.md) | $0.03 / 秒 |
| 用 MAGI-2 生成 4 到 30 秒的 1080p 视频 | [`magi.videos.generate`](../apis/magi/videos/generate.md) | $0.08 / 秒 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能调哪些模型，各要传什么？

提示词都在 `prompt`。不一样的是版本、尺寸和能不能传图，传错了会在报价时就告诉你，不会先扣钱。

| 接口 | 版本 | 规格参数 | 传图 | 起价 |
| --- | --- | --- | --- | --- |
| [`gpt_image.images.generate`](../apis/gpt_image/images/generate.md) | 2.6、2.5、2 | `size`、`quality` | 参考图，最多 9 张 | $0.00474/张 |
| [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | 3、Pro、2.1 | `size`、`ratio`，3 支持 8K | 参考图，最多 9 张 | $0.0336/张 |
| [`seedream.images.generate`](../apis/seedream/images/generate.md) | 5.5、5.0 Pro、5.0 Flash | `size`，1K、2K 或 1024×1536 | 只收文字 | $0.018/张 |
| [`grok.videos.generate`](../apis/grok/videos/generate.md) | 1.5 Lite | 9:16、720p、5 秒 | 上传一张首帧图 | $0.03/秒 |
| [`magi.videos.generate`](../apis/magi/videos/generate.md) | 2 | 1080p、`seconds` | 首帧或首尾帧 | $0.08/秒 |
| [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | 2.6、2.5、2.0 及快速版、2.0 mini | `resolution`、`seconds` | 首帧或首尾帧 | $0.03402/秒 |
| [`kling.videos.generate`](../apis/kling/videos/generate.md) | 4.5、4.0、4.0 Flash、3.0 | `resolution`、`seconds` | 首帧或首尾帧 | $0.084/秒 |
| [`wan.videos.generate`](../apis/wan/videos/generate.md) | 3.0 等 | `resolution`、`seconds` | 3.0 收首帧或首尾帧 | $0.05/秒 |
| [`hailuo.videos.generate`](../apis/hailuo/videos/generate.md) | H3 | 768p、`seconds` | 首帧或首尾帧 | $0.08/秒 |
| [`pixverse.videos.generate`](../apis/pixverse/videos/generate.md) | V7 | `resolution`、`seconds` | 首帧或首尾帧 | $0.035556/秒 |

## 一张商品图变成一条 5 秒视频，怎么连起来？

两个任务接起来。先用 GPT Image 2.5 出一张 1024×1024 低画质图，$0.00588；再把图片链接放进可灵 4.0 Flash 的 `image_urls` 当首帧，生成 5 秒 720p，$0.47。合计 $0.47588。

| 步骤 | 生图 | 生视频 |
| --- | --- | --- |
| 接口 | `gpt_image.images.generate` | `kling.videos.generate` |
| 入参 | `version=2_5`、`size=1024x1024`、`quality=low`、`prompt` | `version=4_0_flash`、`resolution=720p`、`seconds=5`、`image_urls`、`prompt` |
| 拿到 | `url`、`width`、`height`、`expires_at` | `url`、`seconds`、`width`、`height`、`expires_at` |
| 这一步 | $0.00588 | $0.47 |

## 换模型时要改哪几处？

接口编号、`version`，再按新模型调整尺寸或分辨率。取回的文件字段都一样：`url` 是下载链接，过了 `expires_at` 就失效，拿到先存下来。建议在自己的代码里留一张“模型 → 接口、版本、规格”的小表，换模型只改这张表。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# GPT Image 图片生成，$0.00474 到 $0.21072 / 张
npx dataxapi call gpt_image.images.generate 'version=2_6' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=1024x1024' 'quality=medium'

# Nano Banana 图片生成，$0.0336 到 $0.3402 / 张
npx dataxapi call nano_banana.images.generate 'version=3' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=1k'

# 即梦 Seedream 图片生成，$0.018 到 $0.09 / 张
npx dataxapi call seedream.images.generate 'version=5_5' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=2k'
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

- [可灵、即梦、万相、海螺视频 API 每秒多少钱？](kling-seedance-wan-video-api-price-per-second.md)
- [GPT Image、Nano Banana、即梦生图 API 每张多少钱？](gpt-image-nano-banana-seedream-api-prices.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/one-api-for-image-and-video-generation-models/
