# What country is a TikTok or Instagram account from?

DataXAPI looks it up by username: TikTok gives the region code the account is registered under for $0.0025, and Instagram gives the month it joined, its country and how many times it changed its name for $0.0015. It is a check to run before you pay a creator. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Look up the region code TikTok holds for an account, by username | [`tiktok.users.region.get`](../apis/tiktok/users/region/get.md) | $0.0025 a call |
| Check when an Instagram account was created, its country and how many times it changed its username | [`instagram.users.history.get`](../apis/instagram/users/history/get.md) | $0.0015 a call |
| See which countries a TikTok creator's audience comes from and each country's share, by username | [`tiktok.users.audience.metrics`](../apis/tiktok/users/audience/metrics.md) | $0.035 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Five accounts on DataXAPI: what do they show?

Instagram accounts read on December 17 and 22, 2026:

| Account | Joined | Country | Name changes |
| --- | --- | --- | --- |
| nike | 2011-11 | United States | 0 |
| duolingo | 2012-10 | United States | 0 |
| nasa | 2013-08 | United States | 0 |
| ryanair | 2015-02 | — | 0 |
| meta | 2020-01 | United States | 2 |

## Which combinations deserve a second look?

One: several name changes and followers who do not fit what it posts now, which can mean an old account bought for a new use. Two: it calls itself local and is registered elsewhere. Three: it joined months ago and has a large following, in which case see whether the comments are in one language. No one of these proves anything, since brands rename and people move. Read them together.

TikTok gives a two-letter code: stoolpresidente is US. It is where the account is registered, not where the person is now, nor where the followers are. For the followers, `tiktok.users.audience.metrics` is $0.035 a call.

## What does it cost to check 100 creators?

On TikTok, region and audience for each come to $3.75; on Instagram, the account's history comes to $0.15. Filter with the cheap lookup first and take the audience only for those that pass, and most of the cost goes away.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok account region, $0.0025 a call
npx dataxapi call tiktok.users.region.get 'username=stoolpresidente'

# Instagram account history, $0.0015 a call
npx dataxapi call instagram.users.history.get 'username=nasa'

# TikTok audience by country, $0.035 a call
npx dataxapi call tiktok.users.audience.metrics 'username=shakira'
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/instagram/users/history/get" \
  --data-urlencode "username=nasa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `instagram.users.history.get` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "82f84c82-4ec5-4db6-9cbb-0d1aadc36c7b",
  "data": {
    "item": {
      "username": "fieldnotes_studio",
      "id": "DQZW5vNunoD",
      "country": "United States",
      "joined_month": "2022-09",
      "former_usernames_count": 2
    }
  },
  "warnings": [],
  "meta": {
    "capability": "instagram.users.history.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:56:41.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0015",
      "currency": "USD",
      "balance_after": "9.9985"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/tiktok-instagram-account-country-and-age/
