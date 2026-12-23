"""The hand-written half of the SDK: everything that is the same for every capability.

The other half (_generated.py) is made from the public catalog and only says
which capabilities there are, what they take and what they return.

Two modules. _transport.py sends one request: the credential, the envelope
or the error, the retries the service allows. This one says what the
requests are:
  - a call of a capability, under an idempotency key of its own: the same
    key sent again, while the service keeps the call's result (24 hours), is
    the same call and is never charged twice;
  - a walk over pages, one call per page, within limits the caller sets;
  - a call by role, and one role across several platforms;
  - a job, for a capability marked async: quoted, submitted, read until done;
  - the fixed routes: the catalog, a call's record, the account, runs.

Standard library only: nothing to install besides the package itself.
"""

from __future__ import annotations

import json
import time
import urllib.parse
import uuid
from decimal import Decimal
from typing import Any, Dict, Iterator, List, Mapping, Optional, Sequence, TypedDict, Union

from ._transport import APIConnectionError, DataXAPIError, FailedCall, Transport

# --- what comes back -------------------------------------------------------------------


class Page(TypedDict):
    # Pass as `cursor` for the next page; None when there is none.
    next_cursor: Optional[str]
    cursor_expires_at: Optional[str]
    has_more: bool
    returned: int


class Billing(TypedDict):
    # US dollars, as decimal strings.
    amount: str
    currency: str
    balance_after: Optional[str]


class Meta(TypedDict):
    capability: str
    result_status: str
    fetched_at: str
    # From a shared snapshot.
    cached: bool
    # The saved result of an earlier call: nothing was added to the bill.
    replayed: bool
    unavailable: Dict[str, str]
    billing: Billing


class _EnvelopeRequired(TypedDict):
    code: str
    request_id: str
    # {"item": ...} or {"items": [...], "missing": [...]}.
    data: Dict[str, Any]
    warnings: List[Dict[str, Any]]
    meta: Meta


class Envelope(_EnvelopeRequired, total=False):
    """What every capability answers with, exactly as the service sends it."""

    page: Page


class RunRef(TypedDict, total=False):
    id: str
    step: int
    iteration: int


class CallOptions(TypedDict, total=False):
    # Default: a new key per call. Give your own to make a call repeatable
    # across processes: the same key and the same request are the same call
    # for as long as the service keeps its result (24 hours). A call that
    # failed says which key it went under (`error.call`).
    idempotency_key: str
    # The most this call may be charged, in US dollars ("0.01"); a call that
    # could cost more is refused before anything runs.
    max_price: str
    # The run (runs.create) this call belongs to. With a step, the idempotency
    # key is made of the run, the step and the iteration, so the same step
    # sent again is the same call. A walk over pages counts the iteration on
    # from the one given, a page each; a loop over platforms adds the platform.
    run: RunRef
    source: str
    end_user: str
    # How the request is sent ("GET" or "POST"), for whoever knows it from a
    # newer catalog than this client was generated from. Left out: by this
    # client's own table of the parameters that make a POST.
    method: str
    # Seconds one attempt may take, and how many times it is sent again.
    timeout: float
    max_retries: int


class JobOptions(TypedDict, total=False):
    # Default: a new key. The same key sent again finds the same job, never a
    # second purchase; a submit that failed says which key it went under (`error.call`).
    idempotency_key: str
    # Default: the quote's total_max_charge.
    max_price: str
    run: RunRef
    source: str
    end_user: str
    # Seconds to keep reading the job, in all; past it the job is returned as it stands.
    max_wait: float


class JobRef(TypedDict):
    """How a job bought, or perhaps bought, is found again: `jobs.resume(ref)` finds it and waits; it never buys."""

    idempotency_key: str
    job_id: Optional[str]
    quote_ref: str
    max_price: str


class JobInterruptedError(Exception):
    """A job that was submitted, and may have been bought, whose following stopped on an error.

    No answer to the submit, a reading that failed, or an interruption:
    `job` finds it again with `jobs.resume(error.job)`; `last` is how it stood
    when last read; the error is `__cause__`. Submitting it again under a new
    key would buy it twice.
    """

    def __init__(self, job: JobRef, cause: BaseException, last: Optional[Dict[str, Any]] = None) -> None:
        where = f"whether the job was bought is not known (key {job['idempotency_key']})" if job["job_id"] is None else f"job {job['job_id']} goes on"
        super().__init__(f"{where}: following it stopped on {cause}. jobs.resume(error.job) finds it again, and never buys it twice")
        self.job = job
        self.last = last


class PlatformOutcome(TypedDict):
    platform: str
    # None: the platform has no capability of that role.
    capability: Optional[str]
    result: Optional[Envelope]
    error: Optional[Exception]


# --- errors ----------------------------------------------------------------------------


class UnknownRoleError(Exception):
    """A role no capability of that platform has."""


# The longest idempotency key the service takes.
_KEY_MAX = 255


class KeyTooLongError(Exception):
    """A key the client would have to make longer than the service takes.

    The caller's own key, with the page number or the platform added to tell
    the calls of one walk or one loop apart. Raised before anything is sent.
    """


def _fits(key: str, added: str) -> str:
    if len(key) > _KEY_MAX:
        raise KeyTooLongError(f"the idempotency key would be {len(key)} characters with {added} added to it ({key[:24]}...{key[-12:]}): the service takes {_KEY_MAX} at most, so give a shorter one")
    return key


# --- helpers ---------------------------------------------------------------------------


# Dollar amounts are decimal strings on the wire and whole micro-dollars here.
def _micros(amount: str) -> int:
    return int(Decimal(amount) * 1_000_000)


def _dollars(micros: int) -> str:
    text = format(Decimal(micros) / 1_000_000, "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def _given(params: Optional[Mapping[str, Any]], named: Mapping[str, Any]) -> Dict[str, Any]:
    return {name: value for name, value in {**(params or {}), **named}.items() if value is not None}


def _run_key(run: Optional[Mapping[str, Any]]) -> Optional[str]:
    """The key the run gives a step: the same step and iteration is the same call."""
    return f"run:{run['id']}:{run['step']}:{run.get('iteration', 0)}" if run and "step" in run else None


# --- the client ------------------------------------------------------------------------


class Client:
    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        tables: Mapping[str, Any],
        base_url: Optional[str] = None,
        timeout: float = 65.0,
        max_retries: int = 2,
        retry_delay: float = 0.5,
        max_retry_wait: float = 60.0,
        source: Optional[str] = None,
        end_user: Optional[str] = None,
        entry: str = "sdk",
    ) -> None:
        """
        api_key         an API key; default the environment variable the
                        generated half names. The catalog can be read
                        without one.
        timeout         seconds one attempt may take. The service gives up on
                        its own within 60.
        max_retries     how many times a request that may be retried is sent again.
        retry_delay     the first wait, in seconds, when the service names
                        none; doubles each time.
        max_retry_wait  a wait the service asks for that is longer than this
                        is not waited out: the error is raised, with
                        `retry_after_seconds` on it.
        source, end_user  labels recorded on every call for the usage figures.
        entry           "cli" when the command line is the one calling.
        """
        self._tables = tables
        # The catalog revision the generated half was made from.
        self.revision: str = tables["revision"]
        self._transport = Transport(api_key, tables=tables, base_url=base_url, timeout=timeout, max_retries=max_retries, retry_delay=retry_delay, max_retry_wait=max_retry_wait)
        self._source = source
        self._end_user = end_user
        self._entry = entry
        self.catalog = _Catalog(self)
        self.calls = _Calls(self)
        self.runs = _Runs(self)
        self.jobs = _Jobs(self)

    def _send(self, method: str, path: str, **more: Any) -> Any:
        return self._transport.send(method, path, **more)

    def _told(self, method: str, path: str, **more: Any) -> Any:
        return self._transport.told(method, path, **more)

    # --- capabilities ------------------------------------------------------------------

    def call(self, capability: str, params: Optional[Mapping[str, Any]] = None, /, *, options: Optional[CallOptions] = None, **named: Any) -> Envelope:
        """Calls a capability by its ID. One call is one page and is charged on its own.

        Parameters are given as a mapping, as keyword arguments, or both; one
        that is None is left out. An error it raises carries what the same
        call is asked again with (`error.call`, see FailedCall).
        """
        given = _given(params, named)
        options = options or {}
        run = options.get("run")
        # Reads are GET; a request with a list of IDs or terms is a POST.
        post = options["method"] == "POST" if "method" in options else any(name in self._tables["body_params"] for name in given)
        key = options.get("idempotency_key") or _run_key(run) or str(uuid.uuid4())
        # The call as it is sent, which is what an error that ends it carries.
        sent: Dict[str, Any] = {"idempotency_key": key, "method": "POST" if post else "GET"}
        if "max_price" in options:
            sent["max_price"] = options["max_price"]
        if run:
            sent["run"] = dict(run)
        headers = {"Idempotency-Key": key, "X-Entry": self._entry}
        if "max_price" in options:
            headers["X-Max-Price"] = options["max_price"]
        if run:
            headers["X-Run-Id"] = run["id"]
            if "step" in run:
                headers["X-Run-Step"] = str(run["step"])
            if "iteration" in run:
                headers["X-Run-Iteration"] = str(run["iteration"])
        source = options.get("source", self._source)
        end_user = options.get("end_user", self._end_user)
        if source is not None:
            headers["X-Source"] = sent["source"] = source
        if end_user is not None:
            headers["X-End-User"] = sent["end_user"] = end_user
        path = "/v1/" + "/".join(urllib.parse.quote(part, safe="") for part in capability.split("."))
        return self._send(
            sent["method"],
            path,
            body=given if post else None,
            query=None if post else given,
            headers=headers,
            safe=True,
            timeout=options.get("timeout"),
            max_retries=options.get("max_retries"),
            call={"capability": capability, "params": given, "options": sent},
        )

    def pages(
        self,
        capability: str,
        params: Optional[Mapping[str, Any]] = None,
        /,
        *,
        options: Optional[CallOptions] = None,
        max_pages: Optional[int] = None,
        max_items: Optional[int] = None,
        max_spend: Optional[str] = None,
        **named: Any,
    ) -> Iterator[Envelope]:
        """Walks the pages of a list: one call per page, each under its own
        idempotency key, until `page.has_more` is false or a limit is reached.

        A key of the caller's has the page's number added; as a step of a
        run each page is an iteration, counted on from the one given. Either
        way the same walk again is the same calls.

        Each page is charged on its own. `max_items=0` asks for nothing.
        `max_spend` is in US dollars over the whole walk: a page that could
        take the total past it is not fetched (the service refuses it before
        charging). A walk gone through again under the same key or run is
        the same walk: a page that comes back from its saved result counts
        for what it was charged the first time (read off its record), so the
        limit holds over every time. A walk that stopped at a limit ends on
        a page whose `page["has_more"]` is still true. An expired cursor is
        raised as the service says it (`cursor_expired`).
        """
        if max_items is not None and max_items <= 0:
            return
        given = _given(params, named)
        base: CallOptions = dict(options or {})  # type: ignore[assignment]
        own = base.get("idempotency_key")

        def key_of(index: int) -> Optional[str]:
            return None if own is None else _fits(f"{own}:{index}", "the page number")

        # The longest key the walk is known to come to, before its first page is sent.
        key_of(max(max_pages or 1, 1) - 1)
        run = base.get("run")
        stepped = run if run and "step" in run else None
        cursor = given.pop("cursor", None)
        spent = items = index = 0
        while max_pages is None or index < max_pages:
            page_options: CallOptions = dict(base)  # type: ignore[assignment]
            capped = False
            if max_spend is not None:
                # What is left of the budget is this page's price cap.
                left = _micros(max_spend) - spent
                if left <= 0:
                    return
                if "max_price" not in base or _micros(base["max_price"]) > left:
                    page_options["max_price"] = _dollars(left)
                    capped = True
            key = key_of(index)
            if key is not None:
                page_options["idempotency_key"] = key
            if stepped:
                page_options["run"] = {**stepped, "iteration": stepped.get("iteration", 0) + index}  # type: ignore[typeddict-item]
            try:
                page = self.call(capability, {**given, **({} if cursor is None else {"cursor": cursor})}, options=page_options)
            except DataXAPIError as error:
                if capped and error.code == "max_price_exceeded":
                    return
                raise
            yield page
            # A saved result adds nothing to the bill now; what the page was
            # charged the first time is on its record, and counts all the same.
            replayed = max_spend is not None and page["meta"]["replayed"]
            spent += _micros((self.calls.get(page["request_id"])["charged"] or "0") if replayed else page["meta"]["billing"]["amount"])
            paging = page.get("page")
            items += paging["returned"] if paging else 0
            if not paging or not paging["has_more"] or paging["next_cursor"] is None:
                return
            if max_items is not None and items >= max_items:
                return
            cursor = paging["next_cursor"]
            index += 1

    def items(
        self,
        capability: str,
        params: Optional[Mapping[str, Any]] = None,
        /,
        *,
        options: Optional[CallOptions] = None,
        max_pages: Optional[int] = None,
        max_items: Optional[int] = None,
        max_spend: Optional[str] = None,
        **named: Any,
    ) -> Iterator[Dict[str, Any]]:
        """The items of a list, page after page, no more than `max_items` of them."""
        count = 0
        for page in self.pages(capability, params, options=options, max_pages=max_pages, max_items=max_items, max_spend=max_spend, **named):
            for item in page["data"].get("items") or []:
                if max_items is not None and count >= max_items:
                    return
                count += 1
                yield item

    # --- by role -----------------------------------------------------------------------

    def capability_for(self, role: str, platform: str, type: Optional[str] = None) -> str:
        """The capability that plays a role on a platform.

        The role has the same name on every platform, so switching platform
        changes one argument. `type` tells apart two capabilities of one
        platform with the same role.
        """
        roles = self._tables["roles"]
        platforms = roles.get(role)
        if platforms is None:
            raise UnknownRoleError(f"no role {role}; the roles are {', '.join(roles)}")
        found = platforms.get(platform)
        if found is None:
            raise UnknownRoleError(f"{platform} has no {role}; it is on {', '.join(platforms)}")
        if isinstance(found, str):
            return found
        if type is None or type not in found:
            raise UnknownRoleError(f"{platform} has several {role}: say which type, one of {', '.join(found)}")
        return found[type]

    def call_by_role(
        self, role: str, platform: str, params: Optional[Mapping[str, Any]] = None, /, *, type: Optional[str] = None, options: Optional[CallOptions] = None, **named: Any
    ) -> Envelope:
        return self.call(self.capability_for(role, platform, type), params, options=options, **named)

    def across_platforms(
        self,
        role: str,
        platforms: Sequence[str],
        params: Optional[Mapping[str, Any]] = None,
        /,
        *,
        type: Optional[str] = None,
        options: Optional[CallOptions] = None,
        **named: Any,
    ) -> List[PlatformOutcome]:
        """One role on several platforms: a call per platform, one after another,
        each charged and keyed on its own.

        A key of the caller's, or the key a run gives the step, has the
        platform added. A platform that fails, or has no such capability,
        does not stop the others: every platform gets an outcome, with
        `result` or `error`.
        """
        base: CallOptions = dict(options or {})  # type: ignore[assignment]
        shared = base.get("idempotency_key") or _run_key(base.get("run"))
        keys = {platform: None if shared is None else _fits(f"{shared}:{platform}", "the platform") for platform in platforms}
        outcomes: List[PlatformOutcome] = []
        for platform in platforms:
            capability: Optional[str] = None
            try:
                capability = self.capability_for(role, platform, type)
                each: CallOptions = dict(base)  # type: ignore[assignment]
                if keys[platform] is not None:
                    each["idempotency_key"] = keys[platform]  # type: ignore[typeddict-item]
                outcomes.append({"platform": platform, "capability": capability, "result": self.call(capability, params, options=each, **named), "error": None})
            except (DataXAPIError, APIConnectionError, UnknownRoleError) as error:
                outcomes.append({"platform": platform, "capability": capability, "result": None, "error": error})
        return outcomes

    # --- the fixed routes: free, and but for the catalog with the credential -----------

    def account(self) -> Dict[str, Any]:
        """The balance, this key's budget and scopes, the rate limits."""
        return self._told("GET", "/v1/account")

    def usage(self, *, group_by: Union[str, Sequence[str], None] = None, **filters: Optional[str]) -> Dict[str, Any]:
        """The account's finished calls, counted and summed by what is asked for.

        Filters: since, until, capability, key_id, source, end_user.
        group_by: one or more of day, capability, key_id, entry, source, end_user.
        """
        return self._told("GET", "/v1/usage", query={**filters, "group_by": group_by})

    def usage_csv(self, *, group_by: Union[str, Sequence[str], None] = None, **filters: Optional[str]) -> str:
        """The same rows as a CSV file."""
        return self._send("GET", "/v1/usage", query={**filters, "group_by": group_by, "format": "csv"}, safe=True, text=True)


class _Catalog:
    def __init__(self, client: Client) -> None:
        self._client = client

    def get(self) -> Dict[str, Any]:
        """The whole catalog: capabilities, objects, parameters, errors, prices in force."""
        return self._client._told("GET", "/v1/catalog")

    def capabilities(self) -> Dict[str, Any]:
        return self._client._told("GET", "/v1/catalog/capabilities")

    def capability(self, capability: str) -> Dict[str, Any]:
        """One capability's whole contract, and whether it is up right now."""
        return self._client._told("GET", "/v1/catalog/capabilities/" + urllib.parse.quote(capability, safe=""))

    def status(self) -> Dict[str, Any]:
        return self._client._told("GET", "/v1/catalog/status")

    def search(self, query: Optional[str] = None, *, platform: Optional[str] = None, category: Optional[str] = None, topic: Optional[str] = None, input: Union[str, Sequence[str], None] = None) -> Dict[str, Any]:
        """Which capability, from a need in words (Chinese or English), a platform
        by any of its names, a category, a topic (one of the groups) or what
        the caller has in hand (`input`: link, keyword, image, product, shop,
        account, id; one kind, or a list of them, a kind twice for two of it):
        any of them alone, together narrowing it. At most five matches, best
        first; filters without words list everything inside them. `topic` and
        `input` since 1.3.0; an empty list is no filter, an empty kind is
        refused."""
        kinds = [input] if isinstance(input, str) else (list(input) if input else None)
        return self._client._told("GET", "/v1/catalog/search", query={"query": query, "platform": platform, "category": category, "topic": topic, "input": kinds})


class _Calls:
    def __init__(self, client: Client) -> None:
        self._client = client

    def get(self, request_id: str, *, timeout: Optional[float] = None, max_retries: Optional[int] = None) -> Dict[str, Any]:
        """What became of a call and what it was charged: the way to settle a
        `settlement_unknown`."""
        return self._client._told("GET", "/v1/calls/" + urllib.parse.quote(request_id, safe=""), timeout=timeout, max_retries=max_retries)

    def by_key(self, idempotency_key: str, *, timeout: Optional[float] = None, max_retries: Optional[int] = None) -> Dict[str, Any]:
        """What an idempotency key stands for right now. Asking starts nothing.

        `state` is one of: free (nothing answers for it: a request under it
        starts a new call), in_progress, settled (`charged` says for how
        much; the saved result is read with `calls.result(request_id)`),
        failed (ended without a charge, for good), retryable (ended without
        a charge in a way that may be retried: the same request under the
        key starts a new call), retry_refused (its last two calls both ended
        on an answer nobody could read, told as upstream_failed: a third is
        refused).
        """
        return self._client._told("GET", "/v1/calls", query={"idempotency_key": idempotency_key}, timeout=timeout, max_retries=max_retries)

    def result(self, request_id: str, *, view: Optional[str] = None, fields: Optional[Sequence[str]] = None) -> Envelope:
        """The saved result of a call again, in any view, for 24 hours; not charged."""
        return self._client._send("GET", "/v1/calls/" + urllib.parse.quote(request_id, safe="") + "/result", query={"view": view, "fields": fields}, safe=True)


class _Runs:
    def __init__(self, client: Client) -> None:
        self._client = client

    def create(self, *, task_id: str, task_revision: str, max_amount: str, max_calls: int, ttl_seconds: Optional[int] = None, max_cost: Optional[str] = None) -> Dict[str, Any]:
        """Opens the budget of one run of a task.

        Calls that name it (`run` in the call options) are held to its amount
        and call limits by the service. `max_cost` is for internal accounts.
        """
        body = {"task_id": task_id, "task_revision": task_revision, "max_amount": max_amount, "max_calls": max_calls, "ttl_seconds": ttl_seconds, "max_cost": max_cost}
        return self._client._told("POST", "/v1/runs", body={name: value for name, value in body.items() if value is not None})

    def get(self, run_id: str) -> Dict[str, Any]:
        return self._client._told("GET", "/v1/runs/" + urllib.parse.quote(run_id, safe=""))

    def release(self, run_id: str) -> Dict[str, Any]:
        """Internal accounts only: gives back what the run reserved and did not use."""
        return self._client._told("POST", "/v1/runs/" + urllib.parse.quote(run_id, safe="") + "/release")


_UNFINISHED = ("queued", "running")


def _same_job(items: Sequence[Mapping[str, Any]], key: str, data: Dict[str, Any]) -> Optional[bool]:
    """Compare wire values in order, with the service's repeat groups and typed defaults."""
    job, groups = data.get("job"), data.get("check")
    if not isinstance(job, dict) or not job.get("job_id") or job.get("idempotency_key") != key or not job.get("max_charge"):
        return None
    saved = job.get("items")
    if not isinstance(saved, list) or not saved or not isinstance(groups, list) or not groups:
        return None
    if any(not isinstance(row, dict) or row.get("seq") != i or not row.get("capability")
           or not isinstance(row.get("params"), dict) for i, row in enumerate(saved, 1)):
        return None
    if len(items) != len(groups):
        return False
    at = 0
    for item, group in zip(items, groups):
        if not isinstance(group, dict) or not isinstance(group.get("defaults"), dict):
            return None
        count, defaults = group.get("repeat"), group["defaults"]
        if type(count) is not int or count < 1 or at + count > len(saved):
            return None
        if not isinstance(item, Mapping) or set(item) - {"capability", "params", "repeat"}:
            return False
        repeat = item.get("repeat")
        if repeat is None:
            repeat = 1
        if type(repeat) not in (int, float) or repeat != count:
            return False
        params = item.get("params")
        if params is not None and not isinstance(params, Mapping):
            return False
        # As in quote(), a tuple goes over JSON as a list. True is not the integer 1.
        given = {**defaults, **json.loads(json.dumps(params or {}))}
        for row in saved[at:at + count]:
            bought = {**defaults, **row["params"]}
            if item.get("capability") != row["capability"] or given != bought:
                return False
            if any(isinstance(value, bool) != isinstance(bought[name], bool) for name, value in given.items()):
                return False
        at += count
    return True if at == len(saved) else None


class _Jobs:
    """A capability marked async in the catalog is bought as a job.

    Quoted (free, nothing held), submitted under a key of the buyer's (each
    item held on its own), then read until it is done. Several capabilities,
    prompts and repeats go in one job; an item that fails is released, one
    delivered is charged once, and a submit sent again under its key is the
    same job. A job's `status` is queued, running, completed (every item
    delivered), partial (some delivered, the others failed) or failed (none
    delivered: nothing charged); each item's result is read with
    `calls.result(item["request_id"])`.
    """

    def __init__(self, client: Client) -> None:
        self._client = client

    def quote(self, items: Sequence[Mapping[str, Any]], *, quote_ref: Optional[str] = None) -> Dict[str, Any]:
        """What these items would cost: each {"capability", "params", "repeat"?}.

        With `quote_ref`, they are added to that quote: one job of both,
        lasting no longer than the earlier one.
        """
        body: Dict[str, Any] = {"items": [dict(each) for each in items]}
        if quote_ref is not None:
            body["quote_ref"] = quote_ref
        return self._client._told("POST", "/v1/jobs/quote", body=body)

    def submit(
        self,
        quote: Mapping[str, Any],
        *,
        idempotency_key: Optional[str] = None,
        max_price: Optional[str] = None,
        run: Optional[RunRef] = None,
        source: Optional[str] = None,
        end_user: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Buys a quote. Answered at once with the job, before anything is sent upstream."""
        client = self._client
        key = idempotency_key if idempotency_key is not None else str(uuid.uuid4())
        cap = max_price if max_price is not None else quote["total_max_charge"]
        body = {"quote_ref": quote["quote_ref"]}
        # What an error carries: the same submit again, or `jobs.by_key(error.call["options"]["idempotency_key"])`.
        sent: Dict[str, Any] = {"idempotency_key": key, "method": "POST", "max_price": cap}
        headers = {"Idempotency-Key": key, "X-Max-Price": cap, "X-Entry": client._entry}
        if run:
            headers["X-Run-Id"] = run["id"]
            sent["run"] = {"id": run["id"]}
        source = source if source is not None else client._source
        end_user = end_user if end_user is not None else client._end_user
        if source is not None:
            headers["X-Source"] = sent["source"] = source
        if end_user is not None:
            headers["X-End-User"] = sent["end_user"] = end_user
        first = quote["items"][0]["capability"] if quote.get("items") else ""
        return client._send("POST", quote["submit"]["path"], body=body, headers=headers, safe=True, call={"capability": first, "params": body, "options": sent})["data"]

    def get(self, job_id: str) -> Dict[str, Any]:
        return self._client._told("GET", "/v1/jobs/" + urllib.parse.quote(job_id, safe=""))

    def by_key(self, idempotency_key: str) -> Dict[str, Any]:
        """The job a key was submitted under: how a submit that got no answer is found again."""
        return self._client._told("GET", "/v1/jobs", query={"idempotency_key": idempotency_key})

    def _match(self, items: Sequence[Mapping[str, Any]], key: str, cap: Optional[str], run: Optional[RunRef]) -> Optional[Dict[str, Any]]:
        headers = {"X-Job-Check": "1"}
        if cap is not None:
            headers["X-Max-Price"] = cap
        if run:
            headers["X-Run-Id"] = run["id"]
        try:
            answer = self._client._send("GET", "/v1/jobs", query={"idempotency_key": key}, headers=headers, safe=True)
        except DataXAPIError as error:
            if error.code == "result_not_found":
                return None
            raise
        data = answer.get("data") or {}
        same = _same_job(items, key, data)
        if same:
            return data["job"]
        code = "idempotency_conflict" if same is False else "invalid_params"
        body: Dict[str, Any] = dict(code=code, request_id=answer.get("request_id", ""), param="Idempotency-Key",
                                    charged=False, retry="after_fix", retry_after_seconds=None, docs_url="")
        if same is False:
            body.update(message="This idempotency key was used for a different request", message_zh="这个幂等键已用于另一个请求")
        else:
            body.update(reason="resume_explicitly", message="Cannot verify the original request. Read it explicitly with jobs.by_key(key).",
                        message_zh="无法核对原请求，请用 jobs.by_key(key) 按号找回。")
        raise self._client._tables["errors"].get(code, DataXAPIError)(409 if same is False else 400, body)

    def wait(self, job: Union[str, Mapping[str, Any]], *, max_wait: Optional[float] = None) -> Dict[str, Any]:
        """Reads the job, as often as it asks, until every item is delivered or failed."""
        until = None if max_wait is None else time.monotonic() + max_wait
        current = self.get(job) if isinstance(job, str) else dict(job)
        while current["status"] in _UNFINISHED:
            pause = float(current.get("retry_after_seconds") or 1)
            if until is not None:
                pause = min(pause, until - time.monotonic())
            if pause <= 0:
                return current
            time.sleep(pause)
            current = self.get(current["job_id"])
        return current

    def run(self, items: Sequence[Mapping[str, Any]], *, options: Optional[JobOptions] = None) -> Dict[str, Any]:
        """Quote, submit and wait, in one: what a capability's own method does.

        Only a matching request follows an existing job without buying
        again. Once submitted, an error on the way (no
        answer, a reading that failed, an interruption) is a JobInterruptedError
        that finds the job again.
        """
        options = options or {}
        given = options.get("idempotency_key")
        key = given if given is not None else str(uuid.uuid4())
        cap = options.get("max_price")
        if given is not None:
            known = self._match(items, key, cap, options.get("run"))
            if known is not None:
                return self.resume({"idempotency_key": key, "job_id": known["job_id"], "quote_ref": "", "max_price": cap if cap is not None else known["max_charge"]}, max_wait=options.get("max_wait"), first=known)
        quote = self.quote(items)
        ref: JobRef = {"idempotency_key": key, "job_id": None, "quote_ref": quote["quote_ref"], "max_price": options.get("max_price") or quote["total_max_charge"]}
        try:
            job = self.submit(
                quote,
                idempotency_key=key,
                max_price=options.get("max_price"),
                run=options.get("run"),
                source=options.get("source"),
                end_user=options.get("end_user"),
            )
        except DataXAPIError as error:
            # Refused, nothing held: the error as it is. Anything else may have bought it.
            if error.charged is not False or error.unsettled:
                raise JobInterruptedError(ref, error) from error
            if error.code != "idempotency_conflict" or given is None:
                raise
            # Concurrent first calls can have different quote references.
            # Check the winner under the original key, never submit again.
            found = self._match(items, key, ref["max_price"], options.get("run"))
            if found is None:
                raise
            job = found
        except KeyboardInterrupt as error:
            # Stopped by hand: stopped as it is, with how to find the job on it.
            error.job = ref  # type: ignore[attr-defined]
            raise
        except Exception as error:
            raise JobInterruptedError(ref, error) from error
        return self.resume({**ref, "job_id": job["job_id"]}, max_wait=options.get("max_wait"), first=job)

    def resume(self, ref: JobRef, *, max_wait: Optional[float] = None, first: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
        """A job found again by its ID, or else the key it was submitted under, and waited for.

        It never buys: a key that bought nothing is result_not_found, and the
        same submit under that same key is then safe to send.
        """
        last: Optional[Dict[str, Any]] = dict(first) if first is not None else None
        try:
            if last is None:
                last = self.get(ref["job_id"]) if ref["job_id"] is not None else self.by_key(ref["idempotency_key"])
            found: JobRef = {**ref, "job_id": last["job_id"]}
        except DataXAPIError as error:
            if error.code == "result_not_found":
                raise
            raise JobInterruptedError(ref, error, last) from error
        except KeyboardInterrupt as error:
            error.job = ref  # type: ignore[attr-defined]
            raise
        except Exception as error:
            raise JobInterruptedError(ref, error, last) from error
        try:
            return self.wait(last, max_wait=max_wait)
        except KeyboardInterrupt as error:
            error.job = found  # type: ignore[attr-defined]
            raise
        except Exception as error:
            raise JobInterruptedError(found, error, last) from error

    def requote(self, job: Union[str, Mapping[str, Any]]) -> Dict[str, Any]:
        """A new quote of the items of a finished job that failed, and only those.

        The service keeps what each asked; the same question failed twice is
        one item asked twice. Nothing is bought until it is submitted, which is
        to be confirmed again.
        """
        job_id = job if isinstance(job, str) else job["job_id"]
        return self._client._told("POST", "/v1/jobs/quote", body={"again_of": job_id})
