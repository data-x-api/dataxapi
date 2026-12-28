# Company data API: look up a company by its domain

Give DataXAPI a company's domain and get its name, description, industry, headcount band, founding year and LinkedIn page for $0.025. If you do not know the companies yet, describe the business in a sentence and get 10 that match for $0.0065. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up a company by its website domain: name, description, industry, size, year founded and LinkedIn page | [`company.profiles.get`](../apis/company/profiles/get.md) | $0.025 a call |
| Describe a business in words and find the companies that match: name, domain, description, city, headcount and year founded, by country | [`company.profiles.search`](../apis/company/profiles/search.md) | $0.0065 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Five domains on DataXAPI: what came back?

Read on December 17 and 22, 2026, with every field filled:

| Domain | Company | Industry | Headcount | Founded |
| --- | --- | --- | --- | --- |
| stripe.com | Stripe | Finance | 5,001–10,000 | 2010 |
| linear.app | Linear | Software | 51–200 | 2019 |
| shein.com | SHEIN | Retail | 10,001+ | 2008 |
| patagonia.com | Patagonia | Retail | 1,001–5,000 | 1973 |
| canva.com | Canva | Software | 1,001–5,000 | 2012 |

## How do you find companies you do not know?

Describe them in a sentence; there is no industry code to guess. “Payment infrastructure companies in Ireland” returned 10, all in Ireland and 6 in Dublin, from 2 people to 427, with 7 under 50. That many small ones suits a search for early customers. For large ones, put the size in the sentence and filter by headcount.

## How do you enrich a lead list for less?

Take the domain from each email, drop public ones such as gmail.com and the repeats, then look up the rest. 1,000 sign-ups are often a few hundred companies, and 300 come to $7.50. Keep what you find and leave it for half a year: industry and founding year do not change, and headcount moves slowly.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Company data by domain, $0.025 a call
npx dataxapi call company.profiles.get 'domain=example.org'

# Company search, $0.0065 a call
npx dataxapi call company.profiles.search 'query=cloud software'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/company/profiles/get" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `company.profiles.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "0a5a8a93-ce2e-4027-b39d-c6b26a93b6ac",
  "data": {
    "item": {
      "domain": "example.org",
      "name": "Hollowpine Cloud",
      "description": "Cloud backup software for small teams.",
      "industry": "Software Development",
      "size": "2-10 employees",
      "founded": 2010,
      "linkedin_url": "https://profiles.example.org/hollowpine"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "company.profiles.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:40:06.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "country": "capability",
      "city": "capability",
      "employees": "capability"
    },
    "billing": {
      "amount": "0.025",
      "currency": "USD",
      "balance_after": "9.975"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/company-data-api-by-domain/
