# 查一个视频号的直播回放：标题、时长、点赞和转发，导出成表

能，公开的回放都行，不用登录视频号助手。给视频号的完整名字，一条命令把它最近的直播回放列成表：标题、开播时间、时长、点赞、评论、转发、收藏。第一次查名字 $0.06，列回放 $0.02：实测“央视新闻”一次拿到 60 场，花了 $0.08；以后直接用编号，一次 $0.02。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-channels-replays)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 一条命令

```bash
python3 export.py replays 央视新闻 --out live --yes
```

```text
微信视频号直播回放 1 次 × $0.02，微信视频号账号搜索 1 次 × $0.06
大约 $0.08，最多 $0.08；预算 $1，到了就停。实际扣多少，跑完列出来。
央视新闻 第 1 页：60 条
live-直播回放.csv：60 条
这次扣费 $0.08
```

| 标题 | 开播时间（UTC） | 时长（秒） | 赞 | 转发 |
|---|---|---:|---:|---:|
| 国新办举行中外记者见面会 | 2026-12-23 08:36:21 | 5775 | 36 | 42 |
| 读懂孩子藏起来的情绪 | 2026-12-19 14:55:30 | 6942 | 369 | 2352 |
| 新鲜美食洁净安心 家电焕新年味浓 | 2026-12-19 12:00:43 | 7278 | 15 | 38 |

按转发排一下：这 60 场里最多的是 11 月 22 日的“读懂体检单上的‘肺结节’”，转发 4,138 次；60 场的中位数是 127 次。前三名都是健康科普。

名字要和视频号上写的一字不差，差一个字脚本会说没找到。几个号一起查，往后接着写。

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## 拿来做什么

- 看同行多久播一次、每场多长、哪场转发多，挑出值得回看的。
- 每周跑一次，换个 `--out`，看新开了哪几场。10 个号每周查一次，一个月约 $0.8（用编号，不用每次查名字）。

编号是 `v2_` 开头、`@finder` 结尾的一长串，第一次查完记在 `live.jsonl` 里，下次直接用：

```bash
python3 export.py replays 'v2_060000231003b20faec8c7e78d10cad5c60ce835b07750c30d46f2375d2e2b76d9fd609427c4@finder' --out live2 --yes
```

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`wechat_channels.users.live_replays.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_channels/users/live_replays/list.md) | 一个视频号的直播回放，一次最多约 60 场 | $0.02 |
| [`wechat_channels.users.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_channels/users/search.md) | 按名字查视频号编号 | $0.06 |
| [`wechat_channels.users.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_channels/users/videos/list.md) | 一个视频号发过的视频 | $0.02 |

## 要知道的

- 数字是回放这条视频的点赞和转发，不是直播当时的观看人数；场观、成交只有主播自己的后台有。
- 只列主播公开了回放的场次，没开回放的看不到。
- 没有回放的号和不存在的号，返回的都是空表。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [视频号数据怎么导出](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/export-wechat-channels-data.md) · [视频号全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_channels.md)

DataXAPI 团队
