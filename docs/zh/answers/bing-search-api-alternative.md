# 必应搜索 API 停了用什么替代？Google 搜索结果接口怎么选

微软在 2025 年 8 月 11 日停用了 Bing Search APIs，旧 Key 全部失效，也不能再申请。只要一个返回标题、网址、摘要的搜索接口，把旧代码里那个请求函数换掉就行，下面有一段 20 行的替换代码：用 Google 的结果每千次 $0.90，Brave 的 $1.30；一定要必应自己的结果，每千次 $4.50。给大模型查资料也用这几个，拿到的是标题、网址、摘要的列表，怎么排、怎么用由你的程序决定。

**打算改用 Google 官方接口的先停一下**：Google 的 Custom Search JSON API 已经不收新客户，老客户也只能用到 2027 年 1 月 1 日（[Google 文档](https://developers.google.com/custom-search/v1/overview)）。

外部价格和条款都在 2026-12-23 打开官方页面核对过，出处在文末。

## 换之前先看你拿它做什么

| 你原来的用途 | 换成 | 每千次 |
|---|---|---:|
| 给程序一个网页搜索，要结果列表 | [Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search/?ref=gh-answer-bing) | $0.90 |
| 同上，但不想依赖 Google | [Brave 搜索结果](https://dataxapi.com/zh/apis/brave/results/search/?ref=gh-answer-bing) | $1.30 |
| 就是要看必应的排名、广告 | [必应结果整页](https://dataxapi.com/zh/apis/bing/full/results/search/?ref=gh-answer-bing) | $4.50 |
| Google 整页：相关搜索、视频、商品 | [Google 结果整页](https://dataxapi.com/zh/apis/google_search/full/results/search/?ref=gh-answer-bing) | $1.38 |
| 给大模型查资料，回答里带来源 | [Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search/?ref=gh-answer-bing)，标题、网址、摘要一起交给模型 | $0.90 |

都是 [DataXAPI](https://dataxapi.com/zh/?ref=gh-answer-bing) 的接口，按次付费，没有月费，出错不收费。

## 旧代码怎么改

旧代码多半是读 `webPages.value` 里的 `name`、`url`、`snippet`。下面的函数返回同样的结构，后面的代码不用动。只用 Python 标准库，Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-answer-bing)建，新账户有 $0.10 免费额度。

存成 `bing_compat.py`：

```python
import json, os, sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen

def bing_search(q, engine="google_search/results/search"):
    request = Request(f"https://api.dataxapi.com/v1/{engine}?{urlencode({'query': q})}",
                      headers={"Authorization": f"Bearer {os.environ['DATAXAPI_API_KEY']}", "X-Source": "gh-answer-bing", "User-Agent": "gh-answer-bing"})
    with urlopen(request, timeout=90) as response:
        body = json.load(response)
    data = body["data"]
    rows = data["items"] if "items" in data else data["item"]["results"]
    print("扣费 $" + body["meta"]["billing"]["amount"], file=sys.stderr)
    return {"webPages": {"value": [{"name": r["title"], "url": r["url"], "snippet": r.get("snippet")} for r in rows]}}

if __name__ == "__main__":
    for engine in ("google_search/results/search", "brave/results/search", "bing/full/results/search"):
        pages = bing_search("best standing desk", engine)["webPages"]["value"]
        print(f"{engine}：{len(pages)} 条，第一条 {pages[0]['name'] if pages else '没有'}")
```

```sh
export DATAXAPI_API_KEY=你的Key
python3 bing_compat.py
```

2026-12-23 真跑，三个来源各查一次，共 $0.0063：

```text
扣费 $0.0009
扣费 $0.0009
扣费 $0.0045
google_search/results/search：10 条，第一条 The 2 Best Standing Desks of 2026 | Reviews by Wirecutter
brave/results/search：20 条，第一条 Best Standing Desk for Home & Office | Best Electric Standing Desks for Ergonomic Workspaces - Vernal
bing/full/results/search：10 条，第一条 The 2 Best Standing Desks of 2026 | Reviews by Wirecutter
```

想先试一下，不写代码：

```sh
curl -G "https://api.dataxapi.com/v1/google_search/results/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode "query=升降桌 推荐" --data-urlencode "region=HK" --data-urlencode "lang=zh"
```

## 换了来源，结果会不一样

同一天搜“best standing desk”，必应和 Google 的前 10 条里，只有 1 个网站两边都有（nytimes.com）。必应前排是媒体评测，Google 前排有品牌官网和 Reddit。

只是找资料，换过去问题不大。拿必应名次做过报表的，换来源以后新旧数字不能接在一起，要么继续用必应的结果，要么重新起一条线。

## 别家多少钱

都是官方价格页的公开价，2026-12-23 核对：

| 服务 | 免费 | 起步价 | 量大以后 |
|---|---|---|---|
| DataXAPI（Google、Brave） | 一次性 $0.10 | Google $0.90/千次，Brave $1.30/千次，没有月费 | 单价不变 |
| [SerpApi](https://serpapi.com/pricing) | 每月 250 次 | $25/月，1,000 次 | $275/月，3 万次 |
| [SearchApi](https://www.searchapi.io/pricing) | 见官网 | $40/月，1 万次 | $250/月，10 万次 |
| [Scrapingdog](https://www.scrapingdog.com/pricing/) | 100 点 | $40/月，简版 Google 结果 4 万次 | $90/月，20 万次 |
| [Bright Data](https://brightdata.com/pricing/serp) | 每月 5,000 次 | $1.50/千次 | $499/月，38 万次 |
| [Brave 官方 API](https://brave.com/search/api/) | 每月 $5 额度 | $5/千次 | 单价不变 |
| [博查](https://docs.bocha.cn/pricing) | 见官网 | ¥0.036/次 | 有资源包 |

DataXAPI 这几个接口的编号和单价：

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`google_search.results.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/google_search/results/search.md) | Google 搜索结果，标题、网址、摘要 | $0.0009 |
| [`brave.results.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/brave/results/search.md) | Brave 搜索结果 | $0.0013 |
| [`bing.full.results.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bing/full/results/search.md) | 必应结果整页 | $0.0045 |
| [`google_search.full.results.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/google_search/full/results/search.md) | Google 结果整页 | $0.00138 |
| [`baidu.results.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/baidu/results/search.md) | 百度搜索结果 | $0.005 |

按 DataXAPI 的 Google 结果算总价：每天查 100 个词，一个月 3,000 次，$2.70；每天 1,000 个词，一个月 3 万次，$27。换成必应整页，分别是 $13.50 和 $135。

## 每个接口给到哪里

- **国家和语言**：Google 结果能指定国家、语言和城市；必应结果是美国区的。
- **条数**：Google 一页 10 条，最多两页；Brave 一次 20 条左右；必应一次 10 条左右。
- **新闻和图片**：用 Google 的[新闻](https://dataxapi.com/zh/apis/google_search/news/search/?ref=gh-answer-bing)和[图片](https://dataxapi.com/zh/apis/google_search/images/search/?ref=gh-answer-bing)，返回结构和旧的必应接口不同。
- **中文网页**：另有[百度结果](https://dataxapi.com/zh/apis/baidu/results/search/?ref=gh-answer-bing)，每千次 $5。先拿自己的 20 个词两边各搜一遍，看哪边的网页更对题。

## 微软给的替代为什么不能直接换

公告让老客户迁到 Azure 里的 Grounding with Bing Search。它给 Azure 上的 AI 代理查资料，文档写明开发者和用户都拿不到搜索的原始内容，只能拿到模型写好的回答和引用链接。原来要结果列表的程序，换过去没法用。

后来的 Web IQ 能返回带来源的结果，网页、新闻、图片、视频搜索都是每千次 $7。用之前先看条款，三条最容易踩到：

- 内容只能和大模型的回答放在同一个界面上展示。
- 单个来源最多展示 200 个字符，网站自己规定更短的按更短的算。
- 除条款允许的情况外，不能保存、缓存，也不能用来建数据库。

照字面看，排名监测、数据分析、站内搜索框都不在允许的用法里。

## 出处

2026-12-23 核对：

- 停用日期和官方迁移去向：[微软产品生命周期公告](https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement)
- 拿不到原始内容：[Grounding with Bing Search 文档](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/how-to/tools/bing-grounding)
- Web IQ [价格](https://learn.microsoft.com/en-us/web-iq/resources/pricing)和[使用条款](https://www.microsoft.com/en-us/webiq/webiq-legal)（2.5 节、3.2.15、附件 A）
- Google Custom Search JSON API 停止时间：[Google 文档](https://developers.google.com/custom-search/v1/overview)

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [必应搜索 API 替代，官网版](https://dataxapi.com/zh/answers/bing-search-api-alternative/?ref=gh-answer-bing) · [5 家 Google 结果服务按每月 1 万次对比](https://dataxapi.com/zh/compare/google-serp-apis/?ref=gh-answer-bing)

DataXAPI 团队
