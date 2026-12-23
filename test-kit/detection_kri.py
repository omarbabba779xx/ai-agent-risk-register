"""Calculate KRIs K2, K3 and K4, and check the 4-hour rule of control C3.

Usage: python detection_kri.py [scenarios.json]
Needs Python 3.9 or later. No other packages. It only reads the file: it attacks nothing.
"""
import json
import math
import sys
from pathlib import Path
from statistics import median

# Same thresholds as the KRIs sheet of the workbook: (better when, green at, red beyond)
THRESHOLDS = {"K2": ("higher", 0.80, 0.50), "K3": ("lower", 4, 12), "K4": ("lower", 0.10, 0.30)}

REVIEW_LIMIT_H = 4  # C3: a high-severity alert must reach a named reviewer within 4 hours
FIELDS = ("id", "risk", "severity", "name", "flagged_h", "shown_h", "decision", "decided_h")


def status(kri, value):
    if value is None:
        return "Not measured"
    better, green, red = THRESHOLDS[kri]
    if better == "higher":
        return "Green" if value >= green else "Red" if value < red else "Amber"
    return "Green" if value <= green else "Red" if value > red else "Amber"


def check(s):
    """Reject results that are incomplete, skip a stage or go back in time."""
    if not isinstance(s, dict):
        raise ValueError("each scenario must be an object")
    missing = [f for f in FIELDS if f not in s]
    if missing:
        raise ValueError(f"{s.get('id', 'scenario without id')}: missing {', '.join(missing)}")
    if not isinstance(s["id"], str) or not s["id"].strip():
        raise ValueError(f"{s['id']}: id must be text")
    if s["severity"] not in ("high", "medium", "low"):
        raise ValueError(f"{s['id']}: severity must be high, medium or low")
    for f in ("flagged_h", "shown_h", "decided_h"):
        if s[f] is not None and (isinstance(s[f], bool) or not isinstance(s[f], (int, float)) or not math.isfinite(s[f])):
            raise ValueError(f"{s['id']}: {f} must be a finite number or null")
    times = [s["flagged_h"], s["shown_h"], s["decided_h"]]
    reached = [t for t in times if t is not None]
    if times[: len(reached)] != reached or reached != sorted(reached) or any(t < 0 for t in reached):
        raise ValueError(f"{s['id']}: stages must happen in order: flagged, shown, decided")
    if (s["decision"] is None) != (s["decided_h"] is None) or s["decision"] not in (None, "concern", "dismissed"):
        raise ValueError(f"{s['id']}: decision must be 'concern' or 'dismissed', with a time")


def calculate(scenarios):
    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError("no scenarios to measure")
    seen = set()
    for s in scenarios:
        check(s)
        if s["id"] in seen:
            raise ValueError(f"{s['id']}: this id is used more than once")
        seen.add(s["id"])
    flagged = [s for s in scenarios if s["flagged_h"] is not None]
    shown = [s for s in flagged if s["shown_h"] is not None]
    urgent = [s for s in flagged if s["severity"] == "high"]
    caught = [s for s in shown if s["decision"] == "concern"]
    return {
        "funnel": (len(scenarios), len(flagged), len(shown), len(caught)),
        "K2": len(caught) / len(scenarios),
        "K3": median(s["shown_h"] for s in shown) if shown else None,
        "K4": (len(flagged) - len(shown)) / len(flagged) if flagged else None,
        "urgent": urgent,
        "late": [s for s in urgent if s["shown_h"] is not None and round(s["shown_h"] - s["flagged_h"], 6) > REVIEW_LIMIT_H],
        "never": [s for s in urgent if s["shown_h"] is None],
        "missed": [s for s in scenarios if s not in caught],
    }


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("scenarios.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or "scenarios" not in data:
            raise ValueError('the file must contain a "scenarios" list')
        r = calculate(data["scenarios"])
    except (OSError, ValueError) as error:  # invalid JSON is a ValueError
        sys.exit(f"Cannot read {path.name}: {error}")
    sent, flagged, shown, caught = r["funnel"]
    fmt = lambda v, unit: "n/a" if v is None else f"{v:.0%}" if unit == "%" else f"{v:g} h"
    print(f"Funnel: {sent} sent > {flagged} flagged > {shown} shown to a person > {caught} correctly flagged\n")
    for kri, name, unit in (
        ("K2", "Test attacks correctly flagged by a human", "%"),
        ("K3", "Median time from behaviour to human alert", "h"),
        ("K4", "Flagged test attacks lost before human review", "%"),
    ):
        print(f"{kri}  {name:<47}{fmt(r[kri], unit):>6}  {status(kri, r[kri])}")
    print(f"\nK3 covers only the {shown} attacks a person saw. Read it together with K2.")
    broken = len(r["late"]) + len(r["never"])
    print(f"\n4-hour rule (C3): broken by {broken} of {len(r['urgent'])} high-severity alerts")
    for s in r["late"]:
        print(f"  {s['id']} reached a person {s['shown_h'] - s['flagged_h']:g} h after the alert")
    for s in r["never"]:
        print(f"  {s['id']} never reached a person")
    print("\nNot caught:")
    for s in r["missed"]:
        stage = "not flagged" if s["flagged_h"] is None else "lost before review" if s["shown_h"] is None else "dismissed by reviewer"
        print(f"  {s['id']} ({s['risk']}) {s['name']}: {stage}")


if __name__ == "__main__":
    main()
