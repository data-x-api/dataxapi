# Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command

Ask them the questions your customers ask, then look for your name in the answers and your site in the sources. The script below does it in one command: three questions to ChatGPT, Perplexity and Gemini are nine answers for $0.0261, and 20 questions to all three are $0.174. You get each full answer and the pages it cites, as CSV. No account with any of the three is needed.

```sh
python3 brand_check.py --brand "Soundcore,Anker" --file questions.txt --engine chatgpt,perplexity,gemini --english --yes
```

The answers come through [DataXAPI](https://dataxapi.com/?ref=gh-guide-en-brand-in-ai), paid by the answer; errors are not charged. To try a single question first, the [free checker](https://dataxapi.com/tools/ai-citation-checker/?ref=gh-guide-en-brand-in-ai) asks ChatGPT and Google's AI Overviews, 3 times a day.

Checked on December 24, 2026.

## Set up

Python 3.9 or later, nothing to install. Create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-guide-en-brand-in-ai); a new account has $0.10 of free credit with no card.

```sh
git clone --depth 1 https://github.com/data-x-api/ai-answers-api
cd ai-answers-api/examples
export DATAXAPI_API_KEY=your_key
```

## Step 1: write the questions

Put them in `questions.txt`, one per line. **Leave your brand out of the question.** Name it, and the answer will of course name it back, which tells you nothing. The example is headphones:

```text
What are the best noise cancelling headphones under $100?
Which headphones should I buy for long flights?
What is a cheaper alternative to AirPods Max?
```

A budget question, a use, and an alternative to a known product: three ways people ask before they have heard of you. Your support tickets and sales chats have better ones, in customers' own words.

## Step 2: ask three assistants

Separate the spellings of your brand with commas. The first command only shows the price:

```sh
python3 brand_check.py --brand "Soundcore,Anker" --file questions.txt --engine chatgpt,perplexity,gemini --english
python3 brand_check.py --brand "Soundcore,Anker" --file questions.txt --engine chatgpt,perplexity,gemini --english --yes
```

The output on December 24, 2026 (Soundcore is only an example, not a customer of ours):

```text
3 question(s) x 3 assistant(s) = 9 answers: at most $0.02610. Errors are not charged.
Submitted as job 9d8bc407-77bb-439c-bc1e-facadfe8911f, waiting for the answers...
ChatGPT: named, 3 pages cited. What are the best noise cancelling headphones under $100?
Perplexity: named, 8 sources listed, not marked as cited or not. What are the best noise cancelling headphones under $100?
Gemini: named, 4 sources listed, not marked as cited or not. What are the best noise cancelling headphones under $100?
ChatGPT: not named, 2 pages cited. Which headphones should I buy for long flights?
Perplexity: named, 7 sources listed, not marked as cited or not. Which headphones should I buy for long flights?
Gemini: named, 1 source listed, not marked as cited or not. Which headphones should I buy for long flights?
ChatGPT: named, 3 pages cited. What is a cheaper alternative to AirPods Max?
Perplexity: named, 6 sources listed, not marked as cited or not. What is a cheaper alternative to AirPods Max?
Gemini: named, 4 sources listed, not marked as cited or not. What is a cheaper alternative to AirPods Max?
8 of 9 answers name the brand. Written to answers.csv. Charged $0.02610.
```

Eight of nine, and the ninth is the useful one: asked about long flights, ChatGPT did not name Soundcore, while Perplexity and Gemini did, both as the budget choice. For the question about headphones under $100, ChatGPT made the Soundcore Space One its top recommendation. So this brand's gap is one question on one assistant, and the two pages ChatGPT cited there, from RTINGS and SoundGuys, are where to look first.

`answers.csv` has the full text of every answer. If the run is interrupted, repeat the same command: it picks up the same job and does not order again. To ask again another day, give a new `--state` and `--out`.

## Step 3: list the pages they cite

Results can be read again free for 24 hours. Save this as `sources.py` in the same folder and run `python3 sources.py`. If you gave another `--state`, put that file name after it.

```python
import csv, json, sys
from collections import Counter
import dataxapi

dataxapi.EN = True  # error messages in English
from brand_check import ask, cell

saved = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "job.json", encoding="utf-8"))
job, rows = ask("jobs/" + saved["job_id"]), []
for (engine, question), part in zip(saved["plan"], sorted(job["items"], key=lambda i: i["seq"])):
    if part["status"] == "delivered":
        for s in ask(f"calls/{part['request_id']}/result")["item"].get("sources") or []:
            if s.get("url"):
                rows.append([engine, question, s.get("usage"), cell(s.get("title")), s["url"]])
with open("sources.csv", "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerows([["assistant", "question", "usage", "title", "url"], *rows])
for (engine, usage), n in sorted(Counter((r[0], r[2]) for r in rows).items()):
    print(engine, usage, n)
for url, n in Counter(r[4] for r in rows if r[2] == "cited").most_common(3):
    print(n, url)
print(f"{len(rows)} rows written to sources.csv")
```

From the same run:

```text
chatgpt cited 8
chatgpt found 39
gemini unknown 9
perplexity unknown 21
1 https://www.soundguys.com/best-budget-noise-cancelling-headphones-7142/
1 https://www.rtings.com/headphones/reviews/best/budget-noise-cancelling-headphones
1 https://www.scarbir.com/best-anc-headphones-under-100
77 rows written to sources.csv
```

Eight cited pages, none twice, so the addresses alone say little here. Count the sites in `sources.csv` instead: four of the eight are on soundguys.com and two on rtings.com. SoundGuys also turns up in seven of the nine answers' sources, across all three assistants. With 20 questions the repeats show up in the list itself.

## How to read the result

**Named is not recommended.** The script only looks for the name. "A decent second choice" counts, and so does a warning against you. Read the sentence around your name in `answers.csv`; with many rows, give that column to an AI to sort into recommended, mentioned and criticised.

**Count only `cited` as a citation.** `usage` says what the assistant did with a page:

| `usage` | Meaning |
|---|---|
| `cited` | Used in the answer, with a link the reader can open |
| `found` | Came up in its search but is not in the answer |
| `unknown` | The assistant lists sources without saying which it used |

**Score the assistants apart.** They read different sites, so one blended number hides which of them leaves you out.

**One answer is one sample.** Ask again and the wording, the brands and the sources change. For a trend, more questions tell you more than more repeats of the same one; [the measurements are here](https://dataxapi.com/answers/how-much-ai-answers-change/?ref=gh-guide-en-brand-in-ai).

## From your own code

An answer takes the assistant a while to write, so it is ordered as a job: quote, submit, read. The quote is free and also tells you the price:

```sh
curl "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" -H "Content-Type: application/json" \
  -d '{"items": [{"capability": "chatgpt.answers.get", "params": {"prompt": "What is a cheaper alternative to AirPods Max?", "country": "US"}}]}'
```

`country` is optional and takes a two-letter code. Submit the `quote_ref` it returns, then read the result; [`brand_check.py`](https://github.com/data-x-api/ai-answers-api/blob/main/examples/brand_check.py) is a complete example in about 170 lines. In each result, `text` is the answer, `sources` the pages and `search_queries` what the assistant searched for, where it shows that.

## What it costs at your volume

| Assistants | 20 questions, once | Weekly, four weeks |
|---|---:|---:|
| ChatGPT only | $0.0432 | $0.17 |
| ChatGPT and Perplexity | $0.12 | $0.48 |
| ChatGPT, Perplexity and Gemini | $0.174 | $0.70 |

One run takes up to 60 answers: 20 questions to three assistants. The endpoints and their prices on December 24, 2026, one answer a call:

| Endpoint | What it returns | A call |
|---|---|---:|
| [`chatgpt.answers.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/chatgpt/answers/get.md) | The answer on ChatGPT's website, with citations | $0.00216 |
| [`perplexity.answers.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/perplexity/answers/get.md) | The answer on Perplexity's website, with every source | $0.00384 |
| [`gemini.answers.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/gemini/answers/get.md) | The answer on Gemini's website, with the pages it cites | $0.0027 |
| [`google_search.ai_overviews.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/google_search/ai_overviews/get.md) | Google's AI Overview for a search | $0.00192 |

Add `google` to `--engine` for AI Overviews. For Chinese assistants use `doubao`, `deepseek`, `qwen`, `yuanbao` or `kimi`. Current prices are in [prices.json](https://dataxapi.com/prices.json?ref=gh-guide-en-brand-in-ai).

## Why not the OpenAI or Gemini API?

OpenAI's API with its [web search tool](https://developers.openai.com/api/docs/guides/tools-web-search) also returns citations, but it is the model answering under your settings. ChatGPT's website has its own instructions, search and layout, and that is the page your customers read. To know what they see, take the answer from the website.

What no method shows is one signed-in user's personalised answer, or how many people ask a question each day.

The result tells you whether you are named today and whose pages the assistants read. Pages cited under several of your questions are the first ones to get into. Run the same questions on the same assistants every week, and the changes mean something.

More: [Guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) · [AI answer scripts](https://github.com/data-x-api/ai-answers-api) · [Which websites AI assistants cite](https://dataxapi.com/answers/which-websites-ai-assistants-cite/?ref=gh-guide-en-brand-in-ai)

The DataXAPI team
