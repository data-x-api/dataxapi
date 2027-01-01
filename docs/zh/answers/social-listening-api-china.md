# 舆情监控 API 有哪些？一个关键词同时查微博、抖音、小红书等平台

小团队做舆情监测，可以先用 DataXAPI 在微博和小红书搜一个品牌词，两边各取一页只花 $0.022。我们搜“瑞幸咖啡”，把 10 条微博和 19 篇笔记存进同一张 CSV，每一行都保留原文链接。按这个查法监测 5 个词，30 天每天查一次是 $3.30，早晚各查一次是 $6.60，翻页和取评论另计。

## 把两个平台的结果放在一张表里

用 Python 3，先把 DataXAPI 的 Key 放进环境变量 `DATAXAPI_API_KEY`。下面只取两个平台的第一页，按平台和作品编号去重。2027-01-01 实测的 29 行来自同一个词，换时间再搜，条数会变。

```python
import csv, json, os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

def cell(value):
    """= + - @ 开头的文字，Excel 会当公式算，前面加个单引号。"""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

def fetch(path, price, **params):
    url = "https://api.dataxapi.com/v1/" + path
    if params:
        url += "?" + urlencode(params)
    headers = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"],
               "X-Max-Price": price}
    with urlopen(Request(url, headers=headers), timeout=90) as response:
        return json.load(response)["data"]["items"]

word = "瑞幸咖啡"
seen = set()
with open("mentions.csv", "w", encoding="utf-8-sig", newline="") as f:
    out = csv.writer(f)
    out.writerow(["平台", "作品编号", "原文链接"])
    for platform, path, price in [("微博", "weibo/posts/search", "0.002"),
                                   ("小红书", "xiaohongshu/notes/search", "0.02")]:
        for item in fetch(path, price, query=word):
            key = (platform, item["id"])
            if key not in seen:
                seen.add(key)
                out.writerow([cell(value) for value in (*key, item["url"])])
```

## 换成微博、抖音和 B 站，怎么算？

用 DataXAPI 的“关键词搜索与提及”：给一个品牌或关键词，一次查微博、抖音、小红书、B站、快手、知乎、视频号等平台，返回同一种格式的内容，再交给 AI 判断正负面。查微博、抖音、B站三个平台一次是 3 次调用，最多 $0.024；也可以单独调各平台的搜索接口。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo/posts/search.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/search.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/videos/search.md) | $0.002 / 次 |
| 按搜索词取一页知乎的回答和文章，可只要其中一种，可按相关、最新或最多赞同排 | [`zhihu.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/posts/search.md) | $0.002 / 次 |
| 按搜索词取一页快手作品，可按最新或最多点赞排序、按发布时间和视频时长筛选：文案、作者、播放数、互动数、发布时间等 | [`kuaishou.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/kuaishou/videos/search.md) | $0.02 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/posts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一个词查多个平台，怎么做？

两种做法。一是用现成的 Skill“关键词搜索与提及”，告诉它关键词和要查的平台，它按平台各调一次搜索，并写明这次最多花多少；二是自己按平台调搜索接口，比如 `weibo.posts.search`、`douyin.videos.search`、`xiaohongshu.notes.search`。两种做法返回的都是同一种内容对象，作者、正文、互动数、发布时间的字段名都一样。

把结果交给同事选帖，可以直接看[抖音和小红书的同品牌新帖表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/search.md)，带原链和去重方法。

| 平台 | 搜索接口 | 一次 |
| --- | --- | --- |
| 微博 | `weibo.posts.search`（新发的在前） | $0.002 |
| 抖音 | `douyin.videos.search` | $0.02 |
| 小红书 | `xiaohongshu.notes.search` | $0.02 |
| B站 | `bilibili.videos.search` | $0.002 |
| 知乎 | `zhihu.posts.search` | $0.002 |
| 快手 | `kuaishou.videos.search` | $0.02 |
| 微信搜一搜 | `wechat.posts.search`（公众号文章和视频号） | $0.02 |

## 先花一页的钱看看，值不值得把三个平台加齐

只想知道有没有新提及，已有的免费关键词提醒能覆盖就先看提醒。要核清原帖，再让 DataXAPI 用 `weibo.posts.search` 搜“扫地机器人”，先取一页，$0.002。2026 年 12 月 14 日这一页有 10 条。同日小红书和抖音按最新各取一天内一页，分别有 19 篇笔记和 1 条视频。

把平台和原链留在表里，同一平台按作品编号去重。没取到的那一栏写“未取到”，别报成零提及。自己每天查一次，一个词、三个平台、每次各一页，七天 21 次共 $0.294。要加词就乘词数，只给确实要查得更深的平台另留翻页预算。

## 正负面怎么判断？

把取回来的内容和评论交给 AI 判断就行，比固定的情感词表更准，也能说出负面集中在哪几点。接进 Claude 或 ChatGPT 后可以直接说：“查微博、抖音、小红书上最近一周关于某品牌的内容，挑互动最高的 20 条，判断正负面，负面的列出原话。”

## 每天盯一次要多少钱？

10 个词每天查微博、抖音、B站各 1 页，一个月 900 次：微博和 B站 600 × $0.002 = $1.2，抖音 300 × $0.02 = $6，共 $7.2。失败不收费，没有订阅。

## 不写代码，怎么每天盯视频号、B站、快手、微博？

用开源工具 social-media-monitor：把关键词、账号、单条作品写进一个文本名单，每天跑一次，它只报上次之后新发的、哪条涨得快、谁改了标题，推到飞书、企业微信或钉钉。小红书、抖音、公众号写在同一份名单里就行。

下载和用法在 GitHub：[social-media-monitor](https://github.com/data-x-api/social-media-monitor)。快手的搜索不按发布时间排，分不出哪条是新发的，所以盯账号，不盯关键词。微博的热词一天新发很多：2026 年 12 月 24 日傍晚搜“霸王茶姬”，翻 3 页只看回不到半小时，这种词写成“品牌加新品名”更省钱，也更准。没翻到上次查完的地方，日报会写明看到了哪一刻、大约要翻几页。

| 平台 | 关键词，一页 | 账号，一页 | 单条作品的数字 |
| --- | --- | --- | --- |
| 视频号 | $0.02 | $0.02 | 赞、评论、转发、收藏，$0.02 |
| B站 | $0.002 | $0.002 | 播放、赞、评论、收藏、转发，$0.002 |
| 快手 | 不盯 | $0.02 | 播放、赞、评论、收藏、转发，$0.002 |
| 微博 | $0.002 | $0.002 | 赞、评论、转发，视频的播放，$0.002 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博实时搜索，$0.002 / 次
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 微博实时搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call weibo.posts.search 'query=新能源汽车' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`weibo.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 钱难挣屎难吃，我就这样哄自己… | H… | 0 | 3 | 2026-10-12 18:01 |
| 雀104游戏机色、雾山绿色售罄了，会在本周四晚8点补第二批货，目… | 小… | 52 | 35 | 2026-10-12 10:43 |
| 当时我正准备中期考核 她被房东赶出来只好窝在宿舍里 跟我说给我2… | 无… | 0 | 0 | 2026-10-12 15:49 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/one-key-china-social-data-api.md)
- [社媒数据接口给 AI 用要多少 token？每个接口逐个实测](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/social-media-api-token-benchmark.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/api-response-too-many-tokens.md)
- [怎么让 AI 读知乎、B 站、微博](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/ai-read-zhihu-bilibili-weibo.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/chinese-social-media-brand-monitoring.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/social-listening-api-china/
