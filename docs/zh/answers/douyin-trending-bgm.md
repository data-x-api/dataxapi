# 抖音热门 BGM 每天怎么自动取？抖音音乐榜 API

1 次调用取全榜：douyin.trends.list 传 board=music，$0.002 一次，返回抖音音乐榜上的歌，每首带歌名、热度，完整档另有演唱者（ext.artist）；音乐榜不给名次，顺序就是榜上的顺序。每天定时调一次，就有一份每日热门 BGM 记录。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度 | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回什么？

每首歌一条：`id`（歌曲编号）、`name`（歌名）、`heat`（热度）、`ext.artist`（演唱者，要 `view=full`）。一次就是整张榜，不用翻页。要某首歌的音频文件地址、抖音有没有把它标成商用音乐，把它的 `id` 填进 `douyin.music.get`，$0.002 一次。

## 怎么按歌名找一首音乐？

不在榜上、手里也没有编号的歌，用另一个接口 `douyin.music.search` 搜：`query` 填歌名、歌手或风格，一页约 10 首，$0.02。每首带音乐编号、作者、时长、音频文件地址、用它发过作品的人数，以及抖音有没有把它标成商用音乐（`is_commercial`）。这个标记不等于授权，商用前要自己确认。

参数、真实返回和价格见[抖音音乐搜索接口](../apis/douyin/music/search.md)。

## 还有哪些榜？

同一个接口换 `board`：`hot_search` 热搜榜、`rising` 实时上升热点、`topics` 话题热榜、`searches` 热门搜索词，各 $0.002 一次。不想写代码，站上的抖音音乐榜免费页面也能直接看。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“每天早上 9 点取一次抖音音乐榜，存成表；每周一告诉我这周新上榜、热度涨得最快的 10 首歌”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音热榜，$0.002 / 次
npx dataxapi call douyin.trends.list

# 抖音热榜连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.trends.list --pages 5 --max-spend 0.01 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音搜索指数等于搜索次数吗？](douyin-search-index-vs-search-count.md)
- [抖音热点数据怎么用程序拉](douyin-hot-topics-by-program.md)
- [中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口](chinese-social-media-marketing-data-tools.md)
- [热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取](china-trending-api.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-trending-bgm/
