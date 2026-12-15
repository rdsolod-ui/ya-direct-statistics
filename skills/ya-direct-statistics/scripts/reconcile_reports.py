"""Compare closed daily detail rows against an independent campaign report."""
from datetime import date, timedelta
from decimal import Decimal


def money(value):
    if not isinstance(value, str):
        raise ValueError()
    n = Decimal(value)
    if not n.is_finite() or n < 0:
        raise ValueError()
    return n


def collect(block, days):
    result = {}
    seen = set()
    for row in block["rows"]:
        day = row["date"]
        key = row["key"]
        if day not in days or not isinstance(key, str) or not key.strip() or (day, key) in seen:
            raise ValueError()
        seen.add((day, key))
        totals = result.setdefault(day, dict(clicks=0, impressions=0, cost=Decimal(0),
                                             accepted=0, quiz=0))
        for k in totals:
            value = row[k]
            if k == "cost":
                value = money(value)
            elif type(value) is not int or value < 0:
                raise ValueError()
            totals[k] += value
    return result


def audit(d):
    a, b = d["detail"], d["control"]
    for part in (a, b):
        if part["status"] != "ready" or part["complete"] is not True:
            return {"ok": False, "state": "unavailable"}
    scope = a["scope"]
    if scope != b["scope"]:
        return {"ok": False, "state": "scope_mismatch"}
    for field in ("account", "campaign", "timezone", "currency", "vat", "model",
                  "accepted_goal", "quiz_goal", "filter_key"):
        if not isinstance(scope[field], str) or not scope[field].strip():
            raise ValueError()
    if scope["accepted_goal"] == scope["quiz_goal"]:
        raise ValueError()
    start, end = (date.fromisoformat(scope[k]) for k in ("from", "through"))
    if not 0 <= (end - start).days < 366:
        raise ValueError()
    days = [(start + timedelta(days=i)).isoformat() for i in range((end-start).days+1)]
    left, right = collect(a, days), collect(b, days)
    if not left and not right:
        return {"ok": False, "state": "empty"}
    tolerance = money(d["daily_cost_tolerance"])
    missing = sorted(set(days) - (set(left) & set(right)))
    differences = {}
    for day in days:
        if day not in missing:
            delta = {k: str(v-right[day][k]) for k, v in left[day].items()
                     if abs(v-right[day][k]) > (tolerance if k == "cost" else 0)}
            if delta:
                differences[day] = delta
    ok = not (missing or differences)
    return {"ok": ok, "state": "reconciled" if ok else "blocked",
            "missing_days": missing, "differences_by_day": differences}

if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path
    try:
        if len(sys.argv) != 2:
            raise ValueError()
        report = audit(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
    except (ValueError, TypeError, KeyError, AttributeError, OSError, OverflowError, ArithmeticError):
        print("Invalid evidence. Check input types and required fields.", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(report, ensure_ascii=True, indent=2))
    sys.exit(0 if report["ok"] else 1)
