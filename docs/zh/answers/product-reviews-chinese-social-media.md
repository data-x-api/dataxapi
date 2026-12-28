# 用户口碑怎么批量取？小红书、抖音评论和电商评价

口碑在三个地方：小红书笔记和评论、抖音视频评论、小红书商城的买家评价。DataXAPI 一把 Key 都能取：小红书评论一页 $0.02，抖音评论一页 $0.002，商品评价一页 $0.02，取回来交给 AI 归类就行。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页小红书商城的商品：标题、现价和原价（人民币）、已售件数、图片、店铺 | [`xiaohongshu.shop.products.search`](../apis/xiaohongshu/shop/products/search.md) | $0.02 / 次 |
| 按商品编号取小红书商城这件商品排在最前的一页买家评价：正文、评分、买的规格、晒图、点赞数 | [`xiaohongshu.shop.products.reviews.list`](../apis/xiaohongshu/shop/products/reviews/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 从哪里取、用哪个接口？

按产品词先搜内容或商品，再取评论或评价。

| 来源 | 先搜 | 再取 |
| --- | --- | --- |
| 小红书笔记 | `xiaohongshu.notes.search` | `xiaohongshu.notes.comments.list` |
| 抖音视频 | `douyin.videos.search` | `douyin.videos.comments.list` |
| 小红书商城 | `xiaohongshu.shop.products.search` | `xiaohongshu.shop.products.reviews.list`：评分、规格、晒图 |

## 一个产品取多少、花多少？

小红书搜 1 页、20 篇笔记各 1 页评论，$0.42；抖音搜 1 页、20 条视频各 2 页评论，$0.1；商城搜 1 页、5 件商品各 1 页评价，$0.12。共 $0.64，约 1,000 条原话。失败不收费。

## 取回来怎么分析？

接进 Claude 或 ChatGPT 后直接说：“取小红书和抖音上关于某产品的评论，按‘效果、价格、包装、售后’归类，每类挑 3 条原话。”

## 做一轮能回查的口碑研究：先定下的规则

一轮研究要别人能复查，先把四样写下来再取数：中文搜索词和它的英文叫法、时间窗、怎么选样、哪些行不算。下表是 DataXAPI 2026-12-15 在小红书上自测的一轮（第一轮，从关键词起）照实的写法：前四行的规则是取数前定死的，其中“结果”是照规则执行后看到的；最后一行“不算的行”是取回后人工归类的。你做自己的研究，最好连归类规则也写在取数之前。

搜索词用中文用户自己的叫法，英文只作对照，不拿英文去搜。规则写在取数之前，不等看了结果再改；改了规则就算新的一轮，重新取。

| 规则 | 那一轮怎么定的 |
| --- | --- |
| 搜索词和英文叫法 | “通勤双肩包” = commuter backpack；选样时标题或正文要含“双肩包”（backpack）或“通勤”（commute） |
| 时间窗 | 取数那一刻已有的内容，不另设发布日期范围；这条路径在 2026-12-15 09:34–09:37（UTC+8）取数。结果：样本里评论发于 2026-03-17 到 2026-12-09 |
| 选笔记 | 事先单独按相关度搜 1 页，按返回顺序取前 3 篇笔记编号为 24 位、标题或正文含上面的词、显示评论数不少于 40 的，存下链接；这一轮重新按关键词搜。结果：第 1 页找回了这 3 篇 |
| 选评论 | 一级评论按最热排，每篇第 1 页，有下一页再取最多 2 页；每篇在最先出现、显示有回复的那条下补回复，最多 2 页 |
| 不算的行（取回后人工归类） | 说博主长相、穿搭的，只有表情、地名或 @ 好友的；索取购买链接的单独计数，不算反馈；说不清在说包还是说人的标为不明 |

## 口碑表长什么样，这一轮花了多少

每行一条评论，分栏写原文节选、英文译文、主题、原帖关联、看法不同的评论、缺失或排除的原因。原帖关联写笔记和评论的编号，回复连到它的一级评论和直接回复对象；下表把编号换成了 DataXAPI 2026-12-15 小红书自测脱敏样表里的别名，你自己的表要保留原始编号，才能回到原帖核对。长评论只摘几个字，短评论原样照录；不放昵称、编号和链接。

DataXAPI 2026-12-15 小红书自测的第一轮、从关键词“通勤双肩包”起的这条路径，得到 119 条合格评论（有编号、正文、时间、能连回原笔记）。按本次人工归类：46 条计入产品相关讨论，17 条是索取链接，53 条是博主相关和其他非产品内容（含纯表情、地名、@ 好友），1 条说不清对象，2 条只是道谢或回个“OK”。其中一篇笔记的 44 条评论没有一条计入产品反馈：搜索词排得上，不等于评论区在谈产品。

这条路径（DataXAPI 2026-12-15 小红书自测，第一轮从关键词起）按当天公开价每次 $0.02：搜索 1 页 $0.02，3 篇正文 $0.06，一级评论 8 页 $0.16，3 条一级评论下的回复各 1 页 $0.06，计费 15 次、共 $0.3，失败不收费；事先选样那一次搜索另计 $0.02，不在其内。合到每千条合格评论是 $2.52，只算计入产品讨论的 46 条是每千条约 $6.52。

DataXAPI 2026-12-15 这一轮只有 3 篇小红书笔记，是小样，用来看评论者在说什么、怎么说，不代表市场份额，也不代表评论的整体比例。这里只验过小红书，换到别的平台要单独跑一轮再下结论。

| 原文节选 | 英文译文 | 主题 | 原帖关联 | 看法不同 | 缺失或排除 |
| --- | --- | --- | --- | --- | --- |
| 能装下15.6英寸的电脑吗 | Can it fit a 15.6-inch laptop? | 装电脑 | 笔记1 · 一级 评论2 | — | 显示 6 条回复，样本取到 5 条 |
| 能 | Yes. | 装电脑 | 笔记1 · 回复 评论79 → 评论2 | 评论81（看电脑类型） | — |
| 长度能放下但是宽度放不下 | Fits lengthwise but not in width [said of a 15.6-inch gaming laptop] | 装电脑 | 笔记1 · 回复 评论81 → 评论2 | 评论79（看电脑类型） | — |
| 质感真的超出预期 | The feel really beats expectations | 外观与质感 | 笔记3 · 一级 评论36 | 评论65 | — |
| 太丑了吧... | Way too ugly... | 外观与质感 | 笔记3 · 一级 评论65 | 评论36 | — |
| 拉链很容易坏 | The zip breaks easily | 做工 | 笔记3 · 一级 评论39 | — | — |
| 还是蛮实用的。就是雨伞都没地方放。 | Quite practical. Just nowhere to put an umbrella. | 口袋 | 笔记3 · 一级 评论68 | — | — |
| 求链接 | Link, please | 索取链接（汇总） | 笔记1 · 17 条一级评论 | — | 单独计数，不算反馈 |
| 很好看 | Looks great | — | 笔记3 · 一级 评论111 | — | 说包还是说人不明 |
| — | — | — | 笔记2 · 44 条评论（汇总） | — | 都没计入产品反馈：说博主、表情、地名等 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [BettaFish 没有数据怎么办：怎么接小红书、抖音的公开数据](bettafish-data-source.md)
- [小红书 Skill、抖音 Skill 怎么接](xiaohongshu-douyin-skill.md)
- [小红书选品怎么查：哪些单品卖得好、买家怎么说](xiaohongshu-product-research.md)
- [千问办公怎么查小红书、抖音、公众号的数据？加一个连接器](qwenwork-social-media-data.md)
- [给 AI agent 用的社媒数据 MCP 有哪些？WorkBuddy、豆包、千问办公、扣子、Dify 都能接的那种](social-media-data-mcp-for-ai-agents.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/product-reviews-chinese-social-media/
