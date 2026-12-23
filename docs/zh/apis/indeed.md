# Indeed API

DataXAPI 按关键词和城市搜 Indeed 美国职位，带公司、薪资范围、职位说明和申请链接，一次 15 条，每次 $0.0003，1,000 次 $0.30。不用 Indeed 雇主账号。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Indeed 职位搜索](https://dataxapi.com/zh/apis/indeed/jobs/search.md) | 关键词 + 所在地，照平台的原话写 · `GET /v1/indeed/jobs/search` | 招聘职位列表 | $0.0003/次 |
| [Indeed 职位详情](https://dataxapi.com/zh/apis/indeed/jobs/get.md) | 编号 · `GET /v1/indeed/jobs/get` | 招聘职位 | $0.0020/次 |

## Indeed 的 2 个接口，各取什么

- [Indeed 职位详情](https://dataxapi.com/zh/apis/indeed/jobs/get.md)：用职位编号查 Indeed 上的公司、地点、职位说明、薪资范围和申请链接。
- [Indeed 职位搜索](https://dataxapi.com/zh/apis/indeed/jobs/search.md)：按关键词和城市搜 Indeed 美国职位：职位、公司、地点、职位说明、薪资范围和申请链接，可翻页。

## 接口

### 职位 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Indeed 职位搜索](https://dataxapi.com/zh/apis/indeed/jobs/search.md) | 关键词 + 所在地，照平台的原话写 · `GET /v1/indeed/jobs/search` | 招聘职位列表 | $0.0003/次 |
| [Indeed 职位详情](https://dataxapi.com/zh/apis/indeed/jobs/get.md) | 编号 · `GET /v1/indeed/jobs/get` | 招聘职位 | $0.0020/次 |

## 用 DataXAPI 实查：纽约软件工程师开多少工资

用 `indeed.jobs.search` 搜 `software engineer`、`New York`，一次 15 个职位，来自 14 家公司，全部写了年薪。下限中位 $130,000，上限中位 $160,000，最低的从 $78,467 起，最高的到 $275,000。纽约要求招聘启事写薪资，所以这个城市的数据特别全。

录于 2026-12-18。价格和结果随时在变，再调一次就是当天的。

## Indeed 官方接口给谁用

给招聘方和招聘软件。Indeed 的接口用来同步、发布职位（Job Sync API）、接收应聘者和回传处理结果；研究劳动力市场的 Hiring Lab API 给的是汇总数据。按关键词搜全站职位，不在它的接口列表里。

| 你要什么 | 官方接口 | 用 DataXAPI |
| --- | --- | --- |
| 按关键词搜全站职位 | 不提供 | `indeed.jobs.search`，每次 $0.0003 |
| 发布自己的职位 | Job Sync API | 不做这个，只读公开数据 |
| 一个职位的完整说明 | 不提供 | `indeed.jobs.get`，每次 $0.0020 |

读取于 2026-12-22，来自平台自己的文档：[Indeed：接口指南](https://docs.indeed.com/api-guides/)

## 调用前要知道的

- **每页条数**：列表每页 15 条。每个列表都能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。
- **给不了的字段**：2 个接口里有 2 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。

## 常见问题

### 领英和 Glassdoor 的职位也能查吗？

能，用同一个 Key：`linkedin.jobs.get` 按职位编号查详情，每次 $0.0030；`glassdoor.jobs.search` 列出一家公司的在招职位和薪资，每次 $0.0030；`google_search.jobs.search` 汇总多个招聘网站，每次 $0.0020。

### 通过 API 能拿到 Indeed 的哪些数据？

2 个接口：jobs。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 Indeed API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/indeed/jobs/get`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### Indeed API 怎么收费？

按次收费，没有订阅。一次 $0.0003 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

## 怎么做和常见问题

- [Indeed、领英、Glassdoor 的招聘数据有没有 API？](https://dataxapi.com/zh/answers/job-postings-data-api.md)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-23 01:25 UTC。目录修订号 973ccc0e2a65106f。 [网页版](https://dataxapi.com/zh/apis/indeed/)
