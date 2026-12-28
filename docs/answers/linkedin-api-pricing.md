# LinkedIn API pricing (2026): what LinkedIn's own API gives, and profiles, jobs, companies and posts per 1,000

LinkedIn's own API is a matter of permissions: the ones any developer can add read only the signed-in member's own name, headline, photo and email, none reads other people's profiles, job listings, company pages or posts, and the rest need LinkedIn's approval. With DataXAPI a page of 10 job listings is $0.0008 ($0.08 for 1,000), a public profile $0.004 and a company page $0.002, with no LinkedIn app to apply for. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a LinkedIn company page by handle or link: name, description, followers, employee count, industry, size, kind of company, headquarters | [`linkedin.companies.get`](../apis/linkedin/companies/get.md) | $0.002 a call |
| Get the latest posts a LinkedIn company page shows publicly (up to 10), by handle or link: ID, link, text, time | [`linkedin.companies.posts.list`](../apis/linkedin/companies/posts/list.md) | $0.002 a call |
| Get one LinkedIn post by its activity ID or link: text, author, time, reaction count, comment count, images | [`linkedin.posts.get`](../apis/linkedin/posts/get.md) | $0.002 a call |
| Search the ads of the LinkedIn Ad Library by keyword or by the company that advertises: advertiser, text, headline, images and videos | [`linkedin.ads.search`](../apis/linkedin/ads/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does LinkedIn's own API give, and who gets it?

LinkedIn's developer documents split access in two: open permissions any developer adds in the Developer Portal, and partner programs that LinkedIn must approve.

| Permission or program | What it does | Who gets it |
| --- | --- | --- |
| Sign In with LinkedIn (OpenID Connect) | The signed-in member's own name, headline, photo and primary email | Any developer, self-serve |
| Share on LinkedIn | Post, comment and like for the signed-in member | Any developer, self-serve |
| Advertising (Marketing) | Advertising integrations | By application, approved by LinkedIn |
| Sales Navigator (SNAP) | Sales Navigator analytics, display, CRM data validation, matched public profile information | Approved SNAP partners |
| Talent | Recruiting system, apply and premium job posting integrations | By partner application |
| Job Posting API | Posting jobs to LinkedIn for customers, not reading others' listings | Not taking new partners at present |
| Compliance | Archiving and monitoring members' activity | Closed, cannot be requested |

## What that means for getting data

The self-serve permissions cover only the member who signs in. Reading other people's public profiles, job listings, company pages and posts is in none of the open permissions; the partner programs take an application and a review, and the Job Posting API says it is not taking new partners.

Sources: LinkedIn's developer documents, “Getting Access to LinkedIn APIs” and “Job Posting API Overview”, checked 2026-12-02.

DataXAPI reads what LinkedIn shows publicly, on one key paid by the call, with no LinkedIn app to apply for and no LinkedIn account of yours.

## What DataXAPI's LinkedIn endpoints cost, per call and per 1,000

Priced by the call; the 1,000 column is worked out from how many each call gives. A failed call is not charged, and every answer says what it cost.

Every LinkedIn endpoint's price: [LinkedIn API pricing](https://dataxapi.com/pricing/linkedin/?ref=gh-answers).

| You want | Endpoint | A call | Per 1,000 |
| --- | --- | --- | --- |
| Job listings by keyword, optionally in a place, 10 a page | [`linkedin.jobs.search`](../apis/linkedin/jobs/search.md) | $0.0008 | 100 pages, $0.08 |
| A person's public profile: headline, about, location, followers, connections, work history, education, skills | [`linkedin.users.get`](../apis/linkedin/users/get.md) | $0.004 | 1,000 profiles, $4.00 |
| A person's posts, up to 50 a page | [`linkedin.users.posts.list`](../apis/linkedin/users/posts/list.md) | $0.008 | 20 pages, $0.16 |
| A company page: description, followers, employee count, industry, size, headquarters, website | [`linkedin.companies.get`](../apis/linkedin/companies/get.md) | $0.002 | 1,000 companies, $2.00 |
| Company pages by keyword, up to 20 a call | [`linkedin.companies.search`](../apis/linkedin/companies/search.md) | $0.008 | 50 calls, $0.40 |
| A company page's latest posts, up to 10 | [`linkedin.companies.posts.list`](../apis/linkedin/companies/posts/list.md) | $0.002 | 100 companies, $0.20 |
| One post: text, author, time, reactions, comments | [`linkedin.posts.get`](../apis/linkedin/posts/get.md) | $0.002 | 1,000 posts, $2.00 |
| Up to 10 comments on one post, with each commenter's name and headline. Results are sorted from newest to oldest. | [`linkedin.posts.comments.list`](../apis/linkedin/posts/comments/list.md) | $0.005 | About $0.50 for 100 calls if each returns 10 comments |
| Ads in the LinkedIn Ad Library, about 24 a page | [`linkedin.ads.search`](../apis/linkedin/ads/search.md) | $0.002 | 42 pages, $0.084 |

## Tested: how much one call gives, and how far back

From our own calls in December 2026, none of them with a LinkedIn account:

| What | Calls | One call gave |
| --- | --- | --- |
| A person's posts | 17 people, one each | 16 to 50 posts, 42 at the median; for half of the people it went back more than three months |
| Posts by keyword | 87 | 10 a page in most |
| A company page's posts | 20 | 10 in most |

## What does a page of job search give?

One real answer, recorded on 2026-12-02: `product manager` in `London` gave 10 listings and a `cursor` for the next page. The first five are below; each also has the hiring company's handle, page link and logo.

Its request in curl, Python, TypeScript and the command line: [LinkedIn job search API](../apis/linkedin/jobs/search.md).

| Title | Company | Place | Job ID |
| --- | --- | --- | --- |
| Sr Product Mgr II | Elsevier | London, England, United Kingdom | [4444364063](https://www.linkedin.com/jobs/view/4444364063/) |
| Senior Product Manager - Tech, Prime Video Commerce | Prime Video & Amazon MGM Studios | London, England, United Kingdom | [4477837606](https://www.linkedin.com/jobs/view/4477837606/) |
| Senior Product Manager, Apache Kafka and Clients - Confluent | IBM | London, England, United Kingdom | [4493020905](https://www.linkedin.com/jobs/view/4493020905/) |
| Senior Product Manager - Tech, PV Commerce & International Product | Prime Video & Amazon MGM Studios | London, England, United Kingdom | [4494681638](https://www.linkedin.com/jobs/view/4494681638/) |
| Senior Product Manager, Cloudflare Workers | Cloudflare | Greater London, England, United Kingdom | [4476441345](https://www.linkedin.com/jobs/view/4476441345/) |

## A company page

[`linkedin.companies.get`](../apis/linkedin/companies/get.md) takes the company's handle (the part of its link after /company/) or the link: one call returns its name, description, followers, employee count, industry, size, kind of company, headquarters and website.

## Profiles, posts and comments

[`linkedin.users.get`](../apis/linkedin/users/get.md) takes the handle in a profile's link and returns what the profile shows publicly: name, headline, about, location, followers, connections, work history, education and skills, and no email, phone or other contact details.

[`linkedin.users.posts.list`](../apis/linkedin/users/posts/list.md) gives the posts a person published, newest first, with text, time, reactions, comments, reposts and pictures. [`linkedin.posts.comments.list`](../apis/linkedin/posts/comments/list.md) takes a post link and returns up to 10 comments, with text, time, likes, replies, and each commenter's name, handle, picture and headline. The returned comments are sorted from newest to oldest.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# LinkedIn company page, $0.002 a call
npx dataxapi call linkedin.companies.get 'username=nasa'

# LinkedIn company posts, $0.002 a call
npx dataxapi call linkedin.companies.posts.list 'username=unesco'

# LinkedIn post detail, $0.002 a call
npx dataxapi call linkedin.posts.get 'id=7514400676702195712'
```

## What comes back

What `linkedin.companies.posts.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Posted (UTC) |
| --- | --- |
| Rachana, 17, from Nepal is provi… | 2026-10-12 13:00 |
| At 16, Theda thought marriage wa… | 2026-10-11 04:00 |
| Nepal produces only around 0.1%… | 2026-10-10 10:10 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search LinkedIn for data engineer jobs in London, 5 pages, as a table of title, company, place and link, then count the openings by company

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-02.

- LinkedIn developer documents: Getting Access to LinkedIn APIs
- LinkedIn developer documents: Job Posting API Overview

## Read next

- [LinkedIn Ad Library API: search a company's ads by keyword or name](linkedin-ad-library-api.md)
- Every platform in one table: [Everything an account posted: account post list APIs for each platform](../data-types/account-posts.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/linkedin-api-pricing/
