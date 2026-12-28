# GPT Image、Nano Banana、即梦生图 API 每张多少钱？

DataXAPI 按张收费，用同一个 Key 就能换模型：GPT Image $0.00474 起，Nano Banana $0.0336 起，即梦 Seedream $0.018 起。价格随版本、尺寸和画质变，下面是每一档的单价。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用 GPT Image 2.6、2.5（含 Sunburst、Flare） 或 2 按提示词生成图片，可传参考图等 | [`gpt_image.images.generate`](../apis/gpt_image/images/generate.md) | $0.00474 到 $0.21072 / 张 |
| 用 Nano Banana 3、2.1、Pro 按提示词生成或改图，可传参考图，尺寸从 1K 到 8K等 | [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | $0.0336 到 $0.3402 / 张 |
| 用即梦 Seedream 5.5（含竖图）、5.0 Flash 或 5.0 Pro 按提示词生成 1K、2K 图片等 | [`seedream.images.generate`](../apis/seedream/images/generate.md) | $0.018 到 $0.09 / 张 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在 DataXAPI 上，每一档多少钱一张、1,000 张多少？

美元，2026 年 12 月 22 日。最低的 $0.00474 是 GPT Image 2.5 或 2 的长图、低画质；方图最低 $0.00588。比价时版本、尺寸、画质三样都要对上。

| DataXAPI 上的模型和版本 | 规格 | 每张 | 1,000 张 |
| --- | --- | --- | --- |
| GPT Image 2.5 | 1024×1024，低 / 中 / 高画质 | $0.00588 / $0.01317 / $0.05268 | $5.88 / $13.17 / $52.68 |
| GPT Image 2.5 | 1536×1024 或 1024×1536，低 / 中 / 高画质 | $0.00474 / $0.01029 / $0.04116 | $4.74 / $10.29 / $41.16 |
| GPT Image 2.6 | 1024×1024，低 / 中 / 高画质 | $0.02472 / $0.04347 / $0.05268 | $24.72 / $43.47 / $52.68 |
| GPT Image 2.6 | 1536×1024 或 1024×1536，低 / 中 / 高画质 | $0.01992 / $0.03396 / $0.04116 | $19.92 / $33.96 / $41.16 |
| GPT Image 2 | 1024×1024，低 / 中 / 高画质 | $0.00588 / $0.05268 / $0.21072 | $5.88 / $52.68 / $210.72 |
| GPT Image 2 | 1536×1024 或 1024×1536，低 / 中 / 高画质 | $0.00474 / $0.04116 / $0.16464 | $4.74 / $41.16 / $164.64 |
| Nano Banana 3 | 1K / 2K / 4K / 8K | $0.0336 / $0.0504 / $0.1134 / $0.3402 | $33.6 / $50.4 / $113.4 / $340.2 |
| 即梦 Seedream 5.5 | 2K | $0.035 | $35.00 |
| 即梦 Seedream 5.0 Pro | 1K / 2K | $0.045 / $0.09 | $45.00 / $90.00 |

## 一批图怎么选档位最省？

先用低画质出方向，定了再出成品。比如一张商品图要试 10 个方案：用 GPT Image 2.5 低画质试 10 张约 $0.06，选中后出 1 张高画质约 $0.05，合计 $0.11；如果 10 张都用高画质，是 $0.53。

## 能不能一套代码换多个模型？

能。报价、提交、取文件的步骤完全一样，提示词都在 `prompt`。换模型时改接口编号和 `version`，再按新模型调整尺寸和画质。GPT Image 和 Nano Banana 收参考图（`image_urls`），表里的两款 Seedream 只收文字。生视频也是同一套步骤。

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

`gpt_image.images.generate` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "ac64066d-a76e-472f-9ecb-743cf0297b5f",
  "data": {
    "item": {
      "id": "1127696907758386",
      "media_type": "image",
      "version": "2_6",
      "mime_type": "image/png",
      "url": "https://www.dataxapi.com/examples/1127696907758386",
      "expires_at": "2026-12-26T09:16:47.636Z",
      "bytes": 1183981,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 1024,
      "height": 1024
    }
  },
  "warnings": [],
  "meta": {
    "capability": "gpt_image.images.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-19T09:16:47.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "seconds": "capability" },
    "billing": {
      "amount": "0.04347",
      "currency": "USD",
      "balance_after": "9.95653"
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

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/gpt-image-nano-banana-seedream-api-prices/
