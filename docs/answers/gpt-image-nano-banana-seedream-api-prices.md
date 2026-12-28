# GPT Image, Nano Banana and Seedream API: price per image

DataXAPI charges by the image, with one key for every model: GPT Image from $0.00474, Nano Banana from $0.0336, Seedream from $0.018. The price goes by version, size and quality; each one is in the table below. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Generate images from a prompt with GPT Image 2.6, 2.5 (including Sunburst and Flare) or 2, with reference images and three quality levels | [`gpt_image.images.generate`](../apis/gpt_image/images/generate.md) | $0.00474 to $0.21072 an image |
| Generate or edit images from a prompt with Nano Banana 3, 2.1, Pro, from 1K to 8K, with reference images | [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | $0.0336 to $0.3402 an image |
| Generate 1K or 2K images from a prompt with ByteDance's Seedream 5.5 (including portrait), 5.0 Flash or 5.0 Pro | [`seedream.images.generate`](../apis/seedream/images/generate.md) | $0.018 to $0.09 an image |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each tier cost on DataXAPI, for one image and for 1,000?

In US dollars, on December 22, 2026. The lowest, $0.00474, is a wide or tall image at low quality on GPT Image 2.5 or 2; a square one starts at $0.00588. When you compare prices, match all three: version, size and quality.

| Model and version on DataXAPI | Size or quality | An image | 1,000 images |
| --- | --- | --- | --- |
| GPT Image 2.5 | 1024×1024, low / medium / high | $0.00588 / $0.01317 / $0.05268 | $5.88 / $13.17 / $52.68 |
| GPT Image 2.5 | 1536×1024 or 1024×1536, low / medium / high | $0.00474 / $0.01029 / $0.04116 | $4.74 / $10.29 / $41.16 |
| GPT Image 2.6 | 1024×1024, low / medium / high | $0.02472 / $0.04347 / $0.05268 | $24.72 / $43.47 / $52.68 |
| GPT Image 2.6 | 1536×1024 or 1024×1536, low / medium / high | $0.01992 / $0.03396 / $0.04116 | $19.92 / $33.96 / $41.16 |
| GPT Image 2 | 1024×1024, low / medium / high | $0.00588 / $0.05268 / $0.21072 | $5.88 / $52.68 / $210.72 |
| GPT Image 2 | 1536×1024 or 1024×1536, low / medium / high | $0.00474 / $0.04116 / $0.16464 | $4.74 / $41.16 / $164.64 |
| Nano Banana 3 | 1K / 2K / 4K / 8K | $0.0336 / $0.0504 / $0.1134 / $0.3402 | $33.60 / $50.40 / $113.40 / $340.20 |
| Seedream 5.5 | 2K | $0.035 | $35.00 |
| Seedream 5.0 Pro | 1K / 2K | $0.045 / $0.09 | $45.00 / $90.00 |

## How do you choose a tier for a batch?

Draft low, finish high. Say a product picture needs 10 tries: ten on GPT Image 2.5 at low quality come to about $0.06, and the chosen one at high quality to about $0.05, $0.11 in all. Ten at high quality would be $0.53.

## Can one integration switch models?

Yes. Quoting, submitting and fetching the file are the same, and the prompt is always in `prompt`. Change the endpoint and `version`, then the size and quality the new model takes. GPT Image and Nano Banana accept reference images in `image_urls`; the two Seedream versions in the table take text only. Video goes through the same steps.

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

What `gpt_image.images.generate` returned when it was recorded. The figures and dates are real; names and text are examples:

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

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [One API for image and video generation models](one-api-for-image-and-video-generation-models.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/gpt-image-nano-banana-seedream-api-prices/
