# 小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案

用现成的 [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)：把视频链接贴进去，几个平台混着也行，或者给一个博主取最近几十条，每条视频出一份带时间的逐字稿，另有一张总表。不用下载视频，不用登录平台。小红书一条 3 分钟的视频最多 $0.0314，B 站 $0.0154，抖音、快手 $0.0134，视频号 $0.0314；TikTok、YouTube 取平台字幕，一条 $0.002 起。

数据来自 DataXAPI，按次付费，失败不收费。核对日期：2026-12-24，价格以[线上目录](https://dataxapi.com/zh/pricing/?ref=gh-guide-transcripts)为准。

## 三步跑起来

**1. 下载，填 Key**

```bash
git clone https://github.com/data-x-api/bulk-video-transcripts && cd bulk-video-transcripts
cp .env.example .env
```

在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-transcripts)建一把 Key，填进 `.env` 的 `DATAXAPI_API_KEY=`。新账户免费试用最多 333 次、共 $0.10，不用绑卡。Python 3.9 以上，不用装别的包；Windows 把 `python3` 换成 `py`，`cp` 换成 `copy`。

**2. 把链接放进 `links.txt`**，一行一条。App 里点“分享”复制出来的整段文字也认：

```text
8.97 复制打开抖音，看看【央视新闻的作品】SpaceX星舰实现一塔双捕 https://www.douyin.com/video/7722296509961620770
https://www.xiaohongshu.com/explore/6b23b5c9000000001201f528
https://www.bilibili.com/video/BV1erxj6zEi7/
https://www.kuaishou.com/short-video/3x3buv2erp6kc6q
```

**3. 先看价，再转**

```bash
python3 transcripts.py --plan --file links.txt   # 最多花多少，不转
python3 transcripts.py --file links.txt          # 转
```

装了 [uv](https://docs.astral.sh/uv/) 的可以跳过下载，在放 `links.txt` 和 `.env` 的文件夹里直接跑 `uvx bulk-video-transcripts --plan --file links.txt`，参数一样。

不想敲命令，把这句话发给 Claude Code、Codex 或 WorkBuddy：

> 把 https://github.com/data-x-api/bulk-video-transcripts 下载到我的用户目录，读它的 README。我要把这些视频转成文字：［贴链接］。先加 `--plan` 告诉我最多花多少，我同意了再跑。被掐断就原样再跑一次。跑完给我看总表，没有稿的说明原因。

## 六个平台各一条，真跑的结果

2026-12-24，仓库里的 [examples/links.txt](https://github.com/data-x-api/bulk-video-transcripts/blob/main/examples/links.txt)，1 分 44 秒转完，一共 $0.0654：

| 平台 | 标题 | 时长 | 字数 | 稿子来源 |
|---|---|---:|---:|---|
| 抖音 | SpaceX星舰实现一塔双捕 | 0:26 | 101 | 识别语音 |
| 小红书 | 一个月40，还听不了一首完整的歌？ | 3:33 | 1081 | 识别语音 |
| B站 | 请注意，这不是科幻片，这是真实世界的下一个版本.... | 1:47 | 94 | 识别语音 |
| 快手 | 宝爸宝妈们申领2026年度育儿补贴了吗？ | 0:37 | 187 | 识别语音 |
| TikTok | Another huge week of discovery and progress at @NASA! | 1:51 | 313 | 平台字幕 |
| YouTube | Who Can Be a NASA Astronaut? Myth or Fact | 1:04 | 128 | 平台字幕 |

`out/` 里有三样：`index.csv` 是总表，Excel 直接打开；每条视频一份 `.md`；`all.md` 是全部合在一起，直接交给 AI。要字幕文件加 `--srt`。

没有稿的也列在总表里，写明是没人说话、是图文，还是平台没给字幕。

## 拆一个博主：取他最近的视频

```bash
python3 transcripts.py --creator https://www.douyin.com/user/MS4wLjABAAAAVlVXeG5jSANae673ZqtesxdJnMXcffIRYggdheHgyNA --latest 8 --out 36氪抖音
```

2026-12-24 真跑：36氪 抖音最近 8 条，一共 18 分 52 秒，转出 6,015 字，$0.1054。只看每条的第一句，他们怎么开头就清楚了：

| 视频 | 第一句 |
|---|---|
| AI学会了“相面” | 通过一张人脸照片就能预测生死？ |
| 用水也能“炸”薯片？这可太健康了！ | 没想到啊，垃圾食品比我先一步变健康了。 |
| 当电诈遭遇电诈，用魔法打败魔法 | 普通人还在担心被 AI 诈骗时，聪明人已经开始用 AI 反制骗子，拿大结果了。 |
| “土豆之乡”变身“Token之都” | 全世界都在抢 AI 算力，欧美却在把它往外推。 |

四条里有三条是先摆一个反差，再讲新闻。这种规律只看标题看不出来。把 `all.md` 交给 AI，可以这样说：

> 读 `36氪抖音/all.md`。每条列一行：开头第一句、讲了哪几个点、结尾怎么收。再挑出至少三条都用到的开头方式，标明是哪几条，引原句。

各平台怎么指定博主：

| 平台 | 给什么 |
|---|---|
| 小红书、抖音 | 主页链接，App 里分享出来的短链接也行 |
| B 站 | `space.bilibili.com/` 开头的主页链接 |
| 快手 | 他任意一条视频的链接 |
| 视频号 | 他任意一条视频的分享链接，`weixin.qq.com/sph/` 开头 |
| TikTok、YouTube | `tiktok.com/@名字`、`youtube.com/@名字` |

过几天再看他有没有新视频，同一条命令加 `--refresh`，只转新的。

## 断了怎么办

用同一条命令再跑一次，转过的不再花钱。2026-12-24 我们拿另外六条试过：同一批故意掐断两次，第三次补完，一共 $0.0654，正好是六条各转一次的钱，逐个请求核对过扣费。

## 要转一百条，多少钱

| 要转的 | 每条 3 分钟 | 100 条 |
|---|---:|---:|
| 抖音、快手 | $0.0134 | $1.34 |
| B 站 | $0.0154 | $1.54 |
| 小红书、视频号 | 最多 $0.0314 | $3.14 |
| TikTok、YouTube | $0.002 | $0.20 |

不到一分钟按一分钟算。小红书笔记自带字幕的，用字幕，一条只要 $0.02。`--max-spend` 是一个输出文件夹最多花多少，默认 $0.50，转得多就调高，再加 `--out` 换个文件夹。

| 用到的接口 | 做什么 | 一次 |
|---|---|---|
| [`xiaohongshu.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/videos/transcript/get.md) | 小红书视频转文字 | $0.02，识别语音每分钟加 $0.0038 |
| [`bilibili.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/videos/transcript/get.md) | B 站视频转文字 | $0.004，每分钟加 $0.0038 |
| [`douyin.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/transcript/get.md) | 抖音视频转文字 | $0.002，每分钟加 $0.0038 |
| [`kuaishou.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/kuaishou/videos/transcript/get.md) | 快手视频转文字 | $0.002，每分钟加 $0.0038 |
| [`wechat_channels.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_channels/videos/transcript/get.md) | 视频号视频转文字 | $0.02，每分钟加 $0.0038 |
| [`tiktok.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/tiktok/videos/transcript/get.md) | TikTok 平台字幕 | $0.002 |
| [`youtube.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/videos/transcript/get.md) | YouTube 平台字幕 | $0.002 |

## 常见问题

**B 站长视频能转吗？** 能，最长 2 小时。长的先交上去识别，工具接着转别的，好了自己来取。

**文案准不准？** 口播、讲解类的基本能直接用。人名、品牌名和背景音乐很响的地方会有错字，稿子里带着时间，引用前回原视频对一下。

**只要一条，不想装东西？** 用网页工具贴链接：[小红书](https://dataxapi.com/zh/tools/xiaohongshu-transcript/?ref=gh-guide-transcripts)、[B 站](https://dataxapi.com/zh/tools/bilibili-transcript/?ref=gh-guide-transcripts)、[抖音](https://dataxapi.com/zh/tools/douyin-transcript/?ref=gh-guide-transcripts)、[快手](https://dataxapi.com/zh/tools/kuaishou-transcript/?ref=gh-guide-transcripts)。

**转出来的文案能直接发吗？** 文案是作者的作品。拿来学结构、归纳选题没问题；要照念或改写了再发，先问作者。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [每天盯同行发了什么](watch-competitors-on-xiaohongshu-douyin-wechat.md) · [一个抖音博主所有视频的口播怎么批量提取](https://dataxapi.com/zh/answers/douyin-creator-videos-transcripts-bulk/?ref=gh-guide-transcripts)

DataXAPI 团队
