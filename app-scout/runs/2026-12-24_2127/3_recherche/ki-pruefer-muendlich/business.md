# KI-Prüfer für mündliche Prüfungen (DE) – Blickwinkel: Monetarisierung und Umsetzung/Wachstum

Suchen: 10 (Standard-Modus), Stand Recherche 24.12.2026. Belege mit Quelle, Einschätzungen ohne Beleg mit [unbelegt].

## Monetarisierung

**Was Kandidaten heute zahlen (Belege)**
- AEVO-Kammerprüfung: Prüfungsgebühr meist 200–290 €, Spanne bei 18 IHKs 132 € (Ostwestfalen) bis 330 € (Rhein-Neckar). Quelle: testhelden.com/blogs/aevo/ausbilderschein-kosten; Ratgeber-Zusammenfassung 2026.
- Vorbereitung: Online-Kurse meist 500–700 €, IHK Berlin E-Learning 499 €, WBS Training 485–625 €, AEVO-Praxismodul 245 € (exkl. MwSt.). Prüfungstrainer zum Selbstlernen ab 39 €. Quellen: wbstraining.de/kurse/weiterbildung/vorbereitung-auf-die-ausbildereignungspruefung-aevo/; testhelden.com/blogs/aevo/aevo-kurs-vergleich (Vergleichsportal, nicht verifiziert).
- Wer zahlt: Arbeitgeber übernehmen die Kammergebühr oft; Bildungsgutschein, AVGS oder Aufstiegs-BAföG können Kurse ganz finanzieren (laut Vergleichsseite skill-sprinters.de). Der Azubi zahlt damit selten selbst; der Betrieb ist der realistischere Käufer, bei einzelnen Azubis eher der Ausbilder selbst.
- Hinweis zum Preispunkt: 19–39 € liegt auf dem Niveau der bestehenden Prüfungstrainer (ab 39 €) und weit unter Kursen. Ein Einmalpreis für eine einzige Prüfung ist damit ein kleiner Warenkorb mit geringer Wiederkaufrate.

**Vorbilder mit Umsatzbelegen (Ausland)**
- Final Round AI (Interview-Coach, USA): etwa 150 $/Monat monatlich, rund 300 $/Jahr laut ophyai.com/blog/career-advice/final-round-ai-pricing. Preise widersprechen sich zwischen Anbieter und Dritten. Umsatz nicht belegt.
- Yoodli (Sprech-/Rollenspiel-Training): Individuen haben Free-Tier, Umsatz kommt laut Berichterstattung überwiegend aus Enterprise. Series B 40 Mio. $ (geekwire.com, 2025). Umsatzzahl: keine veröffentlicht; Dritt-Schätzungen widersprechen sich stark. Vorbild für B2B, nicht für Einmalkäufe.
- IELTS/TOEFL-Speaking-Apps: keine belastbaren Umsatzzahlen gefunden. [unbelegt]

**Marge (Schätzung)**
- Realtime-API: gpt-realtime laut heise.de/-11170104 Audio-Token-Preise 32 $ Input / 64 $ Output pro 1 Mio. Token (Cache-Input 0,40 $); gpt-realtime-mini deutlich günstiger. Pro-Minuten-Kosten lassen sich aus den Quellen nicht sauber ableiten: die Quellen widersprechen sich, welche Sätze audio-spezifisch sind. Quelle für Preis-Seite: developers.openai.com/docs/guides/realtime-costs. Pro 20-Min-Gespräch: [unbelegt], Größenordnung vermutlich wenige Cent bis unter 1 €. Bei 19–39 € Einmalpreis ist die API-Marge damit wahrscheinlich hoch, aber Bewertungs-Prompts, Nachbearbeitung und Support kommen dazu.
- Bewertungsqualität: nicht recherchiert. Die Kammer-Bewertung ist ein Punkteschema; ob ein LLM das verlässlich abbildet, ist ungeprüft. [unbelegt]

**Was der ChatGPT-Sprachmodus nicht kann (ehrlich)**
- Eigenes Ziel: Prüfungsordnung, Punkteschema und die typischen Prüferfragen je Beruf sind ein Angebot, das ein allgemeiner Sprachmodus nicht von selbst liefert. Dafür braucht es Inhalte und Struktur, nicht nur Sprache. Ob Kunden dafür zahlen, ist nicht belegt.
- Kern (Gespräch führen) ist mit einem allgemeinen Sprachmodus schon heute kostenlos möglich. Hauptrisiko bleibt, wie in der Shortlist vermerkt.

## Recht

- **Urheberrecht an IHK-Aufgaben:** Die IHK weist darauf hin, dass Prüfungsfragen urheberrechtlich geschützt sein können und Hochladen in externe Cloud-Systeme ohne Freigabe problematisch ist. Quelle: IHK-FAQ zur Geheimhaltung von Prüfungsaufgaben (ihk.de, Blob 4343094). Alte Aufgaben werden über den DIHK-Webshop verkauft. Folge: Nur eigene oder frei formulierte Fragen nutzen; keine echten Prüfungsaufgaben. Ob § 60a UrhG auf private Anbieter übertragbar ist, ist offen. Rechtsberatung nötig.
- **EU AI Act:** Annex III nennt Bildung und Berufsbildung; Systeme zur Bewertung von Lernergebnissen sind erfasst (ai-act-service-desk.ec.europa.eu/en/education-and-vocational-training). Ob reines Üben ohne Einfluss auf eine echte Prüfung unter die Ausnahme nach Art. 6(3) fällt, konnte ich nicht klären. Ein Produkt, das Punkte "nach echtem Schema" vergibt, ist eher bewertungsnah. Ich rechne mit einer Hochrisiko-Prüfung; Einordnung juristisch nötig. [unbelegt]
- **Stimme und DSGVO:** Die Einordnung der Stimme als biometrisches Datum (Art. 9) ist umstritten und vom Zweck abhängig (lto.de, datenschutz-bayern.de AI_nut_02.pdf). Die bayerische Aufsicht hält Weitergabe von Sprachdaten zum Training für regelmäßig nicht gedeckt. Folge: kein Training mit Nutzeraufnahmen, Löschfristen, Einwilligung, DSFA. Das ist ein Umsetzungsaufwand, kein Stopp.
- **Werbeaussagen:** Keine Quelle gefunden. Nicht mit "bestehen garantiert" werben. [unbelegt]

## Umsetzung und Wachstum

- **Konkurrenz im Umfeld:** Für Medizin-Fachsprachprüfung gibt es bereits KI-Simulatoren (mwm.ai "Fachsprachprüfung Simulation", Match Doctors "KI-gestützter Simulator", Sprich Doc FSP-Simulator im App Store; Quelle: apps.apple.com/app/id6840148321). Das bestätigt die Nachfrage nach dem Format, senkt aber den Vorsprung in dieser Nische. Für IHK/AEVO habe ich keinen reinen Sprach-Simulator gefunden; die Suche ist aber nicht erschöpfend. PractiPrep (IHK-Fachwirt, App Store, Free mit In-App-Käufen) bietet laut Eintrag unklar Fachgespräch-Simulation.
- **Saisonalität:** AEVO-Termine sind regional bei den IHKs organisiert (z. B. Schwerin: Anmeldeschluss Okt./Nov. 2026; Darmstadt: keine Prüfungen Jan., Juni, Aug.; Köln: Anmeldung mind. 6 Monate vorher). Bundesweit rund 70.000 AEVO-Absolventen pro Jahr (IHK Limburg). Ein Produkt-Launch sollte auf die Anmeldefristen zielen, nicht auf den Prüfungstermin. [Termine 2026 größtenteils vorbei; 2027 bei der IHK prüfen.]
- **Umsetzbarkeit MVP:** Realtime-Voice + einfaches Bewertungsschema + Schwachstellen-Bericht ist mit KI-Coding in 2–6 Wochen plausibel. Schwer: Bewertungsqualität, Prüfungsordnungen je Beruf (Inhaltsaufwand pro Beruf) und Rechtsklärung.
- **Organische Kanäle:** TikTok/YouTube-Creator für IHK-Prüfungen, SEO "Fachgespräch IHK Fragen", Ausbildungsbetriebe als B2B-Käufer: Nachfrage nicht gemessen. [unbelegt]
- **Gegenargumente:** Kleiner, saisonaler Einmalmarkt; Kammern und Verlage (DIHK-Webshop) sind starke Anbieter; Recht (Urheber, AI Act, DSGVO) kostet Vorlauf; Gratis-Sprachmodus als Substitut.

## Fazit (Blickwinkel Monetarisierung/Umsetzung)
Die Marge pro Sitzung ist wahrscheinlich gut, aber der Einmalpreis von 19–39 € konkurriert mit 39-€-Prüfungstrainern und einem Gratis-Sprachmodus, und die Zahlungsbereitschaft ist nicht belegt. Der realistischere Weg ist B2B an Ausbildungsbetriebe oder Kurse, mit vorher geklärtem Urheberrecht und AI-Act-Einordnung.

## Quellen
- https://testhelden.com/blogs/aevo/ausbilderschein-kosten
- https://www.wbstraining.de/kurse/weiterbildung/vorbereitung-auf-die-ausbildereignungspruefung-aevo/
- https://skill-sprinters.de/blog/karriere/ausbilderschein-kosten-finanzierung-2026/
- https://ophyai.com/blog/career-advice/final-round-ai-pricing
- https://yoodli.ai/pricing
- https://www.geekwire.com/2025/ai-roleplay-startup-yoodli-raises-40m-reports-900-revenue-growth/
- https://developers.openai.com/docs/guides/realtime-costs
- https://heise.de/-11170104
- https://www.ihk.de/blueprint/servlet/resource/blob/4343094/f0a7e8454a9da884a06d1b8874f3d39b/faq-geheimhaltung-von-pruefungsaufgaben-data.pdf
- https://ai-act-service-desk.ec.europa.eu/en/education-and-vocational-training
- https://www.lto.de/recht/hintergruende/h/ki-stimme-nachahmen-rechtlicher-schutz-missbrauch-datenschutz-allgemeines-persoenlichkeitsrecht
- https://www.datenschutz-bayern.de/ki/AI_nut_02.pdf
- https://www.ihk.de/berlin/pruefungen-lehrgaenge/pruefungen/ausbildungspruefungen/ki-in-pruefungsleistungen-7253820
- https://www.ihk-muenchen.de/ausbildung-fortbildung/hinweise-einsatz-ki/
- https://apps.apple.com/app/id6840148321
- https://mwm.ai/de/apps/fachsprachprfung-simulation/6760362713
- https://match-doctors.com/en/simulationcourse-fachsprachprüfung
- https://www.ihk.de/limburg/bildung/ihk-pruefungen/fortbildung/aevo-pruefung-3303398
- https://www.ihk.de/koeln/hauptnavigation/weiterbildung/fortbildungspruefungen/ausbildungseignungspruefung-aevo--4992822
