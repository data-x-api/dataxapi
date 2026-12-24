# 怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页

把客户会问的问题批量发给几家 AI，存下回答全文和来源网址，再查里面有没有你。下面的脚本一条命令就能做：3 个问题问豆包、DeepSeek、ChatGPT 三家，共 9 个回答，2026-12-23 实付 $0.09774。20 个问题问三家是 $0.65，每周一次，一个月约 $2.61。不用登录这几家的账号。

核对日期：2026-12-23。

只想先看一两个问题，用[免费的网页工具](https://dataxapi.com/zh/tools/ai-citation-checker/?ref=gh-guide-brand-in-ai)，每天 3 次，查 ChatGPT 和 Google AI 概览。

## 准备

需要 Python 3.9 以上，不用装别的包。Key 在 [DataXAPI 控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-brand-in-ai)建，新账户有 $0.10 免费额度，不用绑卡。

```sh
git clone --depth 1 https://github.com/data-x-api/ai-answers-api
cd ai-answers-api/examples
export DATAXAPI_API_KEY=你的Key
```

## 第一步：写问题

新建 `questions.txt`，一行一个问题。**问题里不要带你的品牌名**，带了 AI 当然会提到你，测不出它会不会主动推荐。例子用扫地机器人：

```text
扫地机器人哪个牌子好？预算三千左右
家里养猫，推荐一款不容易缠毛的扫地机器人
洗地机和扫地机器人买哪个，推荐几个牌子
```

## 第二步：问三家 AI

品牌的几种写法用逗号隔开。先报价，再加 `--yes` 真跑：

```sh
python3 brand_check.py --brand 云鲸,NARWAL --file questions.txt --engine doubao,deepseek,chatgpt
python3 brand_check.py --brand 云鲸,NARWAL --file questions.txt --engine doubao,deepseek,chatgpt --yes
```

2026-12-23 真跑的输出（云鲸只是例子，和我们没有关系）：

```text
3 个问题 × 3 家 AI = 9 个回答，最多 $0.09774，出错不收费。
豆包（网页版，未登录）：提到了，20 个来源，没标明是否引用。扫地机器人哪个牌子好？预算三千左右
DeepSeek 网页版：提到了，引用 8 个网页。扫地机器人哪个牌子好？预算三千左右
ChatGPT 网页版：提到了，引用 4 个网页。扫地机器人哪个牌子好？预算三千左右
豆包（网页版，未登录）：提到了，22 个来源，没标明是否引用。家里养猫，推荐一款不容易缠毛的扫地机器人
DeepSeek 网页版：提到了，引用 7 个网页。家里养猫，推荐一款不容易缠毛的扫地机器人
ChatGPT 网页版：没提到，引用 2 个网页。家里养猫，推荐一款不容易缠毛的扫地机器人
豆包（网页版，未登录）：提到了，33 个来源，没标明是否引用。洗地机和扫地机器人买哪个，推荐几个牌子
DeepSeek 网页版：提到了，引用 11 个网页。洗地机和扫地机器人买哪个，推荐几个牌子
ChatGPT 网页版：没提到，引用 3 个网页。洗地机和扫地机器人买哪个，推荐几个牌子
9 个回答里 7 个提到品牌。写到 answers.csv，实际花费 $0.09774。
```

`answers.csv` 里有每个回答的全文。中途断了，用同一条命令再跑会接着取，不会重复下单。过几天想再问一轮，换一个 `--state` 和 `--out`。

## 第三步：导出它们引用的网页

结果保留 24 小时，这期间再读不收费。在同一个目录把这段存成 `sources.py`，运行 `python3 sources.py`；上一步换过 `--state` 的，把那个文件名写在后面：

```python
import csv, json, sys
from collections import Counter
from brand_check import ENGINES, ask, cell

saved = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "job.json", encoding="utf-8"))
job, seen = ask("jobs/" + saved["job_id"]), []
for (engine, question), part in zip(saved["plan"], sorted(job["items"], key=lambda i: i["seq"])):
    if part["status"] == "delivered":
        for s in ask(f"calls/{part['request_id']}/result")["item"].get("sources") or []:
            if s.get("url"):
                seen.append([ENGINES[engine][0], question, s.get("usage"), cell(s.get("title")), s["url"]])
with open("sources.csv", "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerows([["AI", "问题", "用法", "标题", "网址"], *seen])
for url, times in Counter(r[4] for r in seen if r[2] == "cited").most_common(3):
    print(times, url)
print(f"写了 {len(seen)} 行到 sources.csv")
```

同一次真跑的输出：

```text
3 https://www.cnr.cn/bj/sijh/20260318/t20260318_527555705.shtml#1
2 https://tech.cnr.cn/gstj/20260320/t20260320_527557099.shtml#1
1 https://jd.zol.com.cn/1278/12785212_all.html#1
写了 214 行到 sources.csv
```

排第一的是央广网一篇“北京市消协发布 20 款扫地机器人比较试验结果”，DeepSeek 在三个问题里都引用了它。做内容或公关时，这种一篇管好几个问题的网页值得最先看。

## 结果怎么读

**提到不等于推荐。** 脚本只查品牌名出没出现。回答说“预算有限可以作为次选”也算提到，说你不好同样算。要判断是不是推荐，得读 `answers.csv` 里的原文，品牌多就把那一列交给 AI 归类。

**来源列要分清三种用法：**

| `sources.csv` 的用法 | 意思 | 这次有多少 |
|---|---|---|
| `cited` | 写进了回答，读者能点开 | DeepSeek 26 条、ChatGPT 9 条 |
| `found` | 搜到了，但没用进回答 | ChatGPT 90 条、DeepSeek 14 条 |
| `unknown` | 平台只给来源列表，没说用没用 | 豆包 75 条 |

把 `found` 也算成引用，ChatGPT 的引用数会从 9 变成 99。豆包的 `unknown` 单独统计，别和另外两家加在一起比。

**问一遍只是一次抽样。** 同一个问题隔几秒再问，答案和来源都会变。想看趋势，多出几道题比同一道题多问几遍更准，[实测数据在这里](https://dataxapi.com/zh/answers/how-much-ai-answers-change/?ref=gh-guide-brand-in-ai)。

## 按你的量算一次总价

| 问几家 | 20 个问题问一轮 | 每周一轮，四周 |
|---|---:|---:|
| 只问 ChatGPT | $0.043 | $0.17 |
| 豆包网页版、ChatGPT | $0.19 | $0.77 |
| 豆包网页版、DeepSeek、ChatGPT | $0.65 | $2.61 |

用到的接口，单价是 2026-12-23 的，一次一个回答：

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`doubao.answers.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/doubao/answers/get.md) | 豆包网页版（未登录）的回答和来源 | $0.0075 |
| [`deepseek.web.answers.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/deepseek/web/answers/get.md) | DeepSeek 网页版的回答和引用 | $0.02292 |
| [`chatgpt.answers.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/chatgpt/answers/get.md) | ChatGPT 网页版的回答和引用 | $0.00216 |

`--engine` 还能选豆包 App、元宝、千问、Kimi、Perplexity、Gemini 和 Google AI 概览，一次最多 60 个回答。最新价格在[价目表](https://dataxapi.com/prices.json?ref=gh-guide-brand-in-ai)。

## 和别的办法有什么不同

| 办法 | 能看到什么 | 要留意 |
|---|---|---|
| 本文的脚本 | 几家 AI 的回答全文、来源网址和用法，存成表 | 按回答付费；看的是没登录账号时的回答 |
| 自己打开 App 问 | 你自己账号看到的回答 | 一次一题，手工记；聊天历史可能影响回答 |
| 调模型的官方 API | 模型本身的回答 | 模型接口和 App、网页版不是同一个环境，看不出用户在豆包里看到什么 |

某个真实用户登录后看到的个性化回答，以及一个问题每天有多少人问，这几种办法都看不到。

它能告诉你现在有没有被提到、AI 在读谁的网页，不能保证照着改了就会被推荐。每周固定同一套题、同几家 AI 来跑，变化才有得比。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [豆包](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/doubao.md)、[DeepSeek](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/deepseek.md)、[ChatGPT](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/chatgpt.md)全部接口 · [AI 回答脚本仓库](https://github.com/data-x-api/ai-answers-api)

DataXAPI 团队
