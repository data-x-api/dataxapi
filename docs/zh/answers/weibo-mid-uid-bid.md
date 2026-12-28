# 微博 mid、uid、bid 是什么？怎么从链接里拿

uid 是用户编号，主页链接 weibo.com/u/ 后面的数字；mid 是一条微博的数字编号；bid 是同一条微博在电脑版链接里的字母数字写法，比如 weibo.com/uid/后面那段。DataXAPI 取微博时传数字编号，或者把任意一种链接原样填进 url，一次 $0.002。DataXAPI 有十几个微博接口，一次 $0.002 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按微博编号取一条微博：全文（长微博也是全文）、作者、点赞、评论、转发、阅读数（视频微博是播放数）、图片、话题、IP 属地 | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 / 次 |
| 按微博编号取一页评论：正文、评论者、点赞数、回复数、发布时间、IP 属地 | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 / 次 |
| 按用户编号取微博用户资料：昵称、简介、头像、是否认证和认证说明、粉丝数、关注数、微博数，主页上的转评赞总数、获赞总数等 | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 / 次 |
| 按用户编号取一页该用户主页上的微博（原创和转发），新的在前：正文（长微博在这里是截短的）、点赞、评论、转发数、视频播放数等 | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 三种编号在链接里的位置

手机版链接 m.weibo.cn/detail/ 或 /status/ 后面通常就是 mid。

| 编号 | 例子 | 在哪 |
| --- | --- | --- |
| uid（用户） | `2803301701` | `weibo.com/u/2803301701` |
| mid（微博，数字） | `5352571897120856` | 手机版链接；接口返回的 `id` |
| bid（微博，字母数字） | 9 位左右的字母数字 | 电脑版链接 `weibo.com/uid/…` 的最后一段 |

## 不想自己转换怎么办？

不用转。`weibo.posts.get`、`weibo.posts.comments.list` 都收 `url`：电脑版链接后面是数字还是字母都行，手机版链接和整段分享文字也行。返回里的 `id` 就是 mid，`author.id` 就是 uid，之后可以直接用。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博详情，$0.002 / 次
npx dataxapi call weibo.posts.get 'id=5352571897120856'

# 微博评论，$0.002 / 次
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# 微博用户资料，$0.002 / 次
npx dataxapi call weibo.users.get 'id=2803301701'

# 微博评论连取 5 页，花到上限就停，存成文件
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`weibo.posts.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 全新… |
| 作者 | 小… |
| 赞 | 452 |
| 评论 | 235 |
| 发布时间 (UTC) | 2026-09-23 12:01 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [微博 MCP：在 Claude、Cursor 里查微博和热搜](weibo-mcp.md)
- [微博视频的播放量怎么用 API 取？](weibo-video-play-count.md)
- [微博数据接口哪里有？帖子、评论、热搜怎么取](weibo-data-apis.md)
- [微博爬虫被封之后怎么办](weibo-scraper-blocked.md)
- [写论文要采集微博评论、小红书笔记，不会写代码怎么办？](social-media-data-for-thesis-research.md)
- 教程：[批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](../guides/export-weibo-comments.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/weibo-mid-uid-bid/
