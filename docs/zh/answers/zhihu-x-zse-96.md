# 知乎 x-zse-96 是什么

x-zse-96 是知乎网页版请求上带的签名请求头。我们没有查到知乎的公开说明，开源项目是给每个要签名的请求加上它。用数据接口不用自己处理：一个问题的回答一页 $0.002，你只带 Key 和问题。DataXAPI 有十几个知乎接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排 | [`zhihu.posts.search`](../apis/zhihu/posts/search.md) | $0.002 / 次 |
| 按问题编号或链接取该知乎问题下排在最前的 20 条回答：正文、作者、赞同数、评论数、收藏数 | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 / 次 |
| 按回答编号或链接取一条知乎回答：所属问题、正文、作者、发布时间 | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 / 次 |
| 按主页地址里的用户名取知乎用户资料：显示名、一句话介绍、是否认证、是不是机构号、粉丝数、回答数、文章数、IP 属地 | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么会遇到

自己写程序读知乎被拒时会遇到。MediaCrawler 的知乎请求带 `x-zse-96` 和 `x-zst-81`，并且要带 Cookie。有个开源命令行工具反馈，缺了相关的 `x-zse-93` 头时，部分命令返回 `403` 和 `code 10003`。它怎么算，这里不讲。

## 不想管它怎么办

每件事一次调用，每次 $0.002：`zhihu.posts.search` 搜回答和文章，`zhihu.questions.answers.list` 取问题下的回答，`zhihu.answers.get` 取一条回答，`zhihu.users.get` 取作者。不用你的签名、Cookie 和账号。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 知乎内容搜索，$0.002 / 次
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐'

# 知乎问题回答，$0.002 / 次
npx dataxapi call zhihu.questions.answers.list 'id=55043447'

# 知乎回答详情，$0.002 / 次
npx dataxapi call zhihu.answers.get 'id=2430879961'

# 知乎内容搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call zhihu.posts.search 'query=咖啡机推荐' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`zhihu.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 2026家用全自动咖啡机横测：咖博士H3、飞利浦新5系Ultra… | 搬… | 224 | 3 | 2026-03-03 08:11 |
| 2026年（10月）咖啡机选购指南：附上闭眼入手的TOP10推荐… | 胡… | 420 | 1 | 2025-01-11 03:24 |
| 2026年（10月）公认最建议买的10咖啡机推荐（3000元、4… | 胡… | 107 | 2 | 2026-01-13 06:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- MediaCrawler：知乎请求头
- zhihu-cli issue 15：403 和 code 10003

## 接着看

- [知乎数据接口有哪些？问题、回答、评论怎么取](zhihu-data-apis.md)
- [知乎 MCP：在 Claude、Cursor 里查知乎问答](zhihu-mcp.md)
- [知乎爬虫爬不了了怎么办](zhihu-scraper-not-working.md)
- [怎么让 AI 读知乎、B 站、微博](ai-read-zhihu-bilibili-weibo.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](social-listening-api-china.md)
- 教程：[知乎文章转 Markdown：贴链接批量存成文件，不用登录](../guides/zhihu-article-to-markdown.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/zhihu-x-zse-96/
