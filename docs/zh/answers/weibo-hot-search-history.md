# 怎么查以前某一天的微博热搜？历史榜单免费下载，也能查一个话题哪天上过榜

微博自己只给此刻的热搜，不给往日的。2026-10-17 以后的，可以在公开存档里按日期查：微博、抖音、知乎、B 站、快手五个榜，每天一份，免费下载 CSV，不用注册、不用 Key。装了 uv 的一条命令：`uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 微博 2026-12-24`。

核对日期：2026-12-25。

## 三种查法

| 想要的 | 怎么做 |
|---|---|
| 某一天的整张榜 | `uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 微博 2026-12-24` |
| 一个话题哪几天上过榜、最高第几 | `uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 微博 --search 考研`；把“微博”换成“全部”，五个榜一起查 |
| 一段时间存成 Excel 表 | `uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 全部 --from 2026-12-18 --csv 一周.csv` |

不想装东西，直接下载一个月的文件：[微博 2026 年 12 月](https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/weibo/2026-12.csv)。其他平台把网址里的 `weibo` 换成 `douyin`、`zhihu`、`bilibili`、`kuaishou`，月份换成要的。全部文件在 [hot-search-archive](https://github.com/data-x-api/hot-search-archive)。

`--search 考研` 真跑的结果（节选）：

```text
微博热搜
2026-12-07  最高第  9  年前出考研成绩  热度 454344  15:58
2026-12-12  最高第 35  六级阅读 比考研难  热度 206178  20:00
2026-12-19  最高第  1  考研政治  热度 3176170  11:57–20:00
2026-12-19  最高第  1  考研  热度 1090840  08:05–16:05
```

## 每条记了什么

日期、话题、那天读到的最高名次、最高热度、第一次和最后一次在榜的时间、读到几次。时间都是北京时间。

每 4 小时读一次榜，两次之间上去又下来的可能没记到，真实的最高点也可能更高。2026-12-02 及以前每天只存一张。

## 要更密的记录，自己存

用接口定时取现在的榜，想多密就多密。微博一次一整张约 50 条，$0.002；每小时一次，一个月约 $1.44。

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`weibo.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo/trends/list.md) | 微博热搜榜 | $0.002 |
| [`douyin.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/trends/list.md) | 抖音热榜，另有音乐、热词等榜 | $0.002 |
| [`zhihu.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/trends/list.md) | 知乎热榜 | $0.002 |
| [`bilibili.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/trends/list.md) | B 站热搜 | $0.002 |
| [`kuaishou.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/kuaishou/trends/list.md) | 快手热榜 | $0.002 |

几个榜合成一张表、每天自动跑的脚本：[热榜存成一张表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/hot-lists-to-one-table.md)。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-answer-weibo-history)建，免费试用最多 333 次，出错不收费。

## 常见问题

**2026-10-17 以前的呢？** 这份存档没有。

**能看一个词每天有多热，不只看上没上榜吗？** 那是指数，不是热搜：抖音用[巨量算数关键词指数](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-keyword-trends.md)，按天给出搜索指数。

**能用在论文和报道里吗？** 能，注明出处、网址和访问日期。

DataXAPI 团队
