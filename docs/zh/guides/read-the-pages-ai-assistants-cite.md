# 怎么找出 AI 引用了哪些网页，再把原文读下来分析

用 DataXAPI 问一次 ChatGPT，就能拿到它真正引用的网址，再把每个网页读成 Markdown 来拆。用 3 个接口：ChatGPT 网页版回答与引用 → 网页转 Markdown → 微信公众号文章详情。下面的示例一共 55 次调用，合计 $0.1616；失败的调用不收费。

最后得到一份清单：AI 回答某个问题时用了哪几个网页，每个网页的正文是什么，它们有什么共同写法，你缺哪一类。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 给一个网址，返回网页的标题、描述和 Markdown 正文，可以直接交给 AI 读 | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：ChatGPT 网页版回答与引用

问一个客户会问的问题。`text` 是回答，`sources` 是来源，只留 `usage` 为 `cited` 的，那些才真正用进了回答。（[ChatGPT 网页版回答与引用](../apis/chatgpt/answers/get.md)，$0.00216 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "chatgpt.answers.get", "params": {"prompt": "Which running shoes are best for flat feet?"}}],
                  options={"max_price": "0.00216"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### 第 2 步：网页转 Markdown

把每个来源网址读成 Markdown。看第一段：它是不是直接给了答案、价格和数字？（[网页转 Markdown](../apis/web/pages/get.md)，$0.001 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.get(url="https://example.org/")
print(result["data"]["item"])
```

### 第 3 步：微信公众号文章详情

来源是公众号文章的，用这个接口读全文和作者。问元宝时经常会遇到。（[微信公众号文章详情](../apis/wechat_mp/articles/get.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.articles.get(url="https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc")
print(result["data"]["item"])
```

## 示例花多少钱

问 10 个问题，每个约 4 个被引用的网页，再读 5 篇公众号文章

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [ChatGPT 网页版回答与引用](../apis/chatgpt/answers/get.md) | 10 | $0.00216 | $0.0216 |
| [网页转 Markdown](../apis/web/pages/get.md) | 40 | $0.001 | $0.04 |
| [微信公众号文章详情](../apis/wechat_mp/articles/get.md) | 5 | $0.02 | $0.1 |
| 合计 | 55 |  | $0.1616 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 我们 12 月 22 日拆过 28 个网页的源码，都是 AI 回答数据接口问题时列出过的：24 个带日期，17 个有表格，17 个有常见问题标记，标题或简介里写出价格的只有 8 个。这是它们长什么样，不等于这些特征带来了引用。
- 同一个问题每次引用的网页会变。最重要的一两个问题，在 ChatGPT 上问 4 遍，把来源合起来看。
- 读来的正文只用来分析写法，不要照搬。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# 网页转 Markdown，$0.001 / 次
npx dataxapi call web.pages.get 'url=https://example.org/'

# 微信公众号文章详情，$0.02 / 次
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`chatgpt.answers.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | The best running shoes for flat feet are generally stability running shoes with a wide, supportive base, comfortable cushioning, and enough room… |
| 引用来源 | runnersworld.com · runrepeat.com · fleetfeet.com |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 问 ChatGPT 网页版：“小团队用什么项目管理工具好？”，把它真正引用的网页逐个读下来，总结它们第一段的共同写法，再对照我的页面 example.com/product，告诉我缺什么。总花费不超过 $0.05。

## 接着看

- [网页转 Markdown 用什么 API？给 AI 读网页](../answers/url-to-markdown-api.md)
- [怎么用 Skill 和飞书 CLI 让 AI 把公众号文章写进多维表格](../answers/skill-feishu-cli-write-base.md)
- [网页整页截图用什么 API？给一个网址就出图](../answers/website-screenshot-api.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](../answers/check-if-ai-recommends-your-brand.md)
- [监控几十个公众号，有更新推到飞书，怎么做](../answers/monitor-wechat-accounts-feishu.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/read-the-pages-ai-assistants-cite/
