# 怎么用 API 记录千问 AI 导购的完整回答和淘宝、天猫商品卡顺序？

用 DataXAPI 的 qwen.shopping.get 提交一个购物问题，取回千问回答正文和这次展示的商品卡。每个完成的问答固定收 $0.06，轮询和重读同一结果不重复扣费。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按问题取千问完整导购回答和实际推荐的商品卡，含商品编号、店名、标价、销量展示值和原始顺位 | [`qwen.shopping.get`](../apis/qwen/shopping/get.md) | $0.06 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 四步取回同一个问题的回答和商品卡

例如把“家用咖啡机推荐哪款性价比高”原样放进 `prompt`。每一步都使用同一把 API Key。提交后保存任务号，网络中断时就能接着查。

提交前为本次问答生成一个 `Idempotency-Key`。提交超时重试要复用原键和原报价。要在明天重新观察同一问题，才重新报价、换新键下单。

| 步骤 | 请求 | 下一步要用的值 |
| --- | --- | --- |
| 1. 报价 | POST /v1/jobs/quote | 把接口名和问题放入 items，保存 quote_ref 和 total_max_charge |
| 2. 提交 | POST 到 submit.path | 请求体传 quote_ref，用报价上限填 X-Max-Price，保存返回的 job_id |
| 3. 查进度 | GET /v1/jobs/{job_id} | 等目标项完成，读取 data.items[0].result 给出的地址 |
| 4. 取结果 | GET 到上一步的结果地址 | 在 data.item 中分别读取 answer 和 cards |

## 实录里第一张卡的现价比第二张高

12 月 30 日这次回答开头写道“我先帮你看看现在家用咖啡机里哪些款口碑和性价比都在线”，同时返回 4 张卡。下方示例截取前两张，商品号、店名等已脱敏。第一张的 `pos` 是 0，现价 1098.30 元，第二张是 538.99 元。按价格重排会丢掉千问原来的展示顺序。

## 把四张卡按原始顺位记进表里

用字符串保存商品号 `item_id` 和店铺 `shop_name`。现价 `price`、原价 `origin_price` 和付款展示 `sales` 都保留原文。“2000+人付款”只能说明卡片当时这样显示，不能当成精确订单量或本次问答带来的成交。

| pos | 商品号尾四位 | 店铺简称 | 现价 | 原价 | 付款展示 |
| --- | --- | --- | --- | --- | --- |
| 0 | 7682 | 美的 | 1098.30 | ￥2999 | 2000+人付款 |
| 1 | 0126 | 小熊 | 538.99 | ￥1599 | 1000+人付款 |
| 2 | 4881 | 德龙 | 1614.15 | ￥3090 | 5000+人付款 |
| 3 | 9517 | 飞利浦 | 968.15 | ￥2049 | 1000+人付款 |

## 做 GEO 复查时，分开统计正文提及和商品上卡

每次保存问题原文、采集时间、任务号和完整 `answer`。另建商品表，一张卡一行，按任务号关联。要看某款咖啡机是否再次出现，用商品号匹配两次结果，再比较 `pos`。正文提到品牌但没展示该款商品时，只记正文提及。

完整回答也可能返回空数组 `cards: []`，仍按一次完成问答计费。这样的记录保留在问答表，卡数记 0，顺位留空。单次顺位只描述当次回答，不能推断固定排名。每天重问一次，7 次完成共 $0.42。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 千问购物问答与商品卡，$0.06 / 次
npx dataxapi call qwen.shopping.get 'prompt=家用咖啡机推荐哪款性价比高'
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

## 返回长什么样

`qwen.shopping.get` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "cecec9b9-7ec8-4f5b-b489-6006adb820e9",
  "data": {
    "item": {
      "question": "家用咖啡机推荐哪款性价比高",
      "answer": "家用咖啡机可以先按台面大小和每天杯数选。只冲一杯可以看松桥小型款，常做拿铁可以比较带蒸汽棒的款式。",
      "cards": [
        {
          "item_id": "113250292323",
          "title": "松桥家用咖啡机 1 型",
          "shop_name": "Pine & Oak Home旗舰店",
          "price": "1098.30",
          "origin_price": "￥2999",
          "sales": "2000+人付款",
          "pos": 0,
          "image": "https://www.dataxapi.com/examples/1928090812886626",
          "url": "https://www.dataxapi.com/examples/1017725362176602"
        },
        {
          "item_id": "190022476330",
          "title": "松桥家用咖啡机 2 型",
          "shop_name": "Lumen Outdoor旗舰店",
          "price": "538.99",
          "origin_price": "￥1599",
          "sales": "1000+人付款",
          "pos": 1,
          "image": "https://www.dataxapi.com/examples/1791329639150239",
          "url": "https://www.dataxapi.com/examples/1853101147377733"
        },
        // … 另有 2 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "qwen.shopping.get",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:39.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

---

价格是 2026-12-31 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/qwen-shopping-product-cards-geo/
