# 不会写代码，怎么选抖音、小红书采集工具？

只想拿一张表，在网页粘贴链接就能免费导出评论、作品或笔记，不用注册，也不用登录你自己的抖音、小红书账号。要把几条视频的评论合在一起，可以让 WorkBuddy 等 AI 助手先报价再整理。DataXAPI 这里用到的接口一次 $0.002 起，失败不收费；别家的情况核对于 2026-12-27，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 给一条抖音视频的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题等 | [`douyin.videos.transcript.get`](../apis/douyin/videos/transcript/get.md) | $0.002 / 次，另加 $0.0038 / 分钟 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 想导出评论、视频文案，还是博主笔记？

**想把公开评论批量存成表**，复制视频或笔记链接，打开[抖音评论](https://dataxapi.com/zh/tools/douyin-comment-export/?ref=gh-answers)或[小红书评论](https://dataxapi.com/zh/tools/xiaohongshu-comment-export/?ref=gh-answers)，粘贴链接后点「免费导出」→「下载 CSV」。用 Excel 或 WPS 打开就能筛选。抖音每条视频最多免费导 100 条，小红书每篇笔记最多 20 条。

**想批量提取抖音博主的文案**，要发布时配的文字，把主页链接贴到[抖音作品导出](https://dataxapi.com/zh/tools/douyin-creator-videos-export/?ref=gh-answers)，免费取最近 40 条，看「文案」列。要视频里说的话，得在[浏览器插件](https://dataxapi.com/zh/tools/browser-extension/?ref=gh-answers)里勾选视频转文字，另计费用。

**想按小红书昵称或 ID 采集笔记**，先在小红书搜到本人，复制主页到[博主笔记导出](https://dataxapi.com/zh/tools/xiaohongshu-creator-notes-export/?ref=gh-answers)，免费取最近 20 条。要每篇全文，得再读笔记详情，主页表里只放正文前 100 字。

**有几条链接想合成一张表**，可以[把 DataXAPI 接到 AI 助手](https://dataxapi.com/zh/mcp/?ref=gh-answers)，让它先算钱，确认后再采。

## 抖音评论怎么批量导出？多条视频能放在一起吗？

一条视频贴一次链接就能取多行评论。超过免费条数，登录后可以按页付费继续导。免费表每行是一条直接写给视频的评论。拿下面的样表来说，第一行「回复」写着 1，表里只给了数量。想读那条回复的原文，就用支持二级评论的工具，并选上回复。

连续采集多条视频，可以把视频链接一起发给接了 DataXAPI 的 AI 助手，让它逐条取评论、合成一张表。每条视频单独翻页，每页最多 20 条，$0.002 一页。也可以用支持自动切换视频的插件。合并分析前，先检查表里有没有「视频链接」或「视频 ID」。如果缺这列，合并前就给每张表补上原视频链接。否则，看到十几条「多少钱」，你也不知道问的是哪件商品。

下面是 2026 年 12 月 27 日在 DataXAPI 网页下载的 CSV 行数，表头不算。点第一列就能换自己的链接试。不用注册，也不用登录对应平台。每种工具每天免费 3 次，按网络地址计算。24 小时内同一链接有现成结果时会标出时间，再取不占次数。

| 我要导出 | 复制哪个链接 | 每次免费上限 | 这次拿到 |
| --- | --- | --- | --- |
| [抖音评论](https://dataxapi.com/zh/tools/douyin-comment-export/?ref=gh-answers) | 视频 | 100 条 | 两条视频分别 80、99 条 |
| [B 站评论](https://dataxapi.com/zh/tools/bilibili-comment-export/?ref=gh-answers) | 视频 | 100 条 | 99 条 |
| [微博评论](https://dataxapi.com/zh/tools/weibo-comment-export/?ref=gh-answers) | 单条微博 | 100 条 | 100 条 |
| [小红书评论](https://dataxapi.com/zh/tools/xiaohongshu-comment-export/?ref=gh-answers) | 单篇笔记 | 第一页，最多 20 条 | 15 条 |
| [抖音作品和文案](https://dataxapi.com/zh/tools/douyin-creator-videos-export/?ref=gh-answers) | 博主主页 | 40 条，含置顶 | 40 条 |
| [小红书笔记](https://dataxapi.com/zh/tools/xiaohongshu-creator-notes-export/?ref=gh-answers) | 博主主页 | 20 条 | 20 条 |

## 不写代码，怎么让 WorkBuddy 帮我采评论？

登录 DataXAPI，打开[AI 助手接入页](https://dataxapi.com/zh/mcp/?ref=gh-answers)，选 WorkBuddy，按提示复制专用配置。打开 WorkBuddy 的「插件 → MCP 服务器 → 配置 MCP」，添加 DataXAPI。已有其他服务就只添加这一项。配置里有密钥，请勿分享。重启并启用后，先发一句「用 DataXAPI 免费查余额」确认接通。

把视频链接贴在这句话后面发给助手。

**把这几条抖音视频的评论导成表，先告诉我多少钱。每条只取第一页一级评论，不要回复。等我确认后再查，合成一份 CSV，保留视频链接、评论、时间和点赞数。**

举例算费用。3 条视频各查 1 页，共 3 页，最多 60 条评论。按[抖音评论](../apis/douyin/videos/comments/list.md)每页 $0.002 算，DataXAPI 费用为 $0.006。如果还要回复或更多页，让助手重新算过再查。

## 抖音博主的全部视频文案，能一键提取吗？

先看一条就能分清。我们导出的作品表里，一条视频长 365 秒，「文案」列写的是「谁能拒绝深夜失眠时，刷上一集解压的荒野建造！」和几个话题标签。做标题分析，表里的文字就够了。想研究这 6 分钟里博主怎么讲解，就要拿到口播逐字稿。

用 [DataXAPI 插件](https://chromewebstore.google.com/detail/hidghoionnllpfbhhhjekfkoelbkfmjm?hl=zh-CN)，在电脑上打开博主主页，点插件图标，登录 DataXAPI，选好条数，点「导出作品」下的「开始」，再到「勾选视频转文字」选中需要的视频，看过费用后点「开始转文字」。[抖音转文字](https://dataxapi.com/zh/tools/browser-extension/?ref=gh-answers)每条 $0.002，每分钟另加 $0.0038，作品列表另计。

作品列表一次最多选 5,000 条，能取到多少取决于主页实际可见的作品。要核对有没有漏转，按作品链接比对两张表，单独标出图文和没有口播的视频。

## 只有小红书号或昵称，怎么拿到一个账号的所有笔记？

在小红书搜昵称或小红书号，核对头像、简介和最近一篇笔记，进入主页，点分享里的「复制链接」。如果手上已有主页网址中 `/user/profile/` 后的 24 位账号编号，也能直接填进[笔记导出页](https://dataxapi.com/zh/tools/xiaohongshu-creator-notes-export/?ref=gh-answers)。

**想看选题和互动**，先导最近 20 条，按「收藏」从高到低排。要往前找，点「导出更多」，单次最多选 3,000 条。要核对是否覆盖某个月，按发布时间排序，看最早一条有没有到月初。再用原主页核对几篇日期相隔较远的笔记。

**想保存每篇全文**，先看工具需要哪种链接。把每篇笔记的分享链接发给接了 DataXAPI 的 AI 助手，让它逐篇读取[笔记详情](../apis/xiaohongshu/notes/get.md)，按标题、全文和原链接整理成表，每篇 $0.02。从主页查笔记列表另计。社媒虾的会员功能可以从主页列表批量补正文。小红书采集助手（一键导出 Excel）接收多篇笔记链接，每行一条。在原主页挑一篇超过 100 字的笔记，拿详情导出的最后一句和原文对一遍，再批量处理。两款工具的原页和费用见下表。

## 视频评论表长什么样？

**抖音视频评论表**。这份表有 80 条一级评论，页面标明为当天 14:23 的已有结果。以下是前三行，昵称已替换，时间为北京时间。两条评论都提到设计师，但文字和发表时间不同，统计时要分别保留。

| 昵称 | 评论 | 发表时间 | 赞 | 回复 |
| --- | --- | --- | --- | --- |
| 用户 A | 设计师：终于有人能懂我设计的意义[比心] | 10 月 10 日 15:45 | 11,391 | 1 |
| 用户 B | 此时的设计师：你看，终于有人能懂我设计的意义[比心] | 10 月 10 日 15:44 | 2,984 | 1 |
| 用户 C | 这束光！赋予了灵魂[赞] | 10 月 10 日 15:44 | 928 | 1 |

## 小红书账号的笔记表长什么样？

**小红书博主笔记表**。一家球鞋店的 20 篇笔记，账号名已隐去。这里选了最新三篇和收藏最多的一篇。只看最新三篇，就会漏掉 11 月 5 日那篇。

| 发布日期 | 笔记标题 | 赞 | 收藏 | 分享 |
| --- | --- | --- | --- | --- |
| 11 月 25 日 | 🐇淡颜天菜｜温柔系鸳鸯AF1太绝了 | 6 | 2 | 0 |
| 11 月 24 日 | 🧁温柔暴击｜奶fufu粉内里空军一号💫 | 4 | 1 | 0 |
| 11 月 23 日 | 🐚复古奶银拼色｜秋冬自带氛围感神鞋 | 7 | 0 | 0 |
| 11 月 5 日 | 🍂奶白深棕空军｜秋日氛围感直接 | 13 | 6 | 1 |

## 抖音、小红书采集软件怎么选？六种办法对比

只拿一张表，先用网页。想合并几份结果或按问题分类，可以让 AI 助手处理。要边看边选，用插件。需要重复同一套步骤，可以在桌面软件里设好流程。团队已有脚本或每天要更新自己的报表，再考虑脚本或接口。下表按具体产品对比，价格和用量核对于 2026 年 12 月 27 日。

| 办法 | 账号要求 | 能取多少、花多少 | 哪些情况不合适 |
| --- | --- | --- | --- |
| 网页免费导出 | 这六项都不用注册或登录平台 | 0 元，按项目每次最多 20、40 或 100 条 | 每天要自动更新很多链接 |
| [AI 助手（如 WorkBuddy）](https://dataxapi.com/zh/mcp/?ref=gh-answers) | 用自己的 AI 助手和 DataXAPI 账号，按接入页配置 MCP，无需登录抖音 | 抖音评论每页最多 20 条，$0.002 一页。助手本身的费用另看所用服务 | 助手不能接 MCP，或只要一条链接的免费表 |
| [DataXAPI 插件](https://dataxapi.com/zh/tools/browser-extension/?ref=gh-answers) | 要 DataXAPI 账号，无需登录目标平台 | 抖音作品一次最多选 5,000 条，100 条约 $0.01。转文字每条 $0.002，每分钟另加 $0.0038 | 只用手机，或电脑不允许装扩展 |
| [八爪鱼桌面采集器](https://www.bazhuayu.com/plan) | [需注册登录](https://www.bazhuayu.com/download)，平台登录看具体网页 | 免费版手动导出，每月上限 5 万条。个人版页面显示优惠价 ¥49/月或 ¥499/年 | 不方便安装客户端或配置采集步骤。月额度也不代表某个网站能取到这么多 |
| [bili-dl 现成脚本](https://github.com/Echoziness/bili-dl) | 本地运行，无需注册工具账号。支持 B 站扫码登录，是否必需官网没写 | 免费。[评论导出](https://github.com/Echoziness/bili-dl/blob/main/docs/usage.md)默认最多 200 条主评论，开启回复后每条默认最多 20 条回复 | 不能运行命令，或只想直接打开 Excel。评论文件是 JSON |
| [DataXAPI 抖音评论接口](../apis/douyin/videos/comments/list.md) | 注册后用密钥，无需抖音账号 | 每页最多 20 条，每页 $0.002 | 只查一次，没人把结果接进表格或设置定时任务 |

## 只多查这一次，要付多少钱？

在免费结果下点「导出全部」或「导出更多」，登录 DataXAPI，选条数和花费上限，确认后按页从余额里扣。[无需包月，最低充值 $10，余额不过期](https://dataxapi.com/zh/pricing/?ref=gh-answers)。

例如，想查一个小红书账号的 100 篇笔记列表，每页约 20 篇，按 5 页算是 5 × $0.02 = **$0.1**。从第一页算起，含免费预览过的笔记。换成 100 条小红书评论，每页约 10 条，按 10 页算约 **$0.2**。抖音、B 站和微博评论每页约 20 条，按各取 5 页算，每个平台约 **$0.01**。实际按取到的页数计。

## 还有哪些工具能批量导出公开评论、笔记或视频文案？

以下 7 款工具加上八爪鱼和 bili-dl，共 9 款。价格、免费额度和功能核对于 2026 年 12 月 27 日，点工具名可看官网、商店或项目文档。标「官网没写」的项目，不能据此当作免费或不限量。

只处理你有权使用的公开内容。把评论表交给别人之前，先去掉无关的昵称、账号编号和个人主页链接。

| 工具 | 能导什么 | 注册和平台登录 | 免费额度与价格 |
| --- | --- | --- | --- |
| [抖音评论采集｜批量采集与回复工具](https://chromewebstore.google.com/detail/jcjdbnmkpenigbnmabhfbicnfehnoccc?hl=zh-CN) | 连续处理多条视频，CSV 带视频链接和评论层级 | Google 账号登录工具，也要登录抖音 | 累计免费 50 条，回复也计数。10 万条 ¥39.99，一次购买 |
| [社媒虾 MediaClaw](https://chromewebstore.google.com/detail/ihclbgfnkclacfkbedkdnbpmkcdaccje?hl=zh-CN) | 抖音、小红书主页单次最多 300 篇，单篇评论补采最多 500 条 | 需登录平台，工具注册要求官网没写 | 基础列表和单篇评论免费。批量补全文需会员，[个人版季付 ¥99](https://mediaclaw.app/pricing)，逐字稿另计积分 |
| [星选提取](https://chromewebstore.google.com/detail/piagegkacadbjadneljndcbjmknpombg?hl=zh-CN) | 抖音等平台批量选视频，读字幕或转写语音，存成 CSV 或 Excel | 注册和平台登录要求官网没写 | 单批条数、免费额度和价格官网没写 |
| [小红书采集助手 · 一键导出 Excel](https://chromewebstore.google.com/detail/bbombjcemppnlfcfnilnflcoegemadln?hl=zh-CN) | 每行粘一篇笔记链接，导出完整正文、封面和高赞评论 | 需登录小红书，工具注册要求官网没写 | 单批条数、免费额度和价格官网没写 |
| [小红书下载器 · lab115](https://chromewebstore.google.com/detail/peadpgjojnooldamfigkfbdiahhffjlm?hl=zh-CN) | 主页已加载的笔记列表导出 CSV，单篇正文可另存为文本 | 商店写无需登录账号，未单列平台要求 | 条数上限、免费额度和价格官网没写 |
| [哔哩哔哩评论下载工具](https://chromewebstore.google.com/detail/nfpbagooijcaceicipedbinglbekfknd?hl=zh-CN) | B 站视频一级评论和楼中楼回复，导出 CSV | 注册和平台登录要求官网没写 | 条数上限、免费额度和价格官网没写 |
| [TTCommentExporter](https://chromewebstore.google.com/detail/epjbmmchkjlgmogfoamcleeikmfaffjm?hl=zh-CN) | TikTok 视频评论，可含回复，导出 CSV 或 Excel | 免费版无需工具账号，平台登录要求官网没写 | [每条视频最多免费导 200 条评论，Pro 版 $13.9/月或 $79.9/年](https://ttcommentexporter.toolmagic.app/) |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频评论，$0.002 / 次
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音视频转文字（文案提取、逐字稿），$0.002 / 次，另加 $0.0038 / 分钟
npx dataxapi call douyin.videos.transcript.get 'id=7694940173372575014'

# 抖音视频评论连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.videos.comments.list` 在 2026-10-16 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| …终于有人能懂我设计的意义 | 酒… | 11,209 | 1 | 2026-10-10 07:45 |
| 好聪明呀，瞬间赋予了灵魂… | 🎻… | 2,656 | 1 | 2026-10-10 07:43 |
| 此时的设计师：你看，终于有人能懂… | 浩… | 2,937 | 1 | 2026-10-10 07:44 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-27。

- 抖音评论采集与回复工具
- 社媒虾 · 功能和条数
- 社媒虾 · 价格
- 星选提取
- 小红书采集助手
- 小红书下载器
- 哔哩哔哩评论下载工具
- TTCommentExporter · 商店
- TTCommentExporter · 价格
- 八爪鱼 · 安装
- 八爪鱼 · 定价
- bili-dl · 用法

## 接着看

- [小红书 Skill、抖音 Skill 怎么接](../answers/xiaohongshu-douyin-skill.md)
- [小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选](../answers/best-xiaohongshu-data-api.md)
- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](../answers/claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](../answers/xiaohongshu-mcp-without-login.md)
- [BettaFish 没有数据怎么办：怎么接小红书、抖音的公开数据](../answers/bettafish-data-source.md)
- 教程：[小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案](../guides/video-to-text-xiaohongshu-bilibili-douyin.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/no-code-social-media-tools/
