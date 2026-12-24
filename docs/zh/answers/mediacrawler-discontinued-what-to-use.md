# MediaCrawler 停更删库了，用什么代替？小红书、抖音、B 站、微博一条命令搜内容带评论

MediaCrawler 的作者在 2026 年 12 月宣布永久停止维护，仓库已归档，代码全部删除，只留下公告；本机的旧副本不会再有修复。要继续按关键词取笔记、视频和评论，可以换成数据接口：不用扫码登录、不用 Cookie 和代理，下面一条命令搜一个词，再把每条内容的评论一起取下来，存成两张表。实测小红书搜 20 篇笔记加 161 条评论花了 $0.42，B 站搜 20 个视频加 121 条评论花了 $0.04。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-answer-mediacrawler)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 搜内容，连评论一起

```bash
python3 export.py search xiaohongshu 露营桌 --comments 1                                # 只报价
python3 export.py search xiaohongshu 露营桌 --comments 1 --budget 0.45 --out xhs --yes  # 真跑
python3 export.py search bilibili 露营桌 --comments 1 --out bs --yes                     # 换个平台，表格一模一样
```

2026-12-25 实际运行（中间省略）：

```text
小红书笔记搜索 1 次 × $0.02，小红书笔记评论 20 次 × $0.02
大约 $0.42，最多 $0.42；预算 $0.45，到了就停。实际扣多少，跑完列出来。
露营桌 第 1 页：20 条
6ab51bf5000000000a01c448 第 1 页：3 条
……
xhs-内容.csv：20 条
xhs-评论.csv：161 条
这次扣费 $0.42
```

`xhs-内容.csv`，按评论数排：

| 标题 | 赞 | 评论 | 收藏 | 发布时间 |
|---|---:|---:|---:|---|
| 迪卡侬露营桌到了 | 424 | 97 | 208 | 2026-04-09 |
| 我这是雪峰上瘾症状初期表现了吧 | 105 | 82 | 54 | 2026-05-11 |
| 这是转为轻量化打造的：鱼头桌 | 358 | 51 | 200 | 2026-06-19 |

几个词一起搜，直接往后写，或把词放进文件，写 `@词表.txt`。每个平台导出的列都一样：编号、链接、类型、标题、正文、作者、发布时间、赞、评论、分享、收藏、播放，平台没有的留空。

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## MediaCrawler 的功能，现在对应什么

| MediaCrawler 里的用法 | 换成 |
|---|---|
| `--type search` 关键词搜索 | `python3 export.py search <平台> 关键词` |
| `--type detail` 指定帖子的评论 | `python3 export.py comments <平台> 链接或编号`，知乎写回答的链接 |
| `--type creator` 创作者主页 | `python3 export.py posts <平台> 账号编号`，小红书、抖音也收主页链接 |
| 二级评论 | 各平台的评论回复接口，如 [`xiaohongshu.comments.replies.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/comments/replies/list.md) |
| 登录：扫码、Cookie、手机号 | 不需要，只要一把 Key |
| 平台：小红书、抖音、快手、B 站、微博、知乎 | 都有，另有公众号、视频号、TikTok、YouTube、X、Reddit 等 |
| 贴吧 | [搜索](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/tieba/posts/search.md) |

## 一次多少钱

一次就是一页，每个平台一页给多少条不一样。最后两列是 2026-12-25 用上面的命令搜“露营桌”、每条带一页评论的实际结果。

| 平台 | 搜索一页 | 评论一页 | 实际取到 | 实际扣费 |
|---|---|---|---|---:|
| 小红书 | $0.02，20 篇 | $0.02，约 10 条，最多 20 | 20 篇，161 条评论 | $0.42 |
| 抖音 | $0.02，约 8 个，最多 20 | $0.002，20 条 | 7 个，84 条评论 | $0.034 |
| 快手 | $0.02，约 10 个，最多 20 | $0.002，最多 40 条 | 10 个，118 条评论 | $0.04 |
| B 站 | $0.002，20 个 | $0.002，20 条 | 20 个，121 条评论 | $0.04 |
| 知乎 | $0.002，约 18 个，最多 20 | $0.002，约 10 条，最多 20 | 18 个回答，62 条评论 | $0.012 |
| 微博 | $0.002，约 10 条，最多 20 | $0.002，20 条 | | 约 $0.022 |

失败不扣费，没有月费。

## 出处

[MediaCrawler 仓库的停更公告](https://github.com/NanmiCoder/MediaCrawler)，2026-12-25 读取：公告写明停止全部功能的开发、更新、维护和代码分发，历史代码已删除，原因是收到相关平台的合规通知；作者不支持另建公开仓库或公开 Fork。仓库状态为已归档，当时有 71,778 个星标。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [小红书报 461 是什么意思](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/xiaohongshu-461-status-code.md) · [小红书全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu.md)

DataXAPI 团队
