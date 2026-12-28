# 商品、价格和评价接口：淘宝、京东、1688、抖音商城、亚马逊、eBay、Temu、TikTok Shop 等

按词搜商品，取一件商品的价格、销量和评价：DataXAPI 有 36 个这样的接口，覆盖 17 个平台，一次 $0.0003 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来比价、选品、盯竞品价格、看买家怎么说。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| TikTok | [TikTok Shop 商品详情](../apis/tiktok/shop/products/get.md) | `tiktok.shop.products.get` | $0.002 / 次 |
| TikTok | [TikTok Shop 商品评价](../apis/tiktok/shop/products/reviews/list.md) | `tiktok.shop.products.reviews.list` | $0.002 / 次 |
| TikTok | [TikTok Shop 商品搜索](../apis/tiktok/shop/products/search.md) | `tiktok.shop.products.search` | $0.002 / 次 |
| TikTok | [TikTok Shop 店铺商品](../apis/tiktok/shop/sellers/products/list.md) | `tiktok.shop.sellers.products.list` | $0.002 / 次 |
| 小红书 | [小红书商品详情](../apis/xiaohongshu/shop/products/get.md) | `xiaohongshu.shop.products.get` | $0.02 / 次 |
| 小红书 | [小红书商品评价](../apis/xiaohongshu/shop/products/reviews/list.md) | `xiaohongshu.shop.products.reviews.list` | $0.02 / 次 |
| 小红书 | [小红书商品搜索](../apis/xiaohongshu/shop/products/search.md) | `xiaohongshu.shop.products.search` | $0.02 / 次 |
| 抖音 | [抖音商品搜索](../apis/douyin/shop/products/search.md) | `douyin.shop.products.search` | $0.025 / 次 |
| 抖音 | [抖音商品详情](../apis/douyin/shop/products/get.md) | `douyin.shop.products.get` | $0.025 / 次 |
| 抖音 | [抖音商品评价](../apis/douyin/shop/products/reviews/list.md) | `douyin.shop.products.reviews.list` | $0.025 / 次 |
| 1688 | [1688 商品详情](../apis/alibaba_1688/products/get.md) | `alibaba_1688.products.get` | $0.005 / 次 |
| 1688 | [1688 商品评价](../apis/alibaba_1688/products/reviews/list.md) | `alibaba_1688.products.reviews.list` | $0.015 / 次 |
| 1688 | [1688 货源搜索](../apis/alibaba_1688/products/search.md) | `alibaba_1688.products.search` | $0.002 / 次 |
| 速卖通 | [速卖通商品详情](../apis/aliexpress/products/get.md) | `aliexpress.products.get` | $0.003 / 次 |
| 速卖通 | [速卖通商品评价](../apis/aliexpress/products/reviews/list.md) | `aliexpress.products.reviews.list` | $0.003 / 次 |
| 速卖通 | [速卖通商品搜索](../apis/aliexpress/products/search.md) | `aliexpress.products.search` | $0.002 / 次 |
| 亚马逊 | [亚马逊商品详情](../apis/amazon/products/get.md) | `amazon.products.get` | $0.003 / 次 |
| 亚马逊 | [亚马逊商品评价](../apis/amazon/products/reviews/list.md) | `amazon.products.reviews.list` | $0.003 / 次 |
| 亚马逊 | [亚马逊商品搜索](../apis/amazon/products/search.md) | `amazon.products.search` | $0.0003 / 次 |
| 京东 | [京东商品详情](../apis/jd/products/get.md) | `jd.products.get` | $0.005 / 次 |
| 京东 | [京东商品评价](../apis/jd/products/reviews/list.md) | `jd.products.reviews.list` | $0.02 / 次 |
| 京东 | [京东商品搜索](../apis/jd/products/search.md) | `jd.products.search` | $0.02 / 次 |
| 闲鱼 | [闲鱼商品详情](../apis/xianyu/products/get.md) | `xianyu.products.get` | $0.015 / 次 |
| 闲鱼 | [闲鱼商品搜索](../apis/xianyu/products/search.md) | `xianyu.products.search` | $0.02 / 次 |
| Etsy | [Etsy 商品详情](../apis/etsy/products/get.md) | `etsy.products.get` | $0.0003 / 次 |
| Etsy | [Etsy 商品搜索](../apis/etsy/products/search.md) | `etsy.products.search` | $0.002 / 次 |
| 淘宝 | [淘宝商品搜索](../apis/taobao/products/search.md) | `taobao.products.search` | $0.03 / 次 |
| 淘宝 | [淘宝店铺商品](../apis/taobao/sellers/products/list.md) | `taobao.sellers.products.list` | $0.015 / 次 |
| Temu | [Temu 商品详情](../apis/temu/products/get.md) | `temu.products.get` | $0.005 / 次 |
| Temu | [Temu 商品搜索](../apis/temu/products/search.md) | `temu.products.search` | $0.003 / 次 |
| 阿里巴巴国际站 | [阿里巴巴国际站商品搜索](../apis/alibaba/products/search.md) | `alibaba.products.search` | $0.002 / 次 |
| eBay | [eBay 在售商品搜索](../apis/ebay/products/search.md) | `ebay.products.search` | $0.0003 / 次 |
| 得物 | [得物商品价格](../apis/dewu/products/get.md) | `dewu.products.get` | $0.015 / 次 |
| Shopee | [Shopee 虾皮商品搜索](../apis/shopee/products/search.md) | `shopee.products.search` | $0.015 / 次 |
| 沃尔玛 | [沃尔玛商品搜索](../apis/walmart/products/search.md) | `walmart.products.search` | $0.003 / 次 |
| Google 搜索 | [Google 购物搜索](../apis/google_search/products/search.md) | `google_search.products.search` | $0.001 / 次 |

## 每个接口给什么

- **TikTok Shop 商品详情**：按商品编号取 TikTok Shop 美国站的一件商品：标题、文字说明、图片、评分、评价数、已售件数，店铺和它的评分、粉丝数、在售商品数，商品页上显示的价格和运费。
- **TikTok Shop 商品评价**：按商品编号取 TikTok Shop 美国站这件商品排在最前的 10 条买家评价：正文、评分、时间、买的规格、晒图。
- **TikTok Shop 商品搜索**：按搜索词取 TikTok Shop 美国站的商品：标题、现价和原价、评分、已售件数、店铺。
- **TikTok Shop 店铺商品**：按店铺编号取一页这家 TikTok Shop 美国站店铺在售的商品：标题、现价和原价、评分、评价数、已售件数。
- **小红书商品详情**：按商品编号取小红书商城的一件商品：标题、现价和原价（人民币）、图片、评分、评价数、店铺。
- **小红书商品评价**：按商品编号取小红书商城这件商品排在最前的一页买家评价：正文、评分、买的规格、晒图、点赞数。
- **小红书商品搜索**：按搜索词取一页小红书商城的商品：标题、现价和原价（人民币）、已售件数、图片、店铺。
- **抖音商品搜索**：按关键词搜抖音商城的商品，可按综合、销量、价格从低到高或从高到低排：商品编号、标题、卡片价（人民币）、主图、店铺编号，以及这张卡片是普通商品、视频带货还是直播带货（带视频或直播间编号）。
- **抖音商品详情**：按商品编号或商品链接取抖音商城的一件商品：标题、现价和原价（人民币）、已售件数、评价数、主图和详情图、店铺、规格选项、商品属性、保障服务、运费和发货地。
- **抖音商品评价**：按商品编号或商品链接一页一页取抖音商城一件商品的买家评价，可按综合或最新排，可只看好评、中评、差评、带图视频或有追评的：正文、评价时间、买的规格、晒图、好中差评、有用数、浏览数、追评和商家回复。
- **阿里巴巴国际站商品搜索**：按关键词搜阿里巴巴国际站（Alibaba.com）货源，看报价、厂家和图片，一次最多 25 个，加 view=full 带起订量。
- **1688 商品详情**：用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存、发货地和运费。
- **1688 商品评价**：用 1688 货号或链接取买家评价：正文、星级、购买的规格和发表时间。
- **1688 货源搜索**：按关键词搜 1688 货源，一页最多 60 个，含人民币价格、店铺和货号，同一货号只出现一次，加 view=full 带起订量。
- **速卖通商品详情**：用速卖通（AliExpress）商品号查标题、描述、价格、评价数、图片和店铺。
- **速卖通商品评价**：用商品号翻页取速卖通（AliExpress）买家评价：正文、星级和发表时间，一页 20 条。
- **速卖通商品搜索**：按关键词搜速卖通（AliExpress）商品，一次最多 60 个，含价格、图片、店铺名和商品号。
- **亚马逊商品详情**：用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片。
- **亚马逊商品评价**：用 ASIN 取亚马逊商品页上的买家评价：正文、星级和发表时间。
- **亚马逊商品搜索**：按关键词搜亚马逊美国站，一次返回一页最多 60 个商品的 ASIN、标题、主图和链接，加 view=full 带页面标价。
- **eBay 在售商品搜索**：按关键词搜 eBay 美国站在售商品，一次最多 60 个，含商品号、标题、价格、图片和链接，加 view=full 还有成色和多规格的最高价。
- **得物商品价格**：用得物商品号查标题、图片和人民币起价，加 view=full 带整款最高价。
- **闲鱼商品详情**：用闲鱼商品号查标价、卖家写的描述和图片，加 view=full 带是否包邮。
- **Etsy 商品详情**：用 Etsy 商品号查标题、基础标价、币种和全部图片。
- **Etsy 商品搜索**：按关键词搜 Etsy 商品，返回标题、价格、币种、图片和店铺名、店铺编号。
- **京东商品详情**：用京东商品号查标题、现价、全部图片和店铺编号。
- **京东商品评价**：用京东商品号翻页取买家评价：正文、星级和发表时间，一页最多 10 条。
- **京东商品搜索**：按关键词搜京东商品，一页 20 个，含价格、评价数、店铺和商品号，可翻页。
- **Shopee 虾皮商品搜索**：按关键词搜 Shopee（虾皮）新加坡站商品，返回商品号、店铺编号、价格和图片。
- **淘宝商品搜索**：按关键词搜淘宝天猫商品，返回标题、人民币价格、图片、店铺名和商品号。
- **淘宝店铺商品**：用店铺编号列出一家淘宝店在卖的商品，一次最多 20 个：标题、标价、图片和商品号。
- **Temu 商品详情**：用 Temu 商品号查标题、价格、评价数、图片和所属店铺。
- **Temu 商品搜索**：按关键词搜 Temu 商品，一次最多 40 个，含价格、评价数、图片和商品号。
- **沃尔玛商品搜索**：按关键词搜沃尔玛美国站商品，返回标题、现价和原价、评分和评价数、卖家、图片和商品号，一次约 40 个。
- **闲鱼商品搜索**：按关键词搜闲鱼在卖的二手商品，一次 20 个，含标价、图片、商品号和链接。
- **Google 购物搜索**：按关键词搜 Google 购物，返回各家店的商品标题、现价和原价、店铺、评分和评价数、图片和链接，可选 18 个国家，一次最多 10 个，适合比价。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音商品评价，$0.025 / 次
npx dataxapi call douyin.shop.products.reviews.list 'id=3846910479511454147'

# 小红书商品搜索，$0.02 / 次
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜'

# 淘宝商品搜索，$0.03 / 次
npx dataxapi call taobao.products.search 'query=保温杯'

# 抖音商品评价连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.shop.products.reviews.list 'id=3846910479511454147' --pages 5 --max-spend 0.125 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
