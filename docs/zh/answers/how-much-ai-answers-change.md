# 同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍

不一样。DataXAPI 把 57 道题各问两遍，前后只隔几秒到 4 分钟，引用的网站平均重合：Perplexity 56%，ChatGPT 47%，Gemini 23%；点名的品牌稳一些，是 66%、60% 和 46%。做监测先加题、再加遍数：在 ChatGPT 上，30 道题各问 1 遍的误差比 10 道题各问 3 遍小三分之一，花费一样，都是 $0.0648。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址 | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Gemini，取回回答全文和它引用的网页 | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 让 DeepSeek 联网回答一个问题，走官方接口，通常十秒内返回正文和来源，可按广州、成都检索 | [`deepseek.answers.get`](../apis/deepseek/answers/get.md) | $0.00768 / 次 |
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词 | [`doubao.web.answers.get`](../apis/doubao/web/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给网页版腾讯元宝，取回回答全文、引用的公众号文章和网页 | [`yuanbao.answers.get`](../apis/yuanbao/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |

出错、超时不收费。参数和返回字段点接口编号看。

## 问两遍，差多少？

2026 年 12 月 22 日早上，我们把 57 道买家问题（中文 35、英文 22）各问了两遍，都用网页版。两遍之间，ChatGPT 多半只隔 5 秒，Perplexity 和 Gemini 约 1 分钟，最长 4 分钟。间隔这么短，差别主要来自 AI 自己：它每次搜到的、选用的不完全一样。

重合度的算法：两遍都出现的个数，除以两遍加起来出现过的个数。网站只比两遍都带来源的题；品牌数的是正文里点到的常见数据和工具品牌，只比至少点到一个的题（36 到 46 道）。

| AI | 题数 | 引用的网站重合 | 点名的品牌重合 | 引用的网站完全不同 |
| --- | --- | --- | --- | --- |
| Perplexity | 50 | 56% | 66% | 1 题 |
| ChatGPT | 57 | 47% | 60% | 2 题 |
| Gemini | 51 | 23% | 46% | 15 题 |

## 钱花在加题上，还是加遍数上？

想知道“有百分之几的回答引用了我”，先加题。假设真实比例是 20%，下表是在 ChatGPT 上每种问法离真实比例能差多少（95% 的把握，正负几个百分点），按上面两遍之间的差异算出来（只算出现过 4 次以上的网站）。

原因是差异主要在题目之间：ChatGPT 上约四分之三来自换了题，四分之一来自重问。点名品牌也是这样。Gemini 重问的变化大，值得多问：50 道题问 3 遍，误差从 ±11 降到 ±9。

| 问法 | 回答条数 | 误差 | ChatGPT 合计 |
| --- | --- | --- | --- |
| 10 道题，各 3 遍 | 30 | ±23 | $0.0648 |
| **30 道题，各 1 遍** | 30 | **±14** | $0.0648 |
| 50 道题，各 10 遍 | 500 | ±10 | $1.08 |
| **100 道题，各 1 遍** | 100 | **±8** | $0.216 |

## 只盯一道题，要问几遍？

**Perplexity 3 遍，ChatGPT 4 遍，Gemini 8 遍。** 这次被引用的网站，下一遍再被引用的机会平均是 66%、54% 和 32%；每遍都按这个机会算，问够这些遍数，有 95% 的把握至少看到它一次。很少被引用的网站，要问更多遍才碰得上。

瑞士圣加仑大学 2026 年的论文把同一题一天里最多问了 10 遍，结论相近：看品牌出现率每题至少 7 遍，看来源至少 8 遍。

## App、网页和接口，是同一个答案吗？

也不是。同样的题换一个入口问，来源会变很多。最容易踩的坑是用模型接口代替 App：DeepSeek 两边写得差不多长，可 App 引用的网站里，平均约四成没有出现在接口的回答里。

| 对比 | 题数 | 平均重合 | 回答字数中位 |
| --- | --- | --- | --- |
| DeepSeek：App 对官方接口 | 35 | 51% | 1,270 对 1,285 |
| 元宝：App 对网页 | 10 | 24% | 1,810 对 2,086 |
| 豆包：App 对网页 | 8 | 23% | 1,542 对 1,418 |

## 那监测该怎么设？

一，先凑题：30 道起步，有条件到 100 道，每次用同一套；ChatGPT 和 Perplexity 各问 1 遍，Gemini 问 2 到 3 遍。二，入口固定：客户用手机就问 App，一直问同一个。三，小涨跌别当真：用同一套题比前后两次，ChatGPT 上 30 道题至少差出约 10 个百分点、100 道题至少差出约 5 个，才值得当真。这是按几分钟内的波动算的最低线，隔一周波动只会更大。

100 道题各问 1 遍、每周一次，一个月 400 条：ChatGPT 合计 $0.864，豆包 App 合计 $9.168。

## 下载原始数据

[609 条回答各引用了哪些网站（CSV）](https://dataxapi.com/samples/ai-answer-sources-2026-12-22.csv)：每个来源一行，带题目、第几遍、回答时间和网站类型。公司自己的网站用代号代替，同一个代号就是同一个网站，所以上面的网站重合度都能自己重算。引用时请写“DataXAPI，2026 年 12 月实测”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Perplexity 网页版回答与引用，$0.00384 / 次，带截图加 $0.0006
npx dataxapi call perplexity.answers.get 'prompt=What is the best CRM software for small businesses?'

# Gemini 网页版回答与引用，$0.0027 / 次，带截图加 $0.0006
npx dataxapi call gemini.answers.get 'prompt=What are the best noise cancelling headphones under $200?'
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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [圣加仑大学：Don't Measure Once，AI 搜索可见度怎么测（2026）](https://arxiv.org/abs/2604.07585)

## 接着看

- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](which-websites-ai-assistants-cite.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](ai-answer-screenshot-api.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/how-much-ai-answers-change/
