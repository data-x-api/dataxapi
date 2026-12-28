# 网页转 Markdown 用什么 API？给 AI 读网页

把网址传给 DataXAPI 的 web.pages.get，返回标题和 Markdown 正文（网页写了描述的，也带描述），每页 $0.001，1,000 页 $1.00。还没有网址、只有问题的，用 google_search.sources.search，搜索和转 Markdown 一次做完，每次最多五页。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 给一个网址，返回网页的标题、描述和 Markdown 正文，可以直接交给 AI 读 | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 / 次 |
| 按关键词搜 Google，并把最多五个结果网页的正文转成 Markdown 一起返回，适合给 AI 找资料 | [`google_search.sources.search`](../apis/google_search/sources/search.md) | $0.0075 / 次 |
| 给一个网址，返回网页的 HTML、标题、描述和跳转后的最终地址 | [`web.html.get`](../apis/web/html/get.md) | $0.0015 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么要转成 Markdown？

网页源码里大半是样式、脚本和导航，直接喂给 AI 又贵又容易分心。Markdown 只留标题、段落、列表、表格和链接，AI 读得懂层次，你也能直接存进知识库。

## 同一页，HTML 和 Markdown 差多少？

2026 年 12 月 22 日，用我们自己的错误码文档页 `https://dataxapi.com/docs/errors/` 各取一次。你可以拿这个网址照做，看转换得好不好。

|  | HTML `web.html.get` | Markdown `web.pages.get` |
| --- | --- | --- |
| 总长度 | 45,063 个字符 | 20,779 个字符，少 54% |
| 标题 | 4 个 | 4 个，写成 `#`、`##` |
| 链接 | 183 个 | 141 个，保留网址 |
| 代码块 | 1 段 | 1 段，原样保留 |
| 开头 | 整页的 `<head>` | 页面标题和描述 |

## 四种需求，各用哪个？

先看你手里有什么：

| 你手里有 | 接口 | 返回 | 每次 |
| --- | --- | --- | --- |
| 一个网址 | [`web.pages.get`](../apis/web/pages/get.md) | 这一页的 Markdown | $0.001 |
| 一个问题 | [`google_search.sources.search`](../apis/google_search/sources/search.md) | 最多 5 个相关网页的 Markdown | $0.0075 |
| 需要保留标签结构 | [`web.html.get`](../apis/web/html/get.md) | 网页 HTML | $0.0015 |
| 公众号文章链接 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | 文章正文、作者、发布时间 | $0.02 |

## 怎么用在知识库里？

一页一条存：网址、标题、抓取时间、Markdown。切块时按 `##` 标题切，比按字数切更不容易把一句话拆开。隔一段时间重抓一次，只有正文变了才更新向量，能省下不少费用。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 网页转 Markdown，$0.001 / 次
npx dataxapi call web.pages.get 'url=https://example.org/'

# Google 搜索并读取网页正文，$0.0075 / 次
npx dataxapi call google_search.sources.search 'query=ceramic pour over'

# 网页 HTML 抓取，$0.0015 / 次
npx dataxapi call web.html.get 'url=https://example.org/'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/web/pages/get" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`web.pages.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "10a3e130-1fde-4cbb-9ab7-e02e578acbc8",
  "data": {
    "item": {
      "url": "https://www.dataxapi.com/examples/1869944981249810",
      "final_url": "https://www.dataxapi.com/examples/1566172220986998",
      "title": "I tried weekend hiking for 30 days. Here is what happened",
      "description": null,
      "markdown": "# I tried weekend hiking for 30 days. Here is what happened\n\nWeekend hiking from last night, no filter. Settings in the comments."
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:38:14.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "html": "capability" },
    "billing": {
      "amount": "0.001",
      "currency": "USD",
      "balance_after": "9.999"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](skill-feishu-cli-write-base.md)
- [网页整页截图用什么 API？给一个网址就出图](website-screenshot-api.md)
- [监控几十个公众号，有更新推到飞书，怎么做](monitor-wechat-accounts-feishu.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)
- [we-mp-rss 容器里发现挖矿程序，公众号 RSS 现在怎么办](we-mp-rss-mining-alternative.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/url-to-markdown-api/
