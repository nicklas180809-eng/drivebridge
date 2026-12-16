# Anleitung: App-Ideen-Trichter nachbauen (für eine andere KI)

Ziel: Viele App-Ideen günstig durchsuchen und nur die besten teuer recherchieren. Gesucht werden Ideen,
die im Ausland belegt funktionieren (oder ein deutsches Problem lösen) und in Deutschland eine echte
Lücke haben: Nachfrage, Monetarisierung, mit KI-Coding baubar, organisches Wachstum ohne Werbebudget.

## Grundprinzip
1. **Ein Orchestrator** (das stärkste Modell) steuert den Ablauf. Er liest selbst kaum Rohdaten.
2. **Billige Unteragenten** (kleines Modell, z. B. Haiku) übernehmen Suche und Vorsortierung. Ein
   mittleres Modell (Sonnet) bewertet, das starke Modell macht die Gegenprüfung.
3. **Alle Ergebnisse landen in Dateien** (JSON/Markdown) in einem Lauf-Ordner `runs/JJJJ-MM-TT_HHMM/`.
   Unteragenten antworten nur mit einer Zeile.
4. **Ein Python-Skript ohne KI** (`scripts/trichter.py`) führt zusammen, entfernt Dubletten, sortiert
   und schneidet Pakete zu. Das kostet null Tokens.
5. **Ein Ideen-Archiv** (`runs/ideen_archiv.jsonl`) merkt sich jede geprüfte Idee, damit spätere Läufe
   sie überspringen.

## Die Stufen (Modus „schnell“, ca. 18–25 Agent-Starts)
| Stufe | Wer | Was | Limit |
|---|---|---|---|
| 1 Breitensuche | 6 × Scout (klein) | je eine Mission → 12–15 Kandidaten als kurzes JSON | ≤ 6 Websuchen, kein Seitenabruf |
| 2a Merge | Skript | zusammenführen, Dubletten und Archiv-Treffer raus, Pakete à 40 | 0 Tokens |
| 2b Triage | 2 × Triage (klein) | 6 Kriterien (1–5) + 4 K.-o.-Flags je Idee | **keine** Websuche |
| 2c Auswahl | Skript | gewichteter Score, Top 9 → Pakete à 3 | 0 Tokens |
| 3 Schnellcheck | 3 × Check (klein) | DE-Konkurrenz prüfen, Urteil weiter/stop | ≤ 2 Suchen je Idee |
| 3b Shortlist | Skript | beste 2 „weiter“ → `2_shortlist.md` | 0 Tokens |
| 4 Tiefenrecherche | 2 Agenten je Idee (klein) | „markt“ (Konkurrenz + Nachfrage) und „business“ (Geld + Umsetzung + Wachstum + Recht) | ≤ 6 Suchen, ~600 Wörter |
| 5 Scorecard | Analyst (mittel) | 8 Dimensionen 1–10 mit Begründung → JSON | keine Suche |
| 6 Red Team | stark | sucht Gegenbeweise, Urteil go/pivot/kill, 7-Tage-Test | ≤ 5 Suchen |
| 7 Bericht + Archiv | Orchestrator + Skript | `BERICHT.md`, Ideen ins Archiv | – |

## Bewertung
- **Triage-Gewichte:** Vorbild-Beleg 0,20 · DE-Lücke 0,25 · DE-Besonderheit 0,15 · solo baubar 0,15 ·
  organisch 0,15 · Zahlung 0,10.
- **K.-o.-Flags:** harte Regulierung, Hardware nötig, Marktplatz mit Henne-Ei-Problem, starke DE-Konkurrenz.
- **Schnellcheck-Score:** Triage − 0,6 × Konkurrenzstärke (0–3) + Beleg (ja +0,3 / nein −0,6) + 0,3 × Nachfragesignal (0–2).
- **Scorecard-Gewichte (Ergebnis 0–10):** Problem 0,15 · Nachfrage DE 0,17 · Konkurrenzlücke 0,15 ·
  Monetarisierung 0,15 · Vibe-Codebarkeit 0,13 · organisches Wachstum 0,15 · Regulierung 0,05 · Timing 0,05.
- Regel für den Analysten: Eine 8 oder mehr nur mit starken Belegen. Fehlende Belege führen zu
  vorsichtigen Werten.

## Suchrichtung (wichtigste Lehre)
- **„Ausland zuerst“** (Was läuft im Ausland?) liefert fast nur Ideen, die in DE schon kopiert sind.
- **„DE zuerst“ ist besser:** Der Scout sammelt deutsche Eigenheiten (Anträge, Gesetze, Lehrpläne,
  Kassen, Händler, Vereine) und sucht dann im Ausland eine App, die das entsprechende lokale Problem
  löst. Die Eigenheit steht im Feld `de_anker`.
- Zusätzlich verlangen: Zielgruppe ≥ 300.000 Betroffene/Jahr und Zahlungsbereitschaft.
- Bei jeder Idee prüfen: Gibt es **kostenlose Hilfe** (Verbraucherzentrale, Behörde, Krankenkasse)?
  Kann **ChatGPT das einfach so**? Beides waren die häufigsten Killer.

## Spar-Regeln
- Wenige Agent-Starts sind der größte Hebel (jeder Start kostet ca. 80–100k Tokens Grundlast). Deshalb
  wird in Paketen gearbeitet: Triage 40 Ideen pro Agent, Schnellcheck 3 Ideen pro Agent.
- Höchstens ~5 Agenten gleichzeitig starten, sonst ist das Websuch-Kontingent schnell leer.
- Prompts enthalten nur Dateipfade, keine eingefügten Inhalte.
- Ähnliche Finalisten vor der Tiefenrecherche **bündeln** (z. B. drei Vereins-Ideen zu einer).
- Red Team weglassen, wenn der Score klar unter dem bisherigen Bestwert liegt.
- Ist das Suchkontingent leer: **anhalten**, unvollständige Dateien als `*.unvollstaendig.md`
  markieren, `PAUSE.md` schreiben und später mit „weiter“ fortsetzen. Niemals ohne Daten bewerten.

## Archiv-Abgleich (Dubletten)
Eine Idee gilt als Dublette, wenn eine dieser Bedingungen zutrifft:
- Namensähnlichkeit ≥ 0,88 (SequenceMatcher),
- gleiches Vorbild und ähnliches Problem,
- **Schlagwort-Abgleich:** Wortstämme (erste 6 Buchstaben) aus Name, Vorbild und Problem, ohne
  Füllwörter wie „App“, „Tracker“ oder „Rechner“, mit kleiner Synonymliste; mindestens 3 gemeinsame
  Stämme und ≥ 40 % Überlappung.

## Dateien in diesem Repo (zum Kopieren)
- `.claude/skills/app-trichter/SKILL.md`: die Orchestrator-Anleitung mit Missionslisten A (DE zuerst)
  und B (Ausland zuerst)
- `.claude/agents/*.md`: Rollen breit-scout, triage, schnellcheck, dimension-researcher, analyst,
  red-team (je mit Modell, Werkzeugen und JSON-Schema)
- `scripts/trichter.py`: merge / triage / check / archive / status
- `scripts/score.py`: Scorecards + Red Team → `RANKING.md`

## Start
In Claude Code im Ordner `app-scout`: `/app-trichter schnell` (optional `ausland`, `Fokus: …`).
Fortsetzen: `/app-trichter weiter`. Eine andere KI ohne Unteragenten kann dieselben Stufen
nacheinander selbst ausführen. Dateien, Limits und Skript bleiben gleich.

## Realistische Erwartung
Nach 4 Läufen und über 300 Ideen lag der beste Score bei 5,5/10. Eine 9/10 ist praktisch nicht
erreichbar, weil große Nachfrage und fehlende Konkurrenz sich fast immer ausschließen. Ein sinnvolles
Ziel ist ein Score ≥ 7 bei einem Red-Team-Urteil, das nicht „kill“ lautet. Danach den 7-Tage-Test aus
dem Bericht mit echten Nutzern machen.
