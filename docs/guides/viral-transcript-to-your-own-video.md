# Turn a viral transcript into your own script and vertical video

Use DataXAPI to get a TikTok transcript, write your own script, then use the same key to create a character image and a five-second video. Swap the first step for Douyin or WeChat Channels. 3 endpoints do it: TikTok video transcript → Nano Banana API → Seedance API. The worked example below is 3 calls and costs $0.4136 in all; a failed call is not charged.

Call `tiktok.videos.transcript.get` → `nano_banana.images.generate` → `seedance.videos.generate`. You or your writing assistant supply the new script. If the hook shows a surprise before explaining it, illustrate that structure with your own coffee experiment.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get what is said in a TikTok video by ID or link: the whole text and timed segments | [`tiktok.videos.transcript.get`](../apis/tiktok/videos/transcript/get.md) | $0.002 a call |
| Generate or edit images from a prompt with Nano Banana 3, 2.1, Pro, from 1K to 8K, with reference images | [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | $0.0336 to $0.3402 an image |
| Generate video from a prompt or from first and last frames with ByteDance's Seedance 2.0 to 2.6, from 480p to 4K by version | [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | $0.03402 to $1.01088 a second |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: TikTok video transcript

Pass a captioned video as `url` and read `data.item.text`. Note the question, demonstration and conclusion. Close the source, then write your own facts, lines and action. Stop if the text is missing. Avoid copying the wording, likeness or voice. ([TikTok video transcript](../apis/tiktok/videos/transcript/get.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.transcript.get(id="7665840565958872333")
print(result["data"]["item"])
```

### Step 2: Nano Banana API

Write one line and one shot. For “Same beans, why is this cup lighter?”, use a visual `prompt` like “A fictional barista behind two cups of different shades, high angle over the counter, side light.” Choose Nano Banana 3, 1K, 9:16. ([Nano Banana API](../apis/nano_banana/images/generate.md), $0.0336)

### Step 3: Seedance API

Use the character’s `file.url` as the only first frame in `image_urls`. Make a five-second 720p 9:16 shot with Seedance 2.0 mini. Try “The barista slides the lighter cup toward the camera and stops in the center.” Save the `job_id` and add your narration after downloading. ([Seedance API](../apis/seedance/videos/generate.md), $0.378)

## What the example costs

One TikTok transcript, one Nano Banana 3 character image at 1K and one five-second Seedance 2.0 mini clip at 720p. Writing and voice recording are separate.

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [TikTok video transcript](../apis/tiktok/videos/transcript/get.md) | 1 | $0.002 | $0.002 |
| [Nano Banana API](../apis/nano_banana/images/generate.md) | 1 | $0.0336 | $0.0336 |
| [Seedance API](../apis/seedance/videos/generate.md) | 1 | $0.378 | $0.378 |
| Total | 3 |  | $0.4136 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## FAQ

- **How do I switch platforms?** Use `douyin.videos.transcript.get` or `wechat_channels.videos.transcript.get`. Speech recognition adds a per-minute charge. If the status is `processing`, follow the instructions to collect with `job` before writing.
- **Will the character read the script in my voice?** The workflow provides visuals without a fixed voice or precise lip synchronization. Record your voice first and edit the shots to its pace.
- **Can I add a product as a prop?** Confirm image rights first and avoid unauthorized branding or likenesses. Check one shot before ordering more.

## Run the three steps in Python

Install the latest `dataxapi` and set `DATAXAPI_API_KEY`. Entering the link buys one lookup. Type `yes` to accept each generation quote as its spending cap. Keep the printed job IDs. Resume with `dx.jobs.wait(job_id)` after a disconnect and download before `expires_at`. Running the script again places new orders.

```python
from dataxapi import DataXAPI
dx = DataXAPI()
def make(capability, **params):
    q = dx.jobs.quote([dict(capability=capability, params=params)])
    if input(f"{params.get('image_urls', [])}\nPay up to {q['total_max_charge']} USD? Type yes: ") != "yes": raise SystemExit
    print((job := dx.jobs.submit(q))["job_id"], flush=True)
    return dx.jobs.wait(job)["items"][0]["file"]["url"]
text = dx.call("tiktok.videos.transcript.get", url=input("TikTok URL: "))["data"]["item"]["text"]
cover = make("nano_banana.images.generate", version="3", size="1k", ratio="9:16", prompt=input(f"{text}\nYour original opening frame: "))
print(make("seedance.videos.generate", version="2_0_mini", resolution="720p", seconds="5", ratio="9:16", image_urls=[cover], prompt=input("Your original action: ")))
```

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok video transcript, $0.002 a call
npx dataxapi call tiktok.videos.transcript.get 'id=7665840565958872333'

# Nano Banana API, $0.0336 to $0.3402 an image
npx dataxapi call nano_banana.images.generate 'version=3' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=1k'

# Seedance API, $0.03402 to $1.01088 a second
npx dataxapi call seedance.videos.generate 'version=2_6' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=720p' 'seconds=4'
```

For AI answers, images and videos the command shows a quote first and orders only when you confirm.

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to get the transcript of [video link], study only the hook structure, write an original script based on [my experience], then after my approval make a fictional 1K portrait with Nano Banana 3 and a new 5-second 720p 9:16 shot with Seedance 2.0 mini, asking before each purchase, capping each at its quote and resuming by job ID.

## Read next

- [GPT Image, Nano Banana and Seedream API: price per image](../answers/gpt-image-nano-banana-seedream-api-prices.md)
- [One API for image and video generation models](../answers/one-api-for-image-and-video-generation-models.md)
- [Can ChatGPT read TikTok?](../answers/can-chatgpt-read-tiktok.md)
- [Kling, Seedance, Wan and Hailuo video API: price per second](../answers/kling-seedance-wan-video-api-price-per-second.md)
- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Every platform in one table: [Video transcript APIs: YouTube, TikTok, Instagram, Douyin, Xiaohongshu, Bilibili, Kuaishou and WeChat Channels](../data-types/transcripts.md)

---

Prices as of 2027-01-02. The same page on the site: https://dataxapi.com/guides/viral-transcript-to-your-own-video/
