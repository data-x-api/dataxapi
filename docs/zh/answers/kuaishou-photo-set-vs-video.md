# 快手作品是视频还是图集，接口怎么区分？

1 个字段：type 是 video 为视频、image 为图集，视频另有时长 ext.duration（秒），图集没有。作品详情 kuaishou.videos.get 一次 $0.002，作品搜索和用户作品列表也一样标。DataXAPI 有十几个快手接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按作品编号或链接取一条快手视频：文案、作者、播放数、互动数、发布时间 | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 / 次 |
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](../apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按用户编号取一页这个快手账号发布的视频，按最新或最热门排序：文案、播放数、互动数、发布时间 | [`kuaishou.users.videos.list`](../apis/kuaishou/users/videos/list.md) | $0.02 / 次；sort=popular 时 $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 为什么要区分？

快手平台给图集和视频的类型码是同一个，直接看原始数据分不出来；我们按作品里有没有图集图片来判断，实测一次搜索里的 10 个图集都标对了。统计播放、完播、时长时，要先把图集剔掉。

## 搜索时能只要某种时长吗？

可以。`kuaishou.videos.search` 的 `duration` 传 `under_1_min`、`1_to_5_min` 或 `over_5_min`，`published_within` 传 `day`、`week` 或 `month`，`sort` 传 `latest` 或 `popular`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜快手‘露营装备’最近一周的作品，分开统计视频和图集各有多少、平均点赞多少”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 快手作品详情，$0.002 / 次
npx dataxapi call kuaishou.videos.get 'id=3x5pf8ia4zc76tc'

# 快手视频搜索，$0.02 / 次
npx dataxapi call kuaishou.videos.search 'query=露营装备'

# 快手用户作品，$0.02 / 次；sort=popular 时 $0.002 / 次
npx dataxapi call kuaishou.users.videos.list 'id=917792206'

# 快手视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call kuaishou.videos.search 'query=露营装备' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`kuaishou.videos.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 作者 | 人… |
| 赞 | 214,274 |
| 评论 | 2,420 |
| 分享 | 1,615 |
| 播放 | 4,677,862 |
| 发布时间 (UTC) | 2026-10-07 02:29 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [快手 MCP：在 Claude、Cursor 里查快手数据](kuaishou-mcp.md)
- [快手数据接口有哪些？视频、用户、评论怎么取](kuaishou-data-apis.md)
- [舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台](social-listening-api-china.md)
- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](one-key-china-social-data-api.md)
- [社媒数据接口常见问题：按平台说清能取什么、不能取什么](social-media-data-api-faq.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/kuaishou-photo-set-vs-video/
