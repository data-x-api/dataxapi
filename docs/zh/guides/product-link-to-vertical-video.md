# 怎么把商品链接做成上架图和 9:16 展示短片

把一条 1688 商品链接交给 DataXAPI，用同一把 Key 取标题和主图，做一张竖版上架图，再用它做 5 秒展示短片。用 3 个接口：1688 商品详情 → Nano Banana 图片生成 → 即梦 Seedance 视频生成。下面的示例一共 3 次调用，合计 $0.4166；失败的调用不收费。

调用顺序是 `alibaba_1688.products.get` → `nano_banana.images.generate` → `seedance.videos.generate`。先检查竖图，再决定是否花钱做视频。比如保温杯换到窗边桌面，要对照原图检查杯盖、把手和刻度。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存等 | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 / 次 |
| 用 Nano Banana 3、2.1、Pro 按提示词生成或改图，可传参考图，尺寸从 1K 到 8K等 | [`nano_banana.images.generate`](../apis/nano_banana/images/generate.md) | $0.0336 到 $0.3402 / 张 |
| 用即梦 Seedance 2.0 到 2.6 按提示词或首尾帧生成视频，清晰度按版本从 480p 到 4K，按秒计费等 | [`seedance.videos.generate`](../apis/seedance/videos/generate.md) | $0.03402 到 $1.01088 / 秒 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：1688 商品详情

把详情页链接传给 `url`，或只传货号 `id`。从 `data.item` 取 `title` 和 `images[0]`，对照想卖的颜色和规格。主图缺失或未确认使用权就停下。（[1688 商品详情](../apis/alibaba_1688/products/get.md)，$0.005 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba_1688.products.get(id="802770001495", view="full")
print(result["data"]["item"])
```

### 第 2 步：Nano Banana 图片生成

把一张可公开读取的 HTTPS 主图放进 `image_urls` 数组，选 Nano Banana 3、1K、9:16。提示词举例「保留杯身和杯盖，换成清晨窗边的浅木桌，不加文字」。拿到 `file.url` 后先下载竖图，检查是否多了配件。（[Nano Banana 图片生成](../apis/nano_banana/images/generate.md)，$0.0336）

### 第 3 步：即梦 Seedance 视频生成

将核准的竖图作为唯一首帧传进 `image_urls`。选 Seedance 2.0 mini、720p、5 秒、9:16。只写一个镜头动作，例如「从全杯缓慢推近杯盖，杯子保持不动」。确认报价后提交，保留 `job_id`。（[即梦 Seedance 视频生成](../apis/seedance/videos/generate.md)，$0.378）

## 示例花多少钱

一次 1688 详情、一张 Nano Banana 3 的 1K 竖图、一条 Seedance 2.0 mini 的 5 秒 720p 视频。表中视频价格已含 5 秒。

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [1688 商品详情](../apis/alibaba_1688/products/get.md) | 1 | $0.005 | $0.005 |
| [Nano Banana 图片生成](../apis/nano_banana/images/generate.md) | 1 | $0.0336 | $0.0336 |
| [即梦 Seedance 视频生成](../apis/seedance/videos/generate.md) | 1 | $0.378 | $0.378 |
| 合计 | 3 |  | $0.4166 |

价格是生成本页时的现行价格。失败的调用不收费。

## 常见问题

- **换平台怎么传链接？** 京东用 `jd.products.get` 传商品编号，亚马逊用 `amazon.products.get` 传 ASIN，TikTok Shop 用 `tiktok.shop.products.get` 传商品编号。这三家从链接取出编号后传 `id`，按各自详情价重算。
- **图片打开了，为什么生成读不到？** 有些地址需要登录或已经过期。确认使用权后下载原图，在控制台上传，报价用上传返回的引用。
- **可以直接加讲解吗？** 这里做的是产品展示镜头，不指定固定音色，也不提供逐字唇形同步。口播和字幕请另行制作。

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
p = dx.call("alibaba_1688.products.get", url=input("1688 URL: "))["data"]["item"]
cover = make("nano_banana.images.generate", version="3", size="1k", ratio="9:16", image_urls=[p["images"][0]], prompt="Keep the product on a sunlit table: " + p["title"])
print(make("seedance.videos.generate", version="2_0_mini", resolution="720p", seconds="5", ratio="9:16", image_urls=[cover], prompt="Slow push in. Keep the product still."))
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 1688 商品详情，$0.005 / 次
npx dataxapi call alibaba_1688.products.get 'id=802770001495' 'view=full'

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

> 用 DataXAPI 读取这条 1688 链接的标题和主图【贴链接】，等我确认图片使用权，用 Nano Banana 3 做一张 1K 竖图，给我看过再用它做 Seedance 2.0 mini 的 5 秒 720p、9:16 展示短片，每步生成先报价，等我同意后按报价设上限提交，断线凭原任务号续取。

## 接着看

- [1688 以图搜货怎么用 API 做？一张图找到同款货源](../answers/1688-image-search-api.md)
- [GPT Image、Nano Banana、即梦生图 API 每张多少钱？](../answers/gpt-image-nano-banana-seedream-api-prices.md)
- [有没有一个 API 能同时调多个生图和生视频模型？](../answers/one-api-for-image-and-video-generation-models.md)
- [怎么用 1688 API 找源头工厂，核对资质档案和在售货盘？](../answers/1688-factory-profile-catalog-match.md)
- [可灵、即梦、万相、海螺视频 API 每秒多少钱？](../answers/kling-seedance-wan-video-api-price-per-second.md)
- 教程：[怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌](../guides/price-monitoring-taobao-jd-1688-xianyu.md)
- 各平台一张表：[商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等](../data-types/products.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/product-link-to-vertical-video/
