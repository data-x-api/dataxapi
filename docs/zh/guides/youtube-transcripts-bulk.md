# 批量下载 YouTube 字幕：按频道或链接导出 txt 和 srt，不怕 IP 被封

能。给频道名或一批视频链接，一条命令把字幕存成 txt 和 srt 两种文件。一个视频 $0.002：实测 TED 频道最近 30 个视频再加 1 个单独的视频，31 份字幕花了 $0.064，其中 $0.002 是列频道视频。请求由接口去发，你的服务器 IP 被 YouTube 拦了也不影响，也不用买代理。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-youtube-transcripts)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 一个频道最近的视频

```bash
python3 export.py transcripts youtube @TED --pages 1 --budget 0.07 --out ted --yes
```

一页通常是最近 30 个视频，要更早的加 `--pages 3`，再把 `--budget` 调大。单独的视频直接写链接或编号，可以混着写：

```bash
python3 export.py transcripts youtube dQw4w9WgXcQ @TED --budget 0.07 --out ted --yes
```

```text
YouTube 频道视频 1 次 × $0.002，YouTube 视频字幕 约 31 次 × $0.002
大约 $0.064，最多 $0.124；预算 $0.07，到了就停。实际扣多少，跑完列出来。
@TED 第 1 页：30 条
ted-视频.csv：30 条
ted/：31 份
这次扣费 $0.064
```

`ted/` 里每个视频两个文件，文件名是视频编号加语言；编号对应哪个标题，看 `ted-视频.csv`，里面还有播放数和发布时间。

```text
ted/dQw4w9WgXcQ.en.srt

1
00:00:00,320 --> 00:00:14,580
[Music]

2
00:00:18,800 --> 00:00:25,960
We're no strangers to
```

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## youtube-transcript-api 报 RequestBlocked、IpBlocked

这是 YouTube 在拦你的 IP，不是代码写错了。[youtube-transcript-api 的说明](https://github.com/jdepoix/youtube-transcript-api#working-around-ip-bans-requestblocked-or-ipblocked-exception)写着：YouTube 已经封了大多数云服务商的 IP，自己的 IP 请求太多也会被封，建议买会轮换的住宅代理，而且用了代理也不保证不被封。

在自己电脑上取几个视频，它免费又好用。放到服务器上定时跑、一次几百个，两条路：

| 办法 | 花费 | 要自己管的 |
|---|---|---|
| youtube-transcript-api 加住宅代理 | 代理费，按流量 | 代理轮换、被封后重试 |
| 本篇的命令或接口 | 每个视频 $0.002，1,000 个 $2 | 一把 Key |

YouTube 官方接口的 `captions.download` 只能下载你有权编辑的视频的字幕，别人的不行。

## 换掉旧代码

返回的 `segments` 里，每句有 `start`、`end`、`text`：

```python
import json, os, urllib.request

def transcript(video_id, lang=""):
    url = f"https://api.dataxapi.com/v1/youtube/videos/transcript/get?view=standard&id={video_id}" + (f"&lang={lang}" if lang else "")
    ask = urllib.request.Request(url, headers={"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "User-Agent": "transcript"})
    with urllib.request.urlopen(ask, timeout=90) as r:
        item = json.load(r)["data"]["item"]
    return [{"text": s["text"], "start": s["start"], "duration": s["end"] - s["start"]} for s in item["segments"]]

print(transcript("dQw4w9WgXcQ")[:2])
```

返回的格式和 youtube-transcript-api 的 `to_raw_data()` 一样，后面的代码不用改。

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`youtube.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/videos/transcript/get.md) | 一个视频的字幕，`lang` 选语言 | $0.002 |
| [`youtube.channels.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/channels/videos/list.md) | 一个频道的视频，一页约 30 个，可选短视频 | $0.002 |
| [`youtube.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/videos/search.md) | 按关键词搜视频 | $0.001 |

## 要知道的

- 取的是视频已有的字幕；没有字幕的视频取不到，脚本会列出来。
- 要中文字幕：直接调接口时加 `lang=zh-Hans`，视频得有这条字幕。
- 抖音、B 站、小红书的视频要文字稿，用[贴链接，批量转文字](video-to-text-xiaohongshu-bilibili-douyin.md)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [英文版 / English](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/bulk-youtube-tiktok-transcripts.md) · [YouTube 全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube.md)

DataXAPI 团队
