# 一个脚本导出 15 个平台的公开数据 / Export public data from 15 platforms

搜索结果带评论、一条内容的评论、一个账号的作品、公众号和知乎文章（存成 Markdown）、YouTube 字幕（txt 和 srt）、B 站弹幕、抖音商品的价格和销量、抖音和亚马逊的商品评价、视频号直播回放。不登录任何平台，不用 Cookie；先报价，再调用；中断了接着取。

Search results with comments, a post's comments, an account's posts, articles as Markdown, YouTube transcripts as txt and srt, Bilibili danmaku, product prices, units sold and reviews. No platform login. It states the cost first, stops at your budget and picks up where it left off.

## 运行 / Run

只用 Python 标准库，3.9 以上。[Key](https://dataxapi.com/zh/console/keys/?ref=gh-export) 放进环境变量 `DATAXAPI_API_KEY`。 / Standard library only, Python 3.9+. Put your [key](https://dataxapi.com/console/keys/?ref=gh-export) in `DATAXAPI_API_KEY`.

```sh
python3 export.py search xiaohongshu 露营桌 --comments 1          # 只报价 / states the cost
python3 export.py search xiaohongshu 露营桌 --comments 1 --yes    # 真跑 / runs it
python3 export.py comments weibo 5352434046339577 --pages 10 --yes
python3 export.py posts wechat gh_13c97ab93ce8 --out acct --yes
python3 export.py articles @acct-内容.csv --out articles --yes
python3 export.py transcripts youtube @TED --yes
python3 export.py danmaku BV1ECeJ65EZS --yes
python3 export.py products 露营桌 --yes
python3 export.py reviews douyin 3831536334971994485 --filter negative --yes
python3 export.py replays 央视新闻 --yes
```

## 实跑结果 / Results

2026-12-25：

| 做什么 / Task | 取到 / Got | 花费 / Charged |
|---|---|---:|
| 小红书搜一个词，每篇带一页评论 / Xiaohongshu search with comments | 20 + 161 | $0.42 |
| B 站搜一个词，每个视频带一页评论 / Bilibili search with comments | 20 + 121 | $0.04 |
| TikTok 搜一个词，每个视频带一页评论 / TikTok search with comments | 30 + 382 | $0.062 |
| 一条微博的 10 页评论 / 10 pages of comments of one Weibo post | 200 | $0.02 |
| 一个 YouTube 频道最近 30 个视频加 1 个单独的 / YouTube transcripts | 31 | $0.064 |
| 3 个 B 站视频的弹幕 / Danmaku of 3 Bilibili videos | 3,692 | $0.012 |
| 抖音商城一页商品，带销量 / Douyin products with units sold | 10 | $0.275 |
| 视频号“央视新闻”的直播回放 / Live replays of a Channels account | 60 | $0.08 |

取到的每一页记在 `<--out>.jsonl`，表和文件都从它生成；断了用同一条命令再跑，取过的页不再付费。 / Every page is kept in `<--out>.jsonl` and the tables are rebuilt from it; run the same command again after a break and no page is paid for twice.

每一种的中文教程见[按任务找教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/README.md)。
