# LinkedIn API 价格（2026）：官方接口能取什么，个人资料、职位、公司、帖子每千条多少钱

LinkedIn 官方 API 先看权限：任何开发者都能自助开通的权限，只能读授权登录的那个人自己的姓名、头衔、头像和邮箱，别人的资料、职位、公司主页和帖子都不在其中，其余权限要 LinkedIn 审核批准。用 DataXAPI，职位搜索一页 10 条 $0.0008（1,000 条 $0.08），一个公开的个人资料 $0.004，一个公司主页 $0.002，不用申请 LinkedIn 应用。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按公司的账号名或链接取 LinkedIn 公司主页：名称、简介、关注者数、员工数、行业、规模、公司类型、总部、网站 | [`linkedin.companies.get`](../apis/linkedin/companies/get.md) | $0.002 / 次 |
| 按公司的账号名或链接取 LinkedIn 公司主页上公开展示的最近帖子（最多 10 条）：编号、链接、正文、发布时间 | [`linkedin.companies.posts.list`](../apis/linkedin/companies/posts/list.md) | $0.002 / 次 |
| 按帖子编号或链接取一条 LinkedIn 帖子：正文、作者、发布时间、点赞（全部心情）数、评论数、图片 | [`linkedin.posts.get`](../apis/linkedin/posts/get.md) | $0.002 / 次 |
| 按关键词或公司名搜 LinkedIn 广告库里的广告：广告主、文案、标题、图片和视频素材、落地页、投放起止时间等 | [`linkedin.ads.search`](../apis/linkedin/ads/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## LinkedIn 官方 API 能取什么，谁能开通？

LinkedIn 的开发者文档把权限分成两类：任何开发者在开发者门户里自助加上的开放权限，和要 LinkedIn 明确批准的合作伙伴项目。

| 权限或项目 | 能做什么 | 谁能开通 |
| --- | --- | --- |
| 用 LinkedIn 登录（OpenID Connect） | 授权登录的人自己的姓名、头衔、头像和主邮箱 | 任何开发者，自助开通 |
| Share on LinkedIn | 替授权的人发帖、评论、点赞 | 任何开发者，自助开通 |
| 广告（Marketing） | 广告相关的集成 | 申请，经 LinkedIn 批准 |
| Sales Navigator（SNAP） | Sales Navigator 的分析、展示、CRM 数据核对、匹配到的公开资料 | 批准的 SNAP 合作伙伴 |
| 招聘（Talent） | 对接招聘系统、站内申请、付费职位发布 | 申请成为合作伙伴 |
| 职位发布 API（Job Posting） | 替客户把职位发到 LinkedIn，不是读别家的职位 | 目前不接受新的合作伙伴 |
| 合规（Compliance） | 存档、监控会员的动态 | 已关闭，不能申请 |

## 这对取数意味着什么？

自助能开的权限只管授权的那个人自己；要读别人公开的资料、职位、公司主页和帖子，开放权限里没有，合作伙伴项目要申请、审核，招聘方向的职位发布 API 还写着暂不接受新合作伙伴。

依据：LinkedIn 开发者文档的《Getting Access to LinkedIn APIs》和《Job Posting API Overview》，2026-12-02 核对。

DataXAPI 读的是 LinkedIn 上公开能看到的内容，一把 Key 按次付费，不用你申请 LinkedIn 应用，也不用你的 LinkedIn 账号。

## DataXAPI 的 LinkedIn 接口每次、每千条多少钱？

按次计费，每千条按每次能给多少条折算。失败不收费，每次返回都写明扣了多少。

全部 LinkedIn 接口的价格见[LinkedIn API 价格表](https://dataxapi.com/zh/pricing/linkedin/?ref=gh-answers)。

| 想取什么 | 接口 | 每次 | 每 1,000 条 |
| --- | --- | --- | --- |
| 按关键词（可加地点）搜职位，一页 10 条 | [`linkedin.jobs.search`](../apis/linkedin/jobs/search.md) | $0.0008 | 100 页 $0.08 |
| 一个人公开的个人资料：头衔、简介、所在地、粉丝和人脉数、工作经历、教育、技能 | [`linkedin.users.get`](../apis/linkedin/users/get.md) | $0.004 | 1,000 份 $4.00 |
| 一个人发的帖子，一页最多 50 条 | [`linkedin.users.posts.list`](../apis/linkedin/users/posts/list.md) | $0.008 | 20 页 $0.16 |
| 一个公司主页：简介、关注者数、员工数、行业、规模、总部、官网 | [`linkedin.companies.get`](../apis/linkedin/companies/get.md) | $0.002 | 1,000 家 $2.00 |
| 按关键词找公司主页，一次最多 20 个 | [`linkedin.companies.search`](../apis/linkedin/companies/search.md) | $0.008 | 50 次 $0.4 |
| 一个公司主页最新的帖子，最多 10 条 | [`linkedin.companies.posts.list`](../apis/linkedin/companies/posts/list.md) | $0.002 | 100 家 $0.2 |
| 一条帖子：正文、作者、时间、反应数、评论数 | [`linkedin.posts.get`](../apis/linkedin/posts/get.md) | $0.002 | 1,000 条 $2.00 |
| 一条帖子下的评论，最多 10 条，按时间从新到旧排，带评论人的姓名和头衔 | [`linkedin.posts.comments.list`](../apis/linkedin/posts/comments/list.md) | $0.005 | 按每次取满 10 条折算，100 次约 $0.5 |
| LinkedIn 广告库里的广告，一页约 24 条 | [`linkedin.ads.search`](../apis/linkedin/ads/search.md) | $0.002 | 42 页 $0.084 |

## 实测：一次能拿多少，够看多久？

2026 年 12 月我们自己取的，都没有用 LinkedIn 账号：

| 取什么 | 取了几次 | 一次拿到 |
| --- | --- | --- |
| 一个人发的帖子 | 17 个人，各 1 次 | 16 到 50 条，中位数 42 条；一半的人够看到三个多月以前 |
| 按关键词搜帖子 | 87 次 | 多数一页 10 条 |
| 一个公司主页的帖子 | 20 次 | 多数 10 条 |

## 职位搜索一页给什么？

2026-12-02 记录的一次真实返回：搜 `product manager`，地点 `London`，给了 10 条职位和翻下一页用的 `cursor`。前 5 条如下，每条还带招聘公司的账号名、主页链接和标志。

请求的 curl、Python、TypeScript 和命令行写法，见[LinkedIn 职位搜索 API](../apis/linkedin/jobs/search.md)。

| 职位 | 公司 | 地点 | 职位编号 |
| --- | --- | --- | --- |
| Sr Product Mgr II | Elsevier | London, England, United Kingdom | [4444364063](https://www.linkedin.com/jobs/view/4444364063/) |
| Senior Product Manager - Tech, Prime Video Commerce | Prime Video & Amazon MGM Studios | London, England, United Kingdom | [4477837606](https://www.linkedin.com/jobs/view/4477837606/) |
| Senior Product Manager, Apache Kafka and Clients - Confluent | IBM | London, England, United Kingdom | [4493020905](https://www.linkedin.com/jobs/view/4493020905/) |
| Senior Product Manager - Tech, PV Commerce & International Product | Prime Video & Amazon MGM Studios | London, England, United Kingdom | [4494681638](https://www.linkedin.com/jobs/view/4494681638/) |
| Senior Product Manager, Cloudflare Workers | Cloudflare | Greater London, England, United Kingdom | [4476441345](https://www.linkedin.com/jobs/view/4476441345/) |

## 一个公司主页

[`linkedin.companies.get`](../apis/linkedin/companies/get.md) 传公司的账号名（主页链接里 /company/ 后面那一段）或主页链接，一次调用拿到名称、简介、关注者数、员工数、行业、规模、公司类型、总部和官网。

## 个人资料、帖子和评论

[`linkedin.users.get`](../apis/linkedin/users/get.md) 按个人主页链接里的账号名取公开的资料：姓名、头衔、简介、所在地、粉丝和人脉数、工作经历、教育和技能，只有主页公开显示的内容，没有邮箱、电话等联系方式。

[`linkedin.users.posts.list`](../apis/linkedin/users/posts/list.md) 取这个人自己发的帖子，新的在前，带正文、时间、反应、评论、转发数和图片。[`linkedin.posts.comments.list`](../apis/linkedin/posts/comments/list.md) 按帖子链接取一条帖子下的评论，最多 10 条，按时间从新到旧排，带正文、时间、点赞和回复数，以及评论人的姓名、账号名、头像和头衔。

## 不写代码怎么取？

接上 DataXAPI 后直接说：“在 LinkedIn 上搜伦敦的 data engineer 职位，取 5 页，做成表格：职位、公司、地点、链接，再按公司数一下各招几个”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# LinkedIn 公司主页，$0.002 / 次
npx dataxapi call linkedin.companies.get 'username=nasa'

# LinkedIn 公司帖子，$0.002 / 次
npx dataxapi call linkedin.companies.posts.list 'username=unesco'

# LinkedIn 帖子详情，$0.002 / 次
npx dataxapi call linkedin.posts.get 'id=7514400676702195712'
```

## 返回长什么样

`linkedin.companies.posts.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 发布时间 (UTC) |
| --- | --- |
| Rachana, 17, from Nepal is provi… | 2026-10-12 13:00 |
| At 16, Theda thought marriage wa… | 2026-10-11 04:00 |
| Nepal produces only around 0.1%… | 2026-10-10 10:10 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-02。

- LinkedIn 开发者文档：Getting Access to LinkedIn APIs
- LinkedIn 开发者文档：Job Posting API Overview

## 接着看

- [LinkedIn 广告库 API：按关键词或公司名查广告](linkedin-ad-library-api.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/linkedin-api-pricing/
