# TikTok 账号的粉丝来自哪些国家？粉丝国家和语言分布怎么查

1 次调用一页 50 个粉丝：tiktok.users.followers.list 传账号名，$0.002 一页，每个粉丝带国家或地区（ext.region）和语言（ext.language），从最新关注的开始；取几十页按国家计数，就是粉丝的国家分布。DataXAPI 有 30 多个TikTok接口，一次 $0.001 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号名取一页关注该 TikTok 用户的账号，每页 50 个，从最新关注的开始：账号名、显示名、简介、粉丝数、关注数等 | [`tiktok.users.followers.list`](../apis/tiktok/users/followers/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 要取多少页？

一页 50 个，2,000 个粉丝是 40 页、40 次调用，每次 $0.002。粉丝多的大号取不完，取最新关注的几千个做抽样，看的是最近涨的粉从哪来。翻页把 `page.next_cursor` 作为 `cursor` 传回，失败不扣费。

## 还带什么？

每个粉丝还有账号名、显示名、简介、粉丝数、关注数、作品数和获赞数，可以顺便看出粉丝里有多少是有一定粉丝量的创作者。

评估一批达人时，把粉丝来源和粉丝数、近期播放、互动率放在一起看，见[TikTok 达人的粉丝数和视频数据怎么批量查](tiktok-creators-followers-video-stats-bulk.md)。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“取这个 TikTok 账号（贴账号名）最新的 2,000 个粉丝，按国家和语言统计占比，列出前 10 个国家”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 用户粉丝列表，$0.002 / 次
npx dataxapi call tiktok.users.followers.list 'username=nasa'

# TikTok 用户粉丝列表连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.users.followers.list 'username=nasa' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`tiktok.users.followers.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 名称 | 粉丝 | 作品 | 关注 |
| --- | --- | --- | --- |
| P… | 2 | 0 | 14 |
| A… | 33 | 0 | 167 |
| L… | 1,868 | 149 | 377 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/tiktok-follower-countries/
