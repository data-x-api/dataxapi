# Pinduoduo API

2 endpoints read Pinduoduo group and coupon prices and check subsidies for up to 50 IDs from $0.0120 per call, with no charge for failures.

> 2 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision b69f90945cac4a0f, price book 202.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Pinduoduo product search | Keyword · `GET /v1/pinduoduo/products/search` | Group-buy offer list | $0.0120/call |
| Pinduoduo subsidy batch check | Product IDs · `POST /v1/pinduoduo/products/subsidy/list` | Subsidy status list | $0.0120/call |

## pinduoduo.products.search

Search about 20 products per page with group and coupon prices, sales labels and an estimate flag, from $0.0120 per call with no charge for failures.

- Name: Pinduoduo product search API
- Request: `GET /v1/pinduoduo/products/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/pinduoduo/products/search.md

## pinduoduo.products.subsidy.list

Check subsidies for 1–50 product IDs in one batch and get one flag per distinct ID in first-seen order, with unknown IDs marked false, from $0.0120 per call with no charge for failures.

- Name: Pinduoduo subsidy batch check API
- Request: `POST /v1/pinduoduo/products/subsidy/list`
- Parameters: `product_ids` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/pinduoduo/products/subsidy/list.md
