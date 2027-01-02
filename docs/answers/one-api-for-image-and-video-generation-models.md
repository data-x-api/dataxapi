# One API for image and video generation models

Yes. One DataXAPI key makes images with GPT Image, Nano Banana and Seedream, and video with Grok, MAGI, Seedance, Kling, Wan, Hailuo and PixVerse. Quoting, submitting and fetching the file are the same for all; a new model means another endpoint and its own parameters. Images start at $0.00474 each and videos at $0.03 per second. Grok 1.5 Lite makes a five-second 720p vertical video for $0.15. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Generate images from a prompt with GPT Image 2.6, 2.5 (including Sunburst and Flare) or 2, with reference images and three quality levels | [`gpt_image.images.generate`](../apis/gpt_image/images/generate.md) | $0.00474 to $0.21072 an image |
| Generate or edit images from a prompt with Nano Banana 3, 2.1, Pro, from 1K to 8K, with reference images | [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | $0.0336 to $0.3402 an image |
| Generate 1K or 2K images from a prompt with ByteDance's Seedream 5.5 (including portrait), 5.0 Flash or 5.0 Pro | [`seedream.images.generate`](../apis/seedream/images/generate.md) | $0.018 to $0.09 an image |
| Generate video from a prompt or from first and last frames with ByteDance's Seedance 2.0 to 2.6, from 480p to 4K by version | [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | $0.03402 to $1.01088 a second |
| Generate video from a prompt or from first and last frames with Kling 4.5, 4.0, 4.0 Flash or 3.0, at 720p or 1080p by version | [`kling.videos.generate`](../apis/kling/videos/generate.md) | $0.084 to $0.246 a second |
| Generate video from a prompt or from first and last frames with Alibaba's Wan 3.0, 3.0 Prime, HappyWan or HappyWan Prime | [`wan.videos.generate`](../apis/wan/videos/generate.md) | $0.05 to $0.28 a second |
| Generate 768p video from a prompt or from first and last frames with MiniMax's Hailuo H3, billed by the second | [`hailuo.videos.generate`](../apis/hailuo/videos/generate.md) | $0.08 a second |
| Generate video from a prompt or from first and last frames with PixVerse V7, 480p to 2K, billed by the second | [`pixverse.videos.generate`](../apis/pixverse/videos/generate.md) | $0.035555555555555556 to $0.26666666666666666 a second |
| Animate one 720×1280 PNG into a 5-second 720p portrait clip | [`grok.videos.generate`](../apis/grok/videos/generate.md) | $0.03 a second |
| Generate 4–30 seconds of 1080p video with MAGI-2 from a prompt, optionally with a first frame or both end frames | [`magi.videos.generate`](../apis/magi/videos/generate.md) | $0.08 a second |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which models, and what does each take?

The prompt is always `prompt`. What differs is the version, the size and whether it takes an image. A combination a model does not have is refused at the quote, before anything is charged.

| Endpoint | Versions | Size | Images | From |
| --- | --- | --- | --- | --- |
| [`gpt_image.images.generate`](../apis/gpt_image/images/generate.md) | 2.6, 2.5, 2 | `size`, `quality` | Up to 9 for reference | $0.00474 an image |
| [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | 3, Pro, 2.1 | `size`, `ratio`, up to 8K on 3 | Up to 9 for reference | $0.0336 an image |
| [`seedream.images.generate`](../apis/seedream/images/generate.md) | 5.5, 5.0 Pro, 5.0 Flash | `size`, 1K, 2K or 1024×1536 | Text only | $0.018 an image |
| [`grok.videos.generate`](../apis/grok/videos/generate.md) | 1.5 Lite | 9:16, 720p, 5 seconds | One uploaded first frame | $0.03 a second |
| [`magi.videos.generate`](../apis/magi/videos/generate.md) | 2 | 1080p, `seconds` | First, or first and last frame | $0.08 a second |
| [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | 2.6, 2.5, 2.0, faster versions and 2.0 mini | `resolution`, `seconds` | First, or first and last frame | $0.03402 a second |
| [`kling.videos.generate`](../apis/kling/videos/generate.md) | 4.5, 4.0, 4.0 Flash, 3.0 | `resolution`, `seconds` | First, or first and last frame | $0.084 a second |
| [`wan.videos.generate`](../apis/wan/videos/generate.md) | 3.0 and others | `resolution`, `seconds` | First, or first and last frame, on 3.0 | $0.05 a second |
| [`hailuo.videos.generate`](../apis/hailuo/videos/generate.md) | H3 | 768p, `seconds` | First, or first and last frame | $0.08 a second |
| [`pixverse.videos.generate`](../apis/pixverse/videos/generate.md) | V7 | `resolution`, `seconds` | First, or first and last frame | $0.035556 a second |

## From one product image to a 5-second clip

Two jobs, one after the other. GPT Image 2.5 makes a 1024×1024 image at low quality for $0.00588; its link goes into `image_urls` on Kling 4.0 Flash as the first frame, for 5 seconds at 720p at $0.47. Together, $0.47588.

| Step | Image | Video |
| --- | --- | --- |
| Endpoint | `gpt_image.images.generate` | `kling.videos.generate` |
| Parameters | `version=2_5`, `size=1024x1024`, `quality=low`, `prompt` | `version=4_0_flash`, `resolution=720p`, `seconds=5`, `image_urls`, `prompt` |
| What you get | `url`, `width`, `height`, `expires_at` | `url`, `seconds`, `width`, `height`, `expires_at` |
| This step | $0.00588 | $0.47 |

## What do you change to switch models?

The endpoint, `version`, and then the size or resolution the new model takes. The file comes back in the same fields: `url` is the download link, and it stops working after `expires_at`, so save the file first. Keep a small table in your own code, model to endpoint, version and size, and a switch is one line in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# GPT Image API, $0.00474 to $0.21072 an image
npx dataxapi call gpt_image.images.generate 'version=2_6' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=1024x1024' 'quality=medium'

# Nano Banana API, $0.0336 to $0.3402 an image
npx dataxapi call nano_banana.images.generate 'version=3' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=1k'

# Seedream API, $0.018 to $0.09 an image
npx dataxapi call seedream.images.generate 'version=5_5' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=2k'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## What comes back

What `kling.videos.generate` returned when it was recorded. The figures and dates are real; names and text are examples:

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

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Kling, Seedance, Wan and Hailuo video API: price per second](kling-seedance-wan-video-api-price-per-second.md)
- [GPT Image, Nano Banana and Seedream API: price per image](gpt-image-nano-banana-seedream-api-prices.md)

---

Prices as of 2027-01-02. The same page on the site: https://dataxapi.com/answers/one-api-for-image-and-video-generation-models/
