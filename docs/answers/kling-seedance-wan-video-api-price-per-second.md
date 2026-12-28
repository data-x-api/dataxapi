# Kling, Seedance, Wan and Hailuo video API: price per second

DataXAPI charges all of them by the second, with one key: Seedance from $0.03402, PixVerse from $0.035556, Wan from $0.05, Hailuo $0.08 and Kling from $0.084. A 5-second 720p clip is about $0.36 on the cheapest of them and $1.26 on the dearest. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Generate video from a prompt or from first and last frames with Kling 4.5, 4.0, 4.0 Flash or 3.0, at 720p or 1080p by version | [`kling.videos.generate`](../apis/kling/videos/generate.md) | $0.084 to $0.246 a second |
| Generate video from a prompt or from first and last frames with ByteDance's Seedance 2.0 to 2.6, from 480p to 4K by version | [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | $0.03402 to $1.01088 a second |
| Generate video from a prompt or from first and last frames with Alibaba's Wan 3.0, 3.0 Prime, HappyWan or HappyWan Prime | [`wan.videos.generate`](../apis/wan/videos/generate.md) | $0.05 to $0.28 a second |
| Generate 768p video from a prompt or from first and last frames with MiniMax's Hailuo H3, billed by the second | [`hailuo.videos.generate`](../apis/hailuo/videos/generate.md) | $0.08 a second |
| Generate video from a prompt or from first and last frames with PixVerse V7, 480p to 2K, billed by the second | [`pixverse.videos.generate`](../apis/pixverse/videos/generate.md) | $0.035555555555555556 to $0.26666666666666666 a second |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## On DataXAPI, which is cheaper: Seedance, Kling or the others?

It goes by the tier. For a 480p draft, Seedance 2.0 mini is the cheapest at $0.03402 a second; at 720p it is PixVerse V7 at $0.07111. Between Seedance and Kling, Seedance 2.0 mini is cheaper at 720p, and at 1080p Kling 4.0 ($0.235) costs less than half of Seedance 2.6 ($0.62208).

US dollars a second, on December 22, 2026. The last column is a 5-second clip at 720p; Hailuo comes in 768p only and Kling 4.5 in 1080p only. Seedance also has 2.0, 2.5 and 4K tiers, and the quote before you submit gives their rates.

| Model and version on DataXAPI | 480p | 720p | 1080p | A 5-second clip |
| --- | --- | --- | --- | --- |
| PixVerse V7 | $0.03556 | $0.07111 | $0.14222 | $0.36 |
| Seedance 2.0 mini | $0.03402 | $0.0756 | — | $0.38 |
| Hailuo H3 | — | $0.08 (768p) | — | $0.40 |
| Kling 4.0 Flash | — | $0.094 | — | $0.47 |
| Wan 3.0 | $0.05 | $0.10 | $0.20 | $0.50 |
| Seedance 2.6 Flash | — | $0.10152 | $0.20412 | $0.51 |
| Kling 4.0 | — | $0.157 | $0.235 | $0.79 |
| Seedance 2.6 | — | $0.25272 | $0.62208 | $1.26 |
| Kling 4.5 | — | — | $0.246 | $1.23 (1080p) |

## What do you save by drafting first?

A 5-second ad needs 6 tries. Six at 720p on Seedance 2.0 mini come to about $2.27, and the one you pick, made at 1080p on Seedance 2.6, to about $3.11: $5.38 in all. Six at 1080p on 2.6 would be $18.66. The same prompt works on both; for the final one, set `version=2_6`, `resolution=1080p` and `seconds=5`.

## How do you get the video after submitting?

Quote first and see the most the clip can cost. Submitting gives a job ID at once, and when the clip is made the job gives its download link; links expire, so save the file. To fix where the shot starts and ends, give one image in `image_urls` as the first frame, or two as the first and last; Wan's Prime version takes text only.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Kling API, $0.084 to $0.246 a second
npx dataxapi call kling.videos.generate 'version=4_0' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=720p' 'seconds=3'

# Seedance API, $0.03402 to $1.01088 a second
npx dataxapi call seedance.videos.generate 'version=2_6' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=720p' 'seconds=4'

# Wan video API, $0.05 to $0.28 a second
npx dataxapi call wan.videos.generate 'version=3_0' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=480p' 'seconds=5'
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

- [One API for image and video generation models](one-api-for-image-and-video-generation-models.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/kling-seedance-wan-video-api-price-per-second/
