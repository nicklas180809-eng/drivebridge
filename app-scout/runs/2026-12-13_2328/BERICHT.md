# App-Scout – Abschlussbericht

**Lauf:** 13.12.2026 · Standardmodus · 10 Scouts, 6 Ideen in der Tiefenrecherche (24 Berichte), 6 Scorecards, 3 Red-Team-Prüfungen

## 1. Executive Summary

In diesem Lauf hat **keine Idee die Prüfung als „go“ bestanden**. Alle sechs Ideen der Shortlist landen bei 4,4 bis 5,2 von 10 Punkten. Das Red Team hat den Spitzenreiter verworfen und für die zwei nächsten einen Umbau („pivot“) empfohlen. Das Muster ist dasselbe: Die Vorbild-Apps aus den USA lösen echte Probleme, aber in Deutschland gibt es entweder **kostenlose Angebote von Krankenkassen, Behörden oder Verbänden** oder die Vorbilder sind **schon auf Deutsch** verfügbar. Am meisten versprechen zwei Varianten, die das Red Team vorgeschlagen hat: ein **„Pflegegeld-Rückholer“** (Widerspruch beim Pflegegrad, nicht abgerufene Pflegeleistungen) und ein **„Todesfall-Assistent“** für Hinterbliebene. Beide lösen einen akuten Bedarf mit Frist, lassen sich als schlankes Web-Tool mit Einmalzahlung umsetzen und kosten in der Validierung nur eine Woche und 100–150 € Testbudget. **Die Konkurrenz in genau diesen zwei Nischen wurde noch nicht geprüft**, denn das Suchbudget der Sitzung war am Ende erschöpft.

## 2. Ranking

| # | Idee | Score | Red Team | Hauptrisiko |
|---|---|---|---|---|
| 1 | GLP-1-Tracker (Vorbild Shotsy) | 5,2 | **kill** | Shotsy gibt es schon auf Deutsch für 21,90 €/Jahr. WeightWatchers und GoLighter bündeln seit 09/2026 Tracker, Rezept und Coaching |
| 2 | Pflegekreis (Lotsa, Caring Village) | 5,0 | **pivot** | Nui Care (DAK, kassenunabhängig), AOK, ADAC und fabel bieten den Kern kostenlos an |
| 3 | Nachlassmappe (Trust & Will) | 4,9 | **pivot** | Deutsche Anbieter (Columba, Memoresa u. a.) scheitern seit 2013 am Endkundenmarkt; die Vorsorgequote sinkt |
| 4 | Umgangsplaner (OurFamilyWizard) | 4,9 | nicht geprüft | Kostenlose Staats-App „Getrennt – Gemeinsam“ (Bayern); beide Eltern müssen mitmachen |
| 5 | Mietverwaltung Kleinvermieter (Landlord Studio) | 4,7 | nicht geprüft | Gratis-Tarife (objego, vermietet.de); viele Abos werden nach der Jahresabrechnung gekündigt |
| 6 | Entwicklungsbegleiter Baby (Kinedu) | 4,4 | nicht geprüft | Schrumpfender Markt; Wonder Weeks (38.000 Bewertungen) setzt den Preisanker; Inhalte müssen fachlich geprüft werden |

## 3. Die Finalisten im Detail

### 3.1 GLP-1-Tracker: verwerfen
- **Lücke in DE:** widerlegt. Shotsy unterstützt Deutsch und kostet in EU-Stores 4,39 €/Monat bzw. 21,90 €/Jahr. MyTherapy ist kostenlos und wird von Lilly empfohlen. Dazu kommen Dutzende Klone.
- **Monetarisierung:** Die Umsatzschätzungen für Shotsy liegen 30-fach auseinander (10.000–300.000 $/Monat), damit taugen sie nicht als Beleg.
- **Recht:** Das Heilmittelwerbegesetz verbietet Präparatenamen in der Werbung. Eine Kurve zum Medikamentenspiegel kann die App zum Medizinprodukt machen.
- **Einzige Restoption:** ein White-Label-Modul für kleine Telemedizin-Anbieter oder Praxen, verkauft im Direktvertrieb, und nur mit 2 zahlenden Pilotkunden.

### 3.2 Pflegekreis, umgebaut zum „Pflegegeld-Rückholer“
- **Problem & Vorbild:** 4,9 Mio. Pflegebedürftige werden zu Hause versorgt. Laut VdK-Studie werden viele Leistungen nicht abgerufen (62–93 % je nach Leistung).
- **Warum der Umbau:** Für die Koordination gibt es kostenlose Kassen-Apps. **Beim Widerspruch gegen einen Pflegegrad ist die Kasse aber die Gegenseite.** Dort hat sie einen Interessenkonflikt, und genau da liegt die Lücke.
- **Produkt:** Web-Tool ohne Konto. Teil 1 ist ein Widerspruchs-Assistent: Frist 1 Monat, das Gutachten Punkt für Punkt durchgehen, fertiges Schreiben als PDF. Teil 2 ist ein Leistungs-Check für Entlastungsbetrag (131 €/Monat), Verhinderungs- und Kurzzeitpflege sowie Pflegehilfsmittel (42 €), jeweils mit Musterschreiben.
- **Monetarisierung:** 29–49 € pro Widerspruchspaket (Einmalkauf); der Leistungs-Check ist kostenlos und dient als Einstieg.
- **MVP:** Next.js + Stripe Payment Link + PDF-Generierung. Machbar in 1–2 Wochen.
- **Organisches Wachstum:** Suchintention mit Frist („Pflegegrad abgelehnt“, „Pflegegrad Widerspruch“), Facebook-Gruppen pflegender Angehöriger (mit Erlaubnis der Moderatoren), Pflegestützpunkte.
- **Risiken:** Rechtsdienstleistungsgesetz (nur Vorlagen und Selbsthilfe, keine Einzelfallberatung); **bestehende Widerspruchsdienste und Pflegeberater wurden nicht geprüft.**
- **7-Tage-Test:** Landingpage „Pflegegrad abgelehnt? Widerspruch in 15 Minuten“ mit Vorbestellung für 29 €. Dazu 100–150 € Google Ads auf „Pflegegrad Widerspruch“ und Posts in 2–3 Gruppen. **Erfolg:** ≥ 3 % Klicks auf „Vorbestellen“ oder ≥ 5 echte Zahlungen.

### 3.3 Nachlassmappe, umgebaut zum „Todesfall-Assistenten“ für Hinterbliebene
- **Problem:** rund 1 Mio. Sterbefälle pro Jahr. Hinterbliebene müssen in wenigen Wochen Fristen einhalten (Versicherer, Ausschlagung nach 6 Wochen) und Dutzende Verträge kündigen.
- **Warum der Umbau:** Vorsorge-Tresore verkaufen sich an Endkunden seit über 10 Jahren nicht. Der Bedarf nach einem Todesfall ist dagegen **akut**, und es gibt eine starke Suchintention („Todesfall was tun“, „Vertrag kündigen Todesfall“).
- **Produkt:** Zeitlich gestaffelter Plan (erste 48 Stunden, erste Woche, erster Monat), Fristenrechner, Generator für Kündigungsschreiben (Miete, Strom, Telefon, Streaming, Vereine, Versicherungen) mit Versand-Tracking. Kein Passwort-Tresor, also kein Vertrauens- oder Sicherheitsrisiko.
- **Monetarisierung:** 29–49 € Einmalkauf; später B2B2C über Online-Bestatter.
- **MVP:** Web-App mit Checkliste, Vorlagen und PDF/Briefversand. Machbar in 2–3 Wochen.
- **Risiken:** Columba besetzt den Kanal über Bestatter; kostenlose Checklisten von test.de und Verbraucherzentralen besetzen die Suchergebnisse; Rechtsdienstleistungsgesetz. **Kündigungsdienste für Hinterbliebene wurden nicht geprüft.**
- **7-Tage-Test:** Zwei Landingpages gegeneinander (Todesfall-Assistent für 39 € einmalig vs. Vorsorgemappe für 24,90 €/Jahr), je ca. 150 € Google Ads. **Abbruch:** < 3 % Klicks auf „Kaufen“ oder < 20 Anmeldungen.

## 4. Knapp gescheitert und was sie retten könnte

- **Umgangsplaner:** Den Kalender deckt die Staats-App ab. Eine Lücke gibt es wahrscheinlich bei **Kostenteilung mit Belegen und unveränderbaren Nachrichtenprotokollen**, und zwar als B2B-Werkzeug für Familienanwälte und Mediatoren (29–59 €/Monat), die es ihren Mandanten geben. Vor jedem Bau: 10 Gespräche mit Anwälten und Mediatoren.
- **Kleinvermieter:** Mängelmeldung per Foto durch Mieter ist eher eine Funktion als ein Produkt. Ein schmaleres Tool könnte funktionieren: **Prüfer für Nebenkostenabrechnungen** (Pflichtangaben, Fristen, Plausibilität). Laut Haus & Grund ist die Abrechnung der zweithäufigste Streitpunkt (29,5 %).
- **Entwicklungsbegleiter:** Als Abo-App lohnt es sich nicht (realistisch < 1.000 € MRR). Als SEO-Ratgeberseite mit Affiliate-Einnahmen wäre die Idee vielleicht ein Nebenprojekt.

## 5. Was dieser Lauf über die Suche verrät

- **Zum Markt:** Bei Consumer-Apps für Gesundheit, Familie und Finanzen ist Deutschland gut versorgt. Krankenkassen, Länder und Verbände verschenken viele Basisfunktionen. Lücken finden sich eher bei **Bürokratie mit Frist und Euro-Gegenwert**, wo die kostenlosen Anbieter auf der Gegenseite stehen (Kasse, Versicherer, Vermieter).
- **Zur Belegqualität:** Viele Zahlen sind Eigenangaben oder Schätzungen von Dritten. Suchvolumina konnte kein Agent messen (kein Keyword-Tool). Einige Quellen waren aus der Sitzung nicht erreichbar (trustmrr.com, apps.apple.com teilweise).
- **Zu den Scouts:** Die Haiku-Scouts waren in Runde 1 zu streng; Skandinavien und die Indie-Hacker-Quellen haben nichts geliefert. Mit klaren Belegkriterien war Runde 2 deutlich ergiebiger.

## 6. Nächster Schritt für morgen

1. **Vor dem Bauen die Konkurrenz in den zwei Nischen prüfen** (je 30 Minuten): Bei Google nach „Pflegegrad Widerspruch Vorlage“ und „Todesfall Verträge kündigen Service“ suchen und auflisten, wer dort schon Geld verlangt.
2. Wenn eine Nische frei oder nur schwach besetzt ist: **eine Landingpage** mit Carrd oder Framer bauen, einen Stripe-Vorbestell-Link einbinden und 7 Tage testen (Erfolgskriterien siehe oben).
3. Erst bei bestandenem Test das MVP mit KI-Coding bauen (1–3 Wochen).
