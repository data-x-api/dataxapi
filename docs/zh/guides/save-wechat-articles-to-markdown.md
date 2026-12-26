# 把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库

能。给公众号的原始编号，两条命令：第一条列出它最近的文章，第二条把每篇存成一个 Markdown 文件，带标题、作者、日期和原文链接。列一页 $0.02，实测一页列出 64 篇；取一篇正文 $0.02。100 篇约 $2.04。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-wechat-markdown)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 第一步：列出文章

```bash
python3 export.py posts wechat gh_13c97ab93ce8 --out 上博 --yes
```

`gh_` 开头的是公众号的原始编号。不知道就用 [`wechat.accounts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/accounts/search.md) 按名字查，一次 $0.02：`npx dataxapi call wechat.accounts.search query=上海博物馆`。

```text
gh_13c97ab93ce8 第 1 页：64 条
上博-内容.csv：64 条
这次扣费 $0.02
```

| 标题 | 发布时间（UTC） |
|---|---|
| “明月清风——赵朴初先生诞辰一百二十周年纪念展”今日在上博东馆开幕 | 2026-12-22 13:45:11 |
| 上海博物馆东馆延时开放及导赏直播活动公告（附五楼开放调整信息） | 2026-12-22 13:45:11 |
| 「世界树之声」美洲古代文明大展迎新奇妙夜 | 2026-12-22 13:45:11 |

不想全要，用 Excel 打开这张表，删掉不要的行再存回去。

## 第二步：每篇存成一个文件

```bash
python3 export.py articles @上博-内容.csv --out 上博文章 --budget 0.10          # 只报价
python3 export.py articles @上博-内容.csv --out 上博文章 --budget 0.10 --yes    # 先取 5 篇看看
```

```text
微信公众号文章详情 64 次 × $0.02
大约 $1.28，最多 $1.28；预算 $0.10，到了就停。实际扣多少，跑完列出来。
上博文章/：5 份
这次扣费 $0.1
预算 $0.10 用完，还有 59 处没取。把 --budget 调大，用同一条命令再跑，只取剩下的。
```

满意了把 `--budget` 改成 2 再跑一遍，只取剩下的 59 篇。文件夹里是这样的文件：

```text
2026-12-22 上海博物馆东馆延时开放及导赏直播活动公告（附五楼开放调整信息）.md
```

```markdown
---
title: "上海博物馆东馆延时开放及导赏直播活动公告（附五楼开放调整信息）"
author: "上海博物馆"
date: 2026-12-22
source: https://mp.weixin.qq.com/s?__biz=MzIyNjA4NDYyNQ==&mid=2652577959&idx=2&…
---

# 上海博物馆东馆延时开放及导赏直播活动公告（附五楼开放调整信息）

上海博物馆东馆延时开放及导赏直播活动公告尊敬的观众朋友：……
```

手上已经有链接，直接写链接就行，知乎文章也可以混在一起：

```bash
python3 export.py articles https://mp.weixin.qq.com/s/… https://zhuanlan.zhihu.com/p/521711978 --out 收藏 --yes
```

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## 放进知识库

| 放到哪 | 怎么放 |
|---|---|
| Obsidian | 把文件夹拖进仓库；开头那几行是属性，能按日期和作者筛 |
| ima | 导入原文链接：第一步的表里就有链接，ima 官方 Skill 的 `import_urls` 一次收 1 到 10 个，排版和图片由 ima 自己处理 |
| Dify、RAGFlow 这类知识库 | 新建知识库，批量上传这些 Markdown |
| Claude Code、Cursor | 直接在这个文件夹里打开，让它读 |

## 每天只取新文章

要连续更新一批号，从第一次列目录就用 [social-media-monitor 的公众号名单](https://github.com/data-x-api/social-media-monitor/blob/main/docs/wechat.md)。装好后，建一个 `news.txt`，首行写 `[公众号 账号]`，下面一行一个 `gh_` 编号。

```bash
social-media-monitor only-new --list news.txt --since 2026-12-20        # 先看最高花费
social-media-monitor only-new --list news.txt --since 2026-12-20 --yes  # 确认后运行，下次原样重跑
```

首次从最新取到指定日期（北京时间，含当天），交历史目录、定起点。下次照抄打印的命令才报新增。从第一页翻到上次首篇，或一篇发布更早、已经交过的文章。新 CSV 只列没交过的文章编号、标题、发布时间、公众号编号和链接。没接上的号会点名，按提示补页，再看报价。

每次都要付列表费，10 个已知编号各一页是 $0.20，多翻一页再加 $0.02。要正文，把这次 CSV 的路径放在第二步的 `@` 后，换一个新的 `--out`，正文另计。要推到飞书或变成 RSS，见[订阅一批公众号，转成 RSS](wechat-to-rss-and-feishu.md)。

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md) | 一个公众号发过的文章，从新到旧 | $0.02 |
| [`wechat_mp.articles.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/articles/get.md) | 一篇文章的正文 | $0.02 |
| [`wechat.accounts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/accounts/search.md) | 按名字查公众号的原始编号 | $0.02 |

## 要知道的

- 正文是纯文字，不带图片，段落会连在一起。给 AI 读、做检索够用；要原样排版，用原文链接。
- 已删除的文章取不到，脚本会列出来。
- 文章归原作者，留着自己看和分析可以，别整篇转发。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [公众号历史文章怎么导出](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/export-wechat-history-articles.md) · [公众号全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp.md)

DataXAPI 团队
