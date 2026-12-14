---
name: app-trichter
description: Ideen-Trichter. Sammelt sehr viele App-Ideen breit ein, sortiert sie billig vor (Skript + Triage ohne Websuche), prüft nur die besten kurz nach und recherchiert erst dann wenige Finalisten tief. Spart Kontingent gegenüber /app-scout.
argument-hint: "[schnell | groß | weiter] [Fokus: Thema]"
disable-model-invocation: true
---

# App-Trichter – Orchestrierung

Du steuerst einen Trichter: **breit suchen → billig sortieren → kurz prüfen → wenige tief
recherchieren**. Ziel ist, mit wenig Kontingent sehr viele Ideen abzudecken und teure
Recherche nur für Ideen mit echtem Potenzial auszugeben.

Argumente des Nutzers: `$ARGUMENTS`

## Spar-Regeln (wichtig)

1. **Du liest keine Rohdaten.** Die Dateien in `1_breit/`, `2_triage/` und `3_check/` liest nur
   das Skript `scripts/trichter.py`. Du arbeitest mit dessen Ausgabe auf der Konsole.
2. **Unteragenten antworten mit einer Zeile.** Alle Inhalte stehen in Dateien.
3. **Pakete statt Einzelaufträge:** Triage prüft 40 Ideen pro Agent, der Schnellcheck 3 Ideen
   pro Agent. Jeder Agent-Start kostet Grundlast, deshalb so wenige wie möglich.
4. **Websuche nur dort, wo sie Wert hat:** Triage ohne Suche, Schnellcheck mit 2 Suchen je
   Idee, Tiefenrecherche mit höchstens 6 Suchen je Agent.
5. Starte höchstens **5 Unteragenten gleichzeitig**. Bei mehr parallelen Suchen sperrt das
   Suchkontingent.
6. Prompts an Unteragenten verweisen auf Dateipfade, statt Inhalte einzufügen.

## Größe

| Modus | Breit-Scouts | Ideen roh (ca.) | Schnellcheck | Tiefenrecherche | Red Team | Agent-Starts |
|---|---|---|---|---|---|---|
| `schnell` | 6 | 80 | 9 | 2 | 1 | ≈ 6+2+3+4+2+1 = 18 |
| Standard | 12 | 150 | 15 | 3 | 2 | ≈ 12+4+5+6+3+2 = 32 |
| `groß` | 20 | 250 | 24 | 5 | 3 | ≈ 20+7+8+10+5+3 = 53 |

Zum Vergleich: `/app-scout` Standard braucht ≈ 39 Agent-Starts für nur 6 Ideen.

## Run-Ordner und Fortsetzen

- Neuer Lauf: Lege `runs/JJJJ-MM-TT_HHMM/` an und schreibe `0_auftrag.md` mit Modus, Fokus,
  Startzeit und der Zeile `Typ: trichter`.
- `weiter`: Nimm den neuesten Ordner mit `Typ: trichter` und führe
  `python3 scripts/trichter.py status runs/<ordner>` aus. Mach bei der ersten offenen Stufe
  weiter und überspringe jede Aufgabe, deren Zieldatei schon existiert.

## Stufe 1 – Breitensuche (Unteragent `breit-scout`)

Nimm die ersten N Missionen. Mit Fokus gib jedem Scout den Fokus mit, behalte aber die
Missions-Perspektive bei.

1. US Top-Grossing Lifestyle, Health & Fitness, Productivity (Indie-Apps < 50 Mitarbeiter)
2. TrustMRR / Indie Hackers / Starter Story: Mobile-Apps mit > 5k $ MRR
3. TikTok-virale Apps 2025/2026 (Appfigures, Sensor Tower, AppMagic-Blogs)
4. UK & Irland: Consumer-Apps ohne DACH-Version
5. Frankreich, Spanien, Italien: lokale Erfolgs-Apps
6. Skandinavien & Niederlande: Alltag, Familie, Wohnen, Geld
7. Japan & Südkorea: Nischen- und Alltags-Apps
8. Lateinamerika & Indien: einfache Apps mit Millionen Nutzern
9. KI-Foto-/Scanner-/Utility-Apps mit belegtem Umsatz
10. Eltern, Kinder, Haustiere
11. Geld, Sparen, Verträge, Verwaltung (Gen Z und Familien)
12. Lernen, Prüfungen, Sprachen, Skills
13. Gesundheit & Wellness ohne Medizinprodukt (Schlaf, Stress, Gewohnheiten)
14. Beziehungen, Freunde, Social, Community
15. Hobbys: Garten, Kochen, Angeln, Basteln, Musik, Sammeln
16. Handwerk, Selbstständige, Kleinunternehmer (B2B-light)
17. Wohnen, Umzug, Nachbarschaft, Haushalt
18. Mobilität, Reisen, Auto, Pendeln
19. Senioren und pflegende Angehörige
20. Australien & Kanada

Auftrag je Scout: Mission, ggf. Fokus, Hinweis "bereits geprüfte Ideen stehen in
runs/ideen_archiv.jsonl, nicht erneut vorschlagen" (nicht die Datei lesen lassen, nur
erwähnen) und Zieldatei `runs/<ordner>/1_breit/<nr>_<kurzname>.json`.

## Stufe 2 – Vorsortierung (Skript + Unteragent `triage`)

1. `python3 scripts/trichter.py merge runs/<ordner>` führt alles zusammen und entfernt
   Dubletten und Ideen aus `runs/ideen_archiv.jsonl`. Es schreibt Pakete à 40 nach
   `2_triage_aufgaben/`.
2. Pro Paket ein `triage`-Agent. Auftrag: "Lies runs/<ordner>/2_triage_aufgaben/paket_NN.json,
   schreibe nach runs/<ordner>/2_triage/paket_NN.json." Mit Fokus diesen mitgeben.
3. `python3 scripts/trichter.py triage runs/<ordner> --top <Schnellcheck-Zahl>` schreibt
   `2_triage.md` und legt Schnellcheck-Pakete à 3 nach `3_check_aufgaben/`.

## Stufe 3 – Schnellcheck (Unteragent `schnellcheck`)

1. Pro Paket ein `schnellcheck`-Agent. Auftrag: "Lies runs/<ordner>/3_check_aufgaben/paket_NN.json,
   schreibe nach runs/<ordner>/3_check/paket_NN.json."
2. `python3 scripts/trichter.py check runs/<ordner> --top <Tiefenrecherche-Zahl>` schreibt
   `3_check.md` und `2_shortlist.md` mit Abschnitten `### <slug>`.
3. Lies die Konsolenausgabe. Nur wenn eine ausgewählte Idee offensichtlich nicht zu den
   Kriterien passt, tausche sie gegen die nächste in `3_check.md` und passe `2_shortlist.md` an.

## Stufe 4 – Tiefenrecherche (Unteragent `dimension-researcher`)

Pro Idee **2 Agenten** statt 4, je mit höchstens 6 Suchen:
- `markt`: Blickwinkel konkurrenz_de **und** nachfrage_de, Zieldatei `3_recherche/<slug>/markt.md`
- `business`: Blickwinkel monetarisierung **und** umsetzung_wachstum (inkl. TikTok-/organisches
  Wachstum, Recht), Zieldatei `3_recherche/<slug>/business.md`

Auftrag: "Lies den Abschnitt `### <slug>` in runs/<ordner>/2_shortlist.md." Dazu die Blickwinkel,
die Zieldatei und das Limit von max. ~600 Wörtern.

## Stufe 5 – Scorecards (Unteragent `analyst`) und Red Team (Unteragent `red-team`)

- Pro Idee ein `analyst`. Auftrag: Shortlist-Abschnitt, Ordner `3_recherche/<slug>/` und
  Zieldatei `4_scorecards/<slug>.json`.
- `python3 scripts/score.py runs/<ordner>`
- Red Team für die obersten Finalisten. Auftrag: Pfad der Scorecard, höchstens 6 Suchen,
  Zieldatei `5_red_team/<slug>.json`. Danach `score.py` erneut ausführen.

## Stufe 6 – Bericht und Archiv (du selbst)

1. Lies `RANKING.md`, die Red-Team-JSONs und die Scorecards der Finalisten (nicht die
   Recherche-Berichte). Schreibe `BERICHT.md`:
   - Trichter-Statistik (roh → neu → Schnellcheck → tief)
   - Top-Empfehlung
   - Ranking-Tabelle
   - pro Finalist: Lücke, Preis in €, MVP, TikTok-/organische Strategie, Risiken,
     7-Tage-Test ohne Code
   - die 5 besten im Schnellcheck gestoppten Ideen mit Grund
2. `python3 scripts/trichter.py archive runs/<ordner>`, damit künftige Läufe diese Ideen
   überspringen.
3. Melde dem Nutzer in wenigen Zeilen die Trichter-Zahlen, die Top 3 mit Urteil und den Pfad
   zu `BERICHT.md`. Bei Abbruch nenne die offene Stufe und `/app-trichter weiter`.
