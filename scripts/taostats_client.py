#!/usr/bin/env python3
"""Minimal Taostats API v1 client for Bittensor subnet research.

Authentication: set the environment variable TAOSTATS_API_KEY (never print or commit the key).

The Authorization header must carry the raw key. Do not add a Bearer prefix.

Amounts in TAO/alpha are decimal strings in RAO (1 TAO = 10**9 RAO), except
USD prices on /v1/price and fraction fields such as incentive or miner_share.

Example:
    from taostats_client import TaostatsClient, rao_to_tao
    c = TaostatsClient()
    price = c.price_simple()["price"]          # USD
    rows = c.subnet_metrics(limit=200)         # all subnets, one call
    cost = rao_to_tao(rows[0]["neuron_registration_cost"])
"""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from decimal import Decimal
from typing import Any, Iterator, Mapping

BASE_URL = "https://api.taostats.io"
USER_AGENT = "bittensor-research-taostats-client/1.0"
RAO_PER_TAO = Decimal("1000000000")
DEFAULT_LIMIT = 50
MAX_LIMIT = 200
METAGRAPH_MAX_LIMIT = 256


class TaostatsError(RuntimeError):
    def __init__(self, status: int, message: str, body: Any = None):
        super().__init__(f"HTTP {status}: {message}")
        self.status = status
        self.message = message
        self.body = body


def load_api_key() -> str:
    key = os.environ.get("TAOSTATS_API_KEY", "").strip()
    if not key:
        raise TaostatsError(0, "TAOSTATS_API_KEY is not set")
    if not (key.startswith("tao-") and ":" in key):
        raise TaostatsError(0, "TAOSTATS_API_KEY does not look like a taostats key")
    return key


def rao_to_tao(value: Any) -> Decimal:
    """Convert a RAO amount (int or decimal string) to TAO."""
    if value is None or value == "":
        raise ValueError("RAO value is missing")
    return Decimal(str(value)) / RAO_PER_TAO


def tao_to_rao(value: Any) -> int:
    return int(Decimal(str(value)) * RAO_PER_TAO)


def _redact(text: str, key: str) -> str:
    return text.replace(key, "[REDACTED]") if key and key in text else text


class TaostatsClient:
    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = BASE_URL,
        timeout: float = 30.0,
        max_retries: int = 5,
        retry_backoff: float = 15.0,
    ):
        self.api_key = api_key or load_api_key()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self.retry_backoff = retry_backoff

    def request(
        self,
        path: str,
        params: Mapping[str, Any] | None = None,
        *,
        method: str = "GET",
    ) -> Any:
        """Call a path such as /v1/subnets/metrics and return parsed JSON."""
        query = {}
        for k, v in (params or {}).items():
            if v is None:
                continue
            if isinstance(v, bool):
                query[k] = "true" if v else "false"
            else:
                query[k] = str(v)
        url = self.base_url + path
        if query:
            url += "?" + urllib.parse.urlencode(query)
        headers = {
            "Authorization": self.api_key,  # raw key, no Bearer
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        }
        last_error: Exception | None = None
        for attempt in range(self.max_retries + 1):
            req = urllib.request.Request(url, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    raw = resp.read()
                    if not raw:
                        return None
                    return json.loads(raw.decode())
            except urllib.error.HTTPError as exc:
                body = exc.read()
                text = _redact(body.decode("utf-8", "replace"), self.api_key)
                payload: Any
                try:
                    payload = json.loads(text) if text else None
                except json.JSONDecodeError:
                    payload = text
                message = (
                    payload.get("message")
                    if isinstance(payload, dict) and payload.get("message")
                    else text[:300]
                )
                if exc.code == 429 and attempt < self.max_retries:
                    sleep_s = self.retry_backoff * (2**attempt)
                    time.sleep(min(sleep_s, 90.0))
                    last_error = TaostatsError(exc.code, message, payload)
                    continue
                raise TaostatsError(exc.code, message, payload) from None
            except urllib.error.URLError as exc:
                last_error = TaostatsError(0, _redact(str(exc), self.api_key))
                if attempt < self.max_retries:
                    time.sleep(min(self.retry_backoff * (2**attempt), 90.0))
                    continue
                raise last_error from None
        raise last_error or TaostatsError(0, "request failed")

    def get(self, path: str, **params: Any) -> Any:
        return self.request(path, params)

    def iter_pages(
        self,
        path: str,
        **params: Any,
    ) -> Iterator[dict[str, Any]]:
        """Yield every row from a paginated collection endpoint."""
        page = int(params.pop("page", 1) or 1)
        while True:
            payload = self.get(path, page=page, **params)
            rows = payload.get("data") if isinstance(payload, dict) else payload
            if not isinstance(rows, list):
                if rows is not None:
                    yield rows
                return
            for row in rows:
                yield row
            pagination = (payload or {}).get("pagination") or {}
            next_page = pagination.get("next_page")
            if not next_page:
                return
            page = int(next_page)

    def get_all(self, path: str, **params: Any) -> list[Any]:
        return list(self.iter_pages(path, **params))

    # --- research helpers -------------------------------------------------

    def status(self) -> dict[str, Any]:
        return self.get("/v1/status")

    def price_simple(self) -> dict[str, Any]:
        """Latest TAO/USD price only: {timestamp, price}."""
        payload = self.get("/v1/price/simple")
        return payload["data"][0]

    def price(self, asset: str = "TAO") -> dict[str, Any]:
        """Full USD snapshot (market cap, 24h change, volume, ...)."""
        payload = self.get("/v1/price", asset=asset)
        return payload["data"][0]

    def subnet_pools(self, netuid: int | None = None, **params: Any) -> list[dict[str, Any]]:
        """Alpha price and pool reserves. Use limit=200 to fetch every subnet."""
        if netuid is not None:
            params["netuid"] = netuid
        return self.get_all("/v1/subnets/pools", **params)

    def subnet_metrics(self, netuid: int | None = None, **params: Any) -> list[dict[str, Any]]:
        """Operational metrics, including neuron_registration_cost and emission."""
        if netuid is not None:
            params["netuid"] = netuid
        return self.get_all("/v1/subnets/metrics", **params)

    def subnet_identities(self, netuid: int | None = None, **params: Any) -> list[dict[str, Any]]:
        if netuid is not None:
            params["netuid"] = netuid
        return self.get_all("/v1/subnets/identities", **params)

    def subnet_list(self, limit: int = 200) -> list[dict[str, Any]]:
        """Join metrics + pools + identities on netuid (3 calls at limit=200)."""
        metrics = {row["netuid"]: dict(row) for row in self.subnet_metrics(limit=limit)}
        for row in self.subnet_pools(limit=limit):
            metrics.setdefault(row["netuid"], {}).update(
                {
                    "alpha_price": row.get("price"),
                    "tao_in_pool": row.get("tao_in_pool"),
                    "alpha_in_pool": row.get("alpha_in_pool"),
                    "alpha_staked": row.get("alpha_staked"),
                    "market_cap": row.get("market_cap"),
                    "liquidity": row.get("liquidity"),
                    "symbol": row.get("symbol"),
                    "subnet_emission_enabled": row.get("subnet_emission_enabled"),
                }
            )
        for row in self.subnet_identities(limit=limit):
            metrics.setdefault(row["netuid"], {}).update(
                {
                    "subnet_name": row.get("subnet_name"),
                    "github_repo": row.get("github_repo"),
                    "subnet_url": row.get("subnet_url"),
                    "discord": row.get("discord"),
                    "twitter": row.get("twitter"),
                    "description": row.get("description"),
                }
            )
        return [metrics[k] for k in sorted(metrics)]

    def metagraph(self, netuid: int, **params: Any) -> list[dict[str, Any]]:
        """Latest neurons for one subnet (incentive, emission, coldkey, registered_at_block)."""
        params.setdefault("limit", METAGRAPH_MAX_LIMIT)
        return self.get_all("/v1/subnets/metagraph", netuid=netuid, **params)

    def subnet_history(self, netuid: int, frequency: str = "by_day", **params: Any) -> list[dict[str, Any]]:
        """History of neuron_registration_cost and emission (default: one point per day)."""
        return self.get_all(
            "/v1/subnets/history", netuid=netuid, frequency=frequency, **params
        )

    def subnet_creation_cost(self) -> dict[str, Any]:
        """Cost to register a *new subnet* (not a miner). RAO string."""
        return self.get("/v1/subnets/registration-cost")["data"]

    def subnet_creation_cost_history(self, **params: Any) -> list[dict[str, Any]]:
        return self.get_all("/v1/subnets/registration-cost/history", **params)

    def burns(self, netuid: int | None = None, **params: Any) -> list[dict[str, Any]]:
        """Per-extrinsic call-burns. Empty on subnets that have none."""
        if netuid is not None:
            params["netuid"] = netuid
        return self.get_all("/v1/subnets/burns", **params)

    def burns_daily(self, netuid: int, days: int = 30) -> list[dict[str, Any]]:
        payload = self.get("/v1/subnets/burns/daily", netuid=netuid, days=days)
        return payload.get("data") or []

    def burns_total(self, netuid: int | None = None, **params: Any) -> list[dict[str, Any]]:
        if netuid is not None:
            params["netuid"] = netuid
        return self.get_all("/v1/subnets/burns/total", **params)

    def burns_since_registration(self, netuid: int | None = None, **params: Any) -> list[dict[str, Any]]:
        if netuid is not None:
            params["netuid"] = netuid
        return self.get_all("/v1/subnets/burns/since-registration", **params)

    def neuron_registration_events(self, netuid: int | None = None, **params: Any) -> list[dict[str, Any]]:
        if netuid is not None:
            params["netuid"] = netuid
        return self.get_all("/v1/subnets/neuron-registration-events", **params)

    def coldkey_distribution(self, netuid: int) -> list[dict[str, Any]]:
        """UID counts by coldkey — useful for incumbent concentration."""
        return self.get_all("/v1/subnets/distribution/coldkey", netuid=netuid)


def _cli(argv: list[str]) -> int:
    """Tiny CLI for smoke checks. Does not print the API key."""
    if not argv or argv[0] in {"-h", "--help"}:
        print(
            "Usage: taostats_client.py status|price|metrics [netuid]\n"
            "       taostats_client.py metagraph <netuid>\n"
            "The key is read from the TAOSTATS_API_KEY environment variable."
        )
        return 0
    client = TaostatsClient()
    cmd = argv[0]
    if cmd == "status":
        print(json.dumps(client.status(), indent=2))
    elif cmd == "price":
        print(json.dumps(client.price_simple(), indent=2))
    elif cmd == "metrics":
        netuid = int(argv[1]) if len(argv) > 1 else None
        rows = client.subnet_metrics(netuid=netuid, limit=5 if netuid is None else 50)
        print(json.dumps(rows[:5], indent=2))
    elif cmd == "metagraph":
        if len(argv) < 2:
            print("metagraph requires a netuid", file=sys.stderr)
            return 2
        rows = client.metagraph(int(argv[1]), limit=3)
        print(json.dumps(rows, indent=2))
    else:
        print(f"unknown command: {cmd}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli(sys.argv[1:]))
