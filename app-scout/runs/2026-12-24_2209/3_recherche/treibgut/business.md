# Treibgut: Daten, Geld, Recht, Wachstum (Stand 24.12.2026)

## 0. Wichtigster Fund (gegen die Idee)
**Das Konzept existiert seit gestern.** "Au fil de l'eau": Papierboot falten, bemalen, in den nächsten Fluss in Frankreich setzen, Reise zum Meer mit heutigem Abfluss über Tage bis Wochen, Logbuch mit Orten und Brücken. Ca. 2.100 Pegel (Hub'Eau), Fließzeit nach Jobson (USGS 1996), geprüft am Sandoz-Unfall 1986 (vorhergesagt 4,6/6,5/9,2 Tage, gemessen 5,3/6,6/8,3). Merge am 23.12.2026 ([PR](https://github.com/hanscanonico/websites/pull/12)). Laut Repo "built by Claude in an open-ended loop", 0 Sterne, Adresse https://sites.vantage-ledger.com/ (nicht selbst aufgerufen; [Repo](https://github.com/hanscanonico/websites)). Folgen: Die frühere Aussage "kein Boot auf echten Pegeldaten" ist überholt, der Kern ist schnell und billig nachbaubar, und es gibt keinen technischen Burggraben. Deutschland und Bezahlmodell sind dort nicht besetzt.

## 1. Daten und Technik
- **PEGELONLINE:** REST-API ohne Anmeldung, DL-DE Zero 2.0, kommerzielle Nutzung erlaubt ([Leitfaden](https://pegelonline.wsv.de/webservice/guideRestapi), [ITZBund](https://www.itzbund.de/SharedDocs/Pressemitteilungen/DE/2024/2024-06-14_Pegelonline-DL-DE-Zero.html)). Wasserstand und teils Abfluss, Rohwerte nur 30 Tage, keine Gewähr ([GovData](https://www.govdata.de/daten/-/details/pegelonline)). Nur Bundeswasserstraßen. Pegelzahl ca. 600-700 [unbelegt]; Abdeckung von Q je Pegel nicht prüfbar (Host in dieser Sitzung gesperrt).
- **Länderpegel:** LHP-API, CC BY 4.0 mit Quelle und Zeitstempel; Urheberrecht liegt ggf. bei den Ländern bzw. Betreibern, vor kommerzieller Nutzung prüfen ([LHP](https://www.hochwasserzentralen.de/developers/api-docs-stable-elements)).
- **Weltweit:** USGS gemeinfrei ([USGS](https://www.usgs.gov/tools/water-data-nation-wdfn)). GloFAS über Open-Meteo ist modelliert, nicht gemessen; kommerziell nur im Bezahltarif ([Preise](https://open-meteo.com/en/pricing)).
- **Flussnetz:** HydroRIVERS laut TechDoc auch kommerziell frei, Weitergabe als Einzeldatensatz eingeschränkt, Sekundärquellen widersprechen ([TechDoc](https://data.hydrosheds.org/file/technical-documentation/HydroRIVERS_TechDoc_v10.pdf)). OpenStreetMap: ODbL, Namensnennung, Share-alike für abgeleitete Datenbanken [nicht neu geprüft].
- **Geschwindigkeit:** Eine Näherung reicht für ein Spiel. Aus dem Pegelstand allein folgt keine Geschwindigkeit; nötig ist Abfluss relativ zum Mittel (Jobson) oder je Abschnitt eine Tabelle Niedrig/Mittel/Hoch. Elbe: im Mittel ca. 1 m/s ([Dresdner Gewässersteckbrief](https://stadtplan.dresden.de/getImage/image.ashx?w=500&amp=&id=1458691&amp=&k=FC364546AB66F5934BB387C9DC7CAED3)); km 0-585: 6,7 Tage bei Mittelwasser, 8,8 bei mittlerem Niedrigwasser ([BfG/DGL](https://www.bafg.de/SharedDocs/Downloads/DE/weitere_fach_publikationen/extern_phytoplankton_weser_elbe.pdf?__blob=publicationFile&v=1)).
- **Dresden-Hamburg:** ca. 568 km, rechnerisch rund 7-9 Tage (eigene Schätzung). "Tagelang auf der Kiesbank" ist also erfunden, nicht gemessen: Niedrigwasser bremst nur um etwa 30 %. Unterhalb Geesthacht Tide, das Boot pendelt; Geesthacht bis Cuxhaven 32 Tage (Steckbrief). Die Reise ist kurz und gleichmäßig, die Daten liefern wenig Drama.
- **Push/Widget:** Web-App reicht für den Test (Link aufs Boot, E-Mail). Web Push auf iOS nur nach "Zum Home-Bildschirm" ([WebKit](https://webkit.org/?p=13878)). Homescreen-Widget braucht eine native App.
- **Aufwand (Schätzung, unbelegt):** Web-MVP Elbe 1-2 Wochen; mit Rhein, Donau, Verzweigungen, Stauhaltungen und nativer App mit Widget 4-6 Wochen. Laufend 0-50 €/Monat plus Apple 99 $/Jahr; Moderation ist Arbeitszeit.

## 2. Geld
**Vergleiche**
- Travel Frog: über 10 Mio. iOS-Downloads 2018, 95 % aus China ([ABC](https://www.abc.net.au/news/2018-02-07/travel-frog-game-has-millions-hooked-in-china/9397308)); China-Version für 8.12.2026 abgekündigt ([RADII](https://radii.co/article/travel-frog-ends-its-eight-year-journey-in-china)). Kurzer Hype.
- Slowly: Plus 7,99 $ bzw. 42,99 $ ([App Store](https://apps.apple.com/us/app/slowly-make-global-friends/id1199811908), Zuordnung Monat/Jahr unsicher); Umsatz nicht belegt.
- Finch: Schätzungen ca. 380.000 $/Monat (6/2025) bis ca. 1 Mio. (6/2026) ([Sensor Tower](https://app.sensortower.com/overview/1528595748?country=US)); lebt von täglicher Selbstfürsorge, nicht von Ruhe allein.
- Conqueror: ca. 30 $ je Challenge mit Medaille ([Seite](https://www.theconqueror.events)); Umsatz 12,3 Mio. $ nur Schätzung ([Growjo](https://growjo.com/company/The_Conqueror_Challenges)). Bezahlt wird für Ziel und Gegenstand.

**Umwandlung:** Median Download zu zahlend nach 35 Tagen ca. 2 % (Freemium 2,1 %) ([RevenueCat 2026](https://www.revenuecat.com/state-of-subscription-apps)).

**Rechnung** (19 % USt, 15 % Store-Gebühr; 2,1 % Umwandlung)

| Ziel/Monat | 29 €/Jahr (netto ca. 20,70 €) | 4,99 € einmalig (netto ca. 3,56 €) |
|---|---|---|
| 1.000 € | ca. 580 Abonnenten im Bestand, ca. 28.000 Downloads | ca. 280 Käufe und 13.000 neue Downloads **jeden Monat** |
| 5.000 € | ca. 2.900 Abonnenten, ca. 138.000 Downloads | ca. 1.400 Käufe und 67.000 Downloads **jeden Monat** |

Beim Abo kommt der Ersatz der Kündiger dazu. Ein Abo für eine Reise von gut einer Woche ist schwer zu begründen.

**Nebenwege (alle unbelegt):** Geschenk- oder Gedenkboot als Einmalkauf mit gedrucktem Logbuch oder Karte (am plausibelsten, saisonal); Schulklassen (Budget klein, Datenschutz für Minderjährige); Tourismusverbände an Elbe/Rhein als Sponsor einer Aktion (lange Entscheidungswege, wollen Reichweite zuerst).

## 3. Recht
- **DSA:** Kleinstunternehmen sind von den Plattformpflichten befreit ([Art. 19](https://eu-digitalstrategie.de/kapitel-3-dsa/art-19-dsa-ausnahme-fuer-kleinst-und-kleinunternehmen/)), nicht aber von Kontaktstelle, AGB-Angaben und Melde-/Abhilfeverfahren (Art. 16).
- **Jugendschutz:** Die JMStV-Reform zieht Interaktionsrisiken (u. a. Grooming) in die Altersbewertung ein ([Stellungnahme](https://www.mainzer-medieninstitut.de/wp-content/uploads/Mainzer-Medieninstitut_Stellungnahme-zum-Diskussionsentwurf-zur-Novellierung-des-JMStV.pdf)); Stand des Inkrafttretens nicht geprüft. Stores verlangen bei Nutzerinhalten Filter, Melden, Blockieren (Apple 1.2) [nicht neu geprüft].
- **Ortsdaten:** Startort kann Wohnort verraten. Ort nur grob wählen lassen, Start öffentlich verbergen (so macht es Au fil de l'eau).
- **Empfehlung:** Zum Start kein Freitext zwischen Fremden; nur Freunde per Link oder feste Bausteine.

## 4. Wachstum ohne Budget
- River Runner: in 9 Tagen gebaut, 2021 breit aufgegriffen ([FlowingData](https://flowingdata.com/2021/05/25/map-shows-you-where-a-raindrop-ends-up/), [Laughing Squid](https://laughingsquid.com/river-runner-tracing-path-of-raindrops/)); Besucherzahlen nicht gefunden. Kostenlos, sofortiger Aha-Moment in Sekunden; Treibgut braucht Tage.
- Internet Roadtrip (neal.fun): ca. 15.000 tägliche Nutzer laut [Wikipedia](https://en.wikipedia.org/wiki/Internet_Roadtrip); langsames Reisen kann ziehen, dort aber gemeinsam und mit bestehender Reichweite.
- **Schleife "deine Freundin wohnt stromabwärts":** stärkster Hebel (Boot kommt an einem Datum bei ihr vorbei, sie fischt es per Link heraus), wirkt aber nur entlang desselben Flusssystems. Ungetestet.
- **TikTok:** Papierboot falten ist filmbar, das Warten nicht. Eignung mäßig [Einschätzung].
- **Lokalpresse:** Aufhänger "Wie lange braucht ein Boot von Dresden nach Hamburg?" im Frühjahr. **Bei echter Flut** (2002, 2021): Spielton, Push und Werbung stoppen, Boote "ankern lassen", Hinweis auf amtliche Warnungen. "Hochwasser spült dich voran" nie als Belohnung texten.

## Fazit
Technisch und rechtlich machbar und billig, als Abo-Geschäft aber schwach: kein Zahlungsbeleg, kurze Reise, gleiche Idee seit 23.12.2026 gratis in Frankreich. Sinnvoll höchstens als 1-2-Wochen-Webtest (Elbe, ohne Freitext) mit Einmalkauf/Geschenk; Kriterium: teilen Starter den Link und kommen sie am Zieltag zurück?
