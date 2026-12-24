# 知乎文章转 Markdown：贴链接批量存成文件，不用登录

能。把知乎专栏文章的链接贴到命令后面，每篇存成一个 Markdown 文件，带标题、作者、日期和原文链接。一篇 $0.002，实测 3 篇花了 $0.006。一个作者的全部文章，先列出来再批量存：1 页列表加 20 篇正文约 $0.042。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-zhihu-markdown)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 贴链接，存成文件

```bash
python3 export.py articles https://zhuanlan.zhihu.com/p/626700443 https://zhuanlan.zhihu.com/p/521711978 https://zhuanlan.zhihu.com/p/431119887 --out 知乎 --yes
```

```text
知乎文章详情 3 次 × $0.002
大约 $0.006，最多 $0.006；预算 $1，到了就停。实际扣多少，跑完列出来。
知乎/：3 份
这次扣费 $0.006
```

```text
知乎/2021-11-09 谢谢你抽电子烟：一场瞄准年轻人的健康骗局.md
知乎/2022-05-30 买脱毛仪是在交智商税吗？.md
知乎/2023-05-08 面向开发者的ChatGPT提示工程课程翻译完结.md
```

打开其中一篇：

```markdown
---
title: "买脱毛仪是在交智商税吗？"
author: "丁香医生"
date: 2022-05-30
source: https://zhuanlan.zhihu.com/p/521711978
---

# 买脱毛仪是在交智商税吗？

关于脱毛仪是不是智商税的问题，大家有过不少讨论，支持脱毛仪是智商税的人中，有许多这样的想法：
入手之后以为一次到位，用了几次之后还是长，就丢到一边了！
```

链接多，存成 `链接.txt`，一行一个，写 `@链接.txt`。公众号文章的链接也能放在一起，一篇 $0.02。

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## 一个作者或一个专栏的全部文章

作者主页 `zhihu.com/people/` 后面那段是用户名，专栏地址 `zhuanlan.zhihu.com/` 后面那段是专栏编号：

```bash
npx dataxapi call zhihu.users.articles.list username=ding-xiang-yi-sheng --out 列表.json    # 一页约 20 篇
npx dataxapi call zhihu.columns.articles.list id=intelligentunit --out 列表.json
```

`列表.json` 里每条都有 `url`，挑出来存成 `链接.txt`，再跑上面的命令。列表里的正文只有开头，要全文得逐篇取。要下一页，加 `--pages 3 --max-spend 0.01`。

## 多少钱

| 要存的 | 花费 |
|---|---:|
| 100 篇，已有链接 | $0.20 |
| 一个作者 200 篇：10 页列表加正文 | $0.42 |

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`zhihu.articles.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/articles/get.md) | 一篇文章的全文、点赞、评论数和话题 | $0.002 |
| [`zhihu.users.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/users/articles/list.md) | 一个作者的文章列表 | $0.002 |
| [`zhihu.columns.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/columns/articles/list.md) | 一个专栏的文章列表 | $0.002 |
| [`zhihu.answers.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/answers/get.md) | 一个回答的全文 | $0.002 |

单个回答也能取全文：`npx dataxapi call zhihu.answers.get id=2430879961 view=full`，编号是链接里 `/answer/` 后面的数字。

## 要知道的

- 文件里是文字和分段，不带图片。图要紧的文章，留着原文链接。
- 只取公开能看到的内容。
- 文章归原作者，自己存着看、交给 AI 总结可以，别整篇转发。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [知乎爬虫取不到数据了怎么办](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/zhihu-scraper-not-working.md) · [知乎全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu.md)

DataXAPI 团队
