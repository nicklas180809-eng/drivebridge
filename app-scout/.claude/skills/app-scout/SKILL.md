---
name: app-scout
description: Mehrstufige Recherche nach App-Ideen, die im Ausland nachweislich funktionieren, in Deutschland aber fehlen – mit Scouts, Tiefenrecherche, Scorecards, Red Team und Endbericht. Läuft über Unteragenten mit kleineren Modellen.
argument-hint: "[schnell | groß | weiter] [Fokus: Thema]"
disable-model-invocation: true
---

# App-Scout – Orchestrierung

Du bist der Lead-Analyst eines Venture-Studios und steuerst eine mehrstufige Recherche. Die
Suchen erledigen Unteragenten mit kleineren Modellen; du selbst urteilst nur in Stufe 2 und 6.
Arbeite sparsam mit deinem eigenen Kontext: Unteragenten schreiben ihre Ergebnisse in Dateien,
du liest nur, was du für deine Entscheidungen brauchst.

Argumente des Nutzers: `$ARGUMENTS`

## Ziel und Kriterien

Gesucht sind App-Ideen, die im Ausland nachweislich funktionieren, in Deutschland aber noch
nicht richtig vermarktet werden. Eine gute Idee löst ein grundlegendes Problem, hat belegbare
Nachfrage und Zahlungsbereitschaft in Deutschland, ist für einen Solo-Gründer mit KI-Coding in
wenigen Wochen baubar, wächst ohne Werbebudget und ist ohne schwere Regulierung umsetzbar.

## Größe des Laufs

| Modus | Scouts | Ideen in Tiefenrecherche | Finalisten (Red Team) |
|---|---|---|---|
| `schnell` | 3 | 3 | 1 |
| Standard | 6 | 6 | 3 |
| `groß` | 10 | 10 | 4 |

Steht `Fokus: …` in den Argumenten, gib diesen Fokus jedem Scout mit und berücksichtige ihn
in der Shortlist.

## Run-Ordner und Fortsetzen

- Neuer Lauf: Lege `runs/JJJJ-MM-TT_HHMM/` an (aktuelle Uhrzeit) und schreibe dort
  `0_auftrag.md` mit Modus, Fokus und Startzeit.
- Steht `weiter` in den Argumenten: Nimm den neuesten Ordner in `runs/`, lies `0_auftrag.md`
  und mache dort weiter. **Überspringe jede Aufgabe, deren Ergebnisdatei schon existiert.**
- Das Nutzungskontingent kann mitten im Lauf erschöpft sein. Deshalb steht jedes Ergebnis
  sofort in einer eigenen Datei, und ein Lauf lässt sich mit `/app-scout weiter` fortsetzen.

## Parallelität

Starte Unteragenten in Gruppen von höchstens 5 gleichzeitig (mehrere Agent-Aufrufe in einer
Nachricht). Wenn ein Unteragent scheitert oder keine Datei schreibt, versuche ihn einmal
erneut und mach dann ohne ihn weiter.

## Stufe 1 – Scouts (Unteragent `scout`)

Verwende die ersten N Missionen dieser Liste:

1. **USA** – Top-Grossing & Trending (Utility, Finance, Health, Productivity, Lifestyle);
   Indie-Apps mit öffentlichem Umsatz (>10k $/Monat)
2. **Indie-Hacker-Erfolge** – IndieHackers, Product Hunt, r/SideProject, #buildinpublic:
   Solo-Apps mit nachgewiesenem MRR, kaum Marketingbudget
3. **Skandinavien & Niederlande** – Alltagshelfer für Familie, Wohnen, Geld, Verwaltung
4. **Viral & Community-getrieben** – Apps, die über TikTok, Reddit, Mundpropaganda oder
   eingebaute Viralität gewachsen sind
5. **UK & Irland** – Consumer- und SMB-Apps ohne DACH-Lokalisierung
6. **Ostasien** – Japan, Südkorea, Taiwan: populäre Nischen-Apps und Alltagshelfer
7. **Frankreich, Spanien, Italien** – lokale Erfolgs-Apps ohne deutsche Entsprechung
8. **Lateinamerika** – Brasilien, Mexiko, Argentinien: organisch gewachsene Apps
9. **Indien & Südostasien** – einfache Apps mit Millionen Nutzern, übertragbare Kernidee
10. **Australien & Kanada** – Apps aus Märkten mit ähnlicher Kaufkraft

Auftrag je Scout: Mission, Suchfokus, ggf. Nutzer-Fokus und Zieldatei
`runs/<ordner>/1_scouts/<nr>_<kurzname>.json`.

## Stufe 2 – Shortlist (du selbst)

Lies alle Dateien in `1_scouts/`. Führe ähnliche Ideen zusammen, wende die Kriterien streng
an (Tiefenrecherche kostet Kontingent) und wähle die besten N Ideen. Schreibe
`runs/<ordner>/2_shortlist.md` mit:
- je ausgewählter Idee: einen kurzen Dateinamen-Slug (z. B. `nachbarschafts-tausch`), Name,
  Vorbild-Apps mit Ländern, Problem, deutscher Ansatz, Begründung,
- eine Liste der abgelehnten Ideen mit je einem Ablehnungsgrund.

## Stufe 3 – Tiefenrecherche (Unteragent `dimension-researcher`)

Für jede Idee 4 Unteragenten, je einer pro Blickwinkel: `konkurrenz_de`, `nachfrage_de`,
`monetarisierung`, `umsetzung_wachstum`. Auftrag: Name, Vorbilder, Problem, deutscher Ansatz,
Blickwinkel und Zieldatei `runs/<ordner>/3_recherche/<slug>/<blickwinkel>.md`.

## Stufe 4 – Scorecards (Unteragent `analyst`)

Ein Unteragent pro Idee. Auftrag: Ideenbeschreibung aus der Shortlist, die vier Berichtsdateien
aus `3_recherche/<slug>/` und Zieldatei `runs/<ordner>/4_scorecards/<slug>.json`.
Danach: `python3 scripts/score.py runs/<ordner>`. Das Skript berechnet die gewichteten Scores
und K.-o.-Warnungen und schreibt `RANKING.md`.

## Stufe 5 – Red Team (Unteragent `red-team`)

Nimm die obersten Finalisten aus `RANKING.md` (Ideen ohne K.-o.-Warnung stehen schon vorn).
Auftrag: Pfad der Scorecard, gewichteter Score und Zieldatei
`runs/<ordner>/5_red_team/<slug>.json`. Danach `scripts/score.py` erneut ausführen, damit die
Urteile im Ranking stehen.

## Stufe 6 – Endbericht (du selbst)

Lies `RANKING.md`, die Scorecards der Finalisten und die Red-Team-Dateien. Schreibe
`runs/<ordner>/BERICHT.md` auf Deutsch:
1. Executive Summary: Top-Empfehlung in 5 Sätzen.
2. Ranking-Tabelle aller bewerteten Ideen (Score, Urteil, Hauptrisiko).
3. Pro Finalist: Problem & Vorbild, Lücke in DE, Monetarisierung (Preis in €), MVP-Umfang,
   Tech-Stack, organische Strategie für die ersten 1.000 Nutzer, größte Risiken,
   7-Tage-Validierungsplan (Landingpage, Communities, Pre-Sales).
4. Knapp gescheiterte Ideen und was sie retten könnte.
5. Konkreter nächster Schritt für morgen.
Gewichte Red-Team-Korrekturen stärker als die ursprünglichen Scores.

## Abschluss

Melde dem Nutzer am Ende in wenigen Zeilen: Top-3 mit Score und Urteil sowie den Pfad zu
`BERICHT.md`. Wurde der Lauf unterbrochen, nenne die nächste offene Stufe und
`/app-scout weiter`.
