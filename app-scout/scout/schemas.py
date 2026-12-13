"""Strukturierte Ausgaben der einzelnen Stufen (Pydantic → JSON-Schema)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


# --- Stufe 1: Scouts ---------------------------------------------------------
class Candidate(BaseModel):
    name: str = Field(description="Arbeitstitel der Idee für Deutschland, kurz")
    original_apps: list[str] = Field(description="Namen der Vorbild-Apps im Ausland")
    origin_markets: list[str] = Field(description="Länder, in denen die Vorbilder erfolgreich sind")
    problem: str = Field(description="Welches grundlegende Problem löst die App, in einem Satz")
    target_group: str
    business_model: str
    traction_evidence: str = Field(description="Belege für Erfolg: Downloads, Umsatz, Ranking, Funding")
    why_not_in_de: str = Field(description="Warum gibt es das in DE noch nicht richtig?")
    sources: list[str] = Field(description="URLs der wichtigsten Quellen")


class CandidateList(BaseModel):
    candidates: list[Candidate]


# --- Stufe 2: Shortlist ------------------------------------------------------
class SelectedIdea(BaseModel):
    name: str
    merged_from: list[str] = Field(description="Namen der Kandidaten, die zusammengeführt wurden")
    original_apps: list[str]
    origin_markets: list[str]
    problem: str
    german_angle: str = Field(description="Wie die Idee für Deutschland angepasst werden sollte")
    rationale: str = Field(description="Warum diese Idee in die engere Wahl kommt")


class RejectedIdea(BaseModel):
    name: str
    reason: str


class Shortlist(BaseModel):
    selected: list[SelectedIdea]
    rejected: list[RejectedIdea]


# --- Stufe 4: Scorecard ------------------------------------------------------
class Score(BaseModel):
    score: int = Field(description="Ganzzahl von 1 (sehr schlecht) bis 10 (hervorragend)")
    reasoning: str = Field(description="Begründung mit konkreten Belegen aus der Recherche")


class Scores(BaseModel):
    problem_severity: Score
    demand_de: Score
    competition_gap: Score
    monetization: Score
    vibe_codability: Score
    organic_growth: Score
    regulatory_ease: Score
    timing: Score


class Scorecard(BaseModel):
    name: str
    one_liner: str = Field(description="Elevator Pitch für den deutschen Markt, ein Satz")
    scores: Scores
    german_competitors: list[str] = Field(description="Gefundene deutsche/DACH-Konkurrenten mit kurzer Einschätzung")
    pricing_hypothesis: str = Field(description="Konkreter Preisvorschlag in Euro inkl. Modell")
    revenue_potential: str = Field(description="Grobe Schätzung realistischer Umsätze nach 12 Monaten mit Herleitung")
    mvp_scope: list[str] = Field(description="3–7 Kernfunktionen des MVP")
    tech_stack: str = Field(description="Empfohlener, vibe-coding-freundlicher Stack")
    growth_channels: list[str] = Field(description="Konkrete organische Kanäle ohne Werbebudget")
    kill_risks: list[str] = Field(description="Gründe, an denen die Idee scheitern könnte")
    open_questions: list[str]
    confidence: Literal["niedrig", "mittel", "hoch"] = Field(description="Wie belastbar ist die Datenlage?")


# --- Stufe 5: Red Team -------------------------------------------------------
class Critique(BaseModel):
    name: str
    verdict: Literal["go", "pivot", "kill"]
    strongest_counterargument: str
    verified_claims: list[str] = Field(description="Behauptungen aus der Scorecard, die bestätigt wurden")
    refuted_claims: list[str] = Field(description="Behauptungen, die widerlegt oder zweifelhaft sind")
    overlooked_competitors: list[str]
    score_adjustments: list[str] = Field(description="z. B. 'competition_gap: 8 -> 5, weil …'")
    pivot_suggestion: str = Field(description="Bessere Variante der Idee, falls sinnvoll, sonst leer")
    first_validation_step: str = Field(description="Billigster Test, um Nachfrage in 7 Tagen zu prüfen")
