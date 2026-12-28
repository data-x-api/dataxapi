# 怎么用程序检查我的产品有没有被 AI 推荐？

用 DataXAPI 的接口，把 30 到 100 道客户会问、但不带你名字的问题发给 ChatGPT、豆包、DeepSeek、元宝或 Gemini，每次用同一套，分开记三件事：正文有没有提到你、是不是正面推荐、来源里有没有你的网站。每条都返回回答全文和引用网址，ChatGPT 30 道题合计 $0.0648，100 道题 $0.216。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题发给网页版 Gemini，取回回答全文和它引用的网页 | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址 | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 / 次，带截图加 $0.0006 |
| 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页 | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 / 次 |
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 给一个网址，返回网页的标题、描述和 Markdown 正文，可以直接交给 AI 读 | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 第一步：题目怎么出？

不要问“XX 品牌怎么样”，那等于替 AI 说出答案。问客户还不知道你时会说的话：品类（“小团队用什么项目管理工具”）、任务（“怎么把 PDF 批量转成表格”）、替代（“某某产品太贵，有没有便宜的”）。三类各出 10 道，从客服记录和销售聊天里抄原话最准。

先免费查一道：[AI 回答引用查询](https://dataxapi.com/zh/tools/ai-citation-checker/?ref=gh-answers)里填上问题和你的域名，马上看到 ChatGPT 和 Google AI 概览有没有列你。

## 第二步：记哪五样？

提到、推荐、引用是三回事，不要合成一个数。每条回答记五样：

| 记什么 | 从哪里取 | 告诉你什么 |
| --- | --- | --- |
| 正文提到你没有 | 在 `text` 里找品牌名和别名 | 客户会不会听说你 |
| 是推荐还是只提到 | 读提到你的那一句：列为首选、列在名单里，还是说缺点 | 提到了也未必是好事 |
| 用了你的网站没有 | `sources` 里你的域名，`usage` 是 `cited` 的才算用进回答 | AI 用不用你的内容 |
| 推荐了哪些对手 | 在 `text` 里找对手名单 | 你被谁挤掉 |
| 引用了哪些别人的页面 | `sources` 里剩下的网址 | 该去哪里露面 |

## 第三步：提到了却没引用，说明什么？

引用了却没点名：AI 用了你的内容，但没说出你的名字，先检查那一页的第一段有没有写清“这是谁家的什么产品”。点名但没引用：去看它引用的那几页是怎么写你的。两样都没有：看对手被引用的是哪些页，对照自己缺哪一类。

拿到引用网址后，用 `web.pages.get` 把那些页读成 Markdown（每页 $0.001），让 AI 帮你归纳它们的共同写法。

## 第四步：问几遍、多久问一次？

看整体占比，先加题、再加遍数。每周固定一天，用同一套 30 道题各问一遍 ChatGPT、Perplexity、豆包 App，一周合计 $0.8676。只盯某一道题时才靠重问：ChatGPT 4 遍，Perplexity 3 遍，Gemini 8 遍。

依据是[同一套题问两遍的实测](how-much-ai-answers-change.md)：在 ChatGPT 上，30 道题各问 1 遍，误差约 ±14 个百分点；10 道题各问 3 遍是 ±23，花费一样；加到 100 道题降到 ±8。

## ChatGPT、Gemini、Perplexity 一起测，一周多少钱？

30 道题、三家各问一遍，一共 90 条，合计 $0.261。三家要分开算，不要合成一个分数：它们看的网站不一样，稳定程度也不一样。后两列是我们 12 月 22 日用 57 道题测的。

| AI | 30 条 | 每条列几个网站（英文题中位） | 问两遍，网站重合 |
| --- | --- | --- | --- |
| ChatGPT | $0.0648 | 4 | 47% |
| Gemini | $0.081 | 3.5 | 23% |
| Perplexity | $0.1152 | 7 | 56% |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Gemini 网页版回答与引用，$0.0027 / 次，带截图加 $0.0006
npx dataxapi call gemini.answers.get 'prompt=What are the best noise cancelling headphones under $200?'

# Perplexity 网页版回答与引用，$0.00384 / 次，带截图加 $0.0006
npx dataxapi call perplexity.answers.get 'prompt=What is the best CRM software for small businesses?'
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

## 接着看

- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](how-much-ai-answers-change.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](ai-answer-screenshot-api.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/check-if-ai-recommends-your-brand/
