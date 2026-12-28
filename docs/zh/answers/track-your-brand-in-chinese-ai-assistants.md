# 怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？

用 DataXAPI 直接问豆包、元宝、千问、DeepSeek 的手机 App，四家分开问、分开算：它们的来源很少重合，App 和网页版也不一样。每次 $0.02292 起，返回回答全文和引用网址；30 道题四家各问一遍，合计 $2.8584。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词 | [`doubao.app.answers.get`](../apis/doubao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页 | [`yuanbao.app.answers.get`](../apis/yuanbao/app/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份 | [`deepseek.app.answers.get`](../apis/deepseek/app/answers/get.md) | $0.02652 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给千问的手机 App 端，取回用户看到的回答全文和引用的网页 | [`qwen.app.answers.get`](../apis/qwen/app/answers/get.md) | $0.02292 / 次，带截图加 $0.02292 |
| 把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词 | [`doubao.web.answers.get`](../apis/doubao/web/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给网页版腾讯元宝，取回回答全文、引用的公众号文章和网页 | [`yuanbao.answers.get`](../apis/yuanbao/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给网页版千问，取回回答全文、引用网页和搜索词 | [`qwen.answers.get`](../apis/qwen/answers/get.md) | $0.0075 / 次 |
| 让 DeepSeek 联网回答一个问题，走官方接口，通常十秒内返回正文和来源，可按广州、成都检索 | [`deepseek.answers.get`](../apis/deepseek/answers/get.md) | $0.00768 / 次 |
| 给一个网址，返回网页的标题、描述和 Markdown 正文，可以直接交给 AI 读 | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四家各信什么来源？

我们用 35 道中文买家问题问了豆包、元宝、千问的网页版和 DeepSeek 的 App，四家找资料的地方差别很大。

|  | 谁做的 | 这次测到的来源 | 入口和每次价格 |
| --- | --- | --- | --- |
| 豆包 | 字节跳动 | 引用少，中位 2 个网站；中位先搜 5 个词 | App $0.02292，网页 $0.02292 |
| 元宝 | 腾讯 | 公众号（20% 的回答）、技术社区（26%） | App $0.02292，网页 $0.02292 |
| DeepSeek | 深度求索 | GitHub、PyPI 等代码站（80% 的回答） | App $0.02652，官方接口 $0.00768 |
| 千问 | 阿里巴巴 | CSDN、阿里云社区、知乎（60% 的回答） | App $0.02292，网页 $0.0075 |

## 能用它们的官方接口代替吗？

不能。火山方舟、阿里云百炼、DeepSeek 开放平台卖的是模型，回答取决于你写的提示词和搜索设置；元宝开放平台是让商家接入服务的。DeepSeek 我们对比过 35 道题：App 和官方接口引用的网站平均只有 51% 重合。

## 题目用中文还是英文？

用中文，而且用客户的说法。品牌名把中文名、英文名、常见错写都列进去再匹配，不然会漏。豆包、元宝、DeepSeek、千问的网页版可以指定从 31 个省级地区里的任何一个提问，做本地生意时用得上；要给客户看证据，再加一张整屏截图。

## 拿到引用之后做什么？

读它们引用的原文，看别人是怎么写的。公众号文章用 `wechat_mp.articles.get`，普通网页用 `web.pages.get`（每页 $0.001），同一个 Key 全能读。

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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [阿里云百炼：联网搜索](https://help.aliyun.com/zh/model-studio/web-search)
- [DeepSeek：接口文档](https://api-docs.deepseek.com/)
- [元宝开放平台](https://open.yuanbao.tencent.com/)

## 接着看

- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](how-much-ai-answers-change.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](which-websites-ai-assistants-cite.md)
- [AI 回答能带截图吗？给客户看的证据怎么批量拿](ai-answer-screenshot-api.md)
- 教程：[wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](../guides/wechat-to-rss-and-feishu.md)
- 教程：[把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](../guides/save-wechat-articles-to-markdown.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/track-your-brand-in-chinese-ai-assistants/
