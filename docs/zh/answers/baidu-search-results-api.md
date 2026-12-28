# 百度搜索结果有没有 API？官方接口和取排名的区别

有两种。要看百度搜索页上哪些网页排在第几，用 DataXAPI 的 baidu.results.search，每次 $0.005，每条带名次、标题、链接和摘要。只是让 AI 查资料，百度千帆有官方搜索接口，返回网页摘要和网址，每月送 1,500 次（按天发放，约每天 50 次），要实名认证。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取百度网页搜索第一页的结果：名次、标题、链接和摘要，一般 4 到 8 秒返回 | [`baidu.results.search`](../apis/baidu/results/search.md) | $0.005 / 次 |
| 把问题交给百度 AI 搜索，取回回答全文和引用的网页，看百度用户搜这个问题时先读到什么 | [`baidu.answers.get`](../apis/baidu/answers/get.md) | $0.0075 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两种接口差在哪？

官方信息读自百度智能云文档，2026 年 12 月 22 日核对。

|  | 百度千帆搜索接口 | DataXAPI 百度搜索结果 |
| --- | --- | --- |
| 适合做什么 | 让 AI 查实时信息、补充回答 | 看排名、查品牌词、盯对手 |
| 返回什么 | 网页标题、来源、链接、摘要、日期 | 名次、标题、链接、摘要 |
| 开始之前 | 百度智能云账号，实名认证，开通千帆 | 注册后拿 Key 就能调 |
| 费用 | 每月 1,500 次免费，按天发放；开通付费后，超出当天额度的按量计费 | 每次 $0.005，没有月费 |

## 怎么用它盯自己的百度排名？

列出你关心的词，每天查一次，在结果里找自己的域名，记下名次和排在它前面的是谁。50 个词每天一次，一个月 $7.5。名次按整页算，百度自己的板块也占位置：我们查“装修公司”，排第 1 的就是百度的“精选商户”。所以把整页名次和前面几条的域名都记下来；点击掉了，就看看前面多出来的是谁。

## 百度的 AI 回答也能一起看吗？

能。`baidu.answers.get` 取百度 AI 搜索对同一个问题的回答和来源，每次 $0.0075。同一个词，网页排名和 AI 回答里有没有你，要分开看。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 百度搜索结果，$0.005 / 次
npx dataxapi call baidu.results.search 'query=ceramic pour over'

# 百度 AI 搜索回答，$0.0075 / 次
npx dataxapi call baidu.answers.get 'prompt=适合小户型的扫地机器人推荐哪款？'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/baidu/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`baidu.results.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "fe18cb33-9372-49c2-8b60-899c62dfe271",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1819531838984850",
        "title": "ceramic pour over入门指南：一篇讲清楚",
        "position": 1,
        "snippet": "把ceramic pour over从头到尾讲清楚，看完少走弯路"
      },
      // … 另有 7 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "baidu.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-26T08:57:14.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [百度智能云千帆：百度搜索接口](https://cloud.baidu.com/doc/qianfan-api/s/Wmbq4z7e5)
- [百度智能云千帆：百度搜索接入指南](https://cloud.baidu.com/doc/qianfan/s/nmweljpt3)

## 接着看

- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/baidu-search-results-api/
