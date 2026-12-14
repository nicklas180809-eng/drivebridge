# pflegebudget-tracker – Blickwinkel: monetarisierung und umsetzung_wachstum

Belege und Einschätzung sind getrennt. Preise sind Herstellerangaben und nicht unabhängig geprüft.

## 1. Monetarisierung

### Belege: Zahlungsbereitschaft bei Pflege-Apps für Angehörige
- einfach pflegen: 9,99 €/Monat oder 99 €/Jahr für eine betreute Person; Familie 14,99 €/Monat (bis drei Personen). 30 Tage gratis. https://einfachpflegen.app/
- PflegePur Navigator: Premium 9,99 €/Monat oder 99 €/Jahr, 14 Tage Testphase. https://www.openpr.de/news/1300145/PflegePur-Navigator-erweitert-Vier-spezialisierte-Module-fuer-Angehoerige-Pflegekraefte-und-Betreuungskraefte.html
- sanus+ Care: regulär 13,99 €/Monat, mit sanus+ Pflegebox 6,99 €/Monat; bis Ende 2026 kostenlos. https://sanus-care.de/
- Pflegemio: Familien-Abo 59,99 €/Jahr. https://pflegemio.de/
- MeinPflegetagebuch: Kern kostenlos, Premium 3,99 €/Monat oder 29,99 €/Jahr. https://meinpflegetagebuch.de/pflegedokumentation-app-angehoerige
- HomePflegies: Pflegekreis mit Budget-Funktion ab 0,90 € pro Person/Monat, Gesamtkreis 5,90 bis 9,90 €/Monat. https://plattform.homepflegies.com/
- PflegePur Zuhause: §45b-Budget-Tracker dauerhaft kostenlos. https://pflegepur.de/zuhause

### Belege: Budget-Fakten
- Entlastungsbetrag 131 €/Monat, Ansparen möglich, Rest verfällt erst am 30. Juni des Folgejahres. https://pflegekompass.de/magazin/ratgeber/entlastungsbetrag-2026
- Pflegehilfsmittel zum Verbrauch: bis 42 €/Monat, Zahlung direkt an den Anbieter, keine Barauszahlung. https://pflegekompass.de/magazin/ratgeber/pflegehilfsmittel-42-euro-2026 Quellen widersprechen sich zur Betragshistorie (40 oder 42 €); Betrag bei der Kasse prüfen.
- Geplante Reform 2027 laut Ratgebern: Entlastungsbetrag bei Pflegegrad 1 entfällt, Sozialraumbudget 175 € ab Pflegegrad 2. Nur über Sekundärquellen belegt, nicht geprüft. https://www.zbf-assistenzdienst.de/ratgeber/entlastungsbetrag/

### Belege: Lead- und Provisionsmodell der Box-Anbieter
- Keine Quelle gefunden, die Lead-Prämien oder Vermittlungsprovisionen verbietet oder erlaubt. Ungeklärt.
- Vergleichsportale weisen offen auf Anbieter-Provisionen hin, z. B. https://pflegekompass.de/themen/pflegehilfsmittel
- Vertragsregeln seit Juli 2024: keine telefonische Werbung für kostenlose Produkte; der Anbieter muss Vertragspartner der Kasse sein. https://www.verbraucherzentrale.nrw/aktuelle-meldungen/marktbeobachtung/vorsicht-bei-untergeschobenen-vertraegen-von-pflegehilfsmittelboxen-96519
- Warnsignale: Haustürbesuche, untergeschobene Verträge, ungeklärtes Widerrufsrecht bei reiner Kassenabrechnung. https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/pflege-zu-hause/pflegebeduerftig-diese-verkaufsmaschen-sollten-sie-kennen-106474

### Belege: Entlastungsangebote (§ 45a SGB XI)
- Erstattung nur für Angebote mit Anerkennung nach Landesrecht. Die Anforderungen unterscheiden sich je Bundesland (z. B. 40 Schulungsstunden in NRW, 30 in Berlin). https://dejure.org/gesetze/SGB_XI/45a.html
- Brandenburg: neue Verordnung seit 24.12.2025. Niedersachsen: Nachbarschaftshilfe ohne formelle Anerkennung seit 15.10.2025. https://www.alltagsglueck.eu/angebote-zur-unterstuetzung-im-alltag-nach-%C2%A7-45a-sgb-xi-vollstaendiger-leitfaden-2026/
- Zu Vermittlungsprovisionen für Alltagshelfer nichts gefunden.

### Einschätzung (nicht belegt)
- Abo-Korridor 4 bis 14 €/Monat. Der Preisdruck ist hoch, weil ein kostenloser Budget-Tracker (PflegePur Zuhause) bereits existiert. Tragfähig eher über Familien- oder Mehrpersonen-Tarife oder über Pflegedienst-Lizenzen.
- Provision der Box-Anbieter: als Einnahmequelle riskant. Die Branche steht im Verdacht unseriöser Vertriebsmaschen; ein Lead-Modell könnte der App den Ruf kosten und mit Verbraucherschutz kollidieren.
- B2B an Pflegedienste: keine Quelle gefunden, daher nur Hypothese.

## 2. Umsetzung und Wachstum

### Technik
- MVP mit Expo, Supabase und Stripe in 2 bis 4 Wochen ist plausibel (Einschätzung).
- Beleg-Fotos brauchen Speicher und ggf. OCR; die Kosten sind klein.
- Erstattungsanträge: Kassen stellen eigene Formulare bereit, z. B. AOK-Antrag für Pflegehilfsmittel: https://www.aok.de/gp/fileadmin/user_upload/Hilfsmittel/antrag_kostenuebernahme_pflegehilfsmittel.pdf Die App sollte Kassenformulare verlinken oder ausfüllen lassen, nicht selbst Ansprüche bewerten.

### Recht (Einschätzung, nicht geprüft)
- RDG: Fristen-Tracking und Formular-Hilfe sind unkritisch. Individuelle Aussagen, ob ein Anspruch besteht oder wie er durchzusetzen ist, wären Rechtsdienstleistung. Eine Rechtsberatung bleibt ausgeschlossen.
- DSGVO Art. 9: Pflegedaten sind Gesundheitsdaten. Eine Einwilligung muss sich auf einen festgelegten Zweck beziehen; eine pauschale Zustimmung reicht nicht. https://www.srd-rechtsanwaelte.de/blog/gesundheitsapps-datenschutz-datensicherheit Art. 9 Abs. 2 lit. h gilt für die professionelle Versorgung, für eine Angehörigen-App eher eine gesonderte Einwilligung.
- Medizinprodukt: Reine Budget- und Dokumentenverwaltung ohne Diagnose oder Therapieempfehlung dürfte kein Medizinprodukt sein (Einschätzung).

### Organische Kanäle (nicht gemessen)
- SEO-Begriffe: "Entlastungsbetrag", "Verhinderungspflege beantragen", "Pflegebox 42 Euro". Die Suchvolumina sind nicht erhoben.
- Facebook-Gruppen für pflegende Angehörige, Pflegestützpunkte als Empfehlungsstelle, TikTok und Instagram mit Pflege-Creatorn: plausibel, aber nicht belegt.

## 3. Fazit der Recherche
- Die Zahlungsbereitschaft ist im Abo-Korridor von 4 bis 14 €/Monat belegt, aber ein kostenloser Konkurrent existiert.
- Das Box-Provisionsmodell ist ungeklärt und rechtlich wie reputativ heikel.
- Die Reform 2027 ist das größte Risiko für die Produktlogik. Sie sollte vor dem Bau geprüft werden.

## Quellen
- https://einfachpflegen.app/
- https://www.openpr.de/news/1300145/PflegePur-Navigator-erweitert-Vier-spezialisierte-Module-fuer-Angehoerige-Pflegekraefte-und-Betreuungskraefte.html
- https://sanus-care.de/
- https://pflegemio.de/
- https://meinpflegetagebuch.de/pflegedokumentation-app-angehoerige
- https://plattform.homepflegies.com/
- https://pflegepur.de/zuhause
- https://pflegekompass.de/magazin/ratgeber/entlastungsbetrag-2026
- https://pflegekompass.de/magazin/ratgeber/pflegehilfsmittel-42-euro-2026
- https://www.zbf-assistenzdienst.de/ratgeber/entlastungsbetrag/
- https://pflegekompass.de/themen/pflegehilfsmittel
- https://www.verbraucherzentrale.nrw/aktuelle-meldungen/marktbeobachtung/vorsicht-bei-untergeschobenen-vertraegen-von-pflegehilfsmittelboxen-96519
- https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/pflege-zu-hause/pflegebeduerftig-diese-verkaufsmaschen-sollten-sie-kennen-106474
- https://dejure.org/gesetze/SGB_XI/45a.html
- https://www.alltagsglueck.eu/angebote-zur-unterstuetzung-im-alltag-nach-%C2%A7-45a-sgb-xi-vollstaendiger-leitfaden-2026/
- https://www.srd-rechtsanwaelte.de/blog/gesundheitsapps-datenschutz-datensicherheit
- https://www.aok.de/gp/fileadmin/user_upload/Hilfsmittel/antrag_kostenuebernahme_pflegehilfsmittel.pdf
