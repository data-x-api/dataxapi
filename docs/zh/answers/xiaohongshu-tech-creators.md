# 小红书数码博主怎么批量筛

1 次搜索一页 20 位：xiaohongshu.pgy.creators.search 传 category=科技数码（或“移动数码”“玩机攻略”）、industry=electronics、粉丝和报价范围，$0.04 一页；“数码”不是蒲公英的类目名，填了会回 400。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 数码能用哪些值？

类目 `category`：科技数码、移动数码、玩机攻略、数码科技其他。擅长内容 `feature_tag` 常配 测评、开箱、教程。人设 `persona` 有 数码爱好者、程序员、工程师。近期合作行业 `industry=electronics`（3C 及电器）。主做视频的加 `type=video`，这时 `rate_min`、`rate_max`、`cpm_min`、`cpm_max` 都按视频笔记算。

## 筛完还要看什么？

`xiaohongshu.pgy.creators.notes.list` 传 `tab=sponsored` 看他接过哪些品牌，避开刚接过竞品的；`xiaohongshu.pgy.creators.audience.get` 看粉丝性别和年龄，各 $0.04 一次。失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在蒲公英找科技数码类、主做视频、粉丝 5 万到 50 万、近期合作过 3C 的博主，取 50 位，列出视频报价、粉丝男女比例和最近合作的品牌”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search 'category=科技数码' 'view=full'

# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主粉丝画像，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search 'category=科技数码' 'view=full' --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [蒲公英博主怎么批量导出](export-xiaohongshu-pgy-creators.md)
- [小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查](xiaohongshu-note-traffic-sources.md)
- [蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [小红书博主全部笔记怎么导出 Excel](export-xiaohongshu-creator-notes-excel.md)
- [怎么看一个小红书博主每天的涨粉、掉粉？](xiaohongshu-creator-follower-growth.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-tech-creators/
