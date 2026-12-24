#!/usr/bin/env python3
"""把一个应用在 App Store 或 Google Play 的用户评价导出成 CSV，并按版本数差评。

    python3 app_reviews.py https://apps.apple.com/cn/app/id414478124                    # 只报价，不调用
    python3 app_reviews.py https://apps.apple.com/cn/app/id414478124 --pages 5 --yes    # 真跑，最多 5 页
    python3 app_reviews.py com.duolingo --region us --lang en --since 2026-12-01 --pages 20 --yes

应用可以写商店链接、App Store 的数字编号或 Google Play 的包名。从最新的往前取，
一个应用能取的条数有上限，到头会告诉你：App Store 按地区算，Google Play 按语言算（换国家还是同一批，换 --lang 才是另一批）。
每取完一页就存一次进度。中断了一小时内用同一条命令再跑，会从断的那页接着取，已付过的页不再付。
出错不收费。只用 Python 标准库，3.9 以上，和 dataxapi.py 放在同一个目录。
English output: add --english. (--lang is the language of the reviews.)
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
import uuid
from decimal import Decimal
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request

from dataxapi import BASE, need_key, say, urlopen

SOURCE = say("gh-app-reviews", "gh-app-reviews-en")
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
# 一页多少钱（美元，2026-12-23）。这个数也是单次限价：涨价了会拒绝执行、不扣费，
# 照 https://dataxapi.com/prices.json 改这里就行。
PRICE = "0.003"
STORES = {"app_store": ("App Store", 30), "google_play": ("Google Play", 40)}  # 名字、一页最多几条


def which_app(text: str) -> tuple[str, str, str]:
    """认出商店、应用编号，链接里带了国家也一起取出来。"""
    link = urlsplit(text)
    if link.hostname == "apps.apple.com":
        number = re.search(r"/id(\d+)", link.path)
        country = re.match(r"/([a-z]{2})/", link.path)
        return "app_store", number.group(1) if number else "", country.group(1) if country else ""
    if link.hostname == "play.google.com":
        return "google_play", parse_qs(link.query).get("id", [""])[0], parse_qs(link.query).get("gl", [""])[0].lower()
    if re.fullmatch(r"(id)?\d+", text):
        return "app_store", text.removeprefix("id"), ""
    return "google_play", text if re.fullmatch(r"\w+(\.\w+)+", text) else "", ""


class Expired(RuntimeError):
    """翻页位置过期：再跑也接不上。"""


def get_page(store: str, params: dict, key: str) -> dict:
    request = Request(
        f"{BASE}{store}/apps/reviews/list?{urlencode(params)}",
        headers={"Authorization": f"Bearer {os.environ['DATAXAPI_API_KEY']}", "X-Source": SOURCE, "User-Agent": SOURCE,
                 "X-Max-Price": PRICE, "Idempotency-Key": key},  # 同一个键重发，最多扣一次
    )
    for wait in (3, 10, None):
        try:
            with urlopen(request, timeout=120) as response:
                return json.load(response)
        except HTTPError as error:
            try:
                answer = json.load(error)
            except ValueError:
                answer = {}
            if answer.get("code") == "cursor_expired":
                raise Expired(say("离上一页超过一小时，接不上了。已取到的都写进 CSV；要重新取，换一个 --out，从第一页重新计费",
                                  "more than an hour has passed since the last page, so it cannot go on from there. What was fetched is in the CSV; to start again from page 1, give another --out")) from error
            if wait is None or error.code not in (429, 500, 502, 503, 504):
                raise RuntimeError(answer.get(say("message_zh", "message")) or f"HTTP {error.code}") from error
        except (OSError, ValueError, HTTPException) as error:  # 断线，或回答没收全：同一个键再要一次
            if wait is None:
                raise RuntimeError(say(f"没收到完整回答：{error}", f"no complete answer received: {error}")) from error
        time.sleep(wait)
    raise AssertionError


def version_key(version: str) -> list[int]:
    return [int(n) for n in re.findall(r"\d+", version)]


def safe(value) -> str:
    """Excel 会把 = + - @ 开头的文字当公式，前面加个引号。"""
    text = "" if value is None else str(value)
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@")) else text


def main() -> None:
    parser = argparse.ArgumentParser(description=say("导出应用商店评价，按版本数差评", "Export an app's store reviews and count the low ratings by version"))
    parser.add_argument("app", help=say("商店链接、App Store 数字编号或 Google Play 包名", "a store link, an App Store numeric ID or a Google Play package name"))
    parser.add_argument("--region", help=say("国家代码，如 cn、us；链接里有就不用写", "country code such as us; not needed when the link has it"))
    parser.add_argument("--lang", default="en", help=say("评价语言，只对 Google Play 有用，默认 en", "language of the reviews, Google Play only; en by default"))
    parser.add_argument("--pages", type=int, default=5, help=say("最多取几页，默认 5", "most pages to fetch, 5 by default"))
    parser.add_argument("--since", default="", help=say("取到这一天为止，如 2026-12-01", "stop at this day, for example 2026-12-01"))
    parser.add_argument("--bad", type=int, default=2, help=say("几星及以下算差评，默认 2", "stars counted as low: this many or fewer, 2 by default"))
    parser.add_argument("--out", default="reviews.csv")
    parser.add_argument("--yes", action="store_true", help=say("确认调用（不加只报价）", "make the calls (without it, only the price is shown)"))
    parser.add_argument("--english", action="store_true", help="English output and CSV headers")
    args = parser.parse_args()

    store, app, country = which_app(args.app)
    region = (args.region or country).lower()
    if not app:
        parser.error(say("认不出这个应用：给商店链接、App Store 的数字编号，或 Google Play 的包名", "cannot tell which app this is: give a store link, an App Store numeric ID or a Google Play package name"))
    if not region:
        parser.error(say("加上 --region，比如 --region cn", "add --region, for example --region us"))
    if args.pages < 1 or (args.since and not re.fullmatch(r"\d{4}-\d\d-\d\d", args.since)):
        parser.error(say("--pages 至少是 1，--since 写成 2026-12-01 这样", "--pages is at least 1, and --since looks like 2026-12-01"))
    target = {"id": app, "region": region, **({"lang": args.lang} if store == "google_play" else {})}
    name, size = STORES[store]
    place = f"{region}/{args.lang}" if store == "google_play" else region

    state_file = Path(args.out + ".state.json")
    state = {"store": store, "target": target, "rows": [], "pages": 0, "spent": "0", "cursor": None, "more": True}
    if state_file.exists():
        state = json.loads(state_file.read_text(encoding="utf-8"))
        if (state["store"], state["target"]) != (store, target):
            parser.error(say(f"{args.out} 存的是另一个应用、地区或语言，换一个 --out", f"{args.out} holds another app, country or language; give another --out"))
    left = max(args.pages - state["pages"], 0) if state["more"] else 0
    done = say(f"已取 {state['pages']} 页，", f"{state['pages']} page(s) fetched already, ") if state["pages"] else ""
    end = "" if state["more"] else say("已经到头，", "no more to fetch, ")
    cost = left * Decimal(PRICE)
    print(say(f"{name} {app}（{place}）：{done}{end}最多再取 {left} 页、{left * size} 条，最多 ${cost}，出错不收费。",
              f"{name} {app} ({place}): {done}{end}at most {left} page(s) to go, {left * size} reviews, ${cost}. Errors are not charged."))
    if not args.yes:
        print(say("加 --yes 真跑。", "Add --yes to run it."))
        return
    need_key(SIGN_UP)

    def save() -> None:
        part = Path(str(state_file) + ".part")
        part.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
        part.replace(state_file)

    seen, stopped, again = {r["id"] for r in state["rows"]}, "", say("稍后用同一条命令再跑，会接着取。", "Run the same command again later and it picks up from there.")
    while state["more"] and state["pages"] < args.pages:
        if args.since and state["rows"] and (state["rows"][-1].get("published_at") or "9999")[:10] < args.since:
            break
        state["key"] = state.get("key") or str(uuid.uuid4())
        save()  # 先记下这一页的键再去取，这时断了，重跑用的还是同一个键
        try:
            body = get_page(store, {**target, **({"cursor": state["cursor"]} if state["cursor"] else {})}, state["key"])
        except RuntimeError as error:
            stopped, again = str(error), "" if isinstance(error, Expired) else again
            break
        items = body["data"]["items"]
        for i in items:
            if i["id"] not in seen:
                seen.add(i["id"])
                state["rows"].append(i)
        paid = Decimal(str(body["meta"]["billing"]["amount"]))
        if body["meta"].get("replayed") and items:
            paid = Decimal(PRICE)  # 上次断在这一页：钱那时已经扣了，这次只是把结果补回来
        state["spent"] = str(Decimal(state["spent"]) + paid)
        state["cursor"] = body["page"]["next_cursor"]
        state["more"] = bool(body["page"]["has_more"] and state["cursor"])
        state["pages"] += 1
        state["key"] = None
        save()
        back_to = (items[-1].get("published_at") or say("没写时间", "no date"))[:10] if items else say("头了", "the end")
        print(say(f"第 {state['pages']} 页：{len(items)} 条，到 {back_to}", f"Page {state['pages']}: {len(items)} reviews, back to {back_to}"), file=sys.stderr)

    unfinished = say(f"没取完：{stopped}。{again}", f"Stopped early: {stopped.rstrip('.')}. {again}".strip())
    if not state["rows"]:
        if not stopped:
            state_file.unlink()  # 不留空进度，改对了能直接重跑
        sys.exit(unfinished if stopped else say("一条评价也没有：核对应用编号、地区和语言。", "No reviews at all: check the app, the country and the language."))

    rows = [r for r in state["rows"] if (r.get("published_at") or "9999")[:10] >= args.since]  # 没写时间的留着
    with Path(args.out).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(say("商店 地区/语言 版本 评分 时间 标题 正文 开发者回复 链接 编号", "store country/language version rating date title text developer_reply link id").split())
        for r in rows:
            writer.writerow([name, place, r.get("version") or "", r.get("rating") or "", (r.get("published_at") or "")[:19].replace("T", " "),
                             safe(r.get("title")), safe(r.get("text")), safe(r.get("reply")), r.get("url") or "", r["id"]])

    versions: dict[str, list[float]] = {}
    for r in rows:
        if r.get("rating") is not None:
            versions.setdefault(r.get("version") or say("没写版本", "not given"), []).append(r["rating"])
    print(say(f"\n| 版本 | 评价 | {args.bad} 星及以下 | 占比 | 平均分 |", f"\n| Version | Reviews | {args.bad} stars or fewer | Share | Average |") + "\n|---|---:|---:|---:|---:|")
    for version in sorted(versions, key=version_key, reverse=True):
        stars = versions[version]
        bad = sum(s <= args.bad for s in stars)
        print(f"| {version} | {len(stars)} | {bad} | {bad / len(stars):.0%} | {sum(stars) / len(stars):.1f} |")
    print(say(f"\n写了 {len(rows)} 条到 {args.out}，累计花费 ${state['spent']}。", f"\n{len(rows)} reviews written to {args.out}. Charged ${state['spent']} in all."))
    if not state["more"]:
        print(say("取到头了：再往前的评价接口不给。过几天要新评价，换一个 --out 再跑。", "That is as far back as it goes. For new reviews in a few days, run it again with another --out."))
    if stopped:
        sys.exit(unfinished)


if __name__ == "__main__":
    main()
