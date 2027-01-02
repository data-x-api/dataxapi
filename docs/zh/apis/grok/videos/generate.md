# Grok Video 1.5 Lite 视频生成 API

上传一张 720×1280 PNG 作首帧，生成 5 秒 720p 竖片。声音由模型决定。每次取一个对象；每秒 $0.0300 起，按所选规格计费。出错和超时不收费。

- 地址：`POST https://api.dataxapi.com/v1/grok/videos/generate`
- 编号：`grok.videos.generate`
- 也叫：首帧生成竖片、图生视频
- 价格：$0.0300 / 秒
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个生成的文件对象
- 返回生成的文件，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=grok.videos.generate&params=%7B%22version%22%3A%221_5_lite%22%2C%22prompt%22%3A%22%E4%BB%8E%E8%BF%99%E5%BC%A0%E5%9B%BE%E5%BC%80%E5%A7%8B%EF%BC%8C%E9%95%9C%E5%A4%B4%E7%BC%93%E6%85%A2%E6%8E%A8%E8%BF%9B%EF%BC%8C%E8%83%8C%E6%99%AF%E4%BF%9D%E6%8C%81%E4%B8%8D%E5%8A%A8%E3%80%82%22%2C%22ratio%22%3A%229%3A16%22%2C%22resolution%22%3A%22720p%22%2C%22seconds%22%3A%225%22%7D)
- 英文名：[Grok Video 1.5 Lite API](https://dataxapi.com/apis/grok/videos/generate/)

## 能拿到什么

2026-12-29 05:33 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| media_type | video |
| version | 1_5_lite |
| mime_type | video/mp4 |
| expires_at | 2027-01-05 05:33 UTC |
| bytes | 1,732,636 |
| sha256 | 0000000000000000000000000000000000000000000000000000000000000000 |
| width | 720 |
| height | 1,280 |

## 参数

### POST 下单参数（JSON 请求体）

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `version` | 文本 |  | 型号也可写 1.5-lite、grok-1.5-lite，省略时使用 1_5_lite。取值：`1_5_lite`（默认）。示例：`1_5_lite`。 |
| `prompt` | 文本 | 是 | 描述要生成的内容，最多 4000 字符。示例：`A blue ceramic cup on a plain white table in soft daylight.`。 |
| `resolution` | 文本 |  | 视频分辨率。取值：`720p`（默认）。示例：`720p`。 |
| `image_urls` | 文本列表 | 是 | 一张 720×1280 PNG。先上传，再填本账户的图片引用。示例：`["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"]`。 |
| `ratio` | 文本 | 是 | 画幅 9:16。示例：`9:16`。 |
| `seconds` | 文本 |  | 整数或数字字符串，默认 5 秒。示例：`5`。 |

用一张你有权使用的 720×1280 PNG（最多 4 MiB）做首帧。在控制台选择本地文件，或运行 dataxapi upload ./photo.png，也可把图片原始字节发给 POST /v1/reference-images。

curl https://api.dataxapi.com/v1/reference-images -H "Authorization: Bearer $DATAXAPI_API_KEY" -H "Content-Type: image/png" --data-binary @photo.png

控制台和助手只用同一账户的上传引用，不接受图片网址。HTTP 还可用 PNG 数据 URI，请求内解码后总计不超过 3 MiB。

5 秒、720p、9:16 竖片，每秒 $0.03，整条 $0.15。用同一账户在 quote_before 前把下方 IMAGE_REF 换成 data.ref，发给 POST /v1/jobs/quote 免费询价。

{"items":[{"capability":"grok.videos.generate","params":{"version":"1_5_lite","image_urls":["IMAGE_REF"],"prompt":"从这张图开始，镜头缓慢推进，背景保持不动。","ratio":"9:16","resolution":"720p","seconds":5}}]}

确认总价后向 POST /v1/grok/videos/generate 只发 {"quote_ref":"QUOTE_REF"}，填入报价返回的引用，带上 X-Max-Price: 0.15 和新建并保存的 Idempotency-Key。直接发提示词和规格也会下单。

保存 job_id。用 GET /v1/jobs/{job_id} 查进度。中断后只查 GET /v1/jobs?idempotency_key=原键。完成后 GET 单项的 result 路径，在 expires_at 前下载 data.item.url。另做一版才换新键重新付费。

一般要等多久？示例约 35 秒存好，实际用时会有变化。

命令行用原键继续取件，运行 dataxapi job --key "$KEY" --wait 600。

在 AI 助手中把同一份 items 交给 describe 询价，确认后用返回的 call 购买一次。续取只用 read_more，传原 idempotency_key 或用 job_id 作 result_id。

1_5_lite · 单首帧 720p 5 秒 9:16 · 处理时限 32 分钟

这个接口只用 POST，参数放在 JSON 请求体里。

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

每条数据的典型体积：`compact` 419 B、`standard` 419 B、`full` 419 B（按 2026-12-29 05:33 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | 每秒 $0.0300 起，按所选规格计费 |
| 参数不合法、出错、超时 | 不收费 |
| 示例规格 version=1_5_lite resolution=720p seconds=5 | $0.15 |
| 单次最高扣费 | $0.15 (所有规格中单份的最高价) |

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
curl "https://api.dataxapi.com/v1/grok/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $KEY" \
  -H "X-Max-Price: 0.15" \
  -d '{"version":"1_5_lite","prompt":"从这张图开始，镜头缓慢推进，背景保持不动。","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"}'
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
job = dx.jobs.generate("grok.videos.generate", {"version":"1_5_lite","prompt":"从这张图开始，镜头缓慢推进，背景保持不动。","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"},
    options={"idempotency_key": key, "max_price": "0.15"})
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
const job = await dx.jobs.generate("grok.videos.generate", {"version":"1_5_lite","prompt":"从这张图开始，镜头缓慢推进，背景保持不动。","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"},
  { idempotencyKey: key, maxPrice: "0.15" });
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
dataxapi call grok.videos.generate version=1_5_lite 'prompt=从这张图开始，镜头缓慢推进，背景保持不动。' image_urls=./photo.png ratio=9:16 resolution=720p seconds=5 --direct --idempotency-key "$KEY" --max-price 0.15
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

配置助手后，上传一张 720×1280 PNG。用同一账户的 data.ref 填 image_urls，画幅选 9:16。先用 describe 询价，确认后用返回的 call 买一次。用原 idempotency_key 和 read_more 续取。

### 先看价再买

```bash
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"grok.videos.generate","params":{"version":"1_5_lite","prompt":"从这张图开始，镜头缓慢推进，背景保持不动。","image_urls":["data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtAAAAUAAQMAAABUAPd+AAAABlBMVEVIkFcUKxi/g09WAAAACXBIWXMAAAsTAAALEwEAmpwYAAAAq0lEQVR42u3MQREAAAQAMA30b6kBbxG4LcAiAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAIAfspdSq9VqtVqtVqvVarVarVar1Wq1Wq1Wq9VqtVqtVqvVarVarVarAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAALhgAKeSAWJ2WQWXAAAAAElFTkSuQmCC"],"ratio":"9:16","resolution":"720p","seconds":"5"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/grok/videos/generate" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.15" \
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

取自 2026-12-29 05:33 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 737 B（精简 737 B，完整 737 B）。

```jsonc
{
  "code": "ok",
  "request_id": "c77657e9-f295-4f04-9f65-5427be35ac70",
  "data": {
    "item": {
      "id": "1947305102904582",
      "media_type": "video",
      "version": "1_5_lite",
      "mime_type": "video/mp4",
      "url": "https://www.dataxapi.com/examples/1947305102904582",
      "expires_at": "2027-01-05T05:33:11.000Z",
      "bytes": 1732636,
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "width": 720,
      "height": 1280,
      "seconds": 5.041666666666667
    }
  },
  "warnings": [],
  "meta": {
    "capability": "grok.videos.generate",
    "result_status": "complete",
    "fetched_at": "2026-12-29T05:33:11.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.15",
      "currency": "USD",
      "balance_after": "9.85"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "6257f290-ef74-4b5e-8128-b383add68ef0",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["version 1_5_lite accepts 720p, 5 s, 9:16, one first frame"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "eb5c3b8b-0a25-413c-91c6-a0dc183e41ba",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.15",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.15). Top up at top_up_url: $10 at least, about 66 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.15）。到 top_up_url 充值：最低 $10，按这次的价格约够 66 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "e72d62b8-ef3f-4d7d-92bf-4b766538b5fa",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/grok/videos/generate.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `grok.videos.generate`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/grok/videos/generate.md，然后帮我用 DataXAPI 的接口 grok.videos.generate（Grok Video 1.5 Lite 视频生成）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgrok%2Fvideos%2Fgenerate.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20grok.videos.generate%EF%BC%88Grok%20Video%201.5%20Lite%20%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgrok%2Fvideos%2Fgenerate.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20grok.videos.generate%EF%BC%88Grok%20Video%201.5%20Lite%20%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI AI 生图与视频数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产。

同一件事的其他平台：[即梦 Seedance 视频生成](https://dataxapi.com/zh/apis/seedance/videos/generate/)、[通义万相视频生成](https://dataxapi.com/zh/apis/wan/videos/generate/)、[海螺视频生成](https://dataxapi.com/zh/apis/hailuo/videos/generate/)、[MAGI-2 视频生成](https://dataxapi.com/zh/apis/magi/videos/generate/)、[PixVerse 视频生成](https://dataxapi.com/zh/apis/pixverse/videos/generate/)、[可灵视频生成](https://dataxapi.com/zh/apis/kling/videos/generate/)

其他平台的 AI 生图与视频数据：[GPT Image 图片生成](https://dataxapi.com/zh/apis/gpt_image/images/generate/)、[Nano Banana 图片生成](https://dataxapi.com/zh/apis/nano_banana/images/generate/)、[即梦 Seedream 图片生成](https://dataxapi.com/zh/apis/seedream/images/generate/)

Grok的接口：[Grok 网页版回答与来源](https://dataxapi.com/zh/apis/grok/answers/get/)、[Grok Video 1.5 Lite 视频生成](https://dataxapi.com/zh/apis/grok/videos/generate/)

怎么做和常见问题：[有没有一个 API 能同时调多个生图和生视频模型？](https://dataxapi.com/zh/answers/one-api-for-image-and-video-generation-models/)

相关：[AI 生图与视频数据](https://dataxapi.com/zh/categories/ai-generation/)、[生成的文件对象的字段](https://dataxapi.com/zh/docs/objects/generation/)

## 常见问题

### Grok Video 1.5 Lite 视频生成 API 多少钱？

每秒 $0.0300 起，按所选规格计费。按本页示例生成一份需要 $0.15。

### 什么情况下不收费？

出错和超时不收费。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/grok/videos/generate/)
