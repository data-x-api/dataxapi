# 视频号账号全部作品怎么导出

先找到账号编号，再一页页调 wechat_channels.users.videos.list。每页约 15 条、$0.02，300 条 $0.4，加上按名字找账号的 $0.06，共 $0.46。每条带文案、发布时间、点赞、评论、转发、收藏。不用你的微信号。DataXAPI 有十几个微信视频号接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按名称找视频号账号：名称要一字不差，同名的都返回 | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 / 次 |
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |
| 按作品编号取视频号作品最近的数字：点赞、评论、转发、收藏，带作品文案和发布账号 | [`wechat_channels.videos.metrics`](../apis/wechat_channels/videos/metrics.md) | $0.015 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么拿到账号编号

账号编号以 `v2_` 开头、`@finder` 结尾，App 里显示的 `sph` 开头的 ID 不能用。两个办法：用 `wechat_channels.users.search` 按一字不差的名称找，$0.06；或者用这个号任意一条作品的分享链接调 `wechat_channels.videos.get`，$0.02，返回的 `author.id` 就是。

## 导出

`dataxapi call wechat_channels.users.videos.list id=账号编号 --pages 20 --max-spend 0.4 --out videos.json`，或者跟你的 AI 说：“取这个视频号的全部作品，做成表格。”一页最多 30 条，可能更便宜。游标一小时内有效。失败不收费。

列表里没有播放数。之后想更新互动数又不想重翻列表，用 `wechat_channels.videos.metrics` 逐条取，每条 $0.015，300 条 $4.5。

## 一个号的全部作品，一行命令存成表

不想写代码，用我们开源的 [wechat-channels-videos-export](https://github.com/data-x-api/wechat-channels-videos-export)：给名字、账号编号或一条作品的分享链接，取回公开的全部作品，存成 CSV。`--transcripts 10` 给前 10 条补逐字稿，`--media 5` 存下前 5 条的视频，`--new-only` 每天只取新发的；几个号写进一个文件，出一张总表。

先报价，输入 y 才开始：

```bash
uvx wechat-channels-videos-export https://weixin.qq.com/sph/AUca9DksoW
```

2026 年 12 月 26 日真跑上海博物馆的视频号：主页写着 539 条作品，公开列得出来的 498 条都取到了，从 2022 年 9 月到当天，一共 $0.78，两分半钟左右。取到 60 条时停掉再跑，没有多扣。只有注册送的 $0.1 也能跑：同一天试过，先拿到最新 45 条，1 小时内充值再跑同一条命令，接着取。

## 最近五条的典型表现，别直接取表头五行

2026 年 12 月 6 日，DataXAPI 的 `wechat_channels.users.videos.list` 返回 15 条作品，排在最前面的三条都发在 11 月，下面却有 12 月的新作。手里已有账号编号，取这一页花 $0.02。

把导出表按作品编号去重，再按 `published_at` 从新到旧排。前五条发布于 12 月 2 日至 5 日，点赞依次为 38、322、310、310、470。在表格里选这五格用 `MEDIAN` 算，得到 310 赞。要看同一周就先筛日期，不足五条标实际条数，不从上一周凑数。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号用户作品，$0.02 / 次
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# 微信视频号账号搜索，$0.06 / 次
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# 微信视频号作品详情，$0.02 / 次
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

# 微信视频号用户作品连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_channels.users.videos.list` 在 2026-10-17 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 《时空回响：云上的印加帝国》第8集·卡哈马卡的陷阱 仅仅一百六十… | 上… | 4 | 0 | 8 | 2026-10-17 04:01 |
| 《时空回响：云上的印加帝国》第7集·兄弟相残 瓦斯卡尔与阿塔瓦尔… | 上… | 17 | 0 | 20 | 2026-10-16 03:57 |
| 《时空回响：云上的印加帝国》第6集·神的惩罚 预言中长胡须的白人… | 上… | 20 | 0 | 22 | 2026-10-15 03:54 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](how-to-collect-wechat-channels-data.md)
- [微信视频号评论可以导出吗](export-wechat-channels-comments.md)
- [视频号数据怎么导出](export-wechat-channels-data.md)
- [公众号关联的视频号怎么查？同一家的公众号和视频号一起盯](wechat-official-account-linked-channels.md)
- [视频号数据怎么获取？](how-to-get-wechat-channels-data.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/export-wechat-channels-account-videos/
