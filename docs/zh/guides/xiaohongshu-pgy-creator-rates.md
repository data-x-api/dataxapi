# 如何查小红书蒲公英博主报价和粉丝画像

用 2 个接口：小红书蒲公英博主搜索 → 小红书蒲公英博主粉丝画像。下面的示例一共 6 次调用，合计 $0.24；失败的调用不收费。

按内容方向在蒲公英上找博主，一页里就能看到每位的图文和视频报价；再取挑中博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各占多少。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：小红书蒲公英博主搜索

按搜索词找博主，匹配的是博主写的内容，一页 20 位。加 `view=full` 能看到图文报价 `ext.rate_image_note`、视频报价 `ext.rate_video_note`，以及阅读和互动的中位数。每条的 `id` 是蒲公英博主编号，下一步要它；`account_id` 是小红书用户编号，可以拿去查账号和笔记。（[小红书蒲公英博主搜索](../apis/xiaohongshu/pgy/creators/search.md)，$0.04 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.pgy.creators.search()
print(result["data"]["items"])
```

### 第 2 步：小红书蒲公英博主粉丝画像

把蒲公英博主编号放进 `id`，返回粉丝画像：`gender`、`age`、`province`、`city`、`interest`、`device` 每段一个占比 `share`，`measured_at` 是数据对应的那一天。（[小红书蒲公英博主粉丝画像](../apis/xiaohongshu/pgy/creators/audience/get.md)，$0.04 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.pgy.creators.audience.get(id="5c0017ef6b58b740c92463fb")
print(result["data"]["item"])
```

## 示例花多少钱

搜一页蒲公英博主（20 位，带报价），挑 5 位取粉丝画像

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [小红书蒲公英博主搜索](../apis/xiaohongshu/pgy/creators/search.md) | 1 | $0.04 | $0.04 |
| [小红书蒲公英博主粉丝画像](../apis/xiaohongshu/pgy/creators/audience/get.md) | 5 | $0.04 | $0.2 |
| 合计 | 6 |  | $0.24 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 蒲公英博主编号是 24 位十六进制，不是小红书号；其他蒲公英接口要的都是它。
- 搜一个没有博主匹配的词，平台也会给出沾边的博主，不会返回空，所以先看一眼内容类目 `categories` 对不对。一页 20 位，`page.next_cursor` 一小时内有效。
- 粉丝画像只给占比，不给各段人数（`count`）；城市等级、人群、消费这几组平台不给。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主粉丝画像，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 在小红书蒲公英搜做“咖啡”内容的博主，列出每位的图文报价和视频报价，再取报价最低的 5 位的粉丝画像。

## 接着看

- [小红书数码博主怎么批量筛](../answers/xiaohongshu-tech-creators.md)
- [怎么看一个小红书博主每天的涨粉、掉粉？](../answers/xiaohongshu-creator-follower-growth.md)
- [蒲公英博主怎么批量导出](../answers/export-xiaohongshu-pgy-creators.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](../answers/xiaohongshu-kol-selection-api.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](../answers/xiaohongshu-pgy-filter-values.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/xiaohongshu-pgy-creator-rates/
