# wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书

能。wewe-rss 的仓库 2026 年 5 月 11 日已经归档，不会再修。换法有两类：愿意用自己的微信扫码，就自己部署 we-mp-rss，软件免费；不想挂账号、不想重新扫码，就用下面这一个脚本，它通过 DataXAPI 读公众号文章列表，生成 RSS 文件，有新文章就推到飞书群。每个号查一次 $0.02：20 个号每天查一次，一个月约 $12。

核对日期：2026-12-23。价格以[线上目录](https://dataxapi.com/zh/apis/wechat_mp/?ref=gh-guide-wechat-rss)为准。

## 三步跑起来

**1. 准备三样东西**

- Python 3.9 以上，不用装别的包。
- 一把 DataXAPI Key：在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-wechat-rss)建。新账户免费试用最多 333 次、共 $0.10，不用绑卡，够把下面这个例子跑一遍。
- 飞书群机器人的 webhook 地址：群设置 → 群机器人 → 添加机器人 → 自定义机器人。只要 RSS 就跳过这一步。

**2. 建名单** `accounts.txt`，每行一个号：

```text
gh_240fbf8b33e4 36氪
gh_44e9b2141610 晚点LatePost
```

不知道编号，就在那一行放这个号任意一篇文章的链接（微信里“复制链接”得到的），脚本会从文章里读出编号；写公众号全名也行，但名字有重名和查不到的时候，链接更准。

**3. 把[文末的脚本](#完整脚本)存成 `wechat_watch.py`，运行：**

```bash
export DATAXAPI_API_KEY=你的Key
export FEISHU_WEBHOOK=你的机器人地址     # 不推飞书就不设
# export FEISHU_SECRET=签名密钥          # 机器人开了“签名校验”才设
python3 wechat_watch.py
```

2026-12-23 实际运行，第一次：

```text
$ python3 wechat_watch.py
36氪（gh_240fbf8b33e4）：新文章 37 篇，订阅源共 37 篇
晚点LatePost（gh_44e9b2141610）：新文章 12 篇，订阅源共 12 篇
这次扣费 $0.0400
```

以后每次只推新的。有两篇新文章时是这样（推送这一步按飞书文档的格式发到本机的测试接收端验过，没有发进真的飞书群，第一次用先在测试群里试一条）：

```text
36氪（gh_240fbf8b33e4）：新文章 2 篇，订阅源共 37 篇
推到飞书 2 篇
这次扣费 $0.0200
```

第一次只记下现有的文章，不往群里推旧文。名单里写的是链接或名字，第一次每个号多花 $0.02 换编号，之后记在 `state.json` 里，不再花。

`feeds/` 里每个号一个 `.xml`，长这样：

```xml
<item>
  <title>乌兰察布，被互联网大厂「包场」了</title>
  <link>http://mp.weixin.qq.com/s?__biz=MzI2NDk5NzA0Mw==&amp;mid=2248914506&amp;idx=1&amp;…</link>
  <guid isPermaLink="false">MzI2NDk5NzA0Mw==_2248914506_1</guid>
  <pubDate>Wed, 23 Dec 2026 10:50:15 +0000</pubDate>
  <description>字节租用的机房规模约为阿里的两倍。</description>
</item>
```

发给飞书的消息内容是这样，多篇新文章合成一条，每条最多 20 篇：

```text
公众号更新

【36氪】乌兰察布，被互联网大厂「包场」了
http://mp.weixin.qq.com/s?__biz=MzI2NDk5NzA0Mw==&mid=2248914506&idx=1&…

【36氪】2026年中国量子科技产业研究报告丨36氪研究院
http://mp.weixin.qq.com/s?__biz=MzI2NDk5NzA0Mw==&mid=2248914506&idx=2&…
```

## 让它每天自己跑

放在一台常开的电脑或服务器上，用 cron：

```bash
7 9 * * * cd /你的目录 && DATAXAPI_API_KEY=你的Key FEISHU_WEBHOOK=你的地址 python3 wechat_watch.py >> watch.log 2>&1
```

定在 9:07 而不是 9:00，是因为飞书的文档建议避开整点和半点，那时容易碰到限流。同一份文档写着：自定义机器人每分钟最多 100 次、每秒最多 5 次，请求体不超过 20 KB。

要在阅读器里订阅，把 `feeds/` 用任意静态网站发布出去（Nginx、Cloudflare Pages、GitHub Pages 都行），订阅 `https://你的网址/gh_240fbf8b33e4.xml`。

只要 RSS、还想一次导入阅读器的 OPML 文件，用现成的 [wechat-rss](https://github.com/data-x-api/wechat-rss)。

## 一个月多少钱

| 名单 | 每天查几次 | 一个月（30 天） |
|---|---:|---:|
| 5 个号 | 1 | $3 |
| 20 个号 | 1 | $12 |
| 20 个号 | 2 | $24 |
| 50 个号 | 1 | $30 |

算法：号数 × 次数 × 30 × $0.02。大多数公众号一天最多发一次，每天查一次通常够用。要正文的话，每篇再调一次 `wechat_mp.articles.get`，也是 $0.02。

| 用到的接口 | 做什么 | 一次 |
|---|---|---|
| [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md) | 一个号最近一页文章：标题、摘要、链接、时间 | $0.02 |
| [`wechat_mp.articles.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/articles/get.md) | 一篇文章的正文，也用来从链接读出编号 | $0.02 |
| [`wechat.accounts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/accounts/search.md) | 只有名字时，用名字找编号 | $0.02 |

## 别的办法，分别适合谁

| 办法 | 花费 | 要准备什么 | 适合 |
|---|---|---|---|
| [we-mp-rss](https://github.com/rachelos/we-mp-rss) 自己部署 | 软件免费 | Docker，用自己的微信扫码授权，过期要重扫；自带飞书等 webhook。2026-10-30 有用户[报告容器里出现挖矿进程](https://github.com/rachelos/we-mp-rss/issues/485)，议题已关闭，没看到查明原因的说明，别把它直接开在公网上 | 有服务器、愿意维护，不介意挂自己的微信 |
| [Wechat2RSS](https://wechat2rss.xlab.app/deploy/) | 现成的 300 多个公众号免费；私有部署 15 元/月或 150 元/年 | 私有部署要自己的服务器；用户协议写明只限个人学习研究，不能商用、不能分发内容 | 个人阅读，要订的号正好在它的名单里 |
| [RSSHub](https://docs.rsshub.app/) | 免费 | 它的公众号路由写明“直接抓取困难”，走的是几种间接办法，能不能用要逐个号试 | 已经在用 RSSHub，只多加一两个号 |
| 微信里“设为星标” | 免费 | 什么都不用 | 自己看，十来个号以内 |
| 本篇的脚本 | 每个号查一次 $0.02 | 一把 Key；不用微信号、不用扫码 | 一批号要定时查，结果要进飞书、表格或自己的程序 |

自己运营的号要看后台数据，直接用公众号后台或微信官方接口，见[官方开放平台各能拿到什么](../answers/official-open-platforms.md)。

## 常见问题

**wewe-rss 还想接着用，能修吗？** 账号显示“失效”，是微信读书登录掉了，重新扫码可以恢复。订阅不上、一直不更新，先从你的服务器访问它默认的转发地址 `weread.111965.xyz`：我们 2026-11-04 打开时返回 502，2026-12-23 两次都连不上。仓库已归档，这个地址坏了没有人修。

**提示“没有完全同名的号”或“这次没取到”怎么办？** 按名字找时，脚本只认完全同名的号，避免订错。把那一行换成这个号任意一篇文章的链接再跑。临时没取到的，下次运行会接着取。

**不想写代码？** 把这件事交给 AI 助手或 n8n：[Dify、扣子、n8n 怎么接](social-data-in-dify-coze-n8n.md)、[给 AI 助手接数据](data-for-ai-assistants.md)。

## 完整脚本

```python
"""公众号更新 → RSS 文件 + 飞书群消息。只用 Python 标准库（3.9 以上）。
accounts.txt 每行一个号：gh_ 编号（后面可以写名字）、该号任意一篇文章的链接，或公众号全名。
设了 FEISHU_WEBHOOK 就推飞书，没设就只写 RSS。"""
import base64, hashlib, hmac, json, os, re, time, urllib.error, urllib.parse, urllib.request, uuid
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

STATE, FEEDS = Path("state.json"), Path("feeds")
state = json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}
spent = 0.0

def get(path, **params):
    global spent
    url = f"https://api.dataxapi.com/v1/{path}?{urllib.parse.urlencode(params)}"
    head = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Max-Price": "0.02",
            "Idempotency-Key": str(uuid.uuid4()), "X-Source": "gh-guide-wechat-rss"}  # 重发不会重复扣费
    for wait in (3, 10, None):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=60) as r:
                got = json.load(r)
            spent += float(got["meta"]["billing"]["amount"])
            return got["data"]
        except urllib.error.HTTPError as e:
            error = json.loads(e.read() or b"{}")
            spent += float(error.get("amount") or 0)
            if error.get("retry") in ("no", "after_fix") or wait is None:
                raise RuntimeError(error.get("message_zh") or error.get("code") or e)
        except OSError as e:
            if wait is None:
                raise RuntimeError(e)
        time.sleep(wait)

def push(text):
    body = {"msg_type": "text", "content": {"text": text}}
    if secret := os.environ.get("FEISHU_SECRET"):  # 机器人开了“签名校验”才要
        body["timestamp"] = str(int(time.time()))
        key = f"{body['timestamp']}\n{secret}".encode()
        body["sign"] = base64.b64encode(hmac.new(key, digestmod=hashlib.sha256).digest()).decode()
    req = urllib.request.Request(os.environ["FEISHU_WEBHOOK"], json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        answer = json.load(r)
    if answer.get("code"):
        raise RuntimeError(f"飞书没收：{answer}")

FEEDS.mkdir(exist_ok=True)
news = []
for line in filter(None, map(str.strip, Path("accounts.txt").read_text("utf-8").splitlines())):
    name = line
    try:
        saved = state.setdefault(line, {"id": None, "name": None, "articles": []})
        if not saved["id"]:  # 换成编号，只查一次；直接写编号的不用查
            if known := re.search(r"gh_\w+", line):
                found = [{"id": known[0], "name": line.replace(known[0], "").strip() or known[0]}]
            elif "mp.weixin.qq.com" in line:
                found = [get("wechat_mp/articles/get", url=line)["item"]["author"]]
            else:
                found = [a for a in get("wechat/accounts/search", query=line)["items"] if a["name"] == line]
            if not found:
                print(f"{line}：没有完全同名的号，换成它一篇文章的链接再试")
                continue
            saved["id"], saved["name"] = found[0]["id"], found[0]["name"]
        name = saved["name"]
        first, seen = not saved["articles"], {a["id"] for a in saved["articles"]}
        fresh = [{k: a.get(k) for k in ("id", "url", "title", "text", "published_at")}
                 for a in get("wechat_mp/accounts/articles/list", id=saved["id"])["items"] if a["id"] not in seen]
    except RuntimeError as e:
        print(f"{name}：这次没取到（{e}），下次再取")
        continue
    saved["articles"] = sorted(fresh + saved["articles"], key=lambda a: a["published_at"] or "", reverse=True)[:100]
    items = "".join(
        f"<item><title>{escape(a['title'] or '')}</title><link>{escape(a['url'])}</link><guid isPermaLink=\"false\">{escape(a['id'])}</guid>"
        f"<pubDate>{format_datetime(datetime.fromisoformat(a['published_at'].replace('Z', '+00:00')))}</pubDate>"
        f"<description>{escape(a['text'] or '')}</description></item>" for a in saved["articles"])
    (FEEDS / f"{saved['id']}.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{escape(name)}</title>'
        f"<link>https://mp.weixin.qq.com/</link><description>{escape(name)}</description>{items}</channel></rss>", "utf-8")
    print(f"{name}（{saved['id']}）：新文章 {len(fresh)} 篇，订阅源共 {len(saved['articles'])} 篇")
    if not first:  # 第一次只建底，不把旧文章推进群
        news += [f"【{name}】{a['title']}\n{a['url']}" for a in fresh]

if news and os.environ.get("FEISHU_WEBHOOK"):
    for i in range(0, len(news), 20):  # 合并成一条发，每条消息最多 20 篇
        push("公众号更新\n\n" + "\n\n".join(news[i:i + 20]))
    print(f"推到飞书 {len(news)} 篇")
STATE.write_text(json.dumps(state, ensure_ascii=False), "utf-8")
print(f"这次扣费 ${spent:.4f}")
```

## 出处

2026-12-23 读取：[wewe-rss 仓库](https://github.com/cooderl/wewe-rss)、[we-mp-rss 仓库](https://github.com/rachelos/we-mp-rss)、[Wechat2RSS 部署说明](https://wechat2rss.xlab.app/deploy/)、[RSSHub 文档](https://docs.rsshub.app/)、[飞书自定义机器人文档](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)。

更多：[按任务找教程](README.md) · [wewe-rss 常见故障](https://dataxapi.com/zh/answers/wewe-rss-not-working/?ref=gh-guide-wechat-rss) · [公众号全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp.md)

DataXAPI 团队
