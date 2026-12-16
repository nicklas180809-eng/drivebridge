"""Die mehrstufige Pipeline.

Stufe 1  Scouts (Haiku, parallel, Websuche)        → Kandidaten je Region/Blickwinkel
Stufe 2  Shortlist (Opus)                          → Dubletten raus, K.-o.-Filter, Top-N
Stufe 3  Tiefenrecherche (Haiku, 4 Agenten/Idee)   → Konkurrenz, Nachfrage, Geld, Umsetzung
Stufe 4  Scorecards (Sonnet)                       → 8 Dimensionen, gewichteter Score
Stufe 5  Red Team (Opus, Websuche)                 → Gegenprüfung der Finalisten
Stufe 6  Endbericht (Opus)                         → Ranking + Umsetzungsplan

Jede Stufe speichert ihr Ergebnis als JSON im Run-Ordner. Mit --resume wird eine
abgebrochene Analyse fortgesetzt, ohne bezahlte Schritte zu wiederholen.
"""

from __future__ import annotations

import asyncio
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Awaitable, Callable

from pydantic import TypeAdapter

from . import config, prompts
from .schemas import Candidate, CandidateList, Critique, Scorecard, SelectedIdea, Shortlist


@dataclass
class Options:
    top_n: int = 10
    finalists: int = 4
    focus: str = ""
    quick: bool = False


def weighted_score(card: Scorecard) -> float:
    s = card.scores
    total = sum(max(1, min(10, getattr(s, k).score)) * w for k, w in config.WEIGHTS.items())
    return round(total, 2)


def knockouts(card: Scorecard) -> list[str]:
    return [
        f"{k}={getattr(card.scores, k).score}"
        for k, limit in config.KNOCKOUT_THRESHOLDS.items()
        if getattr(card.scores, k).score < limit
    ]


class Pipeline:
    def __init__(self, llm: Any, run_dir: Path, opts: Options, log: Callable[[str], None] = print):
        self.llm = llm
        self.dir = run_dir
        self.opts = opts
        self.log = log
        self.dir.mkdir(parents=True, exist_ok=True)

    # -- Persistenz -----------------------------------------------------------
    async def _cached(self, name: str, adapter: TypeAdapter, fn: Callable[[], Awaitable[Any]]) -> Any:
        path = self.dir / f"{name}.json"
        if path.exists():
            self.log(f"  (aus Cache: {path.name})")
            return adapter.validate_json(path.read_text(encoding="utf-8"))
        result = await fn()
        path.write_bytes(adapter.dump_json(result, indent=2))
        return result

    def _user_focus(self) -> str:
        return f"Zusätzlicher Fokus des Gründers: {self.opts.focus}\n" if self.opts.focus else ""

    def _searches(self, n: int) -> int:
        return max(2, int(n * config.QUICK_SEARCH_FACTOR)) if self.opts.quick else n

    @staticmethod
    async def _gather(coros: list[Awaitable[Any]], log, what: str) -> list[Any]:
        """Wie asyncio.gather, aber einzelne Fehler brechen nicht die ganze Stufe ab."""
        results = await asyncio.gather(*coros, return_exceptions=True)
        ok = []
        for r in results:
            if isinstance(r, BaseException):
                log(f"    ! {what} fehlgeschlagen: {type(r).__name__}: {r}")
            else:
                ok.append(r)
        return ok

    # -- Stufe 1 --------------------------------------------------------------
    async def stage_scout(self) -> list[Candidate]:
        missions = config.SCOUT_MISSIONS
        if self.opts.quick:
            missions = missions[: config.QUICK_SCOUT_MISSIONS]

        async def one(region: str, focus: str) -> list[Candidate]:
            notes = await self.llm.research(
                label=f"Scout {region}",
                model=config.MODEL_WORKER,
                system=prompts.SCOUT_SYSTEM,
                prompt=prompts.SCOUT_TASK.format(region=region, focus=focus, user_focus=self._user_focus()),
                max_searches=self._searches(config.SCOUT_MAX_SEARCHES),
            )
            extracted = await self.llm.structured(
                label=f"Extraktion {region}",
                model=config.MODEL_WORKER,
                system=prompts.EXTRACT_SYSTEM,
                prompt=f"Recherche-Notizen:\n\n{notes.text}\n\nGefundene Quellen:\n" + "\n".join(notes.sources[:40]),
                schema=CandidateList,
                effort="low",
            )
            return extracted.candidates

        async def run() -> list[Candidate]:
            batches = await self._gather([one(r, f) for r, f in missions], self.log, "Scout")
            return [c for batch in batches for c in batch]

        return await self._cached("1_kandidaten", TypeAdapter(list[Candidate]), run)

    # -- Stufe 2 --------------------------------------------------------------
    async def stage_shortlist(self, candidates: list[Candidate]) -> Shortlist:
        async def run() -> Shortlist:
            listing = "\n\n".join(
                f"[{i + 1}] {c.model_dump_json(exclude={'sources'})}" for i, c in enumerate(candidates)
            )
            return await self.llm.structured(
                label="Shortlist",
                model=config.MODEL_LEAD,
                system=prompts.SHORTLIST_SYSTEM,
                prompt=prompts.SHORTLIST_TASK.format(
                    n=len(candidates),
                    m=len(config.SCOUT_MISSIONS),
                    candidates=listing,
                    top_n=self.opts.top_n,
                    user_focus=self._user_focus(),
                ),
                schema=Shortlist,
                effort="high",
            )

        sl = await self._cached("2_shortlist", TypeAdapter(Shortlist), run)
        sl.selected = sl.selected[: self.opts.top_n]
        return sl

    # -- Stufe 3 --------------------------------------------------------------
    async def stage_deep_research(self, ideas: list[SelectedIdea]) -> dict[str, dict[str, str]]:
        async def one(idea: SelectedIdea, dim: str, brief: str) -> tuple[str, str, str]:
            res = await self.llm.research(
                label=f"{dim} · {idea.name}",
                model=config.MODEL_WORKER,
                system=prompts.DIMENSION_SYSTEM,
                prompt=prompts.DIMENSION_TASK.format(
                    name=idea.name,
                    original_apps=", ".join(idea.original_apps),
                    origin_markets=", ".join(idea.origin_markets),
                    problem=idea.problem,
                    german_angle=idea.german_angle,
                    dimension=dim,
                    dimension_brief=brief,
                ),
                max_searches=self._searches(config.DIMENSION_MAX_SEARCHES),
            )
            src = "\n".join(f"- {u}" for u in res.sources[:15])
            return idea.name, dim, f"{res.text}\n\nQuellen:\n{src}"

        async def run() -> dict[str, dict[str, str]]:
            jobs = [one(i, d, b) for i in ideas for d, b in config.DIMENSIONS.items()]
            out: dict[str, dict[str, str]] = {i.name: {} for i in ideas}
            for name, dim, text in await self._gather(jobs, self.log, "Tiefenrecherche"):
                out[name][dim] = text
            return out

        return await self._cached("3_recherche", TypeAdapter(dict[str, dict[str, str]]), run)

    # -- Stufe 4 --------------------------------------------------------------
    async def stage_scorecards(
        self, ideas: list[SelectedIdea], reports: dict[str, dict[str, str]]
    ) -> list[Scorecard]:
        async def one(idea: SelectedIdea) -> Scorecard:
            rep = reports.get(idea.name, {})
            body = "\n\n".join(f"### {d}\n{t}" for d, t in rep.items()) or "(keine Berichte)"
            card = await self.llm.structured(
                label=f"Scorecard · {idea.name}",
                model=config.MODEL_ANALYST,
                system=prompts.SCORECARD_SYSTEM,
                prompt=prompts.SCORECARD_TASK.format(
                    name=idea.name,
                    original_apps=", ".join(idea.original_apps),
                    origin_markets=", ".join(idea.origin_markets),
                    problem=idea.problem,
                    german_angle=idea.german_angle,
                    reports=body,
                ),
                schema=Scorecard,
                effort="high",
            )
            card.name = idea.name
            return card

        async def run() -> list[Scorecard]:
            return await self._gather([one(i) for i in ideas], self.log, "Scorecard")

        cards = await self._cached("4_scorecards", TypeAdapter(list[Scorecard]), run)
        return sorted(cards, key=weighted_score, reverse=True)

    # -- Stufe 5 --------------------------------------------------------------
    async def stage_red_team(self, finalists: list[Scorecard]) -> list[Critique]:
        async def one(card: Scorecard) -> Critique:
            res = await self.llm.research(
                label=f"Red Team · {card.name}",
                model=config.MODEL_LEAD,
                system=prompts.REDTEAM_SYSTEM,
                prompt=prompts.REDTEAM_TASK.format(
                    total=weighted_score(card), scorecard=card.model_dump_json(indent=2)
                ),
                max_searches=self._searches(config.REDTEAM_MAX_SEARCHES),
                effort="high",
            )
            crit = await self.llm.structured(
                label=f"Urteil · {card.name}",
                model=config.MODEL_WORKER,
                system=prompts.EXTRACT_SYSTEM,
                prompt=f"Idee: {card.name}\n\nPrüfbericht:\n\n{res.text}",
                schema=Critique,
                effort="low",
            )
            crit.name = card.name
            return crit

        async def run() -> list[Critique]:
            return await self._gather([one(c) for c in finalists], self.log, "Red Team")

        return await self._cached("5_red_team", TypeAdapter(list[Critique]), run)

    # -- Stufe 6 --------------------------------------------------------------
    async def stage_report(
        self, cards: list[Scorecard], critiques: list[Critique], shortlist: Shortlist
    ) -> str:
        path = self.dir / "BERICHT.md"
        if path.exists():
            self.log("  (aus Cache: BERICHT.md)")
            return path.read_text(encoding="utf-8")

        crit_by = {c.name: c for c in critiques}

        def card_block(c: Scorecard) -> str:
            extra = {"gewichteter_score": weighted_score(c), "ko_warnungen": knockouts(c)}
            block = f"### {c.name}\n{json.dumps(extra, ensure_ascii=False)}\n{c.model_dump_json(indent=2)}"
            if c.name in crit_by:
                block += f"\n\nRed Team:\n{crit_by[c.name].model_dump_json(indent=2)}"
            return block

        finalists = [c for c in cards if c.name in crit_by]
        others = [c for c in cards if c.name not in crit_by]
        text = await self.llm.write(
            label="Endbericht",
            model=config.MODEL_LEAD,
            system=prompts.FINAL_SYSTEM,
            prompt=prompts.FINAL_TASK.format(
                finalists="\n\n".join(card_block(c) for c in finalists) or "(keine)",
                others="\n\n".join(
                    f"- {c.name}: {weighted_score(c)}/10 – {c.one_liner} (K.-o.: {', '.join(knockouts(c)) or 'keine'})"
                    for c in others
                ) or "(keine)",
                rejected="\n".join(f"- {r.name}: {r.reason}" for r in shortlist.rejected) or "(keine)",
            ),
        )
        path.write_text(text, encoding="utf-8")
        return text

    # -- Gesamtablauf ---------------------------------------------------------
    async def run(self) -> Path:
        self.log("Stufe 1/6 · Scouts durchsuchen Märkte weltweit …")
        candidates = await self.stage_scout()
        self.log(f"  {len(candidates)} Kandidaten gefunden")
        if not candidates:
            raise RuntimeError("Keine Kandidaten gefunden – Abbruch.")

        self.log("Stufe 2/6 · Shortlist: Dubletten zusammenführen, K.-o.-Filter …")
        shortlist = await self.stage_shortlist(candidates)
        self.log(f"  {len(shortlist.selected)} ausgewählt, {len(shortlist.rejected)} aussortiert")
        for s in shortlist.selected:
            self.log(f"   • {s.name}")

        self.log(f"Stufe 3/6 · Tiefenrecherche ({len(config.DIMENSIONS)} Agenten pro Idee) …")
        reports = await self.stage_deep_research(shortlist.selected)

        self.log("Stufe 4/6 · Scorecards …")
        cards = await self.stage_scorecards(shortlist.selected, reports)
        for c in cards:
            ko = knockouts(c)
            self.log(f"   {weighted_score(c):4.1f}  {c.name}" + (f"  [K.-o.: {', '.join(ko)}]" if ko else ""))

        # Finalisten: beste Scores ohne K.-o.-Warnung zuerst
        ranked = sorted(cards, key=lambda c: (not knockouts(c), weighted_score(c)), reverse=True)
        finalists = ranked[: self.opts.finalists]
        self.log(f"Stufe 5/6 · Red Team prüft {len(finalists)} Finalisten …")
        critiques = await self.stage_red_team(finalists)
        for cr in critiques:
            self.log(f"   {cr.verdict.upper():5}  {cr.name}")

        self.log("Stufe 6/6 · Endbericht …")
        await self.stage_report(cards, critiques, shortlist)

        self._write_overview(cards, critiques)
        return self.dir / "BERICHT.md"

    def _write_overview(self, cards: list[Scorecard], critiques: list[Critique]) -> None:
        crit = {c.name: c.verdict for c in critiques}
        rows = ["| # | Idee | Score | K.-o. | Red Team |", "|---|---|---|---|---|"]
        for i, c in enumerate(cards, 1):
            rows.append(
                f"| {i} | {c.name} | {weighted_score(c)} | {', '.join(knockouts(c)) or '–'} | {crit.get(c.name, '–')} |"
            )
        (self.dir / "RANKING.md").write_text("\n".join(rows) + "\n", encoding="utf-8")

