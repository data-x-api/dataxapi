# 小红书点点、抖音 AI 搜索的回答，能用接口拿到吗？

能。DataXAPI 有小红书点点的接口，每次 $0.12684，返回回答全文和它列出的笔记链接；抖音 AI 搜索每次 $0.03036，返回回答全文。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给网页版小红书点点，取回回答全文和它引用的小红书笔记 | [`xiaohongshu.diandian.get`](../apis/xiaohongshu/diandian/get.md) | $0.12684 / 次 |
| 把问题发给小红书点点的手机 App 端，取回回答全文和它引用的小红书笔记 | [`xiaohongshu.app.diandian.get`](../apis/xiaohongshu/app/diandian/get.md) | $0.25356 / 次，带截图加 $0.02292 |
| 把问题交给抖音的 AI 搜索，取回回答全文，回答里列出的抖音视频一并给出来源链接 | [`douyin.ai_search.get`](../apis/douyin/ai_search/get.md) | $0.03036 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 点点的来源是什么？

我们问到的两道题，来源全是小红书站内的笔记。12 月 22 日：“敏感肌适合用什么防晒霜”，回答 1,221 字，列了 19 篇笔记；“小个子女生冬天通勤怎么穿”，972 字，列了 20 篇。想出现在点点的答案里，要看的是笔记，不是官网。

## 拿到这些笔记，还能往下查什么？

把笔记链接接着传给笔记详情接口，就能看到这 20 篇是谁写的、多少赞藏、什么时候发的、正文怎么写。多问几道题之后，就能看出点点常列的是哪一类账号、哪种标题。

| 做什么 | 接口 | 一道题的费用 |
| --- | --- | --- |
| 问点点 | [`xiaohongshu.diandian.get`](../apis/xiaohongshu/diandian/get.md) | $0.12684 |
| 读它列出的 20 篇笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.4 |
| 同一道题问抖音 AI 搜索 | [`douyin.ai_search.get`](../apis/douyin/ai_search/get.md) | $0.03036 |

## 抖音 AI 搜索适合看什么？

看用户搜索时最先读到的那段话里推荐了谁。我们问了防晒、通勤穿搭、成都三日游、扫地机器人、露营装备五类问题，每题都返回了几百到一千多字的完整回答。可以指定从 31 个省级地区里的任何一个提问，做本地生活的可以对比各地差异。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书点点网页版回答，$0.12684 / 次
npx dataxapi call xiaohongshu.diandian.get 'prompt=敏感肌用什么防晒霜比较好？'

# 小红书点点 App 回答，$0.25356 / 次，带截图加 $0.02292
npx dataxapi call xiaohongshu.app.diandian.get 'prompt=敏感肌用什么防晒霜比较好？'

# 抖音 AI 搜索回答，$0.03036 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call douyin.ai_search.get 'prompt=敏感肌用什么防晒霜比较好？'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`xiaohongshu.diandian.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | 敏感肌选防晒霜，关键是成分温和、肤感舒适。可以从防晒类型、成分和自身肤质几个方面来挑选。 先看懂怎么选 - 防晒类型：纯物理或物化结合 纯物理防晒主要靠氧化锌、二氧化钛… |
| 引用来源 | — |
| 返回的其他来源 | xiaohongshu.com |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书笔记搜索排名怎么批量查](xiaohongshu-search-rank-tracking.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [怎么监控小红书博主更新并自动提醒：博主和关键词每天查，有新笔记推到群里](xiaohongshu-creator-keyword-monitor.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [飞书多维表格怎么同步小红书笔记数据](xiaohongshu-feishu-base.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-diandian-and-douyin-ai-search-api/
