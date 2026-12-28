# 公司信息 API：用官网域名查行业、规模和成立年份

用 DataXAPI 传公司官网域名，返回名称、简介、行业、人数规模、成立年份和领英主页，每家 $0.025。还不知道有哪些公司，就用一句话描述业务去找，一次 10 家，$0.0065。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用公司官网域名查名称、简介、行业、规模、成立年份和领英主页 | [`company.profiles.get`](../apis/company/profiles/get.md) | $0.025 / 次 |
| 用一句话描述业务，找出符合的公司：名称、官网域名、简介、所在城市、人数和成立年份，可限定国家 | [`company.profiles.search`](../apis/company/profiles/search.md) | $0.0065 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 用 DataXAPI 实查 5 个域名，返回什么？

2026 年 12 月 17 日和 22 日查的，五项都有值：

| 域名 | 公司 | 行业 | 人数 | 成立 |
| --- | --- | --- | --- | --- |
| stripe.com | Stripe | Finance | 5,001–10,000 | 2010 |
| linear.app | Linear | Software | 51–200 | 2019 |
| shein.com | SHEIN | Retail | 10,001+ | 2008 |
| patagonia.com | Patagonia | Retail | 1,001–5,000 | 1973 |
| canva.com | Canva | Software | 1,001–5,000 | 2012 |

## 不知道有哪些公司，怎么找？

用一句话描述，不用猜行业代码。搜“payment infrastructure companies in Ireland”，返回 10 家，全部在爱尔兰，6 家在都柏林；规模从 2 人到 427 人都有，其中 7 家不到 50 人。小公司多，适合找早期客户；要大公司，把规模写进描述，再按人数筛。

## 给一份线索名单补资料，怎么省？

从邮箱里取域名，先去掉 gmail.com 这类公共邮箱和重复的域名，再查。1,000 个注册用户往往只有几百家公司，查 300 家是 $7.5。查到的存下来，半年内不用重查：行业和成立年份不会变，人数变得也慢。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 企业信息查询，$0.025 / 次
npx dataxapi call company.profiles.get 'domain=example.org'

# 企业搜索，$0.0065 / 次
npx dataxapi call company.profiles.search 'query=cloud software'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/company/profiles/get" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`company.profiles.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "0a5a8a93-ce2e-4027-b39d-c6b26a93b6ac",
  "data": {
    "item": {
      "domain": "example.org",
      "name": "Hollowpine Cloud",
      "description": "Cloud backup software for small teams.",
      "industry": "Software Development",
      "size": "2-10 employees",
      "founded": 2010,
      "linkedin_url": "https://profiles.example.org/hollowpine"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "company.profiles.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:40:06.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "country": "capability",
      "city": "capability",
      "employees": "capability"
    },
    "billing": {
      "amount": "0.025",
      "currency": "USD",
      "balance_after": "9.975"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/company-data-api-by-domain/
