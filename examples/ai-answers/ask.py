"""Export one ChatGPT answer and its source list. Reuse the same folder to resume."""
import argparse
import csv
import json
import uuid
from pathlib import Path

from dataxapi import DataXAPI

CAP = "0.00216"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("question")
parser.add_argument("--yes", action="store_true")
args = parser.parse_args()
print(f"ChatGPT, one question, at most ${CAP}")
if not args.yes:
    print("Preview only. Add --yes to submit.")
    raise SystemExit(0)

state = Path("request.json")
if not state.exists():
    with state.open("x", encoding="utf-8") as f:
        json.dump({"prompt": args.question, "key": str(uuid.uuid4())}, f)
saved = json.loads(state.read_text(encoding="utf-8"))
if saved["prompt"] != args.question:
    parser.error("Use another folder for a different question.")

result = Path("answer.json")
if not result.exists():
    dx = DataXAPI(source="gh-ai-answers", max_retries=0)
    job = dx.jobs.run(
        [{"capability": "chatgpt.answers.get", "params": {"prompt": args.question}}],
        options={"max_price": CAP, "idempotency_key": saved["key"]},
    )
    part = job["items"][0]
    if part["status"] != "delivered":
        raise SystemExit(f"{job['job_id']} {part['status']} {part.get('error')}")
    item = dx.calls.result(part["request_id"])["data"]["item"]
    with result.open("x", encoding="utf-8") as f:
        json.dump(item, f, ensure_ascii=False, indent=2)
    print(f"Charged ${part['charged']}")

item = json.loads(result.read_text(encoding="utf-8"))
pages = item.get("sources")
print(item["status"], "source list unavailable" if pages is None else f"{len(pages)} sources")
print(sum(p.get("usage") == "cited" and bool(p.get("url")) for p in pages or []), "cited links")
with open("sources.csv", "w", newline="", encoding="utf-8-sig") as f:
    out = csv.writer(f)
    out.writerow(["usage", "title", "url"])
    for page in pages or []:
        row = [page.get(k) or "" for k in ("usage", "title", "url")]
        out.writerow("'" + v if v.lstrip().startswith(("=", "+", "-", "@")) else v for v in row)
