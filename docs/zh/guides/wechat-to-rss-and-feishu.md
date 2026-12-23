# wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书

能。wewe-rss 的仓库 2026 年 5 月 11 日已经归档，变成只读。换法有两类：一类是自己部署 we-mp-rss，软件免费，要用自己的微信扫码授权；另一类是下面这一个脚本，不用微信号、不用扫码，它通过 DataXAPI 读公众号文章列表，生成 RSS 文件，有新文章就推到飞书群。每个号查一次 $0.02：20 个号每天查一次，一个月约 $12。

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

新文章先存进 `state.json` 再推。飞书没收下的留着，下次运行先补推，不用重新花钱取。

第一次只记下现有的文章，不往群里推旧文。一次运行最多花 $1，够查 50 个号；名单更长，把脚本开头的 `BUDGET` 调大。名单里写的是链接或名字，第一次每个号多花 $0.02 换编号，之后记在 `state.json` 里，不再花。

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

发给飞书的消息内容是这样，多篇新文章合成一条，太长就按飞书的 20 KB 上限拆成几条：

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
7 9 * * * cd /你的目录 && DATAXAPI_API_KEY=你的Key FEISHU_WEBHOOK=你的地址 FEISHU_SECRET=签名密钥 python3 wechat_watch.py >> watch.log 2>&1
```

机器人没开“签名校验”，就把 `FEISHU_SECRET=签名密钥` 去掉；开了却没写，手动能发、定时发不出去。有号没取到或飞书没收下时，命令以状态 1 退出。

定在 9:07 而不是 9:00，是因为飞书的文档建议避开整点和半点，那时容易碰到限流。同一份文档写着：自定义机器人每分钟最多 100 次、每秒最多 5 次，请求体不超过 20 KB。

要在阅读器里订阅，把 `feeds/` 用任意静态网站发布出去（Nginx、Cloudflare Pages、GitHub Pages 都行），订阅 `https://你的网址/gh_240fbf8b33e4.xml`。脚本只更新本机的 `feeds/`：Nginx 直接指向这个目录就行；放在 Cloudflare Pages、GitHub Pages 上的，每次跑完要再同步一遍。

只要 RSS、还想一次导入阅读器的 OPML 文件，用现成的 [wechat-rss](https://github.com/data-x-api/wechat-rss)。

## 一个月多少钱

| 名单 | 每天查几次 | 一个月（30 天） |
|---|---:|---:|
| 5 个号 | 1 | $3 |
| 20 个号 | 1 | $12 |
| 20 个号 | 2 | $24 |
| 50 个号 | 1 | $30 |

算法：号数 × 次数 × 30 × $0.02。脚本只看每个号最新的一页，两次运行之间新发的超过一页才会漏：上面两个号，一页分别是 37 篇和 12 篇。要正文的话，每篇再调一次 `wechat_mp.articles.get`，也是 $0.02。

| 用到的接口 | 做什么 | 一次 |
|---|---|---|
| [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md) | 一个号最近一页文章：标题、摘要、链接、时间 | $0.02 |
| [`wechat_mp.articles.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/articles/get.md) | 一篇文章的正文，也用来从链接读出编号 | $0.02 |
| [`wechat.accounts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/accounts/search.md) | 只有名字时，用名字找编号 | $0.02 |

## 别的办法

| 办法 | 花费 | 要准备什么、有什么限制 |
|---|---|---|
| [we-mp-rss](https://github.com/rachelos/we-mp-rss) 自己部署 | 软件免费 | Docker，用自己的微信扫码授权，过期要重扫；自带飞书等 webhook。2026-10-30 有用户[报告容器里出现挖矿进程](https://github.com/rachelos/we-mp-rss/issues/485)，议题已关闭，没看到查明原因的说明 |
| [Wechat2RSS](https://wechat2rss.xlab.app/deploy/) | 现成的 300 多个公众号免费；私有部署 15 元/月或 150 元/年 | 私有部署要自己的服务器；用户协议写明只限个人学习研究，不能商用、不能分发内容 |
| [RSSHub](https://github.com/DIYgod/RSSHub/blob/master/lib/routes/wechat/namespace.ts) | 软件免费 | 它的公众号路由写着“公众号直接抓取困难，故目前提供几种间接抓取方案” |
| 本篇的脚本 | 每个号查一次 $0.02 | 一把 Key；不用微信号、不用扫码 |

DataXAPI 适合有一批号要定时查、结果要进飞书、表格或自己程序的人。

自己运营的号要看后台数据，直接用公众号后台或微信官方接口，见[官方开放平台各能拿到什么](../answers/official-open-platforms.md)。

## 常见问题

**wewe-rss 还想接着用，能修吗？** 账号显示“失效”，它的 README 写的是登录状态失效、需要重新登录，可以先试这一步。订阅不上、一直不更新，先从你的服务器访问它默认的转发地址 `weread.111965.xyz`：我们 2026-11-04 打开时返回 502，2026-12-23 两次都连不上。这是从我们的机器上看到的，你那边以自己访问的结果为准。

**提示“没有完全同名的号”或“这次没取到”怎么办？** 按名字找时，脚本只认完全同名的号，避免订错。把那一行换成这个号任意一篇文章的链接再跑。临时没取到的，下次运行会接着取。

**不想写代码？** 把这件事交给 AI 助手或 n8n：[Dify、扣子、n8n 怎么接](social-data-in-dify-coze-n8n.md)、[给 AI 助手接数据](data-for-ai-assistants.md)。

## 完整脚本

```python
"""公众号更新 → RSS 文件 + 飞书群消息。只用 Python 标准库（3.9 以上）。
accounts.txt 每行一个号：原始编号（多数是 gh_ 开头，后面可以写名字）、该号任意一篇文章的链接，或公众号全名。
设了 FEISHU_WEBHOOK 就推飞书，没设就只写 RSS。"""
import base64, hashlib, hmac, http.client, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

PRICE, SOURCE = 0.02, "gh-guide-wechat-rss"
BUDGET = 1.0  # 一次运行最多花多少美元：够查 50 个号，名单更长就调大

spent, unsure = 0.0, []  # 记进这次预算的钱；没法确认扣没扣的几次各按多少记的

def get(path, price, **params):
    """取一页，返回服务端的回答，code 不是 ok 就是没取到。重试都带同一个幂等键，不会扣第二次；
    先按最高价占住预算，服务端明说扣了多少、没扣，才照实改。"""
    global spent
    if not spent + price <= BUDGET + 1e-9:
        return {"code": "over_budget", "message_zh": f"这次的预算 ${BUDGET:g} 用完了"}
    spent += price
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    ask = urllib.request.Request(f"https://api.dataxapi.com/v1/{path}?{query}", headers={
        "Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Max-Price": str(price),
        "Idempotency-Key": str(uuid.uuid4()), "X-Source": SOURCE})
    left, lost = 2, False  # 还能再试几次；有没有哪次没等到说得清的回答
    while True:
        try:
            try:
                with urllib.request.urlopen(ask, timeout=90) as r:
                    got = json.load(r)
            except urllib.error.HTTPError as e:
                got = json.load(e)
            if got["code"] == "ok":
                if not isinstance(got["data"], dict):
                    raise ValueError
                cost = float(got["meta"]["billing"]["amount"])
                if got["meta"].get("replayed"):  # 头一次其实扣过，只是回答丢了
                    unsure.append(price)
                else:
                    spent += cost - price
                return got
        except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError):
            got = {"code": "no_answer", "message_zh": "没等到完整的回答", "retry": "same_key"}
        clear = got.get("charged") is False or (got.get("charged") is True and got.get("amount") is not None)
        lost, retry, wait = lost or not clear, got.get("retry"), got.get("retry_after_seconds") or 3
        left = min(left, 1) if retry == "once" else left
        if retry not in ("yes", "once", "same_key") or left == 0 or wait > 60:
            break
        left -= 1
        time.sleep(wait)
    if lost:
        unsure.append(price)
    else:
        spent += float(got.get("amount") or 0) - price
    return got

def bill():
    line = f"这次扣费 ${spent - sum(unsure):.4f}"
    if unsure:
        line += f"；另有 {len(unsure)} 次没确认扣没扣，按最高价共 ${sum(unsure):.4f} 记进预算，请在控制台调用记录里核对"
    return line

STATE, FEEDS, HOOK = Path("state.json"), Path("feeds"), os.environ.get("FEISHU_WEBHOOK")
state = json.loads(STATE.read_text("utf-8")) if STATE.exists() else {"accounts": {}, "unsent": []}

def save():
    Path("state.json.tmp").write_text(json.dumps(state, ensure_ascii=False), "utf-8")
    os.replace("state.json.tmp", STATE)

def find(line):
    """名单里的一行换成编号和名字。直接写编号的不用查，别的花一次钱，只查一次。"""
    if known := re.search(r"gh_\w+", line):
        return {"id": known[0], "name": line.replace(known[0], "").strip() or known[0]}, None
    if "mp.weixin.qq.com" in line:
        got = get("wechat_mp/articles/get", PRICE, url=line)
        found = (got["data"].get("item") or {}).get("author") if got["code"] == "ok" else None
    else:
        got = get("wechat/accounts/search", PRICE, query=line)
        found = next((x for x in got["data"].get("items") or [] if x["name"] == line), None) if got["code"] == "ok" else None
    return found, got.get("message_zh") or "没有完全同名的号，换成它一篇文章的链接再试"

def rss(account):
    items = ""
    for x in account["articles"]:
        items += f"<item><title>{escape(x['title'] or '')}</title><guid isPermaLink=\"false\">{escape(x['id'])}</guid>"
        items += f"<link>{escape(x['url'])}</link>" if x["url"] else ""
        items += f"<pubDate>{format_datetime(datetime.fromisoformat(x['published_at'].replace('Z', '+00:00')))}</pubDate>" if x["published_at"] else ""
        items += f"<description>{escape(x['text'] or '')}</description></item>"
    return (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{escape(account["name"])}</title>'
            f"<link>https://mp.weixin.qq.com/</link><description>{escape(account['name'])}</description>{items}</channel></rss>")

def message(texts):
    """一条飞书消息的请求体。"""
    body = {"msg_type": "text", "content": {"text": "公众号更新\n\n" + "\n\n".join(texts)}}
    if secret := os.environ.get("FEISHU_SECRET"):  # 机器人开了“签名校验”才要
        body["timestamp"] = str(int(time.time()))
        key = f"{body['timestamp']}\n{secret}".encode()
        body["sign"] = base64.b64encode(hmac.new(key, digestmod=hashlib.sha256).digest()).decode()
    return json.dumps(body, ensure_ascii=False).encode()

FEEDS.mkdir(exist_ok=True)
failed = False
for line in dict.fromkeys(filter(None, map(str.strip, Path("accounts.txt").read_text("utf-8-sig").splitlines()))):
    account = state["accounts"].get(line)
    if not account:
        found, why = find(line)
        if not found or not found.get("id"):
            print(f"{line}：没找到编号（{why}）")
            failed = True
            continue
        account = state["accounts"][line] = {"id": found["id"], "name": found.get("name") or found["id"], "started": False, "articles": []}
        save()
    got = get("wechat_mp/accounts/articles/list", PRICE, id=account["id"])
    if got["code"] != "ok":
        print(f"{account['name']}：这次没取到（{got.get('message_zh') or got['code']}），下次再取")
        failed = True
        continue
    seen = {x["id"] for x in account["articles"]}
    fresh = [{k: x.get(k) for k in ("id", "url", "title", "text", "published_at")} for x in got["data"].get("items") or [] if x["id"] not in seen]
    if account["started"] and HOOK:  # 第一次只建底，不把旧文章推进群
        state["unsent"] += [f"【{account['name']}】{x['title'] or ''}\n{x['url'] or ''}" for x in fresh]
    account["started"] = True
    account["articles"] = sorted(fresh + account["articles"], key=lambda x: x["published_at"] or "", reverse=True)[:100]
    save()  # 花钱取到的先存好，再写 RSS、推飞书
    (FEEDS / f"{account['id']}.xml").write_text(rss(account), "utf-8")
    print(f"{account['name']}（{account['id']}）：新文章 {len(fresh)} 篇，订阅源共 {len(account['articles'])} 篇")

while HOOK and state["unsent"]:  # 没推成功的留在 state.json 里，下次补推，不用重新取
    n = 1
    while n < len(state["unsent"]) and len(message(state["unsent"][:n + 1])) <= 19_000:  # 飞书一条最多 20 KB
        n += 1
    try:
        ask = urllib.request.Request(HOOK, message(state["unsent"][:n]), {"Content-Type": "application/json"})
        with urllib.request.urlopen(ask, timeout=20) as r:
            answer = json.load(r)
        if answer.get("code"):
            raise ValueError(answer)
    except (OSError, http.client.HTTPException, ValueError) as e:
        print(f"飞书没收（{e}），{len(state['unsent'])} 篇留到下次补推")
        failed = True
        break
    state["unsent"] = state["unsent"][n:]
    save()
    print(f"推到飞书 {n} 篇")
    time.sleep(1)  # 飞书限每分钟 100 条、每秒 5 条
print(bill())
sys.exit(1 if failed else 0)
```

## 出处

2026-12-23 读取：[wewe-rss 仓库](https://github.com/cooderl/wewe-rss)、[we-mp-rss 仓库](https://github.com/rachelos/we-mp-rss)、[Wechat2RSS 部署说明](https://wechat2rss.xlab.app/deploy/)、[RSSHub 的公众号路由](https://github.com/DIYgod/RSSHub/blob/master/lib/routes/wechat/namespace.ts)、[飞书自定义机器人文档](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [wewe-rss 常见故障](https://dataxapi.com/zh/answers/wewe-rss-not-working/?ref=gh-guide-wechat-rss) · [公众号全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp.md)

DataXAPI 团队
