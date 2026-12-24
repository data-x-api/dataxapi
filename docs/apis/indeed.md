# Indeed API

DataXAPI searches Indeed US jobs by keyword and city, 15 a call with company, salary range, description and apply link, for $0.0003, or $0.30 for 1,000 calls. No Indeed employer account.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Indeed job search | Keyword + Where the account or creator is, as the platform writes it · `GET /v1/indeed/jobs/search` | Job vacancy list | $0.0003/call |
| Indeed job details | ID · `GET /v1/indeed/jobs/get` | Job vacancy | $0.0020/call |

## The 2 endpoints for Indeed, and what each returns

- [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get.md): Look up one Indeed job by ID: company, location, full description, salary range and apply link.
- [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search.md): Search Indeed US jobs by keyword and city: title, company, location, description, salary range and apply link.

## Endpoints

### Jobs (2)

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search.md) | Keyword + Where the account or creator is, as the platform writes it · `GET /v1/indeed/jobs/search` | Job vacancy list | $0.0003/call |
| [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get.md) | ID · `GET /v1/indeed/jobs/get` | Job vacancy | $0.0020/call |

## One real DataXAPI call: what New York pays software engineers

`indeed.jobs.search` for `software engineer` in `New York` gave 15 jobs from 14 companies, every one with a yearly salary. The low ends had a median of $130,000 and the high ends $160,000, from $78,467 at the bottom to $275,000 at the top. New York City requires job postings to state pay, so its data is unusually complete.

Recorded on 2026-12-18. Prices and results change; run it again for today's.

## Who Indeed's own APIs are for

For employers and their software. Indeed's APIs sync and post jobs (Job Sync API), receive candidates and send back outcomes; the Hiring Lab API gives labor market totals. Searching all of Indeed's jobs by keyword is not on its list.

| What you need | The official API | With DataXAPI |
| --- | --- | --- |
| Search all jobs by keyword | Not offered | `indeed.jobs.search`, $0.0003 a call |
| Post your own jobs | Job Sync API | Not this: public data, read only |
| One job in full | Not offered | `indeed.jobs.get`, $0.0020 a call |

Read on 2026-12-22 in the platform's own documents: [Indeed: API guides](https://docs.indeed.com/api-guides/)

## Good to know before you call

- **Page sizes**: A list returns 15 items a page. Every list goes on to a next page: `page.next_cursor`, passed back as `cursor`, each page a call of its own.
- **Fields it cannot give**: 2 of the 2 endpoints cannot fill every field of the object they return. Each endpoint's page lists which, and every answer repeats them in `meta.unavailable`: a missing field is never a silent zero.

## Questions

### Can I read LinkedIn and Glassdoor jobs too?

Yes, with the same key: `linkedin.jobs.get` reads a job by its ID for $0.0030, `glassdoor.jobs.search` lists a company's openings with salaries for $0.0030, and `google_search.jobs.search` gathers several job sites for $0.0020.

### What Indeed data can I get through the API?

2 endpoints: jobs. Each endpoint's page gives its parameters and fields, with a recorded response.

### How do I call the Indeed API?

Sign up for a key, send it as `Authorization: Bearer <key>` and call the endpoint's address, for example `GET https://api.dataxapi.com/v1/indeed/jobs/get`. Or connect DataXAPI to Claude, Cursor or ChatGPT (MCP) and ask in a sentence. The free trial needs no card.

### How is the Indeed API priced?

Per call, no subscription. From $0.0003 a call; each endpoint's page shows its own price. You are charged when data comes back; a failed call costs nothing.

## How-to guides and answers

- [Job postings API for Indeed, LinkedIn and Glassdoor](https://dataxapi.com/answers/job-postings-data-api.md)

---

How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Last checked 2026-12-24 01:00 UTC. Catalog revision 77ee6af28bb1a495. [HTML version](https://dataxapi.com/apis/indeed/)
