# Website screenshot API: a full page from a URL

Send a URL to DataXAPI's web.screenshots.get and get a PNG of the whole page, top to bottom, with its width and height: $0.00234 each, $2.34 for 1,000. There is no browser to install, queue or restart. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Give a URL and get a PNG of the whole page from top to bottom, with its size | [`web.screenshots.get`](../apis/web/screenshots/get.md) | $0.00234 a call |
| Give a URL and get the page back as Markdown with its title and description, ready for an AI to read | [`web.pages.get`](../apis/web/pages/get.md) | $0.001 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Run your own browser, or use DataXAPI?

For a few dozen a day of your own site, run it yourself. As the number grows, it is the browser that takes your time.

|  | Your own headless browser | DataXAPI |
| --- | --- | --- |
| To start | Install a browser and fonts, Chinese ones for Chinese pages | One POST |
| Many at once | You manage processes, memory and timeouts | Submit a batch, fetch them when done |
| What you get | A file you save | The PNG, its size and the URL after redirects |
| Cost | A server and your time | $0.00234 each |

## A screenshot or the text?

For people to look at, for evidence, for comparing layouts, a screenshot. For an AI to read, `web.pages.get` gives Markdown at $0.001 a page: cheaper, with no text to read out of an image. Some jobs want both, such as watching a rival's pricing page: compare the text, and file the picture.

## What does a daily record of 50 pages cost?

1,500 screenshots come to $3.51, and the text as well adds $1.50. Name each file by address and date, and keep `width` and `height` beside it: when the height jumps, the page has usually been redesigned, so look at those first.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Full-page screenshot, $0.00234 a call
npx dataxapi call web.screenshots.get 'url=https://example.org/'

# URL to Markdown, $0.001 a call
npx dataxapi call web.pages.get 'url=https://example.org/'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/web/screenshots/get" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `web.screenshots.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "121684c0-e175-47bf-b523-473f385f0d0a",
  "data": {
    "item": {
      "url": "https://example.org/",
      "final_url": "https://example.org/",
      "image_base64": "iVBORw0KGgoAAAANSUhEUgAABQAAAAQ4AQAAAAB+wUwuAAAC70lEQVR42u3asRHAMBDDsN9/6WSFNOY5NjQBKlaaZ/MNICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAg4B3A+TxAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQMCzgBsMEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ8BLgLB8g4M+BMgMICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICLgA6NgDCCgzgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAPdCxBxBQZgABAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAXugYw8goMwAAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL2QMceQECZAQQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQE7IGOPYCAMgMICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICNgDHXsAAWUGEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBCwBzr2AALKDCAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgYA907AEElBlAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQMAe6NgDCCgzgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAPdCxBxBQZgABAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAXugYw8goMwAAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL2QMceQECZAQQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBDwD+AKL0jACri5FSAAAAABJRU5ErkJggg==",
      "width": 1280,
      "height": 1080
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.screenshots.get",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:09:38.638Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.00234",
      "currency": "USD",
      "balance_after": "9.99766"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [URL to Markdown API: web pages as text an AI can read](url-to-markdown-api.md)
- [How to check whether AI recommends your brand, with an API](check-if-ai-recommends-your-brand.md)
- [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](track-your-brand-in-chinese-ai-assistants.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/website-screenshot-api/
