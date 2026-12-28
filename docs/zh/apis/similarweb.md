# Similarweb API

DataXAPI 用域名按次查 Similarweb 数据，没有月费：月访问量、排名、停留时间和流量渠道每次 $0.0020，访客的性别、年龄和兴趣每次 $0.0020，最多 20 个相似网站每次 $0.0020。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get.md) | 网站的域名，如 example.com · `POST /v1/similarweb/sites/audience/get` | 网站访客画像 | $0.0020/次 |
| [Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics.md) | 网站的域名，如 example.com · `GET /v1/similarweb/sites/metrics` | 站点访问估算 | $0.0020/次 |
| [Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related.md) | 网站的域名，如 example.com · `GET /v1/similarweb/sites/related` | 同类网站列表 | $0.0020/次 |

## Similarweb 的 3 个接口，各取什么

- [Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics.md)：用域名查一个网站的月访问量和近三个月走势、访客国家分布、全球排名、跳出率、停留时间，以及搜索、社交、AI 等渠道各占多少。
- [Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related.md)：用域名找和它同类的网站，一次最多 20 个，按相似度从高到低排：域名、相似度、分类、在主要国家的排名、访问量级和简介。
- [Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get.md)：用域名查一个网站的访客画像：男女占比、六个年龄段的分布，以及访客还常去哪些网站、关注什么话题和分类。先提交，再用返回的编号取结果，通常 40 到 60 秒，少数网站要一分半左右。

## 接口

### 网站 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get.md) | 网站的域名，如 example.com · `POST /v1/similarweb/sites/audience/get` | 网站访客画像 | $0.0020/次 |
| [Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics.md) | 网站的域名，如 example.com · `GET /v1/similarweb/sites/metrics` | 站点访问估算 | $0.0020/次 |
| [Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related.md) | 网站的域名，如 example.com · `GET /v1/similarweb/sites/related` | 同类网站列表 | $0.0020/次 |

## 用 DataXAPI 实查：python.org 的流量从哪来、谁在看

2026 年 11 月 `python.org` 约有 1,041 万次访问，一半来自自然搜索，33% 是直接打开。访客里男性占 66%，25 到 34 岁最多，占 31%；他们还常去 GitHub、Stack Overflow 和 PyPI。最像它的网站是 w3schools.com，其次是 geeksforgeeks.org。三个接口各查一次，合计 $0.0060，就够判断一个网站值不值得投放或对标。

| 接口 | 每次 | python.org 返回 |
| --- | --- | --- |
| `similarweb.sites.metrics` | $0.0020 | 1,041 万次访问，全球第 5,762 名，每次看 2.8 页、停留 138 秒 |
| `similarweb.sites.audience.get` | $0.0020 | 男 66%、女 34%，18 到 34 岁合计 58% |
| `similarweb.sites.related` | $0.0020 | 20 个相似网站，按相似度排，带分类和访问量级 |

录于 2026-12-24。价格和结果随时在变，再调一次就是当天的。

## Similarweb 官方 API 给谁用

给和 Similarweb 签约的企业客户用。官方文档写明，API 是订阅之外的附加项，要找客户经理开通；只买 API 的套餐也要先联系销售，文档里没有写价格。一个网站有多大、流量从哪来、访客是谁、有哪些同类网站，在 DataXAPI 都能按次查，不用签约；它的外链明细、引用域名、排名的词和两站对比也能查。DataXAPI 是独立服务，不是 Similarweb 的官方接口。

| 你要什么 | 官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 怎么开通 | 联系客户经理或销售 | 自己注册，马上能调 |
| 查 100 个网站的流量 | 看合同 | $0.20 |
| 能看多久以前 | 最多 37 个月 | 近三个月，每次查询都带 |

读取于 2026-12-26，来自平台自己的文档：[Similarweb 开发者文档：网站流量 API](https://developers.similarweb.com/docs/similarweb-web-traffic-api) · [Similarweb 价格页](https://www.similarweb.com/packages/marketing/)

## 调用前要知道的

- **每页条数**：列表每页 20 条。每个列表只有一页，没有下一页可取。
- **给不了的字段**：3 个接口都能填满它返回的对象的每个字段。

## 常见问题

### 没有 Similarweb 账号能查吗？

能。注册 DataXAPI，用一把 Key 调接口，不用 Similarweb 账号。

### 这些数字准吗？

都是 Similarweb 对整个网站的估算，`snapshot` 写明是哪个月的。比较几个网站的大小、看走势很好用，别当成网站后台的真实访问数。

### 小网站查得到吗？

访问量太小的网站可能没有数据，会返回查无结果；有的只有访问量，没有性别和年龄，那几项是 `null`。

### 网站流量和 Ahrefs、Semrush 的流量有什么不同？

Similarweb 算的是所有渠道的总访问，包括直接打开、社交和引荐；Ahrefs 和 Semrush 这边给的是搜索带来的流量。看一个网站有多大用前者，看它的 SEO 做得怎样用后两者。

### 通过 API 能拿到 Similarweb 的哪些数据？

3 个接口：sites。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Similarweb API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/similarweb/sites/metrics`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Similarweb API 怎么收费？

按次收费，没有订阅。3 个接口都是一次 $0.0020。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [SEO 工具月费太贵：外链、排名、流量能不能按次查](https://dataxapi.com/zh/answers/seo-data-api-pay-per-call.md)
- [查网站流量用什么 API？总访问量和自然搜索流量的区别](https://dataxapi.com/zh/answers/website-traffic-api.md)

## 开源工具（GitHub）

- [拆解竞争对手、批量查网站流量](https://github.com/data-x-api/seo-research-skills)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 06:19 UTC。目录修订号 1c94505808e40aac。 [网页版](https://dataxapi.com/zh/apis/similarweb/)
