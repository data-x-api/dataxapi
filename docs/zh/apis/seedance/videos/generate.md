# 即梦 Seedance 视频生成 API

用即梦 Seedance 2.0 到 2.6 按提示词或首尾帧生成视频，清晰度按版本从 480p 到 4K，按秒计费，按任务号取文件。每次取一个对象；每秒 $0.03402 起，按所选规格计费。出错和超时不收费。

- 地址：`POST https://api.dataxapi.com/v1/seedance/videos/generate`
- 编号：`seedance.videos.generate`
- 也叫：AI 生成视频、文生视频、图生视频、即梦
- 价格：$0.03402 / 秒
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个生成的文件对象
- 返回生成的文件，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=seedance.videos.generate&params=%7B%22version%22%3A%222_6%22%2C%22prompt%22%3A%22%E9%95%9C%E5%A4%B4%E7%BC%93%E6%85%A2%E9%9D%A0%E8%BF%91%E7%AA%97%E8%BE%B9%E7%9A%84%E8%96%84%E8%8D%B7%E7%BB%BF%E8%89%B2%E5%8F%B0%E7%81%AF%EF%BC%8C%E7%AA%97%E5%B8%98%E8%BD%BB%E8%BD%BB%E9%A3%98%E5%8A%A8%EF%BC%8C%E5%8F%B0%E7%81%AF%E4%BA%AE%E8%B5%B7%E6%9A%96%E5%85%89%E3%80%82%22%2C%22resolution%22%3A%22720p%22%2C%22seconds%22%3A%224%22%7D)
- 英文名：[Seedance API](https://dataxapi.com/apis/seedance/videos/generate/)

## 用竖图做 5 秒短片 · Seedance 2.6 Flash · 720p · 9:16

整条 $0.5076（每秒 $0.10152） · 本例实测约 2 分钟 44 秒

已有 9:16 竖图就可以直接做短片。只传这一张图作首帧，省略 `image_mode`。参考外观不会指定第一帧。

运行 `python3 -m pip install -U "dataxapi>=1.3.3"`，设置环境变量 `DATAXAPI_API_KEY`。把代码存成 `clip.py`，将提示词里的台灯换成你的商品。运行 `python3 clip.py`，输入本地 JPG、PNG 或 WebP 路径（最多 4 MiB）。先免费询价，核对整单总价后输入 BUY 才会下单。

保留 `clip.order`。断线后在原目录用同一账户重跑，按任务号续查，没收到任务号就用原键找回。查不到先核对调用记录，别换键重买。新订单用新目录。文件做好一份就存一份，签名链接请保密，原件保留 7 天，重复领取不延长有效期。

```python
from pathlib import Path
from uuid import uuid4
from urllib.request import urlopen
from hashlib import sha256
from dataxapi import DataXAPI

dx = DataXAPI()
order = Path("clip.order")
if order.exists():
    key, *ids = order.read_text().split()
    job_id = ids[0] if ids else dx.jobs.by_key(key)["job_id"]
else:
    photo = Path(input("图片路径 > ")).expanduser()
    params = {
        "version": "2_6_flash", "ratio": "9:16",
        "resolution": "720p", "seconds": 5,
        "image_urls": [photo],
        "prompt": "Slowly dolly closer to this table lamp. The lamp stays in place as a curtain moves softly in the background. Keep the design of the lamp and vertical composition. No people, speech, music or text."
    }
    quote = dx.jobs.quote([{
        "capability": "seedance.videos.generate", "params": params
    }])
    total = quote["total_max_charge"]
    print("Seedance 2.6 Flash · 整单上限 $" + total)
    if input("确认下单请输入 BUY > ") != "BUY":
        raise SystemExit
    key = str(uuid4())
    with order.open("x") as out:
        print(key, file=out)
    job = dx.jobs.submit(quote, idempotency_key=key, max_price=total)
    job_id = job["job_id"]
    with order.open("a") as out:
        print(job_id, file=out)

def save(item):
    f = item["file"]
    with urlopen(f["url"], timeout=90) as response:
        data = response.read()
    if sha256(data).hexdigest() != f["sha256"]:
        raise ValueError("文件不完整，请按原单重试")
    path = Path(f["id"] + "." + f["mime_type"].split("/")[-1])
    path.write_bytes(data)
    print("已保存", path, flush=True)

print("任务号", job_id, flush=True)
job = dx.jobs.wait(job_id, on_file=save)
for item in job["items"]:
    if not item.get("file"):
        print(item["request_id"], item.get("file_error") or item["status"])
```

用 MCP 时，先把占位符换成同一账户运行 `dataxapi upload ./photo.jpg` 得到的引用或 HTTPS 图片直链，用 `describe` 免费询价。确认总价后保存返回的 `idempotency_key`，只执行一次报价给出的 `call`。用 `read_more` 传 `result_id`（任务号）或原键 `idempotency_key` 续取。

```json
{
  "items": [
    {
      "capability": "seedance.videos.generate",
      "params": {
        "version": "2_6_flash",
        "ratio": "9:16",
        "resolution": "720p",
        "seconds": 5,
        "prompt": "Slowly dolly closer to this table lamp. The lamp stays in place as a curtain moves softly in the background. Keep the design of the lamp and vertical composition. No people, speech, music or text.",
        "image_urls": [
          "<image_ref>"
        ]
      }
    }
  ]
}
```

## 能拿到什么

2026-12-19 18:16 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| media_type | video |
| version | 2_6 |
| mime_type | video/mp4 |
| expires_at | 2026-12-26 18:16 UTC |
| bytes | 3,423,099 |
| sha256 | 0000000000000000000000000000000000000000000000000000000000000000 |
| width | 1,280 |
| height | 720 |

## 参数

### POST 下单参数（JSON 请求体）

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `version` | 文本 | 是 | 型号也可写 2.0、seedance-2.0、2.0-fast、seedance-2.0-fast、2.0-mini、seedance-2.0-mini、2.5、seedance-2.5、2.5-flash、seedance-2.5-flash、2.6、seedance-2.6、2.6-flash、seedance-2.6-flash。取值：`2_0`、`2_0_fast`、`2_0_mini`、`2_5`、`2_5_flash`、`2_6`、`2_6_flash`。示例：`2_0`。 |
| `prompt` | 文本 | 是 | 描述要生成的内容，最多 4000 字符。示例：`A blue ceramic cup on a plain white table in soft daylight.`。 |
| `resolution` | 文本 |  | 视频分辨率。取值：`480p`、`720p`（默认）、`1080p`、`4k`。示例：`720p`。 |
| `image_urls` | 文本列表 |  | 图片的 HTTPS 直链或上传引用，用途由 image_mode 决定。示例：`["https://example.org/image.jpg"]`。 |
| `image_mode` | 文本 |  | 不填时，一张图定开头，两张定首尾。选 reference 只参考商品或人物的样子，开头由提示词决定。可选版本和张数 2_0_fast (1–9), 2_5 (1–30)。取值：`reference`。示例：`reference`。 |
| `ratio` | 文本 |  | 画幅 16:9, 9:16。带首帧可选 auto 匹配支持的画幅，省略仍为 16:9。参考图另支持 1:1, 4:3, 3:4, 21:9, adaptive（自动构图）。示例：`16:9`。 |
| `seconds` | 文本 |  | 整数或数字字符串，默认 5 秒。示例：`5`。 |

直接 POST 提示词和规格就会下单。repeat 可一次生成 1 到 20 份，每份单独计费。可用 X-Max-Price 限制整单美元总额，超出不占用，不填按下单时的价格。held 是当前占用，max_charge 是最多扣款。

视频立即返回任务号。

用 GET /v1/jobs/{job_id} 查进度，完成后 GET 每项的 result 路径，下载 data.item.url。命令行默认等 600 秒。中断后用原键继续查，运行 dataxapi job --key "$KEY" --wait 600，或用 Python 的 dx.jobs.by_key(key)、TypeScript 的 dx.jobs.byKey(key) 代替下单那一步。

每单保存一个新的 Idempotency-Key。没收到回包，用原键重发同一单，或 GET /v1/jobs?idempotency_key=原键。不带键每次都会新下单，丢了回包请按时间和接口在控制台的调用记录里找。

用 MCP 的 call 直接传提示词和规格，图片默认等 40 秒，最多 45 秒。整单超过 1 美元且未填 max_price 时，只返回价格和待确认的 call。

想先看价再买，可用 POST /v1/jobs/quote 免费报价。确认后只发 quote_ref，并带上 Idempotency-Key 和 X-Max-Price。

在控制台选择本地参考图，或向 POST /v1/reference-images 发送图片原始字节，Content-Type 用 image/jpeg、image/png 或 image/webp。每张最多 4 MiB，每账户 24 小时最多 1000 张且合计最多 2 GiB。把 data.ref 放进 image_urls，限本账户在 quote_before 前报价，24 小时后自动删除。每次生成的图片和表单合计最多 24 MiB。也可直接传 data URI，每次请求解码后合计最多 3 MiB。MCP 只传 HTTPS 直链或引用。

curl https://api.dataxapi.com/v1/reference-images -H "Authorization: Bearer $DATAXAPI_API_KEY" -H "Content-Type: image/jpeg" --data-binary @photo.jpg

命令行 1.3.2 及以上可运行 dataxapi upload ./photo.jpg，把输出的引用放进 image_urls。

不填 image_mode，一张图定开头，两张图定首尾。要保留商品或人物的样子、让镜头自由开场，选 reference。

{"version":"2_0_fast","prompt":"让图中的台灯出现在窗边，保持灯罩的颜色和形状。","image_mode":"reference","image_urls":["https://dataxapi.com/samples/generation/gpt-image.webp","https://dataxapi.com/samples/generation/nano-banana.webp"],"ratio":"3:4","resolution":"480p","seconds":4}

2_0 · 480p/720p/1080p/4k · 16:9/9:16 · 4–15 秒 · 可传首帧或首尾帧 · auto 跟首帧，省略为 16:9 · 处理时限 32 分钟

2_0_fast · 480p/720p · 16:9/9:16 · 4–15 秒 · 可传首帧或首尾帧 · auto 跟首帧，省略为 16:9 · image_mode=reference 参考外观，1–9 张 · 4–15 秒 · 16:9/9:16/1:1/4:3/3:4/21:9/adaptive · 处理时限 32 分钟

2_0_mini · 480p/720p · 16:9/9:16 · 4–15 秒 · 可传首帧或首尾帧 · auto 跟首帧，省略为 16:9 · 处理时限 32 分钟

2_5 · 480p/720p/1080p/4k · 16:9/9:16 · 4–30 秒 · 可传首帧或首尾帧 · auto 跟首帧，省略为 16:9 · image_mode=reference 参考外观，1–30 张 · 4–30 秒 · 16:9/9:16/1:1/4:3/3:4/21:9/adaptive · 处理时限 32 分钟

2_5_flash · 480p/720p · 16:9/9:16 · 4–30 秒 · 可传首帧或首尾帧 · auto 跟首帧，省略为 16:9 · 处理时限 32 分钟

2_6 · 720p/1080p/4k · 16:9/9:16 · 4–30 秒 · 可传首帧或首尾帧 · auto 跟首帧，省略为 16:9 · 处理时限 32 分钟

2_6_flash · 720p/1080p · 16:9/9:16 · 4–30 秒 · 可传首帧或首尾帧 · auto 跟首帧，省略为 16:9 · 处理时限 32 分钟

一般要等多久？通常 3 到 5 分钟。

这个接口只用 POST，参数放在 JSON 请求体里。

`version=2_0` 和 `image_mode` 不能一起带。

`version=2_0_fast` 和 `resolution=1080p` 不能一起带。

`version=2_0_fast` 和 `resolution=4k` 不能一起带。

`version=2_0_mini` 和 `image_mode` 不能一起带。

`version=2_0_mini` 和 `resolution=1080p` 不能一起带。

`version=2_0_mini` 和 `resolution=4k` 不能一起带。

`version=2_5_flash` 和 `image_mode` 不能一起带。

`version=2_5_flash` 和 `resolution=1080p` 不能一起带。

`version=2_5_flash` 和 `resolution=4k` 不能一起带。

`version=2_6` 和 `image_mode` 不能一起带。

`version=2_6` 和 `resolution=480p` 不能一起带。

`version=2_6_flash` 和 `image_mode` 不能一起带。

`version=2_6_flash` 和 `resolution=480p` 不能一起带。

`version=2_6_flash` 和 `resolution=4k` 不能一起带。

### GET 读取结果（查询参数）

以下参数仅用于读取结果，请勿放入 POST 请求体。

`GET /v1/calls/{request_id}/result?view=full`

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个生成的文件对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 文件编号。 | `compact` | 有 |
| `media_type` | 文本 | 成品类型。取值：`image`、`video`。 | `compact` | 有 |
| `version` | 文本 | 所选版本。 | `compact` | 有 |
| `mime_type` | 文本 | 媒体格式。 | `compact` | 有 |
| `url` | 链接 | 文件下载链接。 | `compact` | 有 |
| `expires_at` | 时间 | 文件过期时间。 | `compact` | 有 |
| `bytes` | 整数 | 文件字节数。 | `compact` | 有 |
| `sha256` | 文本 | 文件 SHA-256。 | `compact` | 有 |
| `width` | 整数 | 宽度（像素）。 | `compact` | 有 |
| `height` | 整数 | 高度（像素）。 | `compact` | 有 |
| `seconds` | 数字 | 片长（秒），图片为空。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 402 B、`standard` 402 B、`full` 402 B（按 2026-12-19 18:16 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | 每秒 $0.03402 起，按所选规格计费 |
| 参数不合法、出错、超时 | 不收费 |
| 示例规格 version=2_6 resolution=720p seconds=4 | $1.01088 |
| 单次最高扣费 | $30.3264 (所有规格中单份的最高价) |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 常见报错

所有报错都是同一个结构：`code`、`message`、`charged`、`retry`、`retry_after_seconds`、`param`、`docs_url`。

| 状态码 | 代码 | 含义 | 是否扣费 | 能否重试 |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | 参数不合法 | 未扣费 | 改了再试 |
| 400 | `request_not_served` | 这种参数组合现在取不了 | 未扣费 | 改了再试 |
| 400 | `max_price_exceeded` | 这次调用的最高价超过了你设的上限 | 未扣费 | 改了再试 |
| 401 | `unauthorized` | 没有带凭证，或凭证无效、已停用、已过期 | 未扣费 | 不能 |
| 402 | `insufficient_balance` | 余额不足 | 未扣费 | 改了再试 |
| 402 | `key_budget_exceeded` | 超出这把 Key 的金额上限 | 未扣费 | 改了再试 |
| 402 | `run_budget_exceeded` | 超出这一轮任务的金额或次数上限 | 未扣费 | 不能 |
| 403 | `account_suspended` | 账户已停用 | 未扣费 | 不能 |
| 403 | `forbidden` | 这个凭证不能带这个选项 | 未扣费 | 不能 |
| 403 | `key_scope_denied` | 这把 Key 不能调用这个接口 | 未扣费 | 不能 |
| 404 | `run_not_found` | 没有这个运行编号 | 未扣费 | 不能 |
| 409 | `call_in_progress` | 这个幂等键的调用还在执行，稍后用同一个键再取 | 未扣费 | 只能用同一个幂等键 |
| 409 | `idempotency_conflict` | 这个幂等键已用于另一个请求 | 未扣费 | 改了再试 |
| 410 | `run_expired` | 这一轮任务已到期，不能再发起调用 | 未扣费 | 不能 |
| 429 | `rate_limited` | 请求过快或同时进行的调用过多 | 未扣费 | 能 |
| 429 | `cost_cap_exceeded` | 这个账户今天的额度已用完 | 未扣费 | 能 |
| 429 | `uncharged_cost_limit` | 这个账户今天没取到数据、也没扣费的调用太多，这类接口到明天（UTC）再调 | 未扣费 | 能 |
| 500 | `settlement_unknown` | 这次调用的结算状态未知，请用同一个幂等键或请求号查询 | 待确认：按请求号查询 | 只能用同一个幂等键 |
| 500 | `internal_error` | 服务内部出错 | 未扣费 | 能 |
| 502 | `upstream_failed` | 这次没有取到结果，没有扣费，可以稍后重试 | 未扣费 | 能 |
| 503 | `upstream_busy` | 现在请求较多，请稍后重试 | 未扣费 | 能 |
| 503 | `capability_paused` | 这个接口已暂停 | 未扣费 | 能 |
| 503 | `overloaded` | 服务繁忙，请稍后重试 | 未扣费 | 能 |
| 504 | `timeout` | 没有在时限内取到数据，可以用同一个幂等键重试 | 未扣费 | 同一个 Idempotency-Key 只会找回原单。确认没做成后，换新键重做。 |

[全部错误码](https://dataxapi.com/zh/docs/errors/)

## 请求

代码里的 Key 从环境变量读，不把真 Key 写进页面。

### cURL

```bash
KEY=$(uuidgen) && echo "$KEY" &&
curl "https://api.dataxapi.com/v1/seedance/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -H "X-Max-Price: 1.01088" \
  -d '{"version":"2_6","prompt":"镜头缓慢靠近窗边的薄荷绿色台灯，窗帘轻轻飘动，台灯亮起暖光。","resolution":"720p","seconds":"4"}'
```

### Python

```python
# pip install -U dataxapi  # 1.3.2+
from uuid import uuid4
from dataxapi import DataXAPI
dx = DataXAPI()  # reads DATAXAPI_API_KEY
key = str(uuid4())
print(key, flush=True)
# To resume, replace generate with: job = dx.jobs.by_key("PASTE_PRINTED_KEY")
job = dx.jobs.generate("seedance.videos.generate", {"version":"2_6","prompt":"镜头缓慢靠近窗边的薄荷绿色台灯，窗帘轻轻飘动，台灯亮起暖光。","resolution":"720p","seconds":"4"},
    options={"idempotency_key": key, "max_price": "1.01088"})
print(job["job_id"], job["held"], job["max_charge"], flush=True)
for item in dx.jobs.wait(job)["items"]:
    if item["status"] == "delivered":
        file = item.get("file") or dx.calls.result(item["request_id"])["data"]["item"]
        print(file["url"])
    else:
        print(item["request_id"], item.get("next_step") or item.get("error"))
```

### TypeScript

```typescript
// npm i @dataxapi/sdk@^1.3.2
import { DataXAPI } from "@dataxapi/sdk";
const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const key = crypto.randomUUID();
console.log(key);
// To resume, replace generate with: const job = await dx.jobs.byKey("PASTE_PRINTED_KEY");
const job = await dx.jobs.generate("seedance.videos.generate", {"version":"2_6","prompt":"镜头缓慢靠近窗边的薄荷绿色台灯，窗帘轻轻飘动，台灯亮起暖光。","resolution":"720p","seconds":"4"},
  { idempotencyKey: key, maxPrice: "1.01088" });
console.log(job.job_id, job.held, job.max_charge);
for (const item of (await dx.jobs.wait(job)).items) {
  if (item.status !== "delivered") {
    console.error(item.request_id, "next_step" in item ? item.next_step : item.error);
  } else if (item.file) {
    console.log(item.file.url);
  } else {
    const { data } = await dx.calls.result(item.request_id);
    if ("item" in data) console.log(data.item?.url);
  }
}
```

### 命令行

```bash
KEY=$(uuidgen) && echo "$KEY" &&
dataxapi call seedance.videos.generate version=2_6 'prompt=镜头缓慢靠近窗边的薄荷绿色台灯，窗帘轻轻飘动，台灯亮起暖光。' resolution=720p seconds=4 --direct --idempotency-key "$KEY" --max-price 1.01088
```

### MCP

```json
{
  "mcpServers": {
    "dataxapi": {
      "type": "http",
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer ${DATAXAPI_API_KEY}"
      }
    }
  }
}
```

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `seedance.videos.generate`。 用 call 传 prompt、规格和新的 idempotency_key，max_price 可限制总价。用 read_more 加任务号取下载链接。想先看价可用 describe 的 items。

### 按表单询价后自动下单（每次运行都是新订单）

```bash
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"seedance.videos.generate","params":{"version":"2_6","prompt":"镜头缓慢靠近窗边的薄荷绿色台灯，窗帘轻轻飘动，台灯亮起暖光。","resolution":"720p","seconds":"4"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/seedance/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 1.01088" \
  -d "{\"quote_ref\":\"$QUOTE_REF\"}" | jq -r .data.job_id)

# 3. Read the job every 5 seconds until it is done
while :; do
  JOB=$(curl -s "https://api.dataxapi.com/v1/jobs/$JOB_ID" \
    -H "Authorization: Bearer $DATAXAPI_API_KEY")
  case $(printf '%s' "$JOB" | jq -r .data.status) in queued|running) sleep 5 ;; *) break ;; esac
done

# 4. Read the result by the item's request_id: it is in data.item
REQUEST_ID=$(printf '%s' "$JOB" | jq -r '.data.items[0].request_id')
curl "https://api.dataxapi.com/v1/calls/$REQUEST_ID/result" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回

### 200

取自 2026-12-19 18:16 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 724 B（精简 724 B，完整 724 B）。

```jsonc
{
  "code": "ok",
  "request_id": "a0645c66-f623-44b4-a6e7-636cf13d2d39",
  "data": {
    "item": {
      "id": "1213980334564468",
      "media_type": "video",
      "version": "2_6",
      "mime_type": "video/mp4",
      "url": "https://www.dataxapi.com/examples/1213980334564468",
      "expires_at": "2026-12-26T18:16:29.012Z",
      "bytes": 3423099,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 1280,
      "height": 720,
      "seconds": 4.065
    }
  },
  "warnings": [],
  "meta": {
    "capability": "seedance.videos.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-19T18:16:29.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "1.01088",
      "currency": "USD",
      "balance_after": "8.98912"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "9d29290e-c0a2-4b1b-8865-d2eaacef9fb3",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "version: 2_0 / 2.0 / seedance-2.0, 2_0_fast / 2.0-fast / seedance-2.0-fast, 2_0_mini / 2.0-mini / seedance-2.0-mini, 2_5 / 2.5 / seedance-2.5, 2_5_flash / 2.5-flash / seedance-2.5-flash, 2_6 / 2.6 / seedance-2.6, 2_6_flash / 2.6-flash / seedance-2.6-flash"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "2b6801dd-fca0-4c41-8da6-e41f97b80619",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "1.01088",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($1.01088). Top up at top_up_url: $10 at least, about 9 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$1.01088）。到 top_up_url 充值：最低 $10，按这次的价格约够 9 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "085b4a9e-0203-4108-a59e-94c82be8052c",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/seedance/videos/generate.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `seedance.videos.generate`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/seedance/videos/generate.md，然后帮我用 DataXAPI 的接口 seedance.videos.generate（即梦 Seedance 视频生成）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseedance%2Fvideos%2Fgenerate.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seedance.videos.generate%EF%BC%88%E5%8D%B3%E6%A2%A6%20Seedance%20%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fseedance%2Fvideos%2Fgenerate.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20seedance.videos.generate%EF%BC%88%E5%8D%B3%E6%A2%A6%20Seedance%20%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI AI 生图与视频数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产。

同一件事的其他平台：[通义万相视频生成](https://dataxapi.com/zh/apis/wan/videos/generate/)、[海螺视频生成](https://dataxapi.com/zh/apis/hailuo/videos/generate/)、[MAGI-2 视频生成](https://dataxapi.com/zh/apis/magi/videos/generate/)、[Grok Video 1.5 Lite 视频生成](https://dataxapi.com/zh/apis/grok/videos/generate/)、[PixVerse 视频生成](https://dataxapi.com/zh/apis/pixverse/videos/generate/)、[可灵视频生成](https://dataxapi.com/zh/apis/kling/videos/generate/)

其他平台的 AI 生图与视频数据：[GPT Image 图片生成](https://dataxapi.com/zh/apis/gpt_image/images/generate/)、[Nano Banana 图片生成](https://dataxapi.com/zh/apis/nano_banana/images/generate/)、[即梦 Seedream 图片生成](https://dataxapi.com/zh/apis/seedream/images/generate/)

怎么做和常见问题：[怎么把商品链接做成上架图和 9:16 展示短片](https://dataxapi.com/zh/guides/product-link-to-vertical-video/)、[怎么从爆款口播逐字稿写出原创脚本，再做成竖版视频](https://dataxapi.com/zh/guides/viral-transcript-to-your-own-video/)、[可灵、即梦、万相、海螺视频 API 每秒多少钱？](https://dataxapi.com/zh/answers/kling-seedance-wan-video-api-price-per-second/)、[有没有一个 API 能同时调多个生图和生视频模型？](https://dataxapi.com/zh/answers/one-api-for-image-and-video-generation-models/)

相关：[AI 生图与视频数据](https://dataxapi.com/zh/categories/ai-generation/)、[生成的文件对象的字段](https://dataxapi.com/zh/docs/objects/generation/)

## 常见问题

### 即梦 Seedance 视频生成 API 多少钱？

每秒 $0.03402 起，按所选规格计费。按本页示例生成一份需要 $1.01088。

### 什么情况下不收费？

出错和超时不收费。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/seedance/videos/generate/)
