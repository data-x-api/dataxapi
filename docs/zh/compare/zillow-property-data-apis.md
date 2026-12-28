# Zillow 房产数据怎么用接口拿：4 种办法和价格

Zillow 自己的 Zestimate 接口要企业申请。不想等审批，可以直接读 Zillow 页面上的房源、售价、Zestimate 和租金估价：DataXAPI 查 1,000 套 $2.00，按城市搜一页 20 套 $0.003，注册就能用。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-12-22，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用房源链接查 Zillow 上的地址、户型、面积、售价、状态，以及 Zestimate 估价和租金估价 | [`zillow.listings.get`](../apis/zillow/listings/get.md) | $0.002 / 次 |
| 按城市和州搜 Zillow 房源：地址、卧室数、卫生间数、面积和房源链接，一页 20 套，可翻页 | [`zillow.listings.search`](../apis/zillow/listings/search.md) | $0.003 / 次 |
| 按目的地搜 Airbnb 房源：标题、页面价格、入住和退房日期、评分、评价数和图片，可翻页 | [`airbnb.listings.search`](../apis/airbnb/listings/search.md) | $0.003 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四种办法差在哪？

2026 年 12 月 22 日读自各家网站。先看你要的是 Zillow 上的数，还是房子本身的档案。

| 办法 | 能拿到什么 | 查 1,000 套详情 | 怎么开始 |
| --- | --- | --- | --- |
| Zillow 官方 Zestimate API | 约 1 亿套房的估价 | 不公开 | 企业用途，提交申请，走 Bridge 平台 |
| **DataXAPI** | Zillow 上的在挂房源、售价、Zestimate、租金估价 | $2.00；先搜出这 1,000 套另需 $0.15（50 页，每页 20 套） | 注册就能用，没有月费 |
| ZillAPI | Zillow 房源、搜索 | $5（1,000 积分，查一套 1 积分；搜索按返回的每套计 1 积分） | $5/月 |
| RentCast | 1.5 亿条产权记录、成交和租金对比，自己的数据库 | $74 | 每月 50 次免费，之后 $74/月起 |

## 你要的那个数，从哪个接口来？

搜索给清单，不带价格；价格和估价在单套详情里。

| 要什么 | 接口 | 传什么 | 每次 |
| --- | --- | --- | --- |
| 一个城市的在挂房源：地址、户型、面积、链接 | `zillow.listings.search` | 城市和州，如 Austin, TX | $0.003（20 套） |
| 一套房的价格、Zestimate、租金估价、状态 | `zillow.listings.get` | Zillow 房源链接 | $0.002 |
| 同一城市的短租：整段总价、评分、评价数 | `airbnb.listings.search` | 目的地，可加入住和退房日期 | $0.003（一页） |

## 买来长租还是短租：Zillow 和 Airbnb 怎么一起查？

分两条线查同一座城市。12 月 22 日查奥斯汀：Zillow 搜一页 20 套，再逐套查价格和租金估价；Airbnb 搜一页 20 套，2027 年 1 月 3 日到 8 日住 5 晚，折成每晚 $98.8 到 $601，中位 $172.5。两边不是同一套房，只能看出这座城市的价位，不能直接当成某套房的短租收入。

Airbnb 返回的是整段入住的总价文字，例如 $932 USD for 5 nights，折成每晚要自己除，日期也要一起存。

## 筛一个城市的出租房，要调几次？

搜 50 页拿到 1,000 套，再逐套查估价和租金：$2.15。每套用“月租金估价 × 12 ÷ 价格”粗排，再逐套细看。例如奥斯汀的一套：$1,494 × 12 ÷ $198,900，约 9%，两个数都是估价，没有扣税费、保险和维护。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Zillow 房源详情与估价，$0.002 / 次
npx dataxapi call zillow.listings.get 'url=https://www.zillow.com/homedetails/Example/12345678_zpid/'

# Zillow 房源搜索，$0.003 / 次
npx dataxapi call zillow.listings.search 'query=Boston, MA'

# Airbnb 房源搜索，$0.003 / 次
npx dataxapi call airbnb.listings.search 'query=Rome'

# Zillow 房源搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call zillow.listings.search 'query=Boston, MA' --pages 5 --max-spend 0.015 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/zillow/listings/get" \
  --data-urlencode "url=https://www.zillow.com/homedetails/Example/12345678_zpid/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`zillow.listings.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "ef55564d-ebda-4020-93ba-62d9d2e0a56c",
  "data": {
    "item": {
      "id": "1050193338645071",
      "url": "https://homes.example.org/boston/1050193338645071",
      "street": "18 Juniper Hollow Way",
      "city": "Boston",
      "state": "MA",
      "beds": 3,
      "baths": 2,
      "area_sqft": 1104,
      "price": "198900",
      "currency": "USD",
      "zestimate": "198900",
      "rent_zestimate": "1494",
      "status": "For sale"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "zillow.listings.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- Zillow Group：Zestimate API
- ZillAPI 价格页
- RentCast API

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/zillow-property-data-apis/
