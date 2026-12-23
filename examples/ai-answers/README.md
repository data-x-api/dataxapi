# ChatGPT 引用了哪些网页？ / Export ChatGPT answers and citations

用 DataXAPI 提交一个问题，保存回答和来源。每个问题 $0.00216 起，示例只提交一次，整单上限 $0.00216。先预览，再决定是否提交。

Ask one question and save the answer, search queries when available, and source links. This example uses the preview endpoint `chatgpt.answers.get` at [DataXAPI](https://dataxapi.com/apis/chatgpt/answers/get/?ref=gh-ai-answers). From $0.00216 per question, capped at $0.00216 for this job.

## Run / 运行

在本目录使用 Python 3.9 或更新版。在环境变量 `DATAXAPI_API_KEY` 中设置 [Key](https://dataxapi.com/console/keys/?ref=gh-ai-answers)。不要把密钥写进脚本。

Use Python 3.9+ in this directory. Set `DATAXAPI_API_KEY` in the environment. The first script invocation prints the cap locally. Add `--yes` to request a quote, submit the job and wait for delivery.

```sh
pip install dataxapi
python3 ask.py "Which running shoes are best for flat feet? Cite your sources."
python3 ask.py "Which running shoes are best for flat feet? Cite your sources." --yes
```

## Read the result / 怎样判断有没有被引用

2026-12-23 实跑，回答状态为 `answered`，来源列表有 12 行，其中 5 行是带网址的引用。按来源列表总行数统计会高估引用量。

On 23 December 2026 the job returned an answer with 12 source records and 5 cited links. The answer and its citations can change on a new run.

- `answer.json` keeps the original `prompt`, `status`, `text`, `search_queries` and `sources` when available. A delivered result can also be `refused` or `no_answer`.
- `sources.csv` contains `usage`, `title` and `url`. Count `cited` links separately from `found` or `unknown`. A missing source list means attribution is unavailable. An empty list means no sources were returned.
- If the job is interrupted, keep `request.json` and repeat the same command promptly in the same directory. It reuses the request key. Once `answer.json` exists, the script rebuilds the CSV locally. Stopping the script does not cancel a submitted job. If the result is missing and the request has expired, check your call history before starting over.

换问题或重新取样请用新目录。已保存的回答可以离线重新生成 CSV。请求记录只留本地。调用来源标记为 `gh-ai-answers`，单价核对见[实时价目](https://dataxapi.com/prices.json?ref=gh-ai-answers)。
