"""Report independent site registration residuals in metres from a local CSV."""

import argparse
import csv
import json
import math
from pathlib import Path

HEADER = "id,role,ref_e,ref_n,ref_h,model_e,model_n,model_h".split(",")


def delta(reference, model, line):
    try:
        value = float(model) - float(reference)
    except ValueError as exc:
        raise ValueError(f"line {line}: expected a pair of numbers") from exc
    if not math.isfinite(value):
        raise ValueError(f"line {line}: expected finite coordinates and differences")
    return value


def summarize(points, key):
    measured = [p for p in points if p[key] is not None]
    if not measured:
        return {"count": 0, "rmse_m": None, "max_abs_m": None, "worst_id": None}
    worst = max(measured, key=lambda p: abs(p[key]))
    rms = math.hypot(*(p[key] for p in measured)) / math.sqrt(len(measured))
    if not math.isfinite(rms):
        raise ValueError("residuals too large for a finite result")
    return {
        "count": len(measured),
        "rmse_m": round(rms, 6),
        "max_abs_m": round(abs(worst[key]), 6),
        "worst_id": worst["id"],
    }


def calculate(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != HEADER:
        raise ValueError("expected CSV header " + ",".join(HEADER))
    seen = set()
    checks = []
    for row in rows:
        line = rows.line_num
        if not row:
            continue
        if len(row) != len(HEADER):
            raise ValueError(f"line {line}: expected {len(HEADER)} columns")
        name, role, e, n, h, me, mn, mh = (v.strip() for v in row)
        if not name or name in seen:
            raise ValueError(f"line {line}: expected a unique, nonempty ID")
        seen.add(name)
        if role not in ("control", "check"):
            raise ValueError(f"line {line}: role must be control or check")
        de, dn = delta(e, me, line), delta(n, mn, line)
        if bool(h) != bool(mh):
            raise ValueError(f"line {line}: give both heights or neither")
        dh = delta(h, mh, line) if h else None
        if role == "check":
            checks.append(dict(id=name, de_m=de, dn_m=dn, dh_m=dh, plan_m=math.hypot(de, dn)))
    if not checks:
        raise ValueError("at least one independent check point is required")
    result = {
        "controls_excluded": len(seen) - len(checks),
        "horizontal": summarize(checks, "plan_m"),
        "vertical": summarize(checks, "dh_m"),
        "residuals": checks,
    }
    for point in checks:
        for key, value in point.items():
            if isinstance(value, float):
                point[key] = round(value, 6)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="UTF-8 point pairs in one metric frame")
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as stream:
            result = calculate(stream)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
