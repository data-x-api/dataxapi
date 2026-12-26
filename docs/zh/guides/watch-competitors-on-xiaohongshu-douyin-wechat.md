# 每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉

用现成的 [social-media-monitor](https://github.com/data-x-api/social-media-monitor)：把关键词、账号、作品写进一个文本名单，每天跑一次，它列出新发的内容、哪条涨了多少、谁改了标题，存成日报和表格，也能推到飞书、企业微信、钉钉群。数据来自 DataXAPI，不用平台账号、Cookie 或扫码，按次付费，失败不收费。盯 3 个小红书关键词，加上小红书、抖音、公众号各 5 个账号，一个月约 $8 到 $12。

核对日期：2026-12-24。价格以[线上目录](https://dataxapi.com/zh/pricing/?ref=gh-guide-monitor)为准。

只交一张周表，可以按任务直接选脚本。看[达人作品的赞评变化](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/batch/get.md)，看[同一品牌在抖音和小红书的新帖](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/search.md)，或[从两份公众号目录选稿写简报](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/articles/get.md)。每份都有脱敏样表、实扣金额和下周自己重跑的命令。

## 群里收到的是这样

2026-12-24 早上真跑的一次，盯的是一个奶茶品牌出联名款的当天：

<img src="https://raw.githubusercontent.com/data-x-api/social-media-monitor/main/docs/feishu-card.png" width="480" alt="飞书群里的同行早报：小红书、抖音、公众号的新内容，和盯着的作品涨了多少">

最上面三条是互动最多的，后面按“平台 · 关键词 / 账号 / 作品”分开写。新内容多的时候，群里每类先列最热的 8 条，其余的在本地日报里。

## 三步跑起来

**1. 下载，建名单**

```bash
git clone https://github.com/data-x-api/social-media-monitor && cd social-media-monitor
cp examples/xiaohongshu.txt watchlist.txt && cp .env.example .env
```

装了 [uv](https://docs.astral.sh/uv/) 的可以跳过下载：自己建一个 `watchlist.txt`，后面的 `python3 monitor.py` 都换成 `uvx social-media-monitor`。

打开 `watchlist.txt` 改成你要盯的，三个平台写在一起就行：

```text
[设置]
每次最多花 = 0.5
每月最多花 = 12
重点词 = 降价, 新品, 联名

[小红书 关键词]
露营咖啡

[小红书 账号]
https://www.xiaohongshu.com/user/profile/5c65661700000000100130cf

[抖音 账号]
https://www.douyin.com/user/MS4wLjABAAAAHVs7EA_Ho8tu5oe13OCW2MhZae91cg4nYs0YmR_42RY

[公众号 账号]
gh_240fbf8b33e4 36氪 [重点]
```

账号贴主页链接或分享文案最准，公众号贴它任意一篇文章的链接。行尾加 `[重点]`，它的新内容排在日报最前面。

**2. 填 Key 和群机器人地址**

在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-monitor)建一把 Key，填进 `.env` 的 `DATAXAPI_API_KEY=`。新账户免费试用最多 333 次、共 $0.10，不用绑卡。

要推到群里，就在群里加一个自定义机器人，把地址也填进 `.env`，填了哪个推哪个：

| 群 | 填哪一行 | 机器人的安全设置 |
|---|---|---|
| 飞书 | `FEISHU_WEBHOOK` | 选“关键词”就填“同行早报”；选“签名校验”就把密钥填进 `FEISHU_SECRET` |
| 企业微信 | `WECOM_WEBHOOK` | 不用设 |
| 钉钉 | `DINGTALK_WEBHOOK` | 选“关键词”就填“同行早报”；选“加签”就把密钥填进 `DINGTALK_SECRET` |

**3. 先看价，再跑**

```bash
python3 monitor.py plan   # 这次最多花多少，不花钱
python3 monitor.py run    # 跑一次
```

第一次只记下现有的内容当起点，从第二次开始报变化。Python 3.9 以上，不用装别的包；Windows 把 `python3` 换成 `py`。

不想敲命令，就把仓库地址发给 Claude Code、Codex 或 WorkBuddy，让它照 README 装好、写好名单、每天早上跑一次。现成的一句话在 [README](https://github.com/data-x-api/social-media-monitor#三步跑起来)里。

## 让它每天自己跑

Mac、Linux 在 `social-media-monitor` 文件夹里粘贴这一行，每天 8:07 跑：

```bash
(crontab -l 2>/dev/null; echo "7 8 * * * cd '$PWD' && '$(command -v python3)' monitor.py run >> data/run.log 2>&1") | crontab -
```

Windows 的写法在 [README](https://github.com/data-x-api/social-media-monitor#每天自动跑)里。那天电脑关着也没关系，下次跑会把中间的补上。

## 名单怎么定

| 你想知道 | 写在哪一栏 | 例子 |
|---|---|---|
| 同行今天发了什么 | 账号 | 竞品官方号、它常合作的博主 |
| 谁在聊这个品类、这个新品 | 关键词 | 品类词“露营咖啡”，新品名、联名名 |
| 某一条是不是要爆 | 作品 | 竞品刚发的主推视频、你们投放的那篇笔记 |
| 降价、上新第一时间知道 | `重点词` | 降价, 新品, 联名 |

先从 3 到 5 个账号、1 到 3 个词开始，跑两天看日报里有没有用，再加。大品牌的名字一天新发很多，换成“品牌 + 新品名”更省钱，也更准。

## 一个月多少钱

每天跑一次，按 30 天算：

| 名单 | 每天 | 一个月 |
|---|---:|---:|
| 5 个抖音账号 | $0.01 | $0.30 |
| 5 个公众号 | $0.10 | $3 |
| 3 个小红书关键词 | $0.06 到 $0.18 | $1.80 到 $5.40 |
| 3 个小红书关键词，小红书、抖音、公众号各 5 个账号 | $0.27 到 $0.39 | $8.10 到 $11.70 |

关键词按翻了几页算钱，默认最多 3 页，接上上次就停。`每次最多花`、`每月最多花` 到了就停下，日报里写明停在哪。

| 用到的接口 | 做什么 | 一次 |
|---|---|---|
| [`xiaohongshu.notes.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/notes/search.md) | 小红书按关键词搜最新笔记 | $0.02 |
| [`xiaohongshu.users.notes.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/users/notes/list.md) | 一个小红书账号最近的笔记 | $0.02 |
| [`douyin.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/search.md) | 抖音按关键词搜最新视频 | $0.02 |
| [`douyin.users.videos.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/users/videos/list.md) | 一个抖音账号最近的作品 | $0.002 |
| [`wechat.posts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/posts/search.md) | 用微信搜一搜按关键词找公众号文章 | $0.02 |
| [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md) | 一个公众号最近一页文章 | $0.02 |

## 常见问题

**日报里写“没查完”是什么意思？** 新内容太多，翻满了你设的页数还没接上上一次。日报会写连着看到了哪一刻、大约要翻几页才够，照着把 `关键词最多翻几页` 调大就行。没查完的不会写成“没有更新”。

**推到群里失败了，要重新花钱取吗？** 不用。日报先存在本地，下次运行先补推；想马上补推就运行 `python3 monitor.py push`，不花钱。

**写名字会不会盯错人？** 第一次跑完，日报最前面写着认下的是哪几个账号，看一眼就知道。有同名的它不替你选，会列出候选让你挑一行贴回名单。

**还能盯别的平台吗？** 能，写进同一份名单就行。视频号、B 站、微博、TikTok、X 能盯关键词、账号和单条作品；快手、Instagram、YouTube 的搜索不按发布时间排，盯账号和作品。B 站、微博一页 $0.002，视频号和快手的账号一页 $0.02。各平台怎么写见 [README](https://github.com/data-x-api/social-media-monitor#每个平台能盯什么)。

**只想订公众号，要 RSS？** 看[公众号转成 RSS、更新推到飞书](wechat-to-rss-and-feishu.md)。

**想盯达人的报价？** 看[批量查星图、蒲公英达人的报价](creator-rates-xingtu-pgy.md)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [小红书账号和关键词监控](https://dataxapi.com/zh/answers/xiaohongshu-creator-keyword-monitor/?ref=gh-guide-monitor) · [每天盯抖音同行](https://dataxapi.com/zh/answers/douyin-competitor-monitor-daily/?ref=gh-guide-monitor) · [公众号更新推到飞书](https://dataxapi.com/zh/answers/monitor-wechat-accounts-feishu/?ref=gh-guide-monitor)

DataXAPI 团队
