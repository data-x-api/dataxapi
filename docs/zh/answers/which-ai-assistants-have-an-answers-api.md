# 哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全

国内外常用的都能。DataXAPI 用一把 Key 接了 40 多个 AI 入口：豆包、元宝、DeepSeek、千问、文心的手机 App 和网页版，Kimi App，ChatGPT、Gemini、Perplexity、Grok、Copilot、Google AI 概览等。返回用户看到的回答全文和引用网址，可选 31 个省级地区或 200 多个国家和地区，可要整屏截图。ChatGPT 每条 $0.00216，豆包 App 每条 $0.02292。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给千问的手机 App 端，取回用户看到的回答全文和引用的网页 | [`qwen.app.answers.get`](../apis/qwen/app/answers/get.md) | $0.02292 / 次，带截图加 $0.02292 |
| 把问题发给网页版 Gemini，取回回答全文和它引用的网页 | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址 | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 / 次，带截图加 $0.0006 |
| 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页 | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 / 次 |
| 把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词 | [`doubao.web.answers.get`](../apis/doubao/web/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 取没登录时网页版豆包给出的回答和引用网页，价格是登录版的三分之一左右，适合大批量看趋势 | [`doubao.answers.get`](../apis/doubao/answers/get.md) | $0.0075 / 次 |
| 把问题发给网页版千问，取回回答全文、引用网页和搜索词 | [`qwen.answers.get`](../apis/qwen/answers/get.md) | $0.0075 / 次 |
| 让 DeepSeek 联网回答一个问题，走官方接口，通常十秒内返回正文和来源，可按广州、成都检索 | [`deepseek.answers.get`](../apis/deepseek/answers/get.md) | $0.00768 / 次 |

出错、超时不收费。这里列了 12 个，参数和返回字段点接口编号看。

## 国内 AI 的手机 App

在手机 App 里提问，可以附整屏截图，和你的客户拿着手机问是同一个地方。App 和网页版的来源往往不同：我们实测豆包的 App 和网页版，引用的网站只有 23% 相同。

| App | 深度思考 | 除正文和引用，还有 | 每条 | 整屏截图另加 |
| --- | --- | --- | --- | --- |
| 豆包 App | 可选 | 搜索词、商品、视频、直播间 | $0.02292 | $0.02292 |
| 元宝 App | 可选 | 推荐追问、商品、视频 | $0.02292 | $0.02292 |
| DeepSeek App | 可选 | 搜索词 | $0.02652 | $0.02292 |
| Kimi App | 可选 | 搜索词 | $0.02292 | $0.02292 |
| 千问 App | — | 商品 | $0.02292 | $0.02292 |
| 文心 App | — | 推荐追问、商品、视频、图片 | $0.02652 | $0.02292 |
| 小红书点点 App | — | 引用的笔记 | $0.25356 | $0.02292 |

## 国内 AI 的网页版，可以选省份

加一个参数 `region`，写省级简称，比如 `广东`，回答就从那里问。31 个省、自治区和直辖市都能选。问医院、驾校这类本地服务，[广东和四川的推荐没有一家相同](does-doubao-answer-differ-by-province.md)；全国都卖的产品，换省份差别不大。

| AI | 深度思考 | 每条 | 整屏截图另加 |
| --- | --- | --- | --- |
| 豆包 | 可选 | $0.02292 | $0.02292 |
| 元宝 | 可选 | $0.02292 | $0.02292 |
| DeepSeek | 可选 | $0.02292 | $0.02292 |
| 千问 | 可选 | $0.02292 | $0.02292 |
| 文心一言 | — | $0.02292 | $0.02292 |
| 抖音 AI 搜索 | 可选 | $0.03036 | $0.02292 |
| 夸克 AI 搜索 | — | $0.02292 | $0.02292 |
| 必应国内版 AI 搜索 | — | $0.02292 | $0.02292 |
| 蚂蚁阿福 | 可选 | $0.02652 | $0.02292 |

## 海外 AI，可以选国家

参数是 `country`，写两位国家码，比如 `DE`；能到美国各州的，再加 `region`，比如 `TX`。国家影响很大：[24 道题的四国实测](does-chatgpt-recommend-different-brands-by-country.md)里，外卖、车险这类题换到英国或德国，ChatGPT 的首推品牌全变了。

| AI | 可选的国家和地区 | 美国各州 | 每条 | 整屏截图另加 |
| --- | --- | --- | --- | --- |
| ChatGPT 手机网页版 | 208 | 可选 | $0.0027 | $0.0006 |
| ChatGPT | 151 | — | $0.00216 | — |
| Gemini | 208 | 可选 | $0.0027 | $0.0006 |
| Perplexity | 242 | — | $0.00384 | $0.0006 |
| Google AI 概览 | 49 | 可选 | $0.00192 | — |
| Google AI 模式 | 207 | 可选 | $0.00372 | $0.0006 |
| 微软 Copilot | 242 | — | $0.00498 | — |
| Grok | 242 | — | $0.00522 | $0.0006 |
| Claude | 49 | — | $0.00936 | — |
| Meta AI 完整版 | 231 | 可选 | $0.0045 | $0.0006 |
| 必应 Copilot 搜索 | 242 | 可选 | $0.00564 | $0.0006 |
| 亚马逊购物助手 | 11 | — | $0.01356 | — |

## 这么多入口，该选哪个？

先看你要回答什么问题，再选入口：

| 你想知道 | 用哪个 | 费用 |
| --- | --- | --- |
| 客户用手机问，看到的是什么 | 各家的 App 接口，固定问同一个 | 豆包 App 100 道题 $2.292 |
| 外地客户问，会推荐谁 | 网页版接口加 `region` | 30 道题问 5 个省，豆包合计 $3.438 |
| 海外客户问，会推荐谁 | ChatGPT、Gemini、AI 模式加 `country` | 30 道题问 4 个国家，ChatGPT 合计 $0.2592 |
| 几千道题的大趋势 | 未登录的网页版：`doubao.answers.get`、`qwen.answers.get` | 豆包 1,000 条 $7.5 |
| 模型自己怎么答，不经过 App | 官方接口：`deepseek.answers.get`、`perplexity.api.answers.get` | DeepSeek 每条 $0.00768 |

## 一次能问多少道题？要等多久？

一个任务最多放 300 道题（免费试用时 60 道），可以混着问不同的 AI。先报价，再提交，价格确认了才开始。官方接口几秒就回；ChatGPT 多数在一分钟内；App 和带深度思考的，一般一到几分钟。提交后可以关掉程序，过后按任务号来取。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# 豆包 App 回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call doubao.app.answers.get 'prompt=扁平足适合穿什么跑步鞋？'

# DeepSeek App 回答与引用，$0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call deepseek.app.answers.get 'prompt=敏感肌用什么防晒霜比较好？'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`doubao.app.answers.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | 扁平足跑步，首选稳定支撑型跑鞋，内侧带硬质支撑、后跟包裹牢固，能防止足弓塌陷、纠正足外翻，避免膝盖和足底受伤。 一、选购要点 1. 中底内侧有凸起支撑，顶住足弓不塌陷… |
| 引用来源 | — |
| 返回的其他来源 | iesdouyin.com · modpodpodiatry.com.au · nike.com |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](how-much-ai-answers-change.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](which-websites-ai-assistants-cite.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](ai-answer-screenshot-api.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api/
