#!/usr/bin/env python3
"""把一个应用在 App Store 或 Google Play 的用户评价导出成 CSV，并按版本数差评。

    python3 app_reviews.py https://apps.apple.com/cn/app/id414478124                    # 只报价，不调用
    python3 app_reviews.py https://apps.apple.com/cn/app/id414478124 --pages 5 --yes    # 真跑，最多 5 页
    python3 app_reviews.py com.duolingo --region us --lang en --since 2026-12-01 --pages 20 --yes

应用可以写商店链接、App Store 的数字编号或 Google Play 的包名。从最新的往前取，
一个应用能取的条数有上限，到头会告诉你：App Store 按地区算，Google Play 按语言算（换国家还是同一批，换 --lang 才是另一批）。
每取完一页就存一次进度。中断了一小时内用同一条命令再跑，会从断的那页接着取，已付过的页不再付。
出错不收费。只用 Python 标准库，3.9 以上，和 dataxapi.py 放在同一个目录。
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
from urllib.request import Request, urlopen

from dataxapi import BASE, need_key

SOURCE = "gh-app-reviews"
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
                raise Expired("离上一页超过一小时，接不上了。已取到的都写进 CSV；要重新取，换一个 --out，从第一页重新计费") from error
            if wait is None or error.code not in (429, 500, 502, 503, 504):
                raise RuntimeError(answer.get("message_zh") or f"HTTP {error.code}") from error
        except (OSError, ValueError, HTTPException) as error:  # 断线，或回答没收全：同一个键再要一次
            if wait is None:
                raise RuntimeError(f"没收到完整回答：{error}") from error
        time.sleep(wait)
    raise AssertionError


def version_key(version: str) -> list[int]:
    return [int(n) for n in re.findall(r"\d+", version)]


def safe(value) -> str:
    """Excel 会把 = + - @ 开头的文字当公式，前面加个引号。"""
    text = "" if value is None else str(value)
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@")) else text


def main() -> None:
    parser = argparse.ArgumentParser(description="导出应用商店评价，按版本数差评")
    parser.add_argument("app", help="商店链接、App Store 数字编号或 Google Play 包名")
    parser.add_argument("--region", help="国家代码，如 cn、us；链接里有就不用写")
    parser.add_argument("--lang", default="en", help="评价语言，只对 Google Play 有用，默认 en")
    parser.add_argument("--pages", type=int, default=5, help="最多取几页，默认 5")
    parser.add_argument("--since", default="", help="取到这一天为止，如 2026-12-01")
    parser.add_argument("--bad", type=int, default=2, help="几星及以下算差评，默认 2")
    parser.add_argument("--out", default="reviews.csv")
    parser.add_argument("--yes", action="store_true", help="确认调用（不加只报价）")
    args = parser.parse_args()

    store, app, country = which_app(args.app)
    region = (args.region or country).lower()
    if not app:
        parser.error("认不出这个应用：给商店链接、App Store 的数字编号，或 Google Play 的包名")
    if not region:
        parser.error("加上 --region，比如 --region cn")
    if args.pages < 1 or (args.since and not re.fullmatch(r"\d{4}-\d\d-\d\d", args.since)):
        parser.error("--pages 至少是 1，--since 写成 2026-12-01 这样")
    target = {"id": app, "region": region, **({"lang": args.lang} if store == "google_play" else {})}
    name, size = STORES[store]
    place = f"{region}/{args.lang}" if store == "google_play" else region

    state_file = Path(args.out + ".state.json")
    state = {"store": store, "target": target, "rows": [], "pages": 0, "spent": "0", "cursor": None, "more": True}
    if state_file.exists():
        state = json.loads(state_file.read_text(encoding="utf-8"))
        if (state["store"], state["target"]) != (store, target):
            parser.error(f"{args.out} 存的是另一个应用、地区或语言，换一个 --out")
    left = max(args.pages - state["pages"], 0) if state["more"] else 0
    done = f"已取 {state['pages']} 页，" if state["pages"] else ""
    print(f"{name} {app}（{place}）：{done}{'' if state['more'] else '已经到头，'}最多再取 {left} 页、{left * size} 条，最多 ${left * Decimal(PRICE)}，出错不收费。")
    if not args.yes:
        print("加 --yes 真跑。")
        return
    need_key(SIGN_UP)

    def save() -> None:
        part = Path(str(state_file) + ".part")
        part.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
        part.replace(state_file)

    seen, stopped, again = {r["id"] for r in state["rows"]}, "", "稍后用同一条命令再跑，会接着取。"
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
        print(f"第 {state['pages']} 页：{len(items)} 条，到 {(items[-1].get('published_at') or '没写时间')[:10] if items else '头了'}", file=sys.stderr)

    if not state["rows"]:
        if not stopped:
            state_file.unlink()  # 不留空进度，改对了能直接重跑
        sys.exit(f"没取完：{stopped}。{again}" if stopped else "一条评价也没有：核对应用编号、地区和语言。")

    rows = [r for r in state["rows"] if (r.get("published_at") or "9999")[:10] >= args.since]  # 没写时间的留着
    with Path(args.out).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["商店", "地区/语言", "版本", "评分", "时间", "标题", "正文", "开发者回复", "链接", "编号"])
        for r in rows:
            writer.writerow([name, place, r.get("version") or "", r.get("rating") or "", (r.get("published_at") or "")[:19].replace("T", " "),
                             safe(r.get("title")), safe(r.get("text")), safe(r.get("reply")), r.get("url") or "", r["id"]])

    versions: dict[str, list[float]] = {}
    for r in rows:
        if r.get("rating") is not None:
            versions.setdefault(r.get("version") or "没写版本", []).append(r["rating"])
    print(f"\n| 版本 | 评价 | {args.bad} 星及以下 | 占比 | 平均分 |\n|---|---:|---:|---:|---:|")
    for version in sorted(versions, key=version_key, reverse=True):
        stars = versions[version]
        bad = sum(s <= args.bad for s in stars)
        print(f"| {version} | {len(stars)} | {bad} | {bad / len(stars):.0%} | {sum(stars) / len(stars):.1f} |")
    print(f"\n写了 {len(rows)} 条到 {args.out}，累计花费 ${state['spent']}。")
    if not state["more"]:
        print("取到头了：再往前的评价接口不给。过几天要新评价，换一个 --out 再跑。")
    if stopped:
        sys.exit(f"没取完：{stopped}。{again}")


if __name__ == "__main__":
    main()
