import csv
import sys
import numpy as np


def _to_float_bool(value, default=0.0):
    """Convert 'True'/'False'/'1'/'0'/bool to float 1.0/0.0 safely."""
    if value is None or value == "":
        return default
    if isinstance(value, bool):
        return 1.0 if value else 0.0
    s = str(value).strip().lower()
    if s in ("true", "1", "yes"):
        return 1.0
    if s in ("false", "0", "no"):
        return 0.0
    try:
        return float(s)
    except ValueError:
        return default


def load_monitor(path):
    rows = []
    with open(path, "r") as f:
        lines = [l for l in f if not l.startswith("#")]
    reader = csv.DictReader(lines)
    for row in reader:
        rows.append(row)
    return rows


def summarize(path):
    rows = load_monitor(path)
    if not rows:
        print(path, "no data")
        return

    r = np.array([_to_float_bool(x.get("r", 0)) for x in rows])
    l = np.array([_to_float_bool(x.get("l", 0)) for x in rows])
    succ = np.array([_to_float_bool(x.get("drink_success", 0)) for x in rows])
    angry = np.array([_to_float_bool(x.get("customer_angry", 0)) for x in rows])

    n = len(r)
    last_n = min(1000, n)

    # Also compute first vs last 1000 episodes, so you can see the learning trend
    first_n = min(1000, n)

    print(f"File: {path}")
    print(f"  episodes: {n}")
    print(f"  avg reward   (first {first_n}): {r[:first_n].mean():.3f}")
    print(f"  avg reward   (last  {last_n}): {r[-last_n:].mean():.3f}")
    print(f"  avg length   (first {first_n}): {l[:first_n].mean():.2f}")
    print(f"  avg length   (last  {last_n}): {l[-last_n:].mean():.2f}")
    print(f"  drink_success (first {first_n}): {succ[:first_n].mean():.2%}")
    print(f"  drink_success (last  {last_n}): {succ[-last_n:].mean():.2%}")
    print(f"  customer_angry (first {first_n}): {angry[:first_n].mean():.2%}")
    print(f"  customer_angry (last  {last_n}): {angry[-last_n:].mean():.2%}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python utils/inspect_monitor.py <monitor.csv> [<monitor.csv> ...]")
        sys.exit(1)
    for p in sys.argv[1:]:
        summarize(p)
        print()