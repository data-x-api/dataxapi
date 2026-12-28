# 怎么查一个 TikTok、Instagram 账号是哪国的、哪年注册的

用 DataXAPI 传用户名就能查：TikTok 返回账号登记的地区代码，每次 $0.0025；Instagram 返回注册年月、所在国家和改过几次名，每次 $0.0015。适合合作前核对达人、筛掉买来的号。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 用账号名查 TikTok 上登记的账号地区代码 | [`tiktok.users.region.get`](../apis/tiktok/users/region/get.md) | $0.0025 / 次 |
| 用用户名查 Instagram 账号是哪年哪月注册的、所在国家，以及改过几次名 | [`instagram.users.history.get`](../apis/instagram/users/history/get.md) | $0.0015 / 次 |
| 用账号名查一个 TikTok 达人的受众分布在哪些国家、各占多少 | [`tiktok.users.audience.metrics`](../apis/tiktok/users/audience/metrics.md) | $0.035 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 用 DataXAPI 实查 5 个账号，能看出什么？

2026 年 12 月 17 日和 22 日查的 Instagram 账号：

| 账号 | 注册年月 | 国家 | 改名次数 |
| --- | --- | --- | --- |
| nike | 2011-11 | 美国 | 0 |
| duolingo | 2012-10 | 美国 | 0 |
| nasa | 2013-08 | 美国 | 0 |
| ryanair | 2015-02 | — | 0 |
| meta | 2020-01 | 美国 | 2 |

## 哪些组合要多留个心眼？

一，改过好几次名，粉丝却和现在的内容对不上：可能是买来的老号改了用途。二，自称本地达人，登记国家却是别处。三，注册才几个月就有很多粉丝，再看看评论是不是同一种语言。单看一项说明不了问题，品牌改名、搬家都很正常，几项放在一起看。

TikTok 给的是两位地区代码，例如 stoolpresidente 是 US。它是账号登记的地区，不是这个人此刻在哪里，也不等于粉丝在哪里；粉丝分布用 `tiktok.users.audience.metrics` 查，每次 $0.035。

## 一次核对 100 个达人，要多少钱？

TikTok 查地区加粉丝分布，$3.75；Instagram 查注册信息，$0.15。先用便宜的一步筛，剩下的再查粉丝分布，能省一大半。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 账号所属地区，$0.0025 / 次
npx dataxapi call tiktok.users.region.get 'username=stoolpresidente'

# Instagram 账号注册时间和改名次数，$0.0015 / 次
npx dataxapi call instagram.users.history.get 'username=nasa'

# TikTok 达人粉丝国家分布，$0.035 / 次
npx dataxapi call tiktok.users.audience.metrics 'username=shakira'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/instagram/users/history/get" \
  --data-urlencode "username=nasa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`instagram.users.history.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "82f84c82-4ec5-4db6-9cbb-0d1aadc36c7b",
  "data": {
    "item": {
      "username": "fieldnotes_studio",
      "id": "DQZW5vNunoD",
      "country": "United States",
      "joined_month": "2022-09",
      "former_usernames_count": 2
    }
  },
  "warnings": [],
  "meta": {
    "capability": "instagram.users.history.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:56:41.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0015",
      "currency": "USD",
      "balance_after": "9.9985"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/tiktok-instagram-account-country-and-age/
