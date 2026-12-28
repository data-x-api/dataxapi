# AI 回答能带截图吗？给客户看的证据怎么批量拿

能。用 DataXAPI 问豆包、元宝、DeepSeek、千问、Kimi、文心或 ChatGPT、Gemini、Perplexity 时，加一个参数 screenshot=true，除了回答全文和引用网址，还给一张整屏截图。国内 AI 每张另加 $0.02292，海外 AI 每张另加 $0.0006，拿到才收。也可以设成只在提到你的品牌时才截。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给千问的手机 App 端，取回用户看到的回答全文和引用的网页 | [`qwen.app.answers.get`](../apis/qwen/app/answers/get.md) | $0.02292 / 次，带截图加 $0.02292 |
| 取 Kimi 手机 App 的回答原文和引用来源，看它搜了哪些词 | [`kimi.app.answers.get`](../apis/kimi/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给文心的手机 App 端，取回用户看到的回答全文和引用的网页 | [`ernie.app.answers.get`](../apis/ernie/app/answers/get.md) | $0.02652 / 次，带截图加 $0.02292 |
| 把问题发给小红书点点的手机 App 端，取回回答全文和它引用的小红书笔记 | [`xiaohongshu.app.diandian.get`](../apis/xiaohongshu/app/diandian/get.md) | $0.25356 / 次，带截图加 $0.02292 |
| 把问题交给抖音的 AI 搜索，取回回答全文，回答里列出的抖音视频一并给出来源链接 | [`douyin.ai_search.get`](../apis/douyin/ai_search/get.md) | $0.03036 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 取手机上打开的网页版 ChatGPT 对一个问题的回答全文、引用网页和搜索词 | [`chatgpt.full.answers.get`](../apis/chatgpt/full/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Gemini，取回回答全文和它引用的网页 | [`gemini.answers.get`](../apis/gemini/answers/get.md) | $0.0027 / 次，带截图加 $0.0006 |
| 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址 | [`perplexity.answers.get`](../apis/perplexity/answers/get.md) | $0.00384 / 次，带截图加 $0.0006 |

出错、超时不收费。参数和返回字段点接口编号看。

## 什么时候需要截图？

AI 的回答每次都会变，客户过后自己去问，看到的多半不一样。给客户或老板的报告里，文字说“豆包推荐了你”，不如当时那一屏有说服力：问题、回答、推荐顺序、商品卡片和引用角标都在图上。做日常统计用文字就够了，不用每条都截。

## 只在提到我的品牌时截图，怎么设？

国内各家的 App 和网页版支持这个写法，三个参数一起给：`screenshot=true`、`screenshot_if_mentioned=true`、`brands=["你的品牌"]`，品牌最多写 20 个，中文名、英文名、简称都写上。回答里提到了才截，没提到就不截，也不收截图的钱。

比如每周用豆包 App 问 100 道题：全部截图合计 $4.584；如果有 20 条提到你，只截这 20 条，合计 $2.7504。

## 哪些 AI 能截图？

手机 App 截的是在 App 里提问看到的那一屏，网页版截的是网页。

| AI | 在哪里截 | 每张另加 | 只在提到品牌时截 |
| --- | --- | --- | --- |
| 豆包、元宝、DeepSeek、千问、Kimi、文心 | 手机 App 或网页 | $0.02292 | 可以 |
| 小红书点点、抖音 AI 搜索、夸克 | 点点是 App，其余是网页 | $0.02292 | 可以 |
| ChatGPT 手机网页版、Gemini、Perplexity、Grok、Google AI 模式 | 网页 | $0.0006 | — |

## 截图能留多久？

返回的 `screenshot` 是图片地址，保留 7 天，拿到后存到自己的盘里。报告里建议三样放一起：截图、回答全文、提问时间和地区，客户就能看懂这是什么时候、从哪里问的。部分国内 AI 开了截图还会带官方分享链接，客户点开就能看到同一段对话。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 豆包 App 回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call doubao.app.answers.get 'prompt=扁平足适合穿什么跑步鞋？'

# 元宝 App 回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call yuanbao.app.answers.get 'prompt=500元以内的降噪耳机哪款值得买？'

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

- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](how-much-ai-answers-change.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](which-websites-ai-assistants-cite.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/ai-answer-screenshot-api/
