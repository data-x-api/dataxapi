# Nano Banana 图片生成 API

用 Nano Banana 3、2.1、Pro 按提示词生成或改图，可传参考图，尺寸从 1K 到 8K，按任务号取原图下载链接。每次取一个对象；每张 $0.0336 起，按所选规格计费。出错和超时不收费。

- 地址：`POST https://api.dataxapi.com/v1/nano_banana/images/generate`
- 编号：`nano_banana.images.generate`
- 也叫：AI 生图、文生图、画图
- 价格：$0.0336 / 张
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个生成的文件对象
- 返回生成的文件，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=nano_banana.images.generate&params=%7B%22version%22%3A%223%22%2C%22prompt%22%3A%22%E7%AA%97%E8%BE%B9%E7%9A%84%E6%B5%85%E8%89%B2%E6%9C%A8%E6%A1%8C%E4%B8%8A%E6%94%BE%E7%9D%80%E8%96%84%E8%8D%B7%E7%BB%BF%E8%98%91%E8%8F%87%E5%8F%B0%E7%81%AF%EF%BC%8C%E9%BB%84%E9%93%9C%E6%97%8B%E9%92%AE%EF%BC%8C%E6%9F%94%E5%92%8C%E6%99%A8%E5%85%89%EF%BC%8C%E5%95%86%E5%93%81%E6%91%84%E5%BD%B1%EF%BC%8C%E6%97%A0%E6%96%87%E5%AD%97%E3%80%82%22%2C%22size%22%3A%221k%22%7D)
- 英文名：[Nano Banana API](https://dataxapi.com/apis/nano_banana/images/generate/)

## 把商品图改成竖图 · Nano Banana 3 · 1K · 9:16

一张 $0.0336 · 本例实测约 53 秒

上传一张商品图，保留商品细节，改成 9:16 竖图。可单独购买。

运行 `python3 -m pip install -U "dataxapi>=1.3.3"`，设置环境变量 `DATAXAPI_API_KEY`。把代码存成 `portrait.py`，将提示词里的台灯换成你的商品。运行 `python3 portrait.py`，输入本地 JPG、PNG 或 WebP 路径（最多 4 MiB）。先免费询价，核对整单总价后输入 BUY 才会下单。

保留 `portrait.order`。断线后在原目录用同一账户重跑，按任务号续查，没收到任务号就用原键找回。查不到先核对调用记录，别换键重买。新订单用新目录。文件做好一份就存一份，签名链接请保密，原件保留 7 天，重复领取不延长有效期。

```python
from pathlib import Path
from uuid import uuid4
from urllib.request import urlopen
from hashlib import sha256
from dataxapi import DataXAPI

dx = DataXAPI()
order = Path("portrait.order")
if order.exists():
    key, *ids = order.read_text().split()
    job_id = ids[0] if ids else dx.jobs.by_key(key)["job_id"]
else:
    photo = Path(input("图片路径 > ")).expanduser()
    params = {
        "version": "3", "ratio": "9:16",
        "size": "1k",
        "image_urls": [photo],
        "prompt": "Reframe this same mint ceramic lamp with its brass knob as a vertical 9:16 product photograph on a light oak nightstand by a window, soft blue hour lighting, minimal, entire lamp visible, no lettering."
    }
    quote = dx.jobs.quote([{
        "capability": "nano_banana.images.generate", "params": params
    }])
    total = quote["total_max_charge"]
    print("Nano Banana 3 · 整单上限 $" + total)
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
      "capability": "nano_banana.images.generate",
      "params": {
        "version": "3",
        "ratio": "9:16",
        "size": "1k",
        "prompt": "Reframe this same mint ceramic lamp with its brass knob as a vertical 9:16 product photograph on a light oak nightstand by a window, soft blue hour lighting, minimal, entire lamp visible, no lettering.",
        "image_urls": [
          "<image_ref>"
        ]
      }
    }
  ]
}
```

## 能拿到什么

2026-12-19 09:20 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| media_type | image |
| version | 3 |
| mime_type | image/jpeg |
| expires_at | 2026-12-26 09:20 UTC |
| bytes | 2,123,975 |
| sha256 | 0000000000000000000000000000000000000000000000000000000000000000 |
| width | 2,048 |
| height | 2,048 |

## 参数

### POST 下单参数（JSON 请求体）

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `version` | 文本 |  | 型号也可写 nano-banana-3、gemini-nano-banana-3、nano-banana-pro、gemini-3-pro-image、nano banana pro、2.1、nano-banana-2.1、nano banana 2.1、gemini-nano-banana-2.1，省略时使用 3。取值：`3`（默认）、`pro`、`2_1`。示例：`3`。 |
| `prompt` | 文本 | 是 | 描述要生成的内容，最多 4000 字符。示例：`A blue ceramic cup on a plain white table in soft daylight.`。 |
| `size` | 文本 |  | 图片尺寸。取值：`1k`（默认）、`2k`、`4k`、`8k`。示例：`1k`。 |
| `image_urls` | 文本列表 |  | 参考图的 HTTPS 直链或上传引用。默认出方图，竖图可选 ratio=9:16。示例：`["https://example.org/image.jpg"]`。 |
| `ratio` | 文本 |  | 画幅 1:1, 16:9, 9:16, 4:3, 3:4。示例：`1:1`。 |

直接 POST 提示词和规格就会下单。repeat 可一次生成 1 到 20 份，每份单独计费。可用 X-Max-Price 限制整单美元总额，超出不占用，不填按下单时的价格。held 是当前占用，max_charge 是最多扣款。

图片可用 wait_seconds 等 0 到 120 秒，默认 0。已出图时直接下载 items[].file.url。没做完或断开连接，任务仍会继续。

用 GET /v1/jobs/{job_id} 查进度，完成后 GET 每项的 result 路径，下载 data.item.url。命令行默认等 600 秒。中断后用原键继续查，运行 dataxapi job --key "$KEY" --wait 600，或用 Python 的 dx.jobs.by_key(key)、TypeScript 的 dx.jobs.byKey(key) 代替下单那一步。

每单保存一个新的 Idempotency-Key。没收到回包，用原键重发同一单，或 GET /v1/jobs?idempotency_key=原键。不带键每次都会新下单，丢了回包请按时间和接口在控制台的调用记录里找。

用 MCP 的 call 直接传提示词和规格，图片默认等 40 秒，最多 45 秒。整单超过 1 美元且未填 max_price 时，只返回价格和待确认的 call。

想先看价再买，可用 POST /v1/jobs/quote 免费报价。确认后只发 quote_ref，并带上 Idempotency-Key 和 X-Max-Price。

在控制台选择本地参考图，或向 POST /v1/reference-images 发送图片原始字节，Content-Type 用 image/jpeg、image/png 或 image/webp。每张最多 4 MiB，每账户 24 小时最多 1000 张且合计最多 2 GiB。把 data.ref 放进 image_urls，限本账户在 quote_before 前报价，24 小时后自动删除。每次生成的图片和表单合计最多 24 MiB。也可直接传 data URI，每次请求解码后合计最多 3 MiB。MCP 只传 HTTPS 直链或引用。

curl https://api.dataxapi.com/v1/reference-images -H "Authorization: Bearer $DATAXAPI_API_KEY" -H "Content-Type: image/jpeg" --data-binary @photo.jpg

命令行 1.3.2 及以上可运行 dataxapi upload ./photo.jpg，把输出的引用放进 image_urls。

3 · 1k/2k/4k/8k · 1:1/16:9/9:16/4:3/3:4 · 最多 9 张参考图 · 处理时限 20 分钟

pro · 1k/2k/4k · 1:1/16:9/9:16/4:3/3:4 · 最多 9 张参考图 · 处理时限 20 分钟

2_1 · 1k/2k/4k · 1:1/16:9/9:16/4:3/3:4 · 最多 9 张参考图 · 处理时限 20 分钟

一般要等多久？通常 1 到 2 分钟，忙时可到 7 分钟。

这个接口只用 POST，参数放在 JSON 请求体里。

`version=pro` 和 `size=8k` 不能一起带。

`version=2_1` 和 `size=8k` 不能一起带。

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
| `seconds` | 数字 | 片长（秒），图片为空。 | `compact` | 这个接口不提供 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 386 B、`standard` 386 B、`full` 386 B（按 2026-12-19 09:20 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | 每张 $0.0336 起，按所选规格计费 |
| 参数不合法、出错、超时 | 不收费 |
| 示例规格 version=3 size=1k | $0.0336 |
| 单次最高扣费 | $0.3402 (所有规格中单份的最高价) |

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
curl "https://api.dataxapi.com/v1/nano_banana/images/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -H "X-Max-Price: 0.0336" \
  -d '{"version":"3","prompt":"窗边的浅色木桌上放着薄荷绿蘑菇台灯，黄铜旋钮，柔和晨光，商品摄影，无文字。","size":"1k","wait_seconds":60}'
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
job = dx.jobs.generate("nano_banana.images.generate", {"version":"3","prompt":"窗边的浅色木桌上放着薄荷绿蘑菇台灯，黄铜旋钮，柔和晨光，商品摄影，无文字。","size":"1k","wait_seconds":60},
    options={"idempotency_key": key, "max_price": "0.0336"})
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
const job = await dx.jobs.generate("nano_banana.images.generate", {"version":"3","prompt":"窗边的浅色木桌上放着薄荷绿蘑菇台灯，黄铜旋钮，柔和晨光，商品摄影，无文字。","size":"1k","wait_seconds":60},
  { idempotencyKey: key, maxPrice: "0.0336" });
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
dataxapi call nano_banana.images.generate version=3 'prompt=窗边的浅色木桌上放着薄荷绿蘑菇台灯，黄铜旋钮，柔和晨光，商品摄影，无文字。' size=1k --direct --idempotency-key "$KEY" --max-price 0.0336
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `nano_banana.images.generate`。 用 call 传 prompt、规格和新的 idempotency_key，max_price 可限制总价。用 read_more 加任务号取下载链接。想先看价可用 describe 的 items。

### 按表单询价后自动下单（每次运行都是新订单）

```bash
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"nano_banana.images.generate","params":{"version":"3","prompt":"窗边的浅色木桌上放着薄荷绿蘑菇台灯，黄铜旋钮，柔和晨光，商品摄影，无文字。","size":"1k"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/nano_banana/images/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.0336" \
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

取自 2026-12-19 09:20 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 733 B（精简 733 B，完整 733 B）。

```jsonc
{
  "code": "ok",
  "request_id": "a8a4fd4a-e025-451d-84a4-84857c9bac84",
  "data": {
    "item": {
      "id": "1787699302668926",
      "media_type": "image",
      "version": "3",
      "mime_type": "image/jpeg",
      "url": "https://www.dataxapi.com/examples/1787699302668926",
      "expires_at": "2026-12-26T09:20:05.038Z",
      "bytes": 2123975,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 2048,
      "height": 2048
    }
  },
  "warnings": [],
  "meta": {
    "capability": "nano_banana.images.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-19T09:20:05.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "seconds": "capability" },
    "billing": {
      "amount": "0.0336",
      "currency": "USD",
      "balance_after": "9.9664"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "12d4a5e2-7fec-466a-a604-00a92c64d1d5",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["prompt is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "2c804fd2-cf57-44d7-af54-99623d5c4b18",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0336",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0336). Top up at top_up_url: $10 at least, about 297 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0336）。到 top_up_url 充值：最低 $10，按这次的价格约够 297 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "8f69a1d7-8c0f-4cb2-9893-45ad0cde00b5",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/nano_banana/images/generate.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `nano_banana.images.generate`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/nano_banana/images/generate.md，然后帮我用 DataXAPI 的接口 nano_banana.images.generate（Nano Banana 图片生成）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fnano_banana%2Fimages%2Fgenerate.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20nano_banana.images.generate%EF%BC%88Nano%20Banana%20%E5%9B%BE%E7%89%87%E7%94%9F%E6%88%90%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fnano_banana%2Fimages%2Fgenerate.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20nano_banana.images.generate%EF%BC%88Nano%20Banana%20%E5%9B%BE%E7%89%87%E7%94%9F%E6%88%90%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI AI 生图与视频数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产。

同一件事的其他平台：[GPT Image 图片生成](https://dataxapi.com/zh/apis/gpt_image/images/generate/)、[即梦 Seedream 图片生成](https://dataxapi.com/zh/apis/seedream/images/generate/)

其他平台的 AI 生图与视频数据：[即梦 Seedance 视频生成](https://dataxapi.com/zh/apis/seedance/videos/generate/)、[通义万相视频生成](https://dataxapi.com/zh/apis/wan/videos/generate/)、[海螺视频生成](https://dataxapi.com/zh/apis/hailuo/videos/generate/)、[MAGI-2 视频生成](https://dataxapi.com/zh/apis/magi/videos/generate/)、[Grok Video 1.5 Lite 视频生成](https://dataxapi.com/zh/apis/grok/videos/generate/)、[PixVerse 视频生成](https://dataxapi.com/zh/apis/pixverse/videos/generate/)、[可灵视频生成](https://dataxapi.com/zh/apis/kling/videos/generate/)

怎么做和常见问题：[怎么把商品链接做成上架图和 9:16 展示短片](https://dataxapi.com/zh/guides/product-link-to-vertical-video/)、[怎么从爆款口播逐字稿写出原创脚本，再做成竖版视频](https://dataxapi.com/zh/guides/viral-transcript-to-your-own-video/)、[GPT Image、Nano Banana、即梦生图 API 每张多少钱？](https://dataxapi.com/zh/answers/gpt-image-nano-banana-seedream-api-prices/)、[有没有一个 API 能同时调多个生图和生视频模型？](https://dataxapi.com/zh/answers/one-api-for-image-and-video-generation-models/)

相关：[AI 生图与视频数据](https://dataxapi.com/zh/categories/ai-generation/)、[生成的文件对象的字段](https://dataxapi.com/zh/docs/objects/generation/)

## 常见问题

### Nano Banana 图片生成 API 多少钱？

每张 $0.0336 起，按所选规格计费。按本页示例生成一份需要 $0.0336。

### 什么情况下不收费？

出错和超时不收费。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/nano_banana/images/generate/)
