# 怎么从爆款口播逐字稿写出原创脚本，再做成竖版视频

用 DataXAPI 提取 TikTok 口播逐字稿，自己改写原创脚本，再用同一把 Key 生成人物配图和 5 秒竖片。抖音和视频号只需换取稿步骤。用 3 个接口：TikTok 视频字幕 → Nano Banana 图片生成 → 即梦 Seedance 视频生成。下面的示例一共 3 次调用，合计 $0.4136；失败的调用不收费。

依次调用 `tiktok.videos.transcript.get` → `nano_banana.images.generate` → `seedance.videos.generate`。改稿由你和自己的 AI 完成。比如学到「先展示反常结果，再揭示原因」的结构，就用自己实测的咖啡萃取过程写一个新开场。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取 TikTok 视频里说的话：全文和带时间的分段，可用 lang 指定字幕语言 | [`tiktok.videos.transcript.get`](../apis/tiktok/videos/transcript/get.md) | $0.002 / 次 |
| 用 Nano Banana 3、2.1、Pro 按提示词生成或改图，可传参考图，尺寸从 1K 到 8K等 | [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | $0.0336 到 $0.3402 / 张 |
| 用即梦 Seedance 2.0 到 2.6 按提示词或首尾帧生成视频，清晰度按版本从 480p 到 4K，按秒计费等 | [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | $0.03402 到 $1.01088 / 秒 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：TikTok 视频字幕

传入有字幕的视频 `url`，读 `data.item.text`。只记下开场问题、演示和结论，合上原稿再写自己的事实、台词和动作。没有正文就停下。不要复制原句或模仿原作者的样貌、声音。（[TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md)，$0.002 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.videos.transcript.get(id="7665840565958872333")
print(result["data"]["item"])
```

### 第 2 步：Nano Banana 图片生成

把新开场拆成一句台词和一个画面。例「同样的豆子，为什么这杯更浅？」画面写进 `prompt`「虚构咖啡师站在两杯深浅不同的咖啡后，俯视吧台，侧窗光」。选 Nano Banana 3、1K、9:16。（[Nano Banana 图片生成](../apis/nano_banana/images/generate.md)，$0.0336）

### 第 3 步：即梦 Seedance 视频生成

将人物图的 `file.url` 作为 `image_urls` 中唯一首帧。用 Seedance 2.0 mini 做 5 秒 720p、9:16 的镜头，例如「咖啡师把浅色的一杯推向镜头，停在画面中央」。存好 `job_id`，成片下载后配自己的旁白。（[即梦 Seedance 视频生成](../apis/seedance/videos/generate.md)，$0.378）

## 示例花多少钱

计入一次 TikTok 字幕、一张 Nano Banana 3 的 1K 人物图、一条 Seedance 2.0 mini 的 5 秒 720p 短片。写稿和配音费用另算。

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [TikTok 视频字幕](../apis/tiktok/videos/transcript/get.md) | 1 | $0.002 | $0.002 |
| [Nano Banana 图片生成](../apis/nano_banana/images/generate.md) | 1 | $0.0336 | $0.0336 |
| [即梦 Seedance 视频生成](../apis/seedance/videos/generate.md) | 1 | $0.378 | $0.378 |
| 合计 | 3 |  | $0.4136 |

价格是生成本页时的现行价格。失败的调用不收费。

## 常见问题

- **抖音和视频号怎么换？** 分别用 `douyin.videos.transcript.get`、`wechat_channels.videos.transcript.get`。识别语音另按分钟计费。若返回 `processing`，按提示用 `job` 领取，拿到正文再改稿。
- **会用指定声音念稿吗？** 这里只做画面，不含固定音色或逐字唇形同步。可先录自己的声音，再按语速剪画面。
- **可以拿商品图做道具吗？** 确认商品图使用权后再作为参考，避免出现未经授权的品牌或真人。先生成一个镜头核对，再决定是否续做。

## 用 Python 跑通三步

安装最新版 `dataxapi`，设置 `DATAXAPI_API_KEY`。输入链接会付费取数。两次生成分别询价，输入 `yes` 才按报价上限提交。记下打印的任务号，断线用 `dx.jobs.wait(job_id)` 续取，别重跑脚本。文件链接有时限，请在 `expires_at` 前下载。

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

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 视频字幕，$0.002 / 次
npx dataxapi call tiktok.videos.transcript.get 'id=7665840565958872333'

# Nano Banana 图片生成，$0.0336 到 $0.3402 / 张
npx dataxapi call nano_banana.images.generate 'version=3' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'size=1k'

# 即梦 Seedance 视频生成，$0.03402 到 $1.01088 / 秒
npx dataxapi call seedance.videos.generate 'version=2_6' 'prompt=A blue ceramic cup on a plain white table in soft daylight.' 'resolution=720p' 'seconds=4'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 取这条视频【贴链接】的逐字稿，只分析开场结构，按我提供的经历【填经历】写原创脚本，等我确认后用 Nano Banana 3 做 1K 虚构人物竖图，再用 Seedance 2.0 mini 做 5 秒 720p、9:16 新镜头，两次生成都先报价，等我确认后按报价设上限，断线凭任务号续取。

## 接着看

- [GPT Image、Nano Banana、即梦生图 API 每张多少钱？](../answers/gpt-image-nano-banana-seedream-api-prices.md)
- [有没有一个 API 能同时调多个生图和生视频模型？](../answers/one-api-for-image-and-video-generation-models.md)
- [ChatGPT 能读 TikTok 吗？](../answers/can-chatgpt-read-tiktok.md)
- [可灵、即梦、万相、海螺视频 API 每秒多少钱？](../answers/kling-seedance-wan-video-api-price-per-second.md)
- 教程：[小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案](../guides/video-to-text-xiaohongshu-bilibili-douyin.md)
- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/viral-transcript-to-your-own-video/
