"""Kommandozeile: python -m scout [Optionen]"""

from __future__ import annotations

import argparse
import asyncio
import sys
import time
from datetime import datetime
from pathlib import Path

from .llm import LLM, FakeLLM
from .pipeline import Options, Pipeline


def main() -> int:
    ap = argparse.ArgumentParser(
        prog="python -m scout",
        description="Findet App-Ideen, die im Ausland funktionieren, aber in Deutschland noch fehlen.",
    )
    ap.add_argument("--focus", default="", help='Optionaler Themenfokus, z. B. "Familie & Haushalt"')
    ap.add_argument("--top-n", type=int, default=10, help="Ideen in der Tiefenrecherche (Standard 10)")
    ap.add_argument("--finalists", type=int, default=4, help="Ideen für das Red Team (Standard 4)")
    ap.add_argument("--quick", action="store_true", help="Weniger Scouts und Suchen – günstiger Testlauf")
    ap.add_argument("--concurrency", type=int, default=6, help="Parallele API-Aufrufe (Standard 6)")
    ap.add_argument("--resume", type=Path, help="Bestehenden Run-Ordner fortsetzen")
    ap.add_argument("--dry-run", action="store_true", help="Ohne API: Pipeline mit Fake-Daten testen")
    args = ap.parse_args()

    run_dir = args.resume or Path("runs") / datetime.now().strftime("%Y-%m-%d_%H%M%S")
    opts = Options(top_n=args.top_n, finalists=args.finalists, focus=args.focus, quick=args.quick)
    llm = (FakeLLM if args.dry_run else LLM)(concurrency=args.concurrency)

    print(f"Run-Ordner: {run_dir}")
    t0 = time.time()
    try:
        report = asyncio.run(Pipeline(llm, run_dir, opts).run())
    except KeyboardInterrupt:
        print(f"\nAbgebrochen. Fortsetzen mit: python -m scout --resume {run_dir}")
        return 130
    finally:
        print(f"\nVerbrauch ({time.time() - t0:.0f}s):\n{llm.usage.summary()}")
    print(f"\nFertig! Bericht: {report}\nRanking:  {run_dir / 'RANKING.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
