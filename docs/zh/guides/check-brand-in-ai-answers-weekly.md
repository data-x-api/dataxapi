# 怎么每周测一次：豆包、元宝、ChatGPT 有没有提到我的品牌

用 DataXAPI 每周把同一组 30 道题问豆包、元宝和 ChatGPT，数它们提到你几次、有没有引用你的网站。用 3 个接口：ChatGPT 网页版回答与引用 → 豆包 App 回答与引用 → 元宝 App 回答与引用。下面的示例一共 90 次调用，合计 $1.44；失败的调用不收费。

最后得到一张周表：每家 AI 提到你几次、是推荐还是只提到、有没有明确引用你的网站，和上周比多了还是少了。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词 | [`chatgpt.answers.get`](../apis/chatgpt/answers/get.md) | $0.00216 / 次 |
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：ChatGPT 网页版回答与引用

把 30 道不带你名字的客户问题问 ChatGPT，每题一遍。`text` 里找品牌名；`sources` 里先找你的域名，再看 `usage`：`cited` 是用进了回答，`found` 只是搜到，`unknown` 是分不清，三种分开记。（[ChatGPT 网页版回答与引用](../apis/chatgpt/answers/get.md)，$0.00216 / 一次）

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

### 第 2 步：豆包 App 回答与引用

同样的题问豆包 App。`search_queries` 是它自己拆出来的搜索词，值得抄下来，看你的内容覆盖了几个。（[豆包 App 回答与引用](../apis/doubao/app/answers/get.md)，$0.02292 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "doubao.app.answers.get", "params": {"prompt": "扁平足适合穿什么跑步鞋？"}}],
                  options={"max_price": "0.02292"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

### 第 3 步：元宝 App 回答与引用

再问元宝 App。它会引用公众号文章，看看有没有你的号，或者谁的号常出现。（[元宝 App 回答与引用](../apis/yuanbao/app/answers/get.md)，$0.02292 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "yuanbao.app.answers.get", "params": {"prompt": "500元以内的降噪耳机哪款值得买？"}}],
                  options={"max_price": "0.02292"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["item"])
```

## 示例花多少钱

30 道题、三家 AI 各问一遍，也就是一周的量

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [ChatGPT 网页版回答与引用](../apis/chatgpt/answers/get.md) | 30 | $0.00216 | $0.0648 |
| [豆包 App 回答与引用](../apis/doubao/app/answers/get.md) | 30 | $0.02292 | $0.6876 |
| [元宝 App 回答与引用](../apis/yuanbao/app/answers/get.md) | 30 | $0.02292 | $0.6876 |
| 合计 | 90 |  | $1.44 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 想在自己电脑上出周表，可以换一组三端。2026-12-26 测 HubSpot，我们按[脚本说明](https://github.com/data-x-api/ai-answers-api/blob/main/examples/weekly.md)导入 30 道 CRM 题，运行 `python3 weekly.py --brand HubSpot --max-spend 0.53 --yes`，看完报价输入 `yes`。豆包未登录网页版、DeepSeek 官方联网接口和 ChatGPT 网页版共 90 项，实扣 $0.5202。下周原命令重跑，按同题同端看提及和引用网址的变化。[查看合成样表](https://github.com/data-x-api/ai-answers-api/blob/main/examples/sample.csv)。
- 脚本按正文匹配品牌名，是否推荐要读原文。未回答和拒答留空，只有明确引用的网址才算引用。要只补跑失败项，原命令加 `--retry-failed`，看完新报价再确认。
- 为什么是 30 道题各问一遍，不是 10 道题各问 3 遍：花费一样，按我们的实测，前一种误差约 ±14 个百分点，后一种 ±23。两周用同一套题比，至少差出 10 个百分点再当真；要看得更细，就把题加到 100 道。
- 题目固定，不要每周换。换了题，两周的数就没法比。
- 提到、推荐、引用分三列记。提到你的缺点也算提到，但不是好事。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# ChatGPT 网页版回答与引用，$0.00216 / 次
npx dataxapi call chatgpt.answers.get 'prompt=Which running shoes are best for flat feet?'

# 豆包 App 回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call doubao.app.answers.get 'prompt=扁平足适合穿什么跑步鞋？'

# 元宝 App 回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call yuanbao.app.answers.get 'prompt=500元以内的降噪耳机哪款值得买？'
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

> 用 DataXAPI 把下面 30 道题分别问 ChatGPT 网页版、豆包 App 和元宝 App，每题一遍。统计每家提到“我的品牌”的次数，分清推荐和只提到，列出 `usage` 为 `cited`、来源是 example.com 的回答，再列出最常出现的 5 个竞品。总花费不超过 $1.6。

## 接着看

- [怎么用程序检查我的产品有没有被 AI 推荐？](../answers/check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](../answers/which-websites-ai-assistants-cite.md)
- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](../answers/how-much-ai-answers-change.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](../answers/which-ai-assistants-have-an-answers-api.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](../answers/track-your-brand-in-chinese-ai-assistants.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/check-brand-in-ai-answers-weekly/
