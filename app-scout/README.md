# App-Scout 🌍 → 🇩🇪

Ein mehrstufiger KI-Agent, der App-Ideen findet, die **im Ausland nachweislich funktionieren**, in
**Deutschland aber noch fehlen**, und der sie gründlich darauf prüft, ob sie für einen Solo-Gründer
taugen: echte Nachfrage, Monetarisierung, mit Vibe-Coding baubar, Wachstum ohne Werbebudget.

## Wie es arbeitet

```
Stufe 1  SCOUTS            10× Haiku 5.5 + Websuche, parallel
         Regionen (USA, UK, Skandinavien, LatAm, Asien …) + Blickwinkel (Indie-Hacker, viral)
         → 40–80 Kandidaten mit Belegen und Quellen
              │
Stufe 2  SHORTLIST         Opus 5.5
         Dubletten zusammenführen, K.-o.-Kriterien, Top-10 auswählen
              │
Stufe 3  TIEFENRECHERCHE   4 Haiku-Agenten pro Idee, parallel (= 40 Such-Agenten)
         Konkurrenz DE · Nachfrage DE · Monetarisierung · Umsetzung/Regulierung/Wachstum
              │
Stufe 4  SCORECARDS        Sonnet 5.5
         8 Dimensionen (1–10), gewichteter Score, MVP-Umfang, Preis in €, Kanäle, Risiken
              │
Stufe 5  RED TEAM          Opus 5.5 + Websuche
         Advocatus Diaboli prüft die Top-4 nach: übersehene Konkurrenz, gescheiterte
         Vorgänger, widerlegte Annahmen → go / pivot / kill + 7-Tage-Validierungstest
              │
Stufe 6  ENDBERICHT        Opus 5.5
         Ranking, Umsetzungsplan, erste 1.000 Nutzer ohne Werbebudget, nächster Schritt
```

Die günstigen kleinen Modelle erledigen die vielen Suchen, die großen Modelle urteilen nur dort,
wo es darauf ankommt.

### Bewertung

| Dimension | Gewicht | Bedeutung |
|---|---|---|
| `demand_de` | 17 % | Belegte Nachfrage in Deutschland |
| `problem_severity` | 15 % | Wie fundamental ist das Problem? |
| `competition_gap` | 15 % | 10 = keine ernsthafte deutsche Konkurrenz |
| `monetization` | 15 % | Zahlungsbereitschaft, wiederkehrender Umsatz |
| `organic_growth` | 15 % | Wächst ohne Paid Ads (SEO, viral, Communities) |
| `vibe_codability` | 13 % | MVP mit KI-Coding in wenigen Wochen? |
| `regulatory_ease` | 5 % | Keine Lizenz-/Zulassungspflicht |
| `timing` | 5 % | Warum jetzt? |

Ideen mit zu niedriger Bau-, Wachstums- oder Regulierungsnote bekommen eine **K.-o.-Warnung** und
gehen nicht zuerst ins Red Team. Gewichte, Märkte und Schwellen stehen in `scout/config.py`.

## Variante A: Mit deinem Claude-Abo (Pro/Max) – empfohlen

Diese Variante läuft in **Claude Code** und verbraucht dein Abo-Kontingent statt API-Guthaben.
Ein Haupt-Agent steuert die Pipeline, die Unteragenten in `.claude/agents/` erledigen die Suchen:

| Unteragent | Modell | Aufgabe |
|---|---|---|
| `scout` | Haiku | Stufe 1: Märkte durchsuchen |
| `dimension-researcher` | Haiku | Stufe 3: je ein Blickwinkel pro Idee |
| `analyst` | Sonnet | Stufe 4: Scorecard |
| `red-team` | wie Hauptsitzung | Stufe 5: Gegenprüfung mit Websuche |

Shortlist (Stufe 2) und Endbericht (Stufe 6) schreibt die Hauptsitzung selbst.

```bash
npm install -g @anthropic-ai/claude-code   # falls noch nicht installiert
cd app-scout
claude                                      # einmalig mit dem Claude-Konto anmelden
```

In Claude Code dann:

```
/app-scout                         # Standardlauf: 6 Scouts, 6 Ideen, 3 Finalisten
/app-scout schnell                 # kleiner Testlauf
/app-scout groß Fokus: Finanzen & Verträge
/app-scout weiter                  # unterbrochenen Lauf fortsetzen
```

**Kontingent:** Das Pro-Kontingent wird in 5-Stunden-Fenstern und zusätzlich wöchentlich
begrenzt. Ein Standardlauf startet rund 40 Unteragenten mit Websuche. Ob er in ein Fenster
passt, hängt vom Rechercheumfang ab. Fang deshalb mit `schnell` an. Ist das Kontingent
erschöpft, liegt jedes fertige Teilergebnis schon als Datei vor; im nächsten Fenster setzt
`/app-scout weiter` genau dort fort. Mit `/usage` siehst du, wie viel noch übrig ist.

Ohne Interaktion, z. B. per Cronjob einmal täglich:

```bash
cd app-scout && claude -p "/app-scout weiter"
```

`.claude/settings.json` erlaubt dafür Websuche, Webseitenabrufe, Dateien in `runs/` und das
Bewertungsskript ohne Rückfrage.

### Ideen-Trichter: `/app-trichter` (viele Ideen, wenig Kontingent)

Statt wenige Ideen gründlich zu prüfen, deckt der Trichter **sehr viele Ideen** ab und gibt
teure Recherche nur für die besten aus:

```
Breitensuche     12 breit-scouts (Haiku, ≤6 Suchen) ............. ~150 Ideen in Kurzform
  ↓ Skript       Dubletten + Archiv raus (0 Tokens) ............. ~110 neue
Triage           3 triage-Agenten à 40 Ideen, OHNE Websuche ...... Score 1–5 + K.-o.-Flags
  ↓ Skript       Top 15 auswählen (0 Tokens)
Schnellcheck     5 schnellcheck-Agenten à 3 Ideen, 2 Suchen/Idee . DE-Konkurrenz? Beleg echt?
  ↓ Skript       Top 3 → Shortlist (0 Tokens)
Tiefenrecherche  2 Agenten pro Idee (Markt / Business) .......... 6 Berichte
Scorecards + Red Team (wie /app-scout)  →  BERICHT.md  →  Archiv
```

```
/app-trichter                      # Standard: ~150 Ideen → 15 → 3 → 2 Red Team
/app-trichter schnell              # ~80 Ideen, gut zum Ausprobieren
/app-trichter groß Fokus: TikTok-Apps
/app-trichter weiter
```

Warum das Tokens spart:
- **Pakete statt Einzelaufträge.** Jeder Agent-Start kostet Grundlast. Ein Triage-Agent
  bewertet 40 Ideen auf einmal, ein Schnellcheck-Agent 3.
- **Sortieren im Skript.** `scripts/trichter.py` führt zusammen, entfernt Dubletten, berechnet
  Scores und schneidet ab. Das kostet keine KI.
- **Kein Rohdaten-Lesen im Haupt-Agenten.** Er sieht nur die kurze Skriptausgabe, und
  Unteragenten antworten mit einer Zeile.
- **Websuche gestaffelt:** in der Triage 0 Suchen, im Schnellcheck 2 pro Idee, in der
  Tiefenrecherche ≤6 pro Agent.
- **Ideen-Archiv** (`runs/ideen_archiv.jsonl`): Jede geprüfte Idee landet dort und wird in
  späteren Läufen automatisch übersprungen. Die 97 Ideen der ersten drei Läufe sind schon drin.

Standard: ca. 32 Agent-Starts für ~150 Ideen. `/app-scout` braucht ca. 39 für 6 Ideen.

Zwischenstand prüfen: `python3 scripts/trichter.py status runs/<ordner>`.
Tipp: Für Läufe ohne Rückfrage `"Bash(python3 scripts/trichter.py:*)"` in
`.claude/settings.json` unter `allow` ergänzen.

## Variante B: Über die Claude API (separat abgerechnet)

Die Python-Version in `scout/` ruft die Claude API direkt auf. Sie ist schneller und stärker
parallelisiert, wird aber **nicht** über das Pro-Abo abgerechnet, sondern über API-Guthaben
in der Claude Console.

## Installation (Variante B)

```bash
cd app-scout
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Zugangsdaten für die Claude API (eines von beiden):

```bash
ant auth login                      # Browser-Anmeldung über die Claude Console (empfohlen)
export ANTHROPIC_API_KEY=sk-ant-…   # oder ein API-Key aus console.anthropic.com
```

## Benutzung (Variante B)

```bash
# Erst kostenlos testen, ob alles läuft (keine API-Aufrufe)
python -m scout --dry-run

# Günstiger echter Testlauf: 4 Scouts, halbe Suchtiefe
python -m scout --quick --top-n 5 --finalists 2

# Voller Lauf
python -m scout

# Mit Themenfokus
python -m scout --focus "Familie, Haushalt und Alltagsorganisation"

# Abgebrochenen Lauf fortsetzen (bezahlte Stufen werden nicht wiederholt)
python -m scout --resume runs/2026-12-13_231500
```

Ergebnisse landen in `runs/<zeitstempel>/`:

| Datei | Inhalt |
|---|---|
| `BERICHT.md` | **Der Endbericht** mit Ranking und Umsetzungsplan |
| `RANKING.md` | Kompakte Tabelle aller bewerteten Ideen |
| `1_kandidaten.json` | Alle Funde der Scouts mit Quellen |
| `2_shortlist.json` | Ausgewählte und aussortierte Ideen mit Begründung |
| `3_recherche.json` | Die Tiefenrecherche-Berichte pro Idee und Dimension |
| `4_scorecards.json` | Scorecards |
| `5_red_team.json` | Urteile des Red Teams |

Wenn du eine Stufe neu laufen lassen willst (z. B. nach Änderung der Gewichte), lösche einfach
deren JSON-Datei und alle späteren, dann starte mit `--resume`.

## Kosten

Am Ende jedes Laufs werden Tokens, Websuchen und geschätzte Kosten ausgegeben. Grobe Richtwerte
(stark abhängig davon, wie viel die Suchen zurückliefern):

- `--quick --top-n 5 --finalists 2`: etwa 1–3 USD
- Voller Lauf (10 Scouts, 10 Ideen, 4 Finalisten): etwa 5–15 USD; Websuchen kosten 10 USD pro 1.000

Stellschrauben: `--top-n`, `--finalists`, `--quick`, die `*_MAX_SEARCHES`-Werte und die Modelle
in `scout/config.py`.

## Hinweise

- Für Claude Opus 5.5 und Sonnet 5.5 ist der serverseitige Fallback bei Ablehnungen aktiviert
  (`fallbacks: "default"`). Lehnt das Modell eine Anfrage ab, beantwortet automatisch ein
  Ausweichmodell sie. Abschalten: `FALLBACK_MODELS = set()` in `config.py`.
- Die Recherche ist so gut wie das, was im Web steht. Prüfe die Quellen der Finalisten selbst,
  bevor du Zeit investierst – der 7-Tage-Validierungsplan im Bericht ist genau dafür da.
- Schlägt ein einzelner Agent fehl, läuft der Rest weiter; der Fehler wird im Log angezeigt.
