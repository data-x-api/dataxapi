# youtube-transcript-api 报 RequestBlocked、IpBlocked 怎么办？本地能跑、服务器上取不到字幕

这是 YouTube 把云服务器的地址拦了，代码没有错。三种办法：换回家用宽带跑，免费；在服务器上配会轮换的住宅代理，按流量付费；或者只让被拦的那几条走接口，一条 $0.002，1,000 条 $2。第三种改一行 import 就行，直接能取到的照样免费。

核对日期：2026-12-25，youtube-transcript-api 1.2.6。

## 改一行

```bash
pip install https://github.com/data-x-api/youtube-transcript-fallback/archive/refs/heads/main.tar.gz
export DATAXAPI_API_KEY=你的Key
```

```python
from youtube_transcript_fallback import YouTubeTranscriptApi   # 原来是 from youtube_transcript_api import ...

transcript = YouTubeTranscriptApi().fetch("dQw4w9WgXcQ", languages=["zh-Hans", "en"])
```

返回的还是那个库自己的对象，后面的代码、导出 srt 的写法都不用动。不设 Key，和原来一模一样。源码和全部参数：[youtube-transcript-fallback](https://github.com/data-x-api/youtube-transcript-fallback)。

2026-12-25 在 GitHub 提供的机器上直接取 10 个知名视频的字幕：第 1 个取到，后面 9 个都报 `RequestBlocked`（[公开的运行记录](https://github.com/data-x-api/youtube-transcript-fallback/actions/workflows/blocked.yml)）。同样 10 个走接口：9 条取到，1 条（《江南 Style》）没有所要语言的字幕，一共 $0.018。

## 三种办法怎么选

| 办法 | 花多少 | 适合 |
|---|---|---|
| 在家里的电脑上跑，慢一点 | 免费 | 只取一次，几百条以内 |
| 会轮换的住宅代理 | 按流量收费 | 量很大，有人维护 |
| 被拦的走接口 | 被拦的一条 $0.002 | 放在服务器、GitHub Actions、Colab 上天天跑 |

固定 IP 的代理和机房代理过一阵还会被拦。带 Cookie 目前没用：那个库的说明写着 YouTube 改版后 Cookie 登录已经失效。

## 错误对照

| 报错 | 意思 |
|---|---|
| `RequestBlocked`、`IpBlocked` | 地址被拦 |
| `PoTokenRequired` | YouTube 要求请求带来源证明 |
| `ParseError: no element found` | YouTube 回了空页，多半也是地址被拦 |
| `TranscriptsDisabled` | 视频没有字幕；在被拦的服务器上不一定准 |
| `NoTranscriptFound` | 有字幕，但没有你要的语言 |

## 不写 Python 的

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`youtube.videos.transcript.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/videos/transcript/get.md) | 给视频编号或链接，取字幕全文和每句的时间 | $0.002 |
| [`youtube.channels.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/youtube/channels/videos/list.md) | 列一个频道的视频 | $0.002 |

整个频道一次取完，看[批量下载 YouTube 字幕](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/youtube-transcripts-bulk.md)。没有字幕的不收费，出错不收费；Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-answer-yt-blocked)建，免费试用最多 333 次，不用绑卡。

## 出处

[youtube-transcript-api 的说明](https://github.com/jdepoix/youtube-transcript-api#working-around-ip-bans-requestblocked-or-ipblocked-exception)，2026-12-25 读取：YouTube 已开始拦截大多数已知属于云服务商的地址；作者建议用会轮换的住宅代理。

DataXAPI 团队
