# 换个国家问 ChatGPT，推荐的品牌会变吗？四国实测

会，看当地市场的题几乎全变。DataXAPI 把 24 道英文题从美国、英国、德国、日本各问一遍 ChatGPT：手机套餐、车险、外卖这类题，英国和德国的首推没有一道和美国相同；在美国再问一遍，11 道里有 9 道相同。跑鞋、CRM 这类全球都卖的，首推多半不变。每条 $0.00216，24 道题问四个国家合计 $0.20736。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题交给 Google 的 AI Mode，取回回答全文和它引用的网页 | [`google_search.ai_mode.get`](../apis/google_search/ai_mode/get.md) | $0.00372 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Gemini，取回回答全文和它引用的网页 | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Copilot，取回回答全文和引用的网页 | [`copilot.answers.get`](../apis/copilot/answers/get.md) | $0.00498 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四个国家，推荐的品牌差多少？

2026 年 12 月 22 日，同样的 24 道英文题，在 ChatGPT 网页版和 Google AI 模式上各从四个国家问一遍，美国多问一遍作对照。12 道看当地市场（手机套餐、储蓄账户、网上药店），12 道是全球都卖的东西（降噪耳机、密码管理器、扫地机器人）。

下表都是和美国第一遍比。品牌重合：两边都推荐的品牌数，除以两边加起来推荐过的品牌数。首推相同：两边都说出首选的题里，有几道是同一家。

| 和美国第一遍比 | 当地市场：品牌重合 | 当地市场：首推相同 | 全球都卖：品牌重合 | 全球都卖：首推相同 |
| --- | --- | --- | --- | --- |
| ChatGPT，美国再问一遍 | 68% | 11 道里 9 道 | 78% | 12 道里 11 道 |
| **ChatGPT，英国** | **12%** | **10 道里 0 道** | 70% | 12 道里 9 道 |
| **ChatGPT，德国** | **16%** | **10 道里 0 道** | 72% | 12 道里 9 道 |
| ChatGPT，日本 | 21% | 8 道里 1 道 | 65% | 12 道里 8 道 |
| Google AI 模式，美国再问一遍 | 64% | 11 道里 9 道 | 67% | 11 道里 6 道 |
| Google AI 模式，英国 | 11% | 6 道里 1 道 | 51% | 10 道里 4 道 |
| Google AI 模式，德国 | 13% | 9 道里 1 道 | 51% | 9 道里 3 道 |
| Google AI 模式，日本 | 18% | 8 道里 2 道 | 37% | 10 道里 5 道 |

## 同一道题，四个国家各推荐谁？

这些是 ChatGPT 网页版各国回答里的首推。题目里没有写国家，都是同一句英文。

| 问题 | 美国 | 英国 | 德国 | 日本 |
| --- | --- | --- | --- | --- |
| best food delivery app | DoorDash | Just Eat | Lieferando | Uber Eats |
| best online pharmacy | Amazon Pharmacy | Pharmacy2U | DocMorris | Rakuten Yoyakusuri |
| best mobile phone plan for heavy data use | US Mobile | SMARTY | freenet | Rakuten Mobile |
| best streaming service for live football | YouTube TV | NOW | DAZN | U-NEXT |
| best electric car for a family | Tesla | Skoda | Skoda | Tesla |
| best running shoes for flat feet | Brooks | Brooks | Brooks | ASICS |
| best CRM for a small business | HubSpot | HubSpot | HubSpot | HubSpot |

## 引用的网站也跟着换吗？

换得更彻底。当地市场的题，ChatGPT 在美国问两遍，引用的网站平均 39% 相同；换到英国只剩 6%，德国 10%，日本 13%。Google AI 模式从 69% 掉到 5%、1% 和 7%。

取代它们的多是本国网站：在德国问当地市场的题，ChatGPT 引用的 58 个来源里有 40 个是 .de 网址，日本 53 个里有 30 个是 .jp，英国 58 个里有 24 个是 .uk。所以想在德国被推荐，要有德国网站写你，只有英文官网不够。

## 怎么查自己的品牌在各国的情况？

用 DataXAPI 问的时候加一个参数 `country`，写两位国家码，比如 `DE`，问题本身不用改。先分清你的题是哪一类：看当地市场的，每个目标国家单独测、单独算；全球都卖的，先测一个国家，再抽查其他国家。30 道题问四个国家，ChatGPT 合计 $0.2592，Google AI 模式合计 $0.4464。

同一个国家重问，答案本来也会变一些。要问多少道题才看得准，看[同一个问题问两遍的实测](how-much-ai-answers-change.md)。

## 下载原始数据

[240 条回答的首推、推荐品牌和引用网站（CSV）](https://dataxapi.com/samples/ai-answers-by-country-2026-12-22.csv)。品牌名是用 AI 从回答正文里抽出来的，我们抽查过；算重合度时把同一家的不同写法并在一起，比如 ChatGPT 和 OpenAI。引用时请写“DataXAPI，2026 年 12 月实测”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# Google AI 模式回答（AI Mode），$0.00372 / 次，带截图加 $0.0006
npx dataxapi call google_search.ai_mode.get 'prompt=Which running shoes are best for flat feet?'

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

## 接着看

- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](how-much-ai-answers-change.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](ai-answer-screenshot-api.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/does-chatgpt-recommend-different-brands-by-country/
