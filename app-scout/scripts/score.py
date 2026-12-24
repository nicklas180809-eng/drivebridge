"""Berechnet gewichtete Scores und K.-o.-Warnungen aus den Scorecards eines Runs.

Nutzung: python3 scripts/score.py runs/<ordner>
Liest runs/<ordner>/4_scorecards/*.json, schreibt RANKING.md und gibt das Ranking aus.
Nur Standardbibliothek – Gewichte kommen aus scout/config.py.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scout.config import KNOCKOUT_THRESHOLDS, WEIGHTS  # noqa: E402


def score_of(card: dict, key: str) -> int:
    try:
        return max(1, min(10, int(card["scores"][key]["score"])))
    except (KeyError, TypeError, ValueError):
        return 1


def main(run_dir: Path) -> int:
    files = sorted((run_dir / "4_scorecards").glob("*.json"))
    if not files:
        print(f"Keine Scorecards in {run_dir / '4_scorecards'}")
        return 1
    verdicts = {}
    for f in (run_dir / "5_red_team").glob("*.json"):
        try:
            verdicts[f.stem] = json.loads(f.read_text(encoding="utf-8")).get("verdict", "?")
        except json.JSONDecodeError:
            verdicts[f.stem] = "?"

    rows = []
    for f in files:
        try:
            card = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"! {f.name}: ungültiges JSON ({e})")
            continue
        total = round(sum(score_of(card, k) * w for k, w in WEIGHTS.items()), 2)
        ko = [f"{k}={score_of(card, k)}" for k, lim in KNOCKOUT_THRESHOLDS.items() if score_of(card, k) < lim]
        rows.append((not ko, total, f.stem, card.get("name", f.stem), ko))

    rows.sort(reverse=True)
    lines = ["| # | Idee | Datei | Score | K.-o. | Red Team |", "|---|---|---|---|---|---|"]
    for i, (_, total, slug, name, ko) in enumerate(rows, 1):
        lines.append(f"| {i} | {name} | {slug} | {total} | {', '.join(ko) or '–'} | {verdicts.get(slug, '–')} |")
    table = "\n".join(lines) + "\n"
    (run_dir / "RANKING.md").write_text(table, encoding="utf-8")
    print("Reihenfolge: Ideen ohne K.-o.-Warnung zuerst, dann nach Score.\n")
    print(table)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1])))
