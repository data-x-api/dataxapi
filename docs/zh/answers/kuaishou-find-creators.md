# 快手达人怎么找？按粉丝数排、只看认证或正在直播的账号、按性别筛

1 次调用一页 20 个：kuaishou.users.search 传关键词，sort=most_followers 按粉丝从多到少，filter=verified 只要认证账号、filter=live 只要正在直播的，gender 按性别筛，$0.02 一页；再用 kuaishou.users.get 看 IP 属地和有没有快手小店。DataXAPI 有十几个快手接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页快手账号，可只看认证账号或正在直播的账号、按性别筛选、按粉丝数排序：用户编号、显示名、快手号、简介、粉丝数等 | [`kuaishou.users.search`](../apis/kuaishou/users/search.md) | $0.02 / 次 |
| 按用户编号取快手用户资料：显示名、快手号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`kuaishou.users.get`](../apis/kuaishou/users/get.md) | $0.02 / 次 |
| 按用户编号取一页这个快手账号发布的视频，按最新或最热门排序：文案、播放数、互动数、发布时间 | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 / 次；sort=popular 时 $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 参数都有哪些值？

每个账号带用户编号、显示名、快手号、简介、粉丝数、是否认证。

| 参数 | 取值 |
| --- | --- |
| `sort` | `relevance` 平台默认、`most_followers` 粉丝从多到少、`fewest_followers` 从少到多 |
| `filter` | `verified` 认证账号、`live` 正在直播的账号；不写不限 |
| `gender` | `female`、`male`（按用户资料里填的） |

## 挑出来之后看什么？

`kuaishou.users.get`（完整档）给认证说明、IP 属地、性别、主页有没有快手小店（`ext.has_shop`）和获赞总数，$0.02 一次；`kuaishou.users.videos.list` 传 `sort=popular` 看他最热的作品，带播放数和互动数。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在快手搜‘农产品’相关账号，只要认证的，按粉丝从多到少取 40 个，看哪些主页有小店，再列出各自最热的 3 条作品播放数”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手用户搜索，$0.02 / 次
npx dataxapi call kuaishou.users.search 'query=人民日报'

# 快手用户资料，$0.02 / 次
npx dataxapi call kuaishou.users.get 'id=917792206'

# 快手用户作品，$0.02 / 次；sort=popular 时 $0.002 / 次
npx dataxapi call kuaishou.users.videos.list 'id=917792206'

# 快手用户搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.users.search 'query=人民日报' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`kuaishou.users.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 名称 | 粉丝 |
| --- | --- |
| 人… | 69,664,016 |
| 人… | 45,145,098 |
| 中… | 8,177,363 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [快手数据接口有哪些？视频、用户、评论怎么取](kuaishou-data-apis.md)
- [快手作品是视频还是图集，接口怎么区分？](kuaishou-photo-set-vs-video.md)
- [快手 MCP：在 Claude、Cursor 里查快手数据](kuaishou-mcp.md)
- [怎么批量查账号和评论的 IP 属地？8 个平台 28 个接口逐项对照](ip-location-by-platform.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/kuaishou-find-creators/
