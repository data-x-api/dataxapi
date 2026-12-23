# Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据

能接，不用登录这些平台。做法都是在工具里加一个 DataXAPI 的地址和一把 Key：**n8n** 导入下面的工作流；**Dify** 粘贴下面的 OpenAPI 定义，或装插件；**扣子**按它的文档建一个 MCP 类型的插件。小红书搜一页、抖音搜一页、公众号读一页文章，各 $0.02；每天各取一次，一个月约 $1.80。

核对日期：2026-12-23。n8n 的工作流在 2.50.19 上真跑过；Dify 的定义用 Dify 1.21.0 自己的解析代码检查过，能读出 4 个工具，没有在 Dify 界面里跑；扣子的步骤按它的官方文档配置，没有实跑。

## 先准备一把 Key

在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-workflow)建一把，给它设每日花费上限，因为工作流会自己反复跑。新账户免费试用最多 333 次、共 $0.10，不用绑卡。先在终端试一下 Key 通不通：

```bash
curl -s -G "https://api.dataxapi.com/v1/xiaohongshu/notes/search" \
  --data-urlencode "query=便携咖啡机" -d sort=popular \
  -H "Authorization: Bearer 你的Key" -H "X-Max-Price: 0.02" -H "X-Source: gh-guide-workflow"
```

返回里笔记在 `data.items`，标题在 `title`，点赞在 `metrics.likes`，这次扣了多少在 `meta.billing.amount`。

## n8n：导入这个工作流

它每天 9 点取小红书、抖音、公众号各一页，整理成一张表，后面接飞书、谷歌表格、数据库都行。

1. 新建凭证：类型选 **Header Auth**，Name 填 `Authorization`，Value 填 `Bearer 你的Key`。
2. 新建工作流，右上角菜单选 **Import from File**，或者把下面这段直接粘贴到画布上。
3. 点开 **DataXAPI** 节点，选上刚建的凭证。
4. 在**要取什么**节点里改关键词和公众号编号，点运行，先看一次结果。
5. 核对时区：工作流菜单 → **Settings → Timezone**。这份文件里写的是 `Asia/Shanghai`；改成别的，“每天 9 点”就按那个时区算。
6. 点 **Save**，再点 **Publish**。只保存不发布，定时那一路不会自己跑。

```json
{
  "name": "每天取小红书、抖音、公众号",
  "settings": {"executionOrder": "v1", "timezone": "Asia/Shanghai"},
  "nodes": [
    {"id": "a1", "name": "手动运行", "type": "n8n-nodes-base.manualTrigger", "typeVersion": 1, "position": [0, 0], "parameters": {}},
    {"id": "a2", "name": "每天 9 点", "type": "n8n-nodes-base.scheduleTrigger", "typeVersion": 1.2, "position": [0, 180], "parameters": {"rule": {"interval": [{"field": "days", "triggerAtHour": 9}]}}},
    {"id": "a3", "name": "要取什么", "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [220, 90], "parameters": {"jsCode": "// 改这里：关键词和公众号编号。每行一次调用。\nconst calls = [\n  { platform: '小红书', path: 'xiaohongshu/notes/search', qs: { query: '便携咖啡机', sort: 'popular' } },\n  { platform: '抖音', path: 'douyin/videos/search', qs: { query: '便携咖啡机', sort: 'popular' } },\n  { platform: '公众号', path: 'wechat_mp/accounts/articles/list', qs: { id: 'gh_240fbf8b33e4' } },\n];\n// 每次调用一个幂等键：这一轮里重试多少次都带同一个，不会扣第二次\nconst run = `n8n-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;\nreturn calls.map((call, i) => ({ json: { ...call, key: `${run}-${i}` } }));"}},
    {"id": "a4", "name": "DataXAPI", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [440, 90], "onError": "continueRegularOutput", "parameters": {"url": "=https://api.dataxapi.com/v1/{{ $json.path }}", "authentication": "genericCredentialType", "genericAuthType": "httpHeaderAuth", "sendQuery": true, "specifyQuery": "json", "jsonQuery": "={{ JSON.stringify($json.qs) }}", "sendHeaders": true, "headerParameters": {"parameters": [{"name": "X-Max-Price", "value": "0.02"}, {"name": "Idempotency-Key", "value": "={{ $json.key }}"}, {"name": "X-Source", "value": "gh-guide-n8n"}]}, "options": {"timeout": 90000, "response": {"response": {"fullResponse": true, "neverError": true, "responseFormat": "json"}}}}},
    {"id": "a5", "name": "整理成一张表", "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [660, 90], "parameters": {"jsCode": "const asked = $('要取什么').all();\nreturn $input.all().flatMap((got, i) => {\n  const 平台 = asked[i].json.platform;\n  const { body } = got.json;\n  if (body?.code !== 'ok') { // 没取到也留一行，写明原因，别当成没有新内容\n    const 原因 = body?.message_zh ?? '没等到完整的回答';\n    const 核对 = typeof body?.charged === 'boolean' ? '' : '，请在控制台调用记录里核对扣没扣';\n    return [{ json: { 平台, 状态: `没取到：${原因}${核对}`, 标题: '', 作者: '', 点赞: '', 发布时间: '', 链接: '' } }];\n  }\n  const items = body.data?.items ?? [];\n  if (!items.length) return [{ json: { 平台, 状态: '这次没有内容', 标题: '', 作者: '', 点赞: '', 发布时间: '', 链接: '' } }];\n  return items.map((x) => ({ json: {\n    平台,\n    状态: '取到',\n    标题: (x.title || x.text || '').slice(0, 60),\n    作者: x.author?.name ?? '',\n    点赞: x.metrics?.likes ?? '',\n    发布时间: x.published_at ?? '',\n    链接: x.url ?? '',\n  } }));\n});"}}
  ],
  "connections": {
    "手动运行": {"main": [[{"node": "要取什么", "type": "main", "index": 0}]]},
    "每天 9 点": {"main": [[{"node": "要取什么", "type": "main", "index": 0}]]},
    "要取什么": {"main": [[{"node": "DataXAPI", "type": "main", "index": 0}]]},
    "DataXAPI": {"main": [[{"node": "整理成一张表", "type": "main", "index": 0}]]}
  }
}
```

2026-12-23 实际运行：得到 64 行（小红书 20、抖音 7、公众号 37），扣费 $0.06。表里前几行：

| 平台 | 状态 | 标题 | 点赞 | 发布时间 |
|---|---|---|---:|---|
| 小红书 | 取到 | 盘点一下我认为值得推荐的便携咖啡机 | 731 | 2026-02-06 |
| 小红书 | 取到 | 大爷发明出了能装在口袋里的便携式咖啡机 | 584 | 2026-01-15 |
| 抖音 | 取到 | 便携咖啡机太好用啦！#咖啡机 #便携咖啡机 #家居生活 … | 11025 | 2023-09-05 |
| 公众号 | 取到 | 乌兰察布，被互联网大厂「包场」了 | | 2026-12-23 |

“状态”这一列平时都是“取到”。哪个来源没取到，也会留一行，写明原因，比如 Key 不对、余额不足、超时，不会变成一张看着正常的空表。每次调用带自己的幂等键，这个节点没开自动重试；要开，重试带的也是同一个键，不会扣第二次。

不想手写请求，自己部署的 n8n 可以装社区节点 [`n8n-nodes-dataxapi`](https://github.com/data-x-api/n8n-nodes-dataxapi)：Settings → Community Nodes → Install，填包名。

## Dify：粘贴这份定义

1. **集成 → 工具 → Swagger API**，新建一个自定义工具。
2. 把下面这段粘贴进去。
3. 鉴权方式选 **API Key**，请求头 `Authorization`，前缀 `Bearer`，值填你的 Key。
4. 保存后得到 4 个工具，在工作流里当节点用，或加给 Agent。

```yaml
openapi: 3.1.0
info:
  title: DataXAPI
  description: 查小红书、抖音、公众号的公开数据。每次调用取一页，每页 0.02 美元。
  version: "1.0"
servers:
  - url: https://api.dataxapi.com/v1
paths:
  /xiaohongshu/notes/search:
    get:
      operationId: xiaohongshu_search
      summary: 按关键词搜小红书笔记，一页约 20 条，每次 0.02 美元
      parameters:
        - { name: query, in: query, required: true, description: 搜索词, schema: { type: string } }
        - { name: sort, in: query, description: 排序：relevance 综合，latest 最新，popular 最多点赞, schema: { type: string, enum: [relevance, latest, popular] } }
        - { name: published_within, in: query, description: 只要最近多久发布的, schema: { type: string, enum: [day, week, half_year] } }
      responses: { "200": { description: 一页笔记 } }
  /douyin/videos/search:
    get:
      operationId: douyin_search
      summary: 按关键词搜抖音视频，一页约 10 条，每次 0.02 美元
      parameters:
        - { name: query, in: query, required: true, description: 搜索词, schema: { type: string } }
        - { name: sort, in: query, description: 排序：relevance 综合，latest 最新，popular 最多点赞, schema: { type: string, enum: [relevance, latest, popular] } }
        - { name: published_within, in: query, description: 只要最近多久发布的, schema: { type: string, enum: [day, week, half_year] } }
      responses: { "200": { description: 一页视频 } }
  /wechat/accounts/search:
    get:
      operationId: wechat_find_account
      summary: 按名字找公众号，拿到它的编号（多数 gh_ 开头），每次 0.02 美元
      parameters:
        - { name: query, in: query, required: true, description: 公众号名字, schema: { type: string } }
      responses: { "200": { description: 公众号列表 } }
  /wechat_mp/accounts/articles/list:
    get:
      operationId: wechat_articles
      summary: 按公众号编号取最近一页文章，从新到旧，每次 0.02 美元
      parameters:
        - { name: id, in: query, required: true, description: 公众号编号（多数 gh_ 开头）, schema: { type: string } }
      responses: { "200": { description: 一页文章 } }
```

另外两种接法：

- **装插件**：插件页 → 从 GitHub 安装 → `data-x-api/dify-plugin-dataxapi`，填一次 Key，见[插件说明](https://github.com/data-x-api/dify-plugin-dataxapi)。
- **接 MCP**：集成 → 工具 → MCP，添加 HTTP 服务，地址 `https://api.dataxapi.com/mcp`，自定义请求头 `Authorization: Bearer 你的Key`。让 Agent 自己决定查什么时用这个；请求头这一栏 Dify 1.9.0 起才有。

工作流步骤固定，用自定义工具，花费好算；让模型自己找接口，用 MCP。

## 扣子：建一个 MCP 插件

按文档配置，没有实跑。扣子的文档现在把这个产品叫“TRAE 编程轻量版”，入口是：登录 **TRAE 编程轻量版（低代码）**（在新版首页，就点右上角的“回到旧版”），选工作空间，左侧点**资源库**，右上角**+资源 → 插件**，类型选 **MCP**，照下面填：

| 字段 | 填什么 |
|---|---|
| 插件 URL | `https://api.dataxapi.com/mcp` |
| 授权方式 | Service → Service token / API key |
| 位置 | Header |
| Parameter name | `Authorization` |
| Service token / API key | `Bearer 你的Key`（Bearer 后面有一个空格） |

创建后它会自动同步出工具列表。先在试运行里跑 `find`，它不收费；再发布插件，发布后才能加进智能体和工作流。然后这样说：

> 用 DataXAPI 在小红书搜“便携咖啡机”，按点赞最多排，只取一页，先告诉我多少钱，等我确认。列出标题、点赞和链接。

插件里的 Key 是大家共用的，谁用都花你的余额：只给自己和团队用，不要上架，并给这把 Key 设每日上限。

## 一个月多少钱

| 用量 | 每轮调用 | 一个月（30 天） |
|---|---:|---:|
| 小红书、抖音各 1 个词，1 个公众号，每天一次 | 3 次 | $1.80 |
| 小红书、抖音各 5 个词，10 个公众号，每天一次 | 20 次 | $12 |
| 上一行改成每周一次（4 周） | 20 次 | $1.60 |

这是数据的钱。Dify、扣子里大模型的用量由它们另算。

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`xiaohongshu.notes.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/notes/search.md) | 按词搜小红书笔记 | $0.02 |
| [`douyin.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/videos/search.md) | 按词搜抖音视频 | $0.02 |
| [`wechat.accounts.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat/accounts/search.md) | 用名字找公众号编号 | $0.02 |
| [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md) | 一个公众号最近一页文章 | $0.02 |

换成别的平台，地址照着接口编号写：点换成斜杠，前面加 `https://api.dataxapi.com/v1/`。全部接口见[目录](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis.md)。

## 别的办法

| 办法 | 花费 | 要准备什么、有什么限制 |
|---|---|---|
| 平台官方接口 + HTTP 节点 | 看各平台公布的规则 | 要资质和用户授权，拿到的是自己的或授权给你的账号，见[官方开放平台各能拿到什么](../answers/official-open-platforms.md) |
| 工具商店里别人做的插件 | 看各家 | 数据从哪来、要不要你的平台 Cookie，各家不同 |
| 自己部署开源采集程序，再用 HTTP 节点去调 | 软件免费 | 自己的服务器和平台账号。常被提到的 MediaCrawler，仓库写着已停止维护 |
| 本篇的接法 | 这几个接口一次 $0.02 | 一把 Key；不用平台账号 |

DataXAPI 适合要在工作流里定时取公开数据、又要能算清每次花多少的人。

## 常见问题

**报 401？** 请求头要写成 `Bearer` 加一个空格再加 Key。n8n 里最常见的是凭证的 Value 只填了 Key。

**一次只有一页，怎么多取？** 把返回里的 `page.next_cursor` 当作 `cursor` 参数再调一次，下一页是新的一次调用，另外计费。

**怎么保证不会花超？** 给这把 Key 设每日上限；每次请求带 `X-Max-Price`，超过这个价的调用不会执行。

## 出处

2026-12-23 读取：[Dify 的工具文档](https://docs.dify.ai/zh/cloud/use-dify/workspace/tools)、[扣子：基于 MCP 创建插件](https://docs.coze.cn/guides_create_a_plugin_based_on_mcp)、[MediaCrawler 仓库](https://github.com/NanmiCoder/MediaCrawler)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [给 AI 助手接同样的数据](data-for-ai-assistants.md) · 官网的分步说明：[Dify](https://dataxapi.com/zh/integrations/dify/?ref=gh-guide-workflow)、[扣子](https://dataxapi.com/zh/integrations/coze/?ref=gh-guide-workflow)、[n8n](https://dataxapi.com/zh/integrations/n8n/?ref=gh-guide-workflow)

DataXAPI 团队
