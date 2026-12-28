# 怎么从应用商店评价里找出竞品的短板

用 DataXAPI 取竞品在 App Store 和 Google Play 的评价，只看一二星，按抱怨归类计数。用 3 个接口：Google Play 应用搜索 → Google Play 应用评价 → App Store 应用评价。下面的示例一共 23 次调用，合计 $0.0669；失败的调用不收费。

最后得到一份按次数排好的抱怨清单：竞品用户最不满意什么，哪个版本的低分占比高、值得细看，哪些你已经做得更好。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词和国家搜 Google Play 应用，返回开发者、评分、价格、安装量和包名 | [`google_play.apps.search`](../apis/google_play/apps/search.md) | $0.0009 / 次 |
| 用包名翻页取 Google Play 用户评价：正文、星级、版本号、时间和开发者回复，一页 40 条，按国家和语言取 | [`google_play.apps.reviews.list`](../apis/google_play/apps/reviews/list.md) | $0.003 / 次 |
| 用应用编号和国家翻页取 App Store 用户评价：标题、正文、星级、版本号和时间，一页 30 条 | [`app_store.apps.reviews.list`](../apis/app_store/apps/reviews/list.md) | $0.003 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：Google Play 应用搜索

按关键词搜同类应用，拿到包名 `id`、评分和安装量，挑 3 到 5 个要分析的。（[Google Play 应用搜索](../apis/google_play/apps/search.md)，$0.0009 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_play.apps.search(query="coffee", region="us")
print(result["data"]["items"])
```

### 第 2 步：Google Play 应用评价

用包名翻页取评价，一页 40 条，按国家和语言取。先留 `rating` 为 1 和 2 的。（[Google Play 应用评价](../apis/google_play/apps/reviews/list.md)，$0.003 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_play.apps.reviews.list(id="com.android.chrome", region="us", lang="en")
print(result["data"]["items"])
```

### 第 3 步：App Store 应用评价

再取 App Store 的评价，一页 30 条，要传数字编号和 `region`（如 us）。两个商店分开算低分占比，两边都多的抱怨排在前面看。（[App Store 应用评价](../apis/app_store/apps/reviews/list.md)，$0.003 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.app_store.apps.reviews.list(id="310633997", region="us")
print(result["data"]["items"])
```

## 示例花多少钱

搜一次，再取一个应用在 Google Play 的 200 条、App Store 的 500 条

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [Google Play 应用搜索](../apis/google_play/apps/search.md) | 1 | $0.0009 | $0.0009 |
| [Google Play 应用评价](../apis/google_play/apps/reviews/list.md) | 5 | $0.003 | $0.015 |
| [App Store 应用评价](../apis/app_store/apps/reviews/list.md) | 17 | $0.003 | $0.051 |
| 合计 | 23 |  | $0.0669 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 12 月 17 日取 Spotify 最新 40 条：10 条是一二星，其中 2 条说付了费还有广告，1 条说随机播放总放那几首，还有几条说选歌和跳过要付费。40 条只够看出有哪些抱怨，排名次要取到几百条。
- 平均分会骗人。Facebook 同一天的 30 条里，14 条五星、12 条一星，要看分布。
- 带版本号的评价按版本分组，算每个版本的低分占比，不要只看条数：用的人多的版本，差评本来就多。占比突然升高的版本，再去读原文找原因。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google Play 应用搜索，$0.0009 / 次
npx dataxapi call google_play.apps.search 'query=coffee' 'region=us'

# Google Play 应用评价，$0.003 / 次
npx dataxapi call google_play.apps.reviews.list 'id=com.android.chrome' 'region=us' 'lang=en'

# App Store 应用评价，$0.003 / 次
npx dataxapi call app_store.apps.reviews.list 'id=310633997' 'region=us'

# Google Play 应用评价连取 5 页，花到上限就停，存成文件
npx dataxapi call google_play.apps.reviews.list 'id=com.android.chrome' 'region=us' 'lang=en' --pages 5 --max-spend 0.015 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 取 Google Play 上 com.spotify.music 在美国最近 200 条英文评价，只看一二星，按抱怨的内容归类计数，每类附两条原话，再告诉我哪些可以写成我产品的卖点。总花费不超过 $0.02。

## 接着看

- [App Store、Google Play 评价怎么批量导出，竞品的也要](../answers/export-app-store-and-google-play-reviews.md)
- 教程：[App Store 和 Google Play 的用户评价怎么批量导出，按版本看差评](../guides/export-app-store-google-play-reviews.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/find-complaints-in-app-reviews/
