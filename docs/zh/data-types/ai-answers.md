# AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用

把一个问题问给一家 AI，拿它的回答和引用的网页：DataXAPI 有 52 个这样的接口，覆盖 29 个平台，一次 $0.00156 起。一把 Key 通用，不用登录各平台的账号，出错不收费；新账户免费试用，不用绑卡。常用来查品牌有没有被 AI 推荐、AI 引用了谁。

## 全部接口和价格

| 平台 | 接口 | 编号 | 价格 |
|---|---|---|---|
| 文心 | [文心网页版回答与引用](../apis/ernie/answers/get.md) | `ernie.answers.get` | $0.00252 / 次 |
| 文心 | [文心 App 回答与引用](../apis/ernie/app/answers/get.md) | `ernie.app.answers.get` | $0.02652 / 次，带截图加 $0.02292 |
| 文心 | [文心网页版回答（完整档）](../apis/ernie/full/answers/get.md) | `ernie.full.answers.get` | $0.0075 / 次 |
| 文心 | [文心网页版回答与截图](../apis/ernie/web/answers/get.md) | `ernie.web.answers.get` | $0.02292 / 次，带截图加 $0.02292 |
| Naver | [Naver AI 简报](../apis/naver/ai_briefing/get.md) | `naver.ai_briefing.get` | $0.00252 / 次 |
| Naver | [Naver AI Tab 回答](../apis/naver/ai_tab/get.md) | `naver.ai_tab.get` | $0.00252 / 次 |
| Naver | [Naver AI 简报（完整档）](../apis/naver/full/ai_briefing/get.md) | `naver.full.ai_briefing.get` | $0.00564 / 次 |
| Naver | [Naver AI Tab 回答（完整档）](../apis/naver/full/ai_tab/get.md) | `naver.full.ai_tab.get` | $0.00564 / 次 |
| Google 搜索 | [Google AI 概览（AI Overviews）](../apis/google_search/ai_overviews/get.md) | `google_search.ai_overviews.get` | $0.00192 / 次 |
| Google 搜索 | [Google AI 模式回答（AI Mode）](../apis/google_search/ai_mode/get.md) | `google_search.ai_mode.get` | $0.00372 / 次，带截图加 $0.0006 |
| Google 搜索 | [Google AI 概览（完整档）](../apis/google_search/full/ai_overviews/get.md) | `google_search.full.ai_overviews.get` | $0.00564 / 次 |
| DeepSeek | [DeepSeek 联网回答（官方接口）](../apis/deepseek/answers/get.md) | `deepseek.answers.get` | $0.00768 / 次 |
| DeepSeek | [DeepSeek App 回答与引用](../apis/deepseek/app/answers/get.md) | `deepseek.app.answers.get` | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| DeepSeek | [DeepSeek 网页版回答与引用](../apis/deepseek/web/answers/get.md) | `deepseek.web.answers.get` | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 千问 | [千问网页版回答与引用](../apis/qwen/answers/get.md) | `qwen.answers.get` | $0.0075 / 次 |
| 千问 | [千问 App 回答与引用](../apis/qwen/app/answers/get.md) | `qwen.app.answers.get` | $0.02292 / 次，带截图加 $0.02292 |
| 千问 | [千问网页版回答与截图](../apis/qwen/web/answers/get.md) | `qwen.web.answers.get` | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 豆包 | [豆包网页版回答（未登录）](../apis/doubao/answers/get.md) | `doubao.answers.get` | $0.0075 / 次 |
| 豆包 | [豆包网页版回答与引用](../apis/doubao/web/answers/get.md) | `doubao.web.answers.get` | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 豆包 | [豆包 App 回答与引用](../apis/doubao/app/answers/get.md) | `doubao.app.answers.get` | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 小红书 | [小红书点点网页版回答](../apis/xiaohongshu/diandian/get.md) | `xiaohongshu.diandian.get` | $0.12684 / 次 |
| 小红书 | [小红书点点 App 回答](../apis/xiaohongshu/app/diandian/get.md) | `xiaohongshu.app.diandian.get` | $0.25356 / 次，带截图加 $0.02292 |
| 小红书 | [小红书点点网页版回答与截图](../apis/xiaohongshu/web/diandian/get.md) | `xiaohongshu.web.diandian.get` | $0.25356 / 次，带截图加 $0.02292 |
| ChatGPT | [ChatGPT 网页版回答与引用](../apis/chatgpt/answers/get.md) | `chatgpt.answers.get` | $0.00216 / 次 |
| ChatGPT | [ChatGPT 手机网页版回答（完整档）](../apis/chatgpt/full/answers/get.md) | `chatgpt.full.answers.get` | $0.0027 / 次，带截图加 $0.0006 |
| Perplexity | [Perplexity 网页版回答与引用](../apis/perplexity/answers/get.md) | `perplexity.answers.get` | $0.00384 / 次，带截图加 $0.0006 |
| Perplexity | [Perplexity Sonar 接口回答](../apis/perplexity/api/answers/get.md) | `perplexity.api.answers.get` | $0.01104 / 次 |
| Claude | [Claude 联网回答](../apis/claude/answers/get.md) | `claude.answers.get` | $0.02268 / 次 |
| Claude | [Claude 网页版回答与来源](../apis/claude/web/answers/get.md) | `claude.web.answers.get` | $0.00936 / 次 |
| 元宝 | [元宝网页版回答与引用](../apis/yuanbao/answers/get.md) | `yuanbao.answers.get` | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 元宝 | [元宝 App 回答与引用](../apis/yuanbao/app/answers/get.md) | `yuanbao.app.answers.get` | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| Meta AI | [Meta AI 回答与引用](../apis/meta_ai/answers/get.md) | `meta_ai.answers.get` | $0.0045 / 次 |
| Meta AI | [Meta AI 网页版回答（完整档）](../apis/meta_ai/full/answers/get.md) | `meta_ai.full.answers.get` | $0.0045 / 次，带截图加 $0.0006 |
| 必应 | [必应 Copilot 搜索回答](../apis/bing/copilot_search/get.md) | `bing.copilot_search.get` | $0.00156 / 次 |
| 必应 | [必应 Copilot 搜索回答（完整档）](../apis/bing/full/copilot_search/get.md) | `bing.full.copilot_search.get` | $0.00564 / 次，带截图加 $0.0006 |
| 夸克 | [夸克 AI 搜索回答](../apis/quark/search/get.md) | `quark.search.get` | $0.02292 / 次，带截图加 $0.02292 |
| 夸克 | [夸克对话回答](../apis/quark/chat/get.md) | `quark.chat.get` | $0.02292 / 次，带截图加 $0.02292 |
| Gemini | [Gemini 网页版回答与引用](../apis/gemini/answers/get.md) | `gemini.answers.get` | $0.0027 / 次，带截图加 $0.0006 |
| 百度 | [百度 AI 搜索回答](../apis/baidu/answers/get.md) | `baidu.answers.get` | $0.0075 / 次 |
| Copilot | [微软 Copilot 回答与引用](../apis/copilot/answers/get.md) | `copilot.answers.get` | $0.00498 / 次 |
| 亚马逊 | [亚马逊 AI 购物助手回答](../apis/amazon/assistant/get.md) | `amazon.assistant.get` | $0.01356 / 次 |
| 智谱 | [智谱清言回答与引用](../apis/zhipu/answers/get.md) | `zhipu.answers.get` | $0.07608 / 次 |
| 秘塔 | [秘塔 AI 搜索回答](../apis/metaso/answers/get.md) | `metaso.answers.get` | $0.07608 / 次 |
| 蚂蚁阿福 | [蚂蚁阿福回答与引用](../apis/afu/answers/get.md) | `afu.answers.get` | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 抖音 | [抖音 AI 搜索回答](../apis/douyin/ai_search/get.md) | `douyin.ai_search.get` | $0.03036 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| Grok | [Grok 网页版回答与来源](../apis/grok/answers/get.md) | `grok.answers.get` | $0.00522 / 次，带截图加 $0.0006 |
| Kimi | [Kimi App 回答与引用](../apis/kimi/app/answers/get.md) | `kimi.app.answers.get` | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 讯飞星火 | [讯飞星火网页版回答与来源](../apis/spark/answers/get.md) | `spark.answers.get` | $0.07608 / 次 |
| 必应国内版 | [必应国内版 AI 搜索回答](../apis/bing_cn/ai_search/get.md) | `bing_cn.ai_search.get` | $0.02292 / 次，带截图加 $0.02292 |
| 微博 | [微博智搜回答与视频](../apis/weibo/ai_search/get.md) | `weibo.ai_search.get` | $0.02292 / 次，带截图加 $0.02292 |
| 知乎 | [知乎直答回答与引文](../apis/zhihu/zhida/get.md) | `zhihu.zhida.get` | $0.00918 / 次 |
| 微信搜一搜 | [微信搜一搜 AI 回答（测试中）](../apis/wechat/ai_search/get.md) | `wechat.ai_search.get` | $0.25356 / 次，带截图加 $0.02292 |

## 每个接口给什么

- **ChatGPT 网页版回答与引用**：把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词。
- **Gemini 网页版回答与引用**：把问题发给网页版 Gemini，取回回答全文和它引用的网页。
- **Perplexity 网页版回答与引用**：把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址。
- **Google AI 概览（AI Overviews）**：查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页。
- **DeepSeek 联网回答（官方接口）**：让 DeepSeek 联网回答一个问题，走官方接口，通常十秒内返回正文和来源，可按广州、成都检索。
- **千问网页版回答与引用**：把问题发给网页版千问，取回回答全文、引用网页和搜索词。
- **文心网页版回答与引用**：把问题发给网页版文心，取回回答全文和引用的网页。
- **豆包网页版回答（未登录）**：取没登录时网页版豆包给出的回答和引用网页，价格是登录版的三分之一左右，适合大批量看趋势。
- **百度 AI 搜索回答**：把问题交给百度 AI 搜索，取回回答全文和引用的网页，看百度用户搜这个问题时先读到什么。
- **Google AI 模式回答（AI Mode）**：把问题交给 Google 的 AI Mode，取回回答全文和它引用的网页。
- **微软 Copilot 回答与引用**：把问题发给网页版 Copilot，取回回答全文和引用的网页。
- **Claude 联网回答**：让 Claude 联网回答一个问题，走官方接口，通常十秒内返回正文、引用网页和它搜过的词。
- **元宝网页版回答与引用**：把问题发给网页版腾讯元宝，取回回答全文、引用的公众号文章和网页。
- **Perplexity Sonar 接口回答**：用 Perplexity 官方 Sonar 接口联网回答一个问题，几秒内返回正文和来源，可以和网页版对照。
- **Meta AI 回答与引用**：把问题发给网页版 Meta AI，取回回答全文和引用的网页，看 Facebook、Instagram 背后那个助手怎么说你。
- **必应 Copilot 搜索回答**：取必应搜索里 Copilot 对一个问题的回答和引用网页，是必应用户最先看到的 AI 答案。
- **Naver AI 简报**：取韩国 Naver 搜索结果顶部 AI 简报的全文和引用网页。
- **Naver AI Tab 回答**：把问题交给韩国 Naver 的 AI Tab，取回回答全文和引用的网页。
- **亚马逊 AI 购物助手回答**：把购物问题发给亚马逊的 AI 助手，取回它的完整回答和给出的来源，看它推荐哪些商品、有没有你的。
- **豆包网页版回答与引用**：把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词。
- **智谱清言回答与引用**：把问题发给网页版智谱，取回回答全文和引用的网页。
- **秘塔 AI 搜索回答**：把问题交给秘塔 AI 搜索，取回回答全文和它列出的来源。
- **蚂蚁阿福回答与引用**：把健康类问题发给蚂蚁阿福网页版，取回回答全文和引用来源，适合医药和健康品牌。
- **夸克 AI 搜索回答**：取夸克搜索里 AI 对一个问题的回答和引用的网页。
- **夸克对话回答**：把问题发给夸克的 AI 对话，取回回答全文和引用的网页。
- **抖音 AI 搜索回答**：把问题交给抖音的 AI 搜索，取回回答全文，回答里列出的抖音视频一并给出来源链接。
- **小红书点点网页版回答**：把问题发给网页版小红书点点，取回回答全文和它引用的小红书笔记。
- **豆包 App 回答与引用**：把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词。
- **元宝 App 回答与引用**：把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页。
- **千问 App 回答与引用**：把问题发给千问的手机 App 端，取回用户看到的回答全文和引用的网页。
- **DeepSeek App 回答与引用**：把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份。
- **文心 App 回答与引用**：把问题发给文心的手机 App 端，取回用户看到的回答全文和引用的网页。
- **小红书点点 App 回答**：把问题发给小红书点点的手机 App 端，取回回答全文和它引用的小红书笔记。
- **ChatGPT 手机网页版回答（完整档）**：取手机上打开的网页版 ChatGPT 对一个问题的回答全文、引用网页和搜索词。
- **Google AI 概览（完整档）**：取 Google 美国搜索里 AI 概览展开后的全文和全部引用，问题最长 2,000 个字符。
- **必应 Copilot 搜索回答（完整档）**：取必应 Copilot 搜索的完整回答和全部引用。
- **Naver AI 简报（完整档）**：取韩国 Naver AI 简报展开后的全文和全部引用，问题最长 2,000 个字符。
- **Naver AI Tab 回答（完整档）**：取韩国 Naver AI Tab 的完整回答和全部引用，问题最长 2,000 个字符。
- **文心网页版回答（完整档）**：取网页版文心的完整回答和全部引用，问题最长 1,000 个字符。
- **Grok 网页版回答与来源**：查看 Grok 用了哪些检索词、列了哪些来源，连同回答全文和推荐追问一起取回。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音 AI 搜索回答，$0.03036 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call douyin.ai_search.get 'prompt=敏感肌用什么防晒霜比较好？'

# 小红书点点网页版回答与截图，$0.25356 / 次，带截图加 $0.02292
npx dataxapi call xiaohongshu.web.diandian.get 'prompt=石头和科沃斯的扫地机器人哪个好？'

# 微博智搜回答与视频，$0.02292 / 次，带截图加 $0.02292
npx dataxapi call weibo.ai_search.get 'prompt=扁平足适合穿什么跑步鞋？'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`douyin.ai_search.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | 敏感肌选防晒霜核心原则：优先选纯物理防晒（氧化锌/二氧化钛，温和不渗透）或温和化学防晒（大分子防晒剂），避开酒精、香精、色素、矿物油及高刺激防腐剂（如羟基苯甲酸酯），优… |
| 引用来源 | — |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。全部接口：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-answers)
