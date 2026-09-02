#!/usr/bin/env python3
"""Read-only availability check for official Yandex Direct statistics pages."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import sys
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass


URLS = (
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard",
    "https://yandex.ru/support/direct/ru/statistics/library",
    "https://yandex.ru/support/direct/ru/statistics/library/search-queries",
    "https://yandex.ru/support/direct/ru/statistics/library/platforms-report",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/settings/period",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/settings/group-metrics",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/settings/filter",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/settings/attribution",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/settings/tax",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/settings/save-report",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/data-table",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/data-table/filters-by-metrics",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/data-table/download",
    "https://yandex.ru/support/direct/ru/statistics/new-reports-wizard/graph",
)
USER_AGENT = (
    "ya-direct-statistics-doc-check/1.0 "
    "(+https://github.com/rdsolod-ui/ya-direct-statistics)"
)


@dataclass(frozen=True)
class Result:
    url: str
    ok: bool
    status: int | None
    bytes: int
    error: str | None = None


def check(url: str, timeout: float) -> Result:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "text/html,text/markdown"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read()
            return Result(
                url=url,
                ok=response.status == 200 and bool(body.strip()),
                status=response.status,
                bytes=len(body),
            )
    except urllib.error.HTTPError as exc:
        return Result(url, False, exc.code, 0, f"HTTP {exc.code}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return Result(url, False, None, 0, str(exc))


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=20.0)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if not 1 <= args.workers <= 12:
        parser.error("--workers must be between 1 and 12")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda url: check(url, args.timeout), URLS))

    payload = {
        "checked": len(results),
        "ok": sum(item.ok for item in results),
        "failures": [asdict(item) for item in results if not item.ok],
        "results": [asdict(item) for item in results],
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        for item in results:
            print(f"{item.status or '-'} {item.bytes:>8} {item.url}")
        print(f"total: checked={payload['checked']} ok={payload['ok']}")
    return 0 if payload["checked"] == payload["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
