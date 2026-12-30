# 小红书笔记编号和 xhslink 短链接是什么？

笔记编号是笔记链接末尾那 24 位十六进制字符，用户编号也是这个格式。xhslink.com 链接是 App 复制出来的短链接，打开后跳到笔记或主页的完整链接。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按笔记编号或链接取一篇小红书笔记：标题、正文、作者、互动数、图片，以及是不是报备过的品牌合作笔记 | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取小红书账号资料：昵称、小红书号、简介、粉丝数、关注数、笔记数、是否认证等 | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 在哪里看到

笔记编号是浏览器地址栏里 `/explore/<编号>` 的末段，或者网页版分享链接 `/discovery/item/<编号>` 的末段。用户编号是 `/user/profile/<编号>` 的末段。两者都像 `0123456789abcdef01234567`（虚构）：数字加 a 到 f 的字母。

用户编号不是主页上显示的小红书号（用户自己定的），DataXAPI 把小红书号放在 `username` 里返回。小红书没有公开这两种格式；据公开的开源项目说明，单独的编号就是 24 位十六进制，xhslink.com 链接和另外两种写法一样当作笔记链接识别。

## 短链接

App 复制出来的是一段分享文案，里面有一个 `http://xhslink.com/<短码>`。短码里没有笔记编号，要打开一次才知道它跳到哪里。

DataXAPI 的 `url` 参数原样收它，单独贴或连同分享文案一起贴都行：我们打开一次短链接，看它跳到哪篇笔记或哪个主页，再从完整链接里取编号。打不开时，请贴完整链接或编号。

## 哪些接口用它

`xiaohongshu.notes.get` 和 `xiaohongshu.notes.comments.list` 收笔记编号（`id`）或链接（`url`）。`xiaohongshu.users.get` 和 `xiaohongshu.users.notes.list` 收用户编号（`id`）或主页链接（`url`）。搜索结果里的编号原样传进去就行。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书笔记详情，$0.02 / 次
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# 小红书笔记评论，$0.02 / 次
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# 小红书用户资料，$0.02 / 次
npx dataxapi call xiaohongshu.users.get 'id=63bed214000000002702b862'

# 小红书笔记评论连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`xiaohongshu.notes.get` 在 2026-10-10 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 这画风，很 J-Hope… |
| 作者 | N… |
| 赞 | 927 |
| 评论 | 122 |
| 分享 | 256 |
| 收藏 | 59 |
| 发布时间 (UTC) | 2026-10-09 01:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- MediaCrawler（开源项目）：识别笔记编号
- MediaCrawler（开源项目）：链接写法

## 接着看

- [小红书数据接口哪个好？官方开放平台、第三方接口、自己爬怎么选](best-xiaohongshu-data-api.md)
- [Claude Code、Cursor、Codex 怎么读小红书，不用 Cookie](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp 登录老失效，有不用登录的小红书 MCP 吗](xiaohongshu-mcp-without-login.md)
- [小红书爬虫总被封，自己维护和按次调用各要花多少](xiaohongshu-scraper-blocked-cost.md)
- [小红书数据怎么导出？](export-xiaohongshu-data.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-note-id-and-xhslink/
