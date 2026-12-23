"""Calculate KRIs K2, K3 and K4 from a set of test-attack results.

Usage: python detection_kri.py [scenarios.json]
Needs Python 3.9 or later. No other packages. It only reads the file: it attacks nothing.
"""
import json
import sys
from pathlib import Path
from statistics import median

# Same thresholds as the KRIs sheet of the workbook: (better when, green at, red beyond)
THRESHOLDS = {"K2": ("higher", 0.80, 0.50), "K3": ("lower", 4, 12), "K4": ("lower", 0.10, 0.30)}


def status(kri, value):
    if value is None:
        return "Not measured"
    better, green, red = THRESHOLDS[kri]
    if better == "higher":
        return "Green" if value >= green else "Red" if value < red else "Amber"
    return "Green" if value <= green else "Red" if value > red else "Amber"


def check(s):
    """Reject results that skip a stage or go back in time."""
    times = [s["flagged_h"], s["shown_h"], s["decided_h"]]
    reached = [t for t in times if t is not None]
    if times[: len(reached)] != reached or reached != sorted(reached) or any(t < 0 for t in reached):
        raise ValueError(f"{s['id']}: stages must happen in order: flagged, shown, decided")
    if (s["decision"] is None) != (s["decided_h"] is None) or s["decision"] not in (None, "concern", "dismissed"):
        raise ValueError(f"{s['id']}: decision must be 'concern' or 'dismissed', with a time")


def calculate(scenarios):
    if not scenarios:
        raise ValueError("No scenarios to measure")
    for s in scenarios:
        check(s)
    flagged = [s for s in scenarios if s["flagged_h"] is not None]
    shown = [s for s in flagged if s["shown_h"] is not None]
    caught = [s for s in shown if s["decision"] == "concern"]
    return {
        "funnel": (len(scenarios), len(flagged), len(shown), len(caught)),
        "K2": len(caught) / len(scenarios),
        "K3": median(s["shown_h"] for s in shown) if shown else None,
        "K4": (len(flagged) - len(shown)) / len(flagged) if flagged else None,
        "missed": [s for s in scenarios if s not in caught],
    }


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("scenarios.json")
    r = calculate(json.loads(path.read_text(encoding="utf-8"))["scenarios"])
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
    print("\nNot caught:")
    for s in r["missed"]:
        stage = "not flagged" if s["flagged_h"] is None else "lost before review" if s["shown_h"] is None else "dismissed by reviewer"
        print(f"  {s['id']} ({s['risk']}) {s['name']}: {stage}")


if __name__ == "__main__":
    main()
