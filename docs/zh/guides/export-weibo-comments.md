# 批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV

能，公开微博都行，不用登录微博。给一条微博的链接，一条命令一页页取评论，存成 CSV，带评论者、点赞数、回复数、时间和 IP 属地。一页最多 20 条，$0.002：实测 10 页 200 条花了 $0.02。微博开放平台的官方接口只返回授权用户自己的评论，取不了别人的。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-weibo-comments)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 一条命令

```bash
python3 export.py comments weibo https://m.weibo.cn/detail/5352434046339577 --pages 10 --out weibo --yes
```

```text
微博评论 10 次 × $0.002
大约 $0.02，最多 $0.02；预算 $1，到了就停。实际扣多少，跑完列出来。
https://m.weibo.cn/detail/5352434046339577 第 1 页：20 条
……
https://m.weibo.cn/detail/5352434046339577 第 10 页：20 条
weibo-评论.csv：200 条
这次扣费 $0.02
```

`weibo-评论.csv` 的前几行（评论者的名字这里不放）：

| 评论 | 赞 | 回复数 | 时间（UTC） | IP 属地 |
|---|---:|---:|---|---|
| 以少年赤诚之声唱响《奇迹》🇨🇳 致敬长征先辈的英勇无畏…… | 4715 | 70 | 2026-10-10 03:34:15 | 四川 |
| 山河铭记热血，歌声礼赞奇迹…… | 4019 | 40 | 2026-10-10 03:34:10 | 湖南 |
| 很喜欢《奇迹》里的叙事感，用音乐留存历史，传递永不褪色的初心。 | 3051 | 23 | 2026-10-10 03:34:23 | 河北 |

这 200 条里，IP 属地最多的是河南 28 条、广东 25 条、江苏 21 条、山东 21 条。

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## 一次导出很多条微博

把链接存成 `微博.txt`，一行一条，几条同时取：

```bash
python3 export.py comments weibo @微博.txt --pages 5 --out weibo --yes
```

不知道有哪些微博，先按关键词搜，再带上每条的第一页评论：

```bash
python3 export.py search weibo 新能源汽车 --pages 2 --comments 1 --out weibo --yes
```

## 按量算

| 要导出的 | 页数 | 花费 |
|---|---:|---:|
| 一条微博 1,000 条评论 | 50 | $0.10 |
| 50 条微博，每条前 100 条评论 | 250 | $0.50 |
| 10 个词各搜 2 页，每条带一页评论 | 约 220 | 约 $0.44 |

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`weibo.posts.comments.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo/posts/comments/list.md) | 一条微博的评论，一页最多 20 条 | $0.002 |
| [`weibo.comments.replies.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo/comments/replies/list.md) | 一条评论下的回复 | $0.002 |
| [`weibo.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo/posts/search.md) | 按关键词搜微博 | $0.002 |

自己写代码，直接请求：

```bash
curl "https://api.dataxapi.com/v1/weibo/posts/comments/list?id=5352434046339577&view=full" -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

下一页把返回里的 `page.next_cursor` 作为 `cursor` 传；IP 属地在 `view=full` 才有。

## 要知道的

- 有的页不满 20 条，后面照样能往下翻：我们另一次跑，第 2 页只有 1 条，第 3 页又是 20 条。
- 微博显示的评论总数包含回复和被折叠的，导出来的一级评论会比它少。
- 评论里有别人的名字和发言，发布或长期保存前，先看你所在地区的隐私规定。

## 出处

[微博开放平台 comments/show](https://open.weibo.com/wiki/2/comments/show)：接口说明写着只返回授权用户的评论。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [微博爬虫被拦怎么办](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/weibo-scraper-blocked.md) · [微博全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo.md)

DataXAPI 团队
