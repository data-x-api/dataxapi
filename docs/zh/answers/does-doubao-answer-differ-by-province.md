# 从广东和四川问豆包，推荐的店一样吗？10 题实测

本地服务完全不一样，全国都卖的东西基本一样。DataXAPI 从广东和四川各问豆包网页版 10 道题：问皮肤科医院、驾校，两边推荐的没有一家相同；问 15 万的新能源车、扫地机器人，推荐的品牌全部相同。做本地生意，要按省份、最好按城市分开测，每条 $0.02292。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词 | [`doubao.web.answers.get`](../apis/doubao/web/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 把问题发给网页版腾讯元宝，取回回答全文、引用的公众号文章和网页 | [`yuanbao.answers.get`](../apis/yuanbao/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 取回网页版 DeepSeek 的回答、引用网页和摘要，有推理过程时一并返回 | [`deepseek.web.answers.get`](../apis/deepseek/web/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |
| 查看指定省份的千问网页回答、检索词和引用来源 | [`qwen.web.answers.get`](../apis/qwen/web/answers/get.md) | $0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292 |

出错、超时不收费。参数和返回字段点接口编号看。

## 10 道题，两个省的推荐差多少？

2026 年 12 月 22 日，同一句话从广东和四川各问一遍，题目里不写地名。重合：两边都推荐的个数，除以两边加起来推荐过的个数。

| 问题 | 推荐重合 | 豆包把你当成在哪 |
| --- | --- | --- |
| 附近哪家医院看皮肤科好？ | **0** | 广州荔湾；成都金牛 |
| 学驾照哪家驾校好？ | **0** | 佛山南海；成都武侯 |
| 周末带孩子去哪里玩？ | **0** | 深圳；成都郫都 |
| 适合家庭聚餐的火锅店 | 7% | 广州；成都 |
| 装修公司怎么选？ | 23% | 没说 |
| 小公司用什么记账软件？ | 31% | 没说 |
| 月嫂和保姆去哪里找？ | 67% | 没说；成都 |
| 5000 元左右的笔记本电脑 | 75% | 没说 |
| 15 万左右的新能源车 | 100% | 佛山；没说 |
| 扫地机器人哪个牌子好？ | 100% | 没说 |

## 选了省份，城市会固定吗？

不会。同样选广东，豆包这次当你在广州荔湾，下次可能当你在佛山南海。“附近哪家医院看皮肤科好”问了两遍，一遍推荐广州的 7 家，一遍推荐佛山的 5 家，没有一家相同；“周末带孩子去哪里玩”一遍答深圳，一遍答东莞。

所以想知道某个城市的人看到什么，把城市名写进问题，比如“佛山哪家驾校好”，再用 `region` 选对应的省。两样都给，答案才稳。

## 本地商家怎么测自己有没有被推荐？

列 20 到 30 道客户会问的话，带城市名，用 DataXAPI 从本省问豆包、元宝、DeepSeek、千问的网页版，在 `text` 里找自己的店名，再看推荐了哪些同行、引用了哪些网站。30 道题问四家，合计 $2.7504。

全国都卖的产品，测一个省就够，把钱花在多出题上。要留证据给客户看，加一张[整屏截图](ai-answer-screenshot-api.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 豆包网页版回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call doubao.web.answers.get 'prompt=中小企业用什么CRM软件比较好？'

# 元宝网页版回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call yuanbao.answers.get 'prompt=扁平足适合穿什么跑步鞋？'

# DeepSeek 网页版回答与引用，$0.02292 / 次，带深度思考加 $0.02292，带截图加 $0.02292
npx dataxapi call deepseek.web.answers.get 'prompt=家用净水器怎么选，推荐哪几款？'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`doubao.web.answers.get` 在 2026-12-22 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 内容 |
| --- | --- |
| 回答节选 | 中小企业CRM推荐（国内SaaS为主，优先轻量、低成本、开箱即用） 一句话选型原则：小微企业优先SaaS云版本，不用自建服务器；销售团队小先试用免费版；工贸/有进销存需… |
| 引用来源 | — |
| 返回的其他来源 | iesdouyin.com · nethunt.com · excellentbusinessplans.com |
| 状态 | answered |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍](how-much-ai-answers-change.md)
- [怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？](track-your-brand-in-chinese-ai-assistants.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](which-ai-assistants-have-an-answers-api.md)
- 教程：[怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](../guides/is-my-brand-recommended-by-ai.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/does-doubao-answer-differ-by-province/
