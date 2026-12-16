# Fahrtenbuch-App für Selbstständige: Monetarisierung und Umsetzung/Wachstum

Belege sind mit Quelle markiert, Einschätzungen mit „Einschätzung“. Suchen: 6 (EN und DE).

## 1. Monetarisierung

**Belege**
- **MileIQ (USA):** Der Unlimited-Tarif wird in mehreren Quellen mit etwa 13,99 $/Monat (monatlich) angegeben, teils 11,66 $/Monat im Jahresabo. Kostenlos sind 40 Fahrten pro Monat. Ältere Quellen nennen 5,99 $. Die Shortlist-Angabe „ca. 6 $/Monat“ ist damit veraltet. Eine belastbare Umsatzzahl habe ich nicht gefunden. Ein Suchtreffer nennt eine Übernahme durch Bending Spoons (2025) für 233 Mio. $; das ist ungeprüft ([Wikipedia: MileIQ](https://en.wikipedia.org/wiki/MileIQ), [MileIQ Pricing (SaaSworthy)](https://www.saasworthy.com/product/mileiq/pricing), [AppMatchup](https://appmatchup.com/what-mileiq-costs.html)).
- **Vimcar (DE):** Offiziell 21,90 €/Monat bei 24 Monaten Laufzeit, 24,90 € bei 12 Monaten, pro Fahrzeug zzgl. MwSt. Drittquellen nennen 19,90 bis 24,90 €. Teamtarif ab 2 Fahrzeugen 19,90 €. Die offizielle Seite wurde laut Suchergebnis seit etwa 700 Tagen nicht neu indexiert, deshalb vor Ort prüfen ([Vimcar](https://www.vimcar.de/fahrtenbuch), [Let's Be Crazy](https://letsbecrazy.de/fahrtenbuch-app/), [Suitapp](https://suitapp.de/software/vimcar/), [dasfinanzen.de](https://dasfinanzen.de/was-kostet-das-vimcar-fahrtenbuch)).
- **Widerspruch zur Shortlist:** Laut Drittquellen enthält das Vimcar-Abo den OBD-Stecker. „Hardware nötig“ bezieht sich also auf Miete im Abo, nicht auf Kauf.
- **Weitere DE-Apps:** Für die Preise der übrigen genannten Apps (WISO, Driverslog, Accountable) habe ich nichts recherchiert.

**Einschätzung**
- Zahlungsbereitschaft: Das Steuerargument ist stark. Mit einem Fahrtenbuch kann der Privatanteil eines Firmenwagens unter der 1-%-Regelung gesenkt werden. Ein Rechenbeispiel (Fahrzeugwert, Privatanteil, Grenzsteuersatz) sollte das Marketing tragen, denn 288 €/Jahr (24 €/Monat) müssen sich rechnen.
- Preisrahmen: Für Einzelne eher 4 bis 8 €/Monat oder ein Jahresabo. Vimcar ist ein Flotten- und Hardware-Produkt und liegt darüber.

## 2. Anerkennung durch das Finanzamt (Rechtliches)

**Belege**
- Das Finanzamt zertifiziert keine Software. Werbeaussagen wie „vom Finanzamt anerkannt“ sind oft nur Marketing. Ob ein Fahrtenbuch akzeptiert wird, entscheidet das Finanzamt im Einzelfall, unter anderem nach Vollständigkeit und Zeitnähe der Einträge ([FleetGO](https://fleetgo.de/blog/welche-rechtlichen-anforderungen-muss-eine-fahrtenbuch-app-erfuellen/), [steuer-katze.de](https://steuer-katze.de/fahrtenbuch-app-2026/)).
- Anbieter nennen als Kriterien: unveränderbare Speicherung, Pflichtfelder, prüffähiger Export, GoBD-Nachweis. Tabellen, in denen Einträge unbemerkt geändert werden können, gelten laut Anbieterangabe nicht als Fahrtenbuch (BFH). Quelle hierfür ist nur ein Anbieter-Ratgeber; das BMF-GoBD-Schreiben und die BFH-Urteile habe ich nicht selbst gelesen.

**Einschätzung**
- Haftung: Die Verantwortung für ein korrektes Fahrtenbuch liegt beim Steuerpflichtigen. Die App-Firma haftet nur vertraglich. Die App darf daher nicht mit „anerkannt“ werben, sondern braucht klare AGB-Hinweise, sonst droht Irreführung (UWG).
- DSGVO: Sobald Standortdaten einer Person zuzuordnen sind, sind sie personenbezogen. Die Datenschutzbehörde Rheinland-Pfalz hält Standortüberwachung von Beschäftigten nur in engen Grenzen für zulässig und sieht Einwilligung oft als ungeeignet an. Der Arbeitgeber-Fall ist deshalb riskant. Im MVP nur Solo-Selbstständige ansprechen, Privatfahrten ausschaltbar machen, Löschfristen festlegen und eine DSFA (Art. 35) prüfen ([LfDI RLP: GPS-Ortung](https://www.datenschutz.rlp.de/themen/gps-ortung), [Dr. Datenschutz](https://www.dr-datenschutz.de/gps-tracking-im-firmenwagen/), [Crewmeister](https://crewmeister.com/de/magazin/standorterfassung-und-datenschutz)).

## 3. Technik

**Belege**
- Hintergrund-Standort mit Expo braucht einen Development Build; Expo Go unterstützt es nicht. „Always“ wird separat über `requestBackgroundPermissionsAsync` angefragt, und in der Info.plist muss der Hintergrundmodus „location“ stehen ([Expo: Location](https://docs.expo.dev/versions/latest/sdk/location/), [Expo-Issue #15066](https://github.com/expo/expo/issues/15066)).
- App Review lehnt laut Entwickler-Praxis die Expo-Standardtexte für Standortzugriff ab. Eigene, konkrete Begründungen sind nötig. Empfohlen wird, zuerst „Bei Verwendung“ anzufragen und „Immer“ nur bei echtem Bedarf ([GitHub-PR-Beispiel](https://github.com/gridlinestudioa-max/LIFTING-TRACKING/pull/14), [Newly: Always-Rejections](https://newly.app/guides/location-permission-always-rejection)). Die Apple-Richtlinien selbst habe ich nicht geprüft.

**Einschätzung**
- Akku: Dauerhaftes GPS ist der größte Akkufresser. Besser sind Bewegungserkennung (iOS CoreMotion, Android Activity Recognition) zum Starten und Stoppen plus GPS nur während der Fahrt. Android braucht für Hintergrundstandort eine Begründung in Play Console und ggf. einen Foreground-Service.
- Fahrterkennung ohne Hardware ist machbar. Das eigentliche Problem ist der Fahrtzweck: Er ist Pflichtfeld, muss aber nachträglich erfasst werden. Die UX sollte daher Vorschläge machen (Kunde, Zweck, letzte Fahrten).
- GoBD: Jede Fahrt mit Hash über Inhalt und Vorgänger-Hash verketten, Änderungen nur als Storno-Eintrag mit Zeitstempel. Serverzeitstempel und ein Änderungsprotokoll ergänzen das. Ein Export als CSV und PDF mit Prüfsumme ist für Steuerberater sinnvoll. Eine direkte DATEV-Schnittstelle ist für das MVP nicht nötig.

## 4. Organisches Wachstum

**Belege**
- Keine Suchvolumina gefunden. Die Suchergebnisse zu „Fahrtenbuch Vorlage“ und „Fahrtenbuch App“ sind von Großanbietern dominiert (Pleo, Lexware, netzwelt). Das macht SEO über Vorlagen-Seiten schwerer ([Pleo](https://blog.pleo.io/de/fahrtenbuch-vorlage), [Lexware](https://www.lexware.de/tools/vorlage-fahrtenbuch/)).
- Lexware behauptet, das Fahrtenbuch müsse ausgedruckt werden und dürfe nicht online geführt werden. Das widerspricht der gängigen Praxis für digitale Bücher und ist eine Herstellerangabe. Vor der Nutzung in Werbetexten prüfen.

**Einschätzung**
- SEO: Suchvolumina über ein Keyword-Tool (Semrush, Google Keyword Planner) prüfen. Ein Fahrtenbuch-Generator (kostenlos, PDF-Export) kann als Lead-Magnet dienen.
- Creator: Steuer-Creator auf TikTok und YouTube mit Rechenbeispiel „So sparst du X € Steuer“ als Hook. Nicht recherchiert.
- Steuerberater: Empfehlungsprogramm mit DATEV- oder CSV-Export, da Steuerberater die Datenlieferung vereinfachen.

## Offene Punkte
- MileIQ-Umsatz und die Übernahmesumme sind nicht belegt.
- Vimcar-Preis muss vor Ort geprüft werden.
- Regeln zur Finanzamt-Anerkennung aus BMF und BFH selbst lesen.

## Quellen
- https://en.wikipedia.org/wiki/MileIQ
- https://www.saasworthy.com/product/mileiq/pricing
- https://appmatchup.com/what-mileiq-costs.html
- https://www.vimcar.de/fahrtenbuch
- https://letsbecrazy.de/fahrtenbuch-app/
- https://suitapp.de/software/vimcar/
- https://dasfinanzen.de/was-kostet-das-vimcar-fahrtenbuch
- https://fleetgo.de/blog/welche-rechtlichen-anforderungen-muss-eine-fahrtenbuch-app-erfuellen/
- https://steuer-katze.de/fahrtenbuch-app-2026/
- https://www.datenschutz.rlp.de/themen/gps-ortung
- https://www.dr-datenschutz.de/gps-tracking-im-firmenwagen/
- https://crewmeister.com/de/magazin/standorterfassung-und-datenschutz
- https://docs.expo.dev/versions/latest/sdk/location/
- https://github.com/expo/expo/issues/15066
- https://github.com/gridlinestudioa-max/LIFTING-TRACKING/pull/14
- https://newly.app/guides/location-permission-always-rejection
- https://blog.pleo.io/de/fahrtenbuch-vorlage
- https://www.lexware.de/tools/vorlage-fahrtenbuch/
