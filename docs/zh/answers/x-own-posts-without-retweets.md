# 怎么只取一个 X（推特）账号自己发的帖子，不要转推？

1 次调用一页：x.users.posts.list 传账号名，默认 tab=posts 取主页“帖子”栏，$0.002 一页；栏里的转推用 ext.is_retweet 标出，去掉这些就是他自己发的。tab=replies 只给他自己发的回复，tab=media 是带图和视频的。DataXAPI 有 20 多个X（推特）接口，一次 $0.0003 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号名取一页该 X 用户主页上的帖子，从最新的开始 | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 转推怎么认？

`ext.is_retweet` 为真的就是转推，同时给原帖编号 `ext.retweeted_id` 和原帖作者编号 `ext.retweeted_author_id`。引用帖（quote）不算转推，是他自己发的，引用数在 `ext.quotes`。

## 回复栏有什么不同？

`tab=replies` 只给这个账号自己写的回复，被回复的别人的帖子不在里面，每条的 `parent_id` 指向被回复的那条。一页约 20 条，翻页把 `page.next_cursor` 作为 `cursor` 传回，失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取这 10 个 X 账号（贴账号名）最近两周自己发的帖子，不要转推，按互动排出每人最好的 3 条”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# X 用户帖子列表，$0.002 / 次
npx dataxapi call x.users.posts.list 'username=NASA'

# X 用户帖子列表连取 5 页，花到上限就停，存成文件
npx dataxapi call x.users.posts.list 'username=NASA' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`x.users.posts.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| RT… | B… | 0 | 0 | 4 | 2025-11-19 11:31 |
| RT… | B… | 0 | 0 | 11 | 2024-05-01 16:05 |
| RT… | B… | 0 | 0 | 10 | 2024-04-22 18:38 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [盯推特账号，X 官方 API 太贵怎么办](watch-x-accounts-official-api-too-expensive.md)
- [推特（X）API 替代方案（2026）：每 1,000 条推文多少钱，逐家对比](x-twitter-api-alternatives-price-per-1000-tweets.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/x-own-posts-without-retweets/
