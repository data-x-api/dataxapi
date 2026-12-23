"""Compare one model across Amazon and eBay, one page each."""
import argparse
import csv
import json
import re
import uuid
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import median

from dataxapi import DataXAPI

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("query")
parser.add_argument("--must", required=True, help="model number in the title")
parser.add_argument("--yes", action="store_true")
args = parser.parse_args()
markets = {"amazon": "amazon.products.search", "ebay": "ebay.products.search"}
cap = "0.0003"
print(f"Two searches, at most ${2 * Decimal(cap)}")
if not args.yes:
    print("Preview only. Add --yes to search.")
    raise SystemExit(0)

state = Path("search.json")
if not state.exists():
    with state.open("x", encoding="utf-8") as f:
        json.dump({"query": args.query, "keys": {m: str(uuid.uuid4()) for m in markets}}, f)
saved = json.loads(state.read_text(encoding="utf-8"))
if saved["query"] != args.query:
    parser.error("Use another folder for a different query.")
dx = DataXAPI(source="gh-marketplace-prices", max_retries=0)
exclude = re.compile(r"\b(lot|bundle|case|cover|pad|used|refurbished|renewed|parts)\b"
                     r"|pack of|\d+[- ]?pack|open box|(?:receiver|dongle) only"
                     r"|(?:no|without) (?:usb )?(?:nano )?(?:receiver|dongle)|not included", re.I)
model = re.compile(r"(?<!\w)" + re.escape(args.must) + r"(?!\w)", re.I)
spent = Decimal(0)
with open("listings.csv", "w", newline="", encoding="utf-8-sig") as f:
    out = csv.writer(f)
    out.writerow(["market", "kept", "price", "currency", "condition", "title", "url"])
    for market, endpoint in markets.items():
        path = Path(market + ".json")
        if not path.exists():
            response = dx.call(endpoint, query=args.query, view="full",
                               options={"max_price": cap, "idempotency_key": saved["keys"][market]})
            page = {"items": response["data"].get("items") or [],
                    "amount": response["meta"]["billing"]["amount"]}
            with path.open("x", encoding="utf-8") as cache:
                json.dump(page, cache, ensure_ascii=False)
        page = json.loads(path.read_text(encoding="utf-8"))
        spent += Decimal(page["amount"])
        prices = defaultdict(list)
        for p in page["items"]:
            title, currency = p.get("title") or "", p.get("currency") or ""
            extra = p.get("ext") or {}
            condition = extra.get("condition") or ""
            value = p.get("price")
            if market == "amazon":
                # The US search returns a display string, sometimes a range.
                match = re.fullmatch(r"\$([0-9]+(?:\.[0-9]{2})?)", extra.get("price_text") or "")
                value, currency = (match[1], "USD") if match else (None, "")
            try:
                price = Decimal(str(value))
            except InvalidOperation:
                price = Decimal(0)
            keep = bool(price.is_finite() and price > 0 and currency and model.search(title)
                        and not exclude.search(title) and not extra.get("price_max")
                        and (market == "amazon" or condition.lower() in ("new", "brand new", "totalmente nuevo")))
            if keep:
                prices[currency].append(price)
            row = [market, "yes" if keep else "no", str(value or ""), currency,
                   condition, title, p.get("url") or ""]
            out.writerow("'" + v if v.lstrip().startswith(("=", "+", "-", "@")) else v for v in row)
        print(market, len(page["items"]), "listings")
        for currency, values in prices.items():
            print("Candidates:", len(values), currency, "min", min(values), "median", median(values))
print(f"Cost of saved pages: ${spent}")
