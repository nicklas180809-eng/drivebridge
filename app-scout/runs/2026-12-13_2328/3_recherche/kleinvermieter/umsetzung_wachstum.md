# kleinvermieter – Blickwinkel umsetzung_wachstum

## Kurzfazit
Ein MVP (Objekte, Mieter, Zahlungsliste per Import, Dokumente, Mängelmeldung per Foto, Fristen, Stripe-Abo) ist mit KI-Coding in 3–6 Wochen realistisch. Schwer sind die Nebenkostenabrechnung (Rechtsrisiko) und die PSD2-Bankanbindung (Kosten, Regulierung). Beides sollte nicht im MVP stehen.

## Belege (Quellen)
- **Preise Wettbewerb:** Nebenkosten-Guru Einmalkauf 39,95 € (Capterra); immocloud ab 4,99 €/Monat (trusted.de); WISO Vermieter 365 Einstieg 34,99 € für bis zu 5 Wohneinheiten (buhl.de).
- **Abrechnungsfrist:** Vermieter hat 12 Monate nach Ende des Abrechnungszeitraums (§ 556 Abs. 3 BGB). Mieter-Einwendungen ebenfalls 12 Monate ab Zugang. Nachforderungen nach Fristablauf sind in der Regel ausgeschlossen, außer der Vermieter hat die Verspätung nicht zu vertreten (Berliner Mieterverein).
- **Formelle Anforderungen:** Laut Sekundärquelle zu BGH VIII ZR 93/15 genügt: Gesamtkosten je Kostenart, Verteilerschlüssel, Mieteranteil, Abzug der Vorauszahlungen. Formfehler können die Nachforderung kosten, inhaltliche Fehler machen die Abrechnung nicht insgesamt unwirksam (deutschesmietrecht.de, bmgev.de).
- **Bankanbindung:** finAPI nennt Lizenzgebühren pro Monat (AIS 200 € für bis zu 200 Nutzer/Calls, AIS+PIS 300 €), zusätzlich volumenabhängige Call-Preise. Webform 49 €/Monat. Eine PSD2-Lizenz von finAPI ist nutzbar. GoCardless Bank Account Data: Marketingseite nennt 100 €/Monat plus 0,25 € pro Requisition; Drittquellen bestätigen das nicht. Eine verbindliche deutsche Preisliste fand ich bei keinem Anbieter.
- **DSGVO:** Auch private Vermieter fallen unter die DSGVO. Bei Cloud-Vermietersoftware braucht es einen Auftragsverarbeitungsvertrag nach Art. 28 (Schluss aus Haus & Grund/Haufe, nicht ausdrücklich für Software). Zu führen sind ein Verarbeitungsverzeichnis und Löschkonzepte mit Aufbewahrungspflichten (§ 147 AO).
- **SEO-Umfeld:** Indexmiete-Rechner gibt es bereits kostenlos bei Finanztip, Haus & Grund, ImmoScout24, Immoportal und Stiftung Warentest. Eine freie Mieterhöhungs-Vorlage fand ich nicht.
- **Zielgruppe:** Haus & Grund gibt ca. 957.000 Mitglieder an. Der Verband schätzt ca. 5,2 Mio. private Vermieter (eigene Angaben, nicht unabhängig geprüft).
- **Fehlerquote:** Keine belastbare Studie zur Fehlerquote von Betriebskostenabrechnungen gefunden.

## Einschätzung
- **MVP:** Die Kernfunktionen sind in 3–6 Wochen mit KI-Coding machbar. Schwierig werden Mandantenrechte, Mieterportal-Login und Dokumentenablage mit Zugriffskontrolle.
- **Nebenkostenabrechnung:** Zu hohes Haftungsrisiko für ein Erstprodukt. Empfehlung: Erfassung und Plausibilitätsprüfung (Pflichtangaben-Checkliste, Summenabgleich, Fristwarnung), Vorlage nur mit juristischer Prüfung. Die Heizkostenverordnung (u. a. verbrauchsabhängiger Anteil von 50–70 %) habe ich nicht vertieft geprüft.
- **Bankanbindung:** Für Kleinvermieter mit wenigen Konten bei 5–10 € Abo nicht wirtschaftlich. Besser zuerst CSV/MT940-Import, dann Aggregator als Pro-Feature.
- **DSGVO:** Mit EU-Hosting, AV-Verträgen der Dienstleister (Supabase, Stripe, Hosting) und Verarbeitungsverzeichnis gut beherrschbar.
- **Organisches Wachstum:** Der Indexmiete-Rechner ist Massenware. Lead-Magnet eher über Pflichtangaben-Checklisten zur Nebenkostenabrechnung oder Mietvertrags-Prüfung. Haus & Grund ist ein Verband mit eigenen Rechnern; eine Mitgliedschafts-Kooperation ist plausibel, aber nicht belegt. Die Mieter-Einladung zur Mängelmeldung per Foto ist der stärkste Viralitätshebel, weil Mieter ohne Abo nutzen können.
- **Nicht geprüft:** YouTube-/Creator-Kanal, Vermieter-Foren und Nutzungsdaten zur Mieter-Einladung.

## Quellen
- https://www.capterra.com/p/10047832/Nebenkostenabrechnung/
- https://trusted.de/beste-nebenkostenabrechnung-software
- https://www.buhl.de/produkte/wiso-vermieter
- https://www.berliner-mieterverein.de/recht/infoblaetter/fl08.htm
- https://www.lto.de/recht/hintergruende/h/betriebskostenabrechnungen-mieter-nebenkosten-Vermieter-heizkosten/print.html
- https://deutschesmietrecht.de/betriebskosten/17-betriebskostenabrechnung-kontrolle.html
- https://www.haufe.de/immobilien/verwaltung/betriebskostenabrechnung/haeufige-fehler-und-streitpunkte-zu-betriebskosten_258_648062.html
- https://www.finapi.io/en/prices/
- https://www.finapi.io/?p=15165
- https://gocardless.com/bank-account-data/personal-finance
- https://developer.gocardless.com/bank-account-data/overview
- https://www.haufe.de/id/beitrag/heizkv-heizkostenabrechnung-73-weitergabe-von-daten-an-dritte-und-auftragsdatenverarbeitung-HI14907569.html
- https://www.hausundgrund.de/verband/berlin/20-fragen-und-antworten-zum-datenschutz-im-mietrecht
- https://www.finanztip.de/mietvertrag/indexmiete
- https://www.hausundgrund.de/verein/crailsheim/beratung-service/preisindexrechner
- https://www.immobilienscout24.de/wissen/vermieten/indexmiete-berechnung.html
- https://www.hausundgrund.de/verein/crailsheim/beratung-service/preisindexrechner
- https://www.hausundgrund.de/ueber-uns/verband/verband
- https://www.hausundgrund.de/vermieterbefragung
</content>
