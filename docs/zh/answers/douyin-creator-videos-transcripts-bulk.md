# 怎么把一个抖音博主所有视频的口播文案批量提取出来：四种做法和 50 条的总价

要的是视频里说的话，不是标题，所以要两步：先列出这个博主的全部作品，再逐条把语音转成文字。用 DataXAPI 可以一次做完，50 条一分钟以内的口播约 $0.3，不用登录抖音；不会写代码就把主页链接交给 AI 助手，会用命令行就跑一个现成的开源脚本，每条视频一份逐字稿，另有一份合并稿。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 给一条抖音视频的链接、分享文案或编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同标题等 | [`douyin.videos.transcript.get`](../apis/douyin/videos/transcript/get.md) | $0.002 / 次，另加 $0.0038 / 分钟 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四种做法，先挑适合你的

价格和功能是 2026 年 12 月 23 日在各家页面上读到的。只要一两条的，下面“只要一条”那段贴链接就行；要一个号的，看这张表。

| 做法 | 怎么操作 | 计费方式和 50 条估算 | 要准备什么 |
| --- | --- | --- | --- |
| **AI 助手 + DataXAPI** | 发主页链接，说一句话，直接得到逐字稿和分析 | 按条和分钟，一分钟以内的 50 条约 $0.3 | WorkBuddy、豆包、Claude 这类能接 MCP 的助手，一把 Key |
| **开源脚本 + DataXAPI** | 一条命令，自动翻页、转写、合并、断点续跑 | 同上，约 $0.3 | Python 3.9 以上，一把 Key |
| 视频说 Videosays | 粘主页链接，登录后勾选公开作品，一批最多 100 条，导出 TXT、SRT 或 VTT | 按分钟，每月免费 10 分钟，超出买分钟包；页面没写单价，没法估算 | 网页账号 |
| 社媒虾 MediaClaw | 浏览器插件，先采主页作品，再提取逐字稿，可同步飞书 | 按积分，个人版季付 ¥99，折 ¥33/月，含 400 积分；页面没写一条扣多少，没法估算 | 电脑、浏览器插件、登录抖音网页版 |

## 不写代码怎么做？

一整个号，把主页链接发给接好数据的 AI 助手；只要一条视频，用网页工具贴链接。两种都不用登录抖音。

**一整个号，交给 AI 助手。** 先[接上 DataXAPI](https://dataxapi.com/zh/mcp/?ref=gh-answers)，再把博主主页链接发过去：“这是我的对标账号：〔主页链接〕。取最近 50 条视频，逐条转成文字。每条列出发布时间、标题、点赞和口播全文；没有人说话的标出来，别用标题代替。最后总结前三秒怎么开头、结尾怎么引导。最多花 $1。”手机上点博主主页右上角分享、复制链接，整段粘贴就行。

**先看看这个号值不值得拆。** 打开[抖音博主作品导出](https://dataxapi.com/zh/tools/douyin-creator-videos-export/?ref=gh-answers)，贴主页链接，最近 40 条作品免费导出，不用登录，有标题、点赞、评论、分享和收藏。按收藏从高到低排，只转前 20 条，往往比全转更有用。

**只要一条。** 用[抖音视频转文字](https://dataxapi.com/zh/tools/douyin-transcript/?ref=gh-answers)，贴视频链接，登录后直接出全文和每一句的时间。

## 用开源脚本，一条命令

脚本是我们开源的 [douyin-user-videos-export](https://github.com/data-x-api/douyin-user-videos-export)，不用装依赖。`--limit` 是最近多少条，`--max-spend` 是这个目录累计最多花多少美元，到了就停，已经拿到的照样存下。两种用法：

跑完有三样东西：一张作品表（标题、点赞、评论、收藏、时长）；每条视频一份 Markdown 逐字稿；一份 `all.md` 合并稿，直接发给 AI 就能分析。中途断了，用同一条命令、同一个目录再跑，已经转好的不会再调用。

**到了上限怎么接着跑。** 脚本每转一条前先按最高价留出预算，所以会在快到上限时停下，最后会写明还有几条待转写。看一眼已经花了多少，确认要继续，就把 `--max-spend` 调高，用同一个目录再跑。50 条都是四五分钟的长口播，按价格表要 $1.06，上限填 1 就不够。

批量提取一个博主的口播：

```bash
git clone https://github.com/data-x-api/douyin-user-videos-export
cd douyin-user-videos-export
export DATAXAPI_API_KEY=dx_...

# 最近 50 条
python3 dy_user_videos.py "博主主页链接" --transcribe --limit 50 --max-spend 2 --out out/zuijin50

# 全部可见作品：去掉 --limit，上限按自己的预算填
python3 dy_user_videos.py "博主主页链接" --transcribe --max-spend 5 --out out/quanbu
```

装了 uv 的不用下载代码，把 `python3 dy_user_videos.py` 换成 `uvx douyin-user-videos-export`，后面照写。没有 Key 也能先跑：加 `--dry-run`，只打印计划和单价，不调用。注册送的 $0.1 试用，列一页作品再转写，一分钟以内的约够 14 条，四到五分钟的够 4 条（每条开始前，余额要够这一条的最高价 $0.021），先把 `--limit` 改小试。

## 真跑一次：央视新闻最近 42 条

2026 年 12 月 23 日，我们用这个脚本取央视新闻的最近作品，转完 42 条：37 条有文字，5 条没有识别到人声；视频一共约 52 分钟，逐字稿一万多字，扣费 $0.325。其中一条 5 分多钟的视频当天早些时候已经转过，没有再扣。

标题和口播差得很远。有一条 41 秒的，标题是“技多不压身！飞行员教你开国产大飞机”，口播是“打开油泵，打开空调，设置灯光。输入飞行计划，启动发动机……”。只导标题，拿到的是运营写的那句话；要拆结构、学开头，得看后面这种。

按这个价格往外推，2026 年 12 月 23 日的单价是列作品一页 20 条 $0.002，转写每条 $0.002 再加每分钟 $0.0038，不足一分钟按一分钟：

| 50 条视频，每条 | 列作品 | 转写 | 合计 |
| --- | --- | --- | --- |
| 不超过 1 分钟 | 3 页，$0.006 | 50 × $0.0058 | **$0.3** |
| 大于 1 分钟，不超过 2 分钟 | 3 页，$0.006 | 50 × $0.0096 | $0.49 |
| 大于 4 分钟，不超过 5 分钟 | 3 页，$0.006 | 50 × $0.021 | $1.06 |

## 转出来的稿子，要防这几件事

**背景音乐的歌词会混进来。** 一条拍雾凇的 13 秒视频没人说话，转出来却是一句歌词。字数很少、和标题完全对不上的，先当歌词处理，别拿去分析话术。

**同音字会认错。** 一条讲雪豹误入羊圈的，稿子里写成了“圆圈”；药名 CAR-T 写成了“CRT”。人名、品牌、药名、数字，用之前对着视频听一遍。可以让 AI 参照标题先挑出可疑的词。

**字幕条不是口播。** 只在画面上打字、没有人声的视频，转写拿不到画面里的字。那 5 条就是现场声或配乐，脚本会写明“未识别到人声”，不会拿标题充数。

**图文作品没有口播。** 一个号里混着图文的，脚本会把它们单独标出来，算条数的时候别当成转写失败。

**长视频要等。** 单条最长 2 小时。超过 5 分钟的会先排队，脚本自己等着取回，那次最长的一条等了几分钟。50 条不是秒出，留出半小时比较稳。

## 自己写程序的，只要两个接口

[`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) 传主页链接，一页 20 条，拿到每条的编号；[`douyin.videos.transcript.get`](../apis/douyin/videos/transcript/get.md) 传编号，返回全文、每一句的起止时间和字幕，单条视频最长 2 小时。返回里写着 `job` 的，按提示的秒数等一会儿，再用它取结果。

把结果按作品编号存进库里，每天只转新发的，费用就只跟新视频的条数走。一个每天发 3 条短口播的号，盯一个月约 90 条，列作品一天一次 $0.06，转写约 $0.52。

## DataXAPI 适合哪些活？

**适合：** 拆对标账号的选题和开头、给自己的号做内容存档、把一批口播交给 AI 归类、给新人整理话术参考。不用你的抖音账号，$10 起充，余额不过期。

**用到别人的文案：** 逐字稿是博主的作品。拿来学结构没有问题；整段照念，或换个说法再发，先征得作者同意。

只要作品清单和数据，看[抖音博主所有视频数据怎么导出](export-douyin-creator-videos.md)；小红书的视频，看[小红书视频转文字](xiaohongshu-video-to-text.md)；抖音、小红书、B 站、快手的链接要混在一起转，用我们另一个开源工具 [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)；还没有对标账号，先看[小红书低粉爆文怎么找](xiaohongshu-low-fan-viral-notes.md)和[抖音低粉爆款怎么找](douyin-low-fan-viral-videos.md)；在比会员工具的，看[飞瓜、灰豚有 API 吗](feigua-huitun-api.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音视频转文字（文案提取、逐字稿），$0.002 / 次，另加 $0.0038 / 分钟
npx dataxapi call douyin.videos.transcript.get 'id=7694940173372575014'

# 抖音视频播放量，$0.002 / 次
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# 抖音用户视频连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.users.videos.list` 在 2026-10-29 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁能拒绝深夜失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 9,137 | 822 | 2,501 | 2026-10-28 13:00 |
| 在如此极寒的天气下，居住在这样的庇护所中生存一晚，你愿意… | 荒… | 21,391 | 3,387 | 3,403 | 2026-10-26 13:30 |
| 谁能拒绝晚上失眠的时候，刷上一集解压的荒野建造呢… | 荒… | 15,242 | 5,902 | 3,202 | 2026-10-25 13:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-23。

- [开源脚本 douyin-user-videos-export](https://github.com/data-x-api/douyin-user-videos-export)
- 视频说 Videosays
- MediaClaw：价格方案
- MediaClaw：抖音采集工具

## 接着看

- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](douyin-competitor-monitor-daily.md)
- [抖音博主所有视频数据怎么导出](export-douyin-creator-videos.md)
- [怎么用 AI 给账号做诊断和复盘](ai-account-audit-and-review.md)
- [抖音视频的播放地址（下载链接）怎么用 API 拿到？](douyin-video-play-url-api.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- 教程：[小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案](../guides/video-to-text-xiaohongshu-bilibili-douyin.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[视频转文字接口：抖音、小红书、B 站、快手、视频号、YouTube、TikTok 的口播和字幕](../data-types/transcripts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-creator-videos-transcripts-bulk/
