# 怎么查一个抖音号有没有商品橱窗、能不能直播带货、是不是蓝 V？

1 次调用：douyin.users.get 传主页链接、加 view=full，$0.002，返回 ext.has_shop（有没有橱窗）、ext.live_commerce（能不能直播带货）、ext.is_live（是否正在直播）、ext.is_business（是否蓝 V）、认证那行字和 IP 属地。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 字段怎么读？

`url` 可以是网页主页链接、手机分享页、v.douyin.com 短链接或整段分享文字；有 sec_uid 就填 `id`。

| 字段 | 是什么 |
| --- | --- |
| `ext.has_shop` | 主页是否有商品橱窗入口 |
| `ext.live_commerce` | 平台是否标了可以直播带货 |
| `ext.is_live`、`ext.live_room_id` | 取数时是否在直播，在播时的直播间编号 |
| `ext.verified_label`、`ext.is_business` | 认证标旁边那行字；是不是企业、机构或店铺认证 |
| `ext.ip_location` | 主页显示的 IP 属地 |

## 只知道主播的名字，怎么查在不在播？

用 `douyin.lives.search`，`query` 填抖音号或昵称，$0.02 一页。返回一页账号，带抖音号、昵称和粉丝数，同名或名字相近的用抖音号区分；加 `view=full`，还有是否在播（`ext.is_live`），以及在播时的直播间编号和标题。它按账号找，不按直播内容找。已经有主页链接或 sec_uid 时，用上面的 `douyin.users.get` 查更省。

参数、真实返回和价格见[抖音直播搜索接口](../apis/douyin/lives/search.md)。

## 能用来做什么？

给一批达人打标签：哪些在带货、哪些是品牌官号。要看达人在星图上的电商带货等级，用星图达人搜索 `douyin.xingtu.creators.search` 的 `ext.ecommerce_level`（加 `view=full`）。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 50 个抖音号（贴主页链接），标出有橱窗的、能直播带货的、蓝 V 的，做成表”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音用户资料，$0.002 / 次
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' 'view=full'

# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 返回长什么样

`douyin.users.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 名称 | 衡… |
| 粉丝 | 4,022 |
| 作品 | 1,094 |
| 关注 | 115 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- [100 万粉丝的星图报价怎么查？按粉丝段批量查抖音达人报价](douyin-xingtu-rates-by-followers.md)
- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-account-showcase-live-selling/
