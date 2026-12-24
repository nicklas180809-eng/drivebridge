# Saalspiele / Kritzel-Derby: Business-Check (Stand 24.12.2026)

Zahlen aus Suchzusammenfassungen, Originalseiten nicht geprüft (eventinc.de und track-night.com sind im Sitzungsnetz gesperrt). [unbelegt] = Vorwissen, Annahme oder Schätzung.

## 1. Nachfrage in DE

**Anlässe pro Jahr**
- Hochzeiten: 348.800 (2025), Tiefstand seit 1950 [1].
- Zivilgesellschaftliche Organisationen: 656.888 (2022), überwiegend Vereine; reine e.V.-Zahl nicht ermittelt [2].
- Betriebe: 53 % von 1.065 Beschäftigten sagen, ihr Arbeitgeber richte eine Weihnachtsfeier aus (Nov. 2025, Quelle in der Zusammenfassung nicht sauber zugeordnet) [3].
- Runde Geburtstage: grob 1 Mio. Menschen je Jahrgang, bei 30/40/50/60 also rund 4 Mio. Jubilare. Feiern 5 % mit 30+ Gästen, sind das 200.000 Feiern [unbelegt].

**Gegenwind:** Laut DEHOGA-Umfrage (1.–13.12.2026, 934 Betriebe) melden 62,9 % Einbußen bei Firmenweihnachtsfeiern, 48,2 % bei privaten Feiern [4].

**Budgets:** MICE-Report: 144 € je Kopf für Weihnachtsfeiern 2025, +11 % [3]. Der 110-€-Freibetrag gilt weiter (max. 2 Feiern/Jahr); die 25-%-Pauschalierung nur noch für Feiern, die allen offenstehen [5]. 79–129 € für 100 Gäste sind unter 1 % eines solchen Budgets.

**Suchsignale:** Viele Ratgeber- und Anbieterseiten zu "Spiele 50. Geburtstag" und "Weihnachtsfeier Spiele" [6]. Echte Suchvolumina wurden nicht erhoben [unbelegt]. SEO ist umkämpft.

**Pferderennen-Verleih:** Mindestens sechs Anbieter gefunden (Gesamtzahl unbekannt): 250 € Selbstabholung, 583 €, 650 € netto, ab 950 € mit Animateur, bis 2.990 € [7]. Belegt: Rennen als Eventprogramm wird verkauft. Nicht belegt: dass jemand eine Handy-Version will.

## 2. Geld

| Vergleich | Preis |
|---|---|
| Track Night (QR, Handy, Rennabend) | 5 £ bis 10 Pers., 10 £ bis 20, 1 £/Person bis 500 [8] |
| Slides With Friends | ab ca. 35 $ (50 Spieler), 99 $ (250), 30 Tage [9] |
| Kahoot Event | 199 $ (200 Teilnehmer) bis 799 $ [9] |
| Crowdpurr | 49,99–499,99 $/Monat, gratis bis 20 [10] |
| Online-Pferderennen moderiert (Hirschfeld) | auf Anfrage; Rezensionen nennen 100–115 € p. P. [11] |
| Race Night UK mit Moderator | ab 240–750 £ [8] |

39 € (30 Gäste) und 129 € (150 Gäste) sind marktüblich. Track Night setzt aber mit rund 1 £/Person einen niedrigen Anker.

**Kleine Teams:** Keine belastbaren Umsätze von Anlass-Spiele-Anbietern gefunden. Ein Partyspiel (Imposter AI) wird je nach Tracker mit 12.000–21.000 $ MRR geführt, ist aber ein anderes Modell [12].

**Rechnung (brutto, vor Gebühren und Steuern)**

| Monatsziel (Jahresmittel) | à 39 € | à 59 € (Mischpreis) | à 129 € |
|---|---|---|---|
| 1.000 € | 26 Abende/Monat | 17 (204/Jahr) | 8 |
| 5.000 € | 128 | 85 (1.020/Jahr) | 39 |

Alternativ Jahreslizenz 199 € [unbelegt] für DJs, Hotels, Agenturen: 60 Lizenzen = 1.000 €/Monat, 300 = 5.000 €/Monat.

**Einschätzung:** Privatkunden per Einmalkauf, sie kommen selten wieder. Lizenzen erst anbieten, wenn DJs von sich aus zweimal buchen. 1.000 €/Monat sind im zweiten Jahr denkbar, 5.000 € nur mit starkem SEO oder Partnern [unbelegt]. Der Umsatz wird saisonal (Nov./Dez., Mai–Sept.) schwanken.

## 3. Technik

- **Aufbau:** Web-App, Leinwand als Host, Handys per QR, Realtime-Kanal.
- **Supabase:** Free: 200 gleichzeitige Verbindungen, 2 Mio. Nachrichten/Monat, 100 Nachrichten/s. Pro: 500 Verbindungen, 5 Mio., 500/s; Mehrverbrauch 2,50 $ je Mio. [13].
- **Kosten je Abend:** 150 Handys × 1 Tipp-Paket/s × 90 s × 10 Rennen ≈ 135.000 Nachrichten, mit Antworten an alle mehr. Praktisch Cent-Beträge; fix fällt der Pro-Tarif an (ca. 25 $/Monat [unbelegt]). Free reicht für 150 Spieler beim Durchsatz nicht. PartyKit/Durable Objects als Alternative [unbelegt].
- **Zeichnen:** Canvas, wenige Farben, Versand als kleines Bild.
- **Animation:** Hüpfen, Wippen, Stauchen und Staubwolke per Code genügen. Metas AnimatedDrawings (Open Source seit 2023) ist für Figurenzeichnungen gedacht und hier unnötig; Lizenz nicht geprüft [14].
- **Netzprobleme:** Der Host simuliert das Rennen selbst, Tippen gibt nur Bonus. Zeichnungen vorab hochladen, Reconnect mit gleicher ID, Probe-Knopf für den Gastgeber, Notfallmodus mit Ersatztieren. Ohne Internet läuft nichts.
- **Aufwand nur Derby:** 3–5 Wochen mit KI-Coding bis verkaufbar, davon 1 Woche Saaltests [unbelegt].

## 4. Recht (Einschätzung, keine Rechtsberatung)

- **Wetten:** Ohne Einsatz und ohne Gewinn mit Geldwert liegt kein Glücksspiel vor [unbelegt]. "Spielgeld" nicht kaufbar machen, keine an den Kaufpreis gekoppelten Preise.
- **Anstößige Zeichnungen:** Vorschau für den Host, Löschen per Tipp, Namensfilter, Familienmodus.
- **DSGVO:** Nur Spitzname und Zeichnung, keine Konten und Fotos, automatisch löschen nach z. B. 24 h, EU-Region, AVV. Das ist ein echter Vorteil gegenüber Foto-Spielen.
- **Rechnungen:** Automatische PDF-Rechnung mit Firmenangaben. Bis 250 € Kleinbetragsrechnung; E-Rechnungsfristen vor dem Start prüfen [unbelegt].

## 5. Wachstum ohne Budget

- Jede Feier zeigt das Produkt 20–150 Menschen. Abschlussbild mit Siegertier, Link und Teilen-Funktion. Bringt jeder 10. Abend eine Folgebuchung, ist das nur ein Zuschuss, kein Selbstläufer [unbelegt].
- TikTok/Reels: Krakelpferd mit Kommentator ist gut filmbar; Reichweite offen [unbelegt].
- DJs: Hochzeits-DJs nehmen 900–3.000 €, Fotoboxen 250–400 € als Zusatz [15]. Das Derby könnte ein Aufpreis-Modul sein. Provisionsmodelle nicht belegt.
- SEO: "Spiele für Weihnachtsfeier" bis Spätsommer 2027 aufbauen. Die Saison 2026 ist vorbei; Testfelder sind Karneval, runde Geburtstage und Sommerfeste.
- Gratis bis 8 Personen zum Ausprobieren; echte Feiern liegen darüber.

## Gründe dagegen
- Phone-Rennspiele und Gratis-Partyplattformen existieren [16]; Track Night ist sehr billig. Ein Spiel mit selbstgemalten Rennern wurde in einer englischen Suche nicht gefunden (kein Beweis, dass es keines gibt).
- Kopierbar, Einmalkauf, Saison, WLAN, schwächere Feierlaune.

**Empfehlung:** 2-Wochen-Prototyp, auf 3 echten Feiern testen, dabei mindestens einmal Geld verlangen. Erst dann weiterbauen.

## Quellen
1. https://destatis.de/DE/Presse/Pressemitteilungen/2026/06/PD26_220_126.html
2. https://www.ziviz.de/sites/ziv/files/ziviz-survey_2023_main_report.pdf
3. https://eventinc.de/mice-report/ ; https://www.naboo.app/de-de/blog/procurement/weihnachtsfeier-kosten-2026
4. https://www.tageskarte.io/gastronomie/detail/knapp-die-haelfte-der-restaurants-erwartet-schwaecheres-weihnachtsgeschaeft.html
5. https://www.grantthornton.de/themen/2026/betriebsveranstaltungen-ab-2026-steuert-ihr-unternehmen-noch-in-die-richtige-richtung/
6. https://snapmee.de/spiele-zum-50-geburtstag/ ; https://quiztreff.de/blog/weihnachtsfeier-spiele-team/
7. https://www.mse-connection.de/produkt/pferdederby/ ; https://www.supaevent.de/derbyrennen-pferdederby ; https://eveprocom.de/eventmodule/messe-gewinnspiele/pferderennen-deluxe/ ; https://www.eventportal.de/eventmodule/pferderennen/
8. https://www.track-night.com/ ; https://sussexracenights.co.uk/corporate-race-nights/ ; https://www.theracenightpeople.co.uk/
9. https://slideswith.com/blog/fun-learning-games-like-kahoot ; https://ahaslides.com/blog/kahoot-pricing/
10. https://www.capterra.com/p/173921/Crowdpurr/pricing/
11. https://www.hirschfeld.de/event/0518558-pferderennen-online-das-teamevent/
12. https://chartmrr.com/startup/imposter-ai ; https://www.provenmrr.com/startup/imposter-ai
13. https://supabase.com/docs/guides/realtime/pricing ; https://supabase.com/docs/guides/realtime/limits
14. https://developers.facebook.com/blog/post/2023/04/13/meta-os-animated-drawings/
15. https://bridebook.com/de/article/was-kostet-hochzeitsunterhaltung-die-aktuellen-preise-im-ueberblick
16. https://gamesocial.io/ ; https://steerit.app/ ; https://github.com/cdilga/multiplayer-racer
