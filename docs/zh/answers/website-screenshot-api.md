# 网页整页截图用什么 API？给一个网址就出图

把网址传给 DataXAPI 的 web.screenshots.get，返回从顶到底的整页 PNG 和它的宽高，每张 $0.00234，1,000 张 $2.34。不用自己装浏览器、排队和清内存。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 给一个网址，返回从顶到底的整页 PNG 截图和图片尺寸 | [`web.screenshots.get`](../apis/web/screenshots/get.md) | $0.00234 / 次 |
| 给一个网址，返回网页的标题、描述和 Markdown 正文，可以直接交给 AI 读 | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 自己跑浏览器，还是用 DataXAPI？

一天几十张、只截自己的网站，自己跑就行。量一上来，花时间的是浏览器本身。

|  | 自己跑无头浏览器 | DataXAPI |
| --- | --- | --- |
| 开始 | 装浏览器和字体，中文页还要装中文字体 | 一次 POST |
| 并发 | 自己管进程、内存和超时 | 一批提交，做好再取 |
| 拿到 | 自己存成文件 | PNG 图片、宽高、跳转后的网址 |
| 费用 | 服务器和你的时间 | 每张 $0.00234 |

## 截图和网页正文，要哪个？

给人看、留证据、比版面，用截图。给 AI 读内容，用 `web.pages.get` 转成 Markdown，每页 $0.001，便宜，也不用再认图里的字。两样都要的，比如盯竞品价格页：正文用来比数字，截图用来存档。

## 每天给 50 个竞品页面留档，一个月多少钱？

截图 1,500 张，$3.51；同时存正文，再加 $1.5。文件名用“网址 + 日期”，图片的 `width` 和 `height` 一起存：高度突然变了，往往是页面改版，先看这几张。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 网页整页长截图，$0.00234 / 次
npx dataxapi call web.screenshots.get 'url=https://example.org/'

# 网页转 Markdown，$0.001 / 次
npx dataxapi call web.pages.get 'url=https://example.org/'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/web/screenshots/get" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`web.screenshots.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "121684c0-e175-47bf-b523-473f385f0d0a",
  "data": {
    "item": {
      "url": "https://example.org/",
      "final_url": "https://example.org/",
      "image_base64": "iVBORw0KGgoAAAANSUhEUgAABQAAAAQ4AQAAAAB+wUwuAAAC70lEQVR42u3asRHAMBDDsN9/6WSFNOY5NjQBKlaaZ/MNICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAg4B3A+TxAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQMCzgBsMEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ8BLgLB8g4M+BMgMICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICLgA6NgDCCgzgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAPdCxBxBQZgABAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAXugYw8goMwAAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL2QMceQECZAQQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQE7IGOPYCAMgMICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICNgDHXsAAWUGEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBCwBzr2AALKDCAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgYA907AEElBlAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQMAe6NgDCCgzgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAPdCxBxBQZgABAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAXugYw8goMwAAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL2QMceQECZAQQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBDwD+AKL0jACri5FSAAAAABJRU5ErkJggg==",
      "width": 1280,
      "height": 1080
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.screenshots.get",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:09:38.638Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.00234",
      "currency": "USD",
      "balance_after": "9.99766"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [网页转 Markdown 用什么 API？给 AI 读网页](url-to-markdown-api.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/website-screenshot-api/
