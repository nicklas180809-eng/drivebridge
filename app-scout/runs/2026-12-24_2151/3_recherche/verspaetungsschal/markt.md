# Verspätungsschal: Marktrecherche (14 Websuchen, davon 11 extended)

## Konkurrenz
- **Original belegt:** Claudia Weber (Moosburg) strickte 2018/19 täglich zwei Reihen: grau unter 5 Min, rosa 5–30 Min, rot ab 30 Min. Die Tochter stellte den Schal online, das DB-Digitalteam ersteigerte ihn für 7.550 € (2019). Erlös an die Bahnhofsmission. Quelle: [Münchner Stadtportal](https://ru.muenchen.de/amp/aktuell/2019-01/deutsche-bahn-ersteigert-verspaetungs-schal.html), [Abendzeitung](https://abendzeitung-muenchen.de/inhalt.verspaetungen-eindrucksvoll-dokumentiert-gestrickte-bahn-kritik-verspaetungsschal-wird-versteigert.d8b49c50-1e9a-40b8-9342-79d8b05316aa.html). Englische Presse nennt 8.650 $ bzw. 8.600 $ (Zahlen widersprechen sich, Originalwährung ist Euro).
- **Digitale Umsetzung:** Keine App gefunden, die Verspätungen in einen Schal- oder Strickplan übersetzt. Gesucht: App Store/Google-Suche mit Kundensprache (extended). Lücke bestätigt, aber Suche nicht erschöpfend.
- **Verspätungs-Widgets (Konkurrenz für den Datenteil):** DB Navigator hat ein offizielles Pendler-Widget mit Push bei Verspätungen ([bahn.de](https://www.bahn.de/service/fahrplaene/digitale-reisebegleitung/pendlerwidgets)). Drittanbieter: „Verspätungen Widget für DB“ (App Store, Live Activity), „Mein Zug“, Pendly, „ha-db-pendler“ (GitHub). Der Schal als Visualisierung fehlt dort.
- **Träwelling:** Laut Startseite 10.455 registrierte Nutzer [unbelegt: Stand/Datum]. Fahrten-Logbuch mit Statistik, keine Schal-Funktion. Keine Gesamtzahl Check-ins gefunden.
- **Temperatur-/Datenschals:** Temperaturdecken sind etabliert (Ravelry-Muster mit 83.230 Projekten, ein Muster). Apps dafür (z. B. „Temp Blanket“, iOS) erzeugen aber keine Verspätungsdaten.
- **Datenprojekt:** David Kriesel „BahnMining“ (36C3, Dez. 2019): jeder Halt jeder Fernzugfahrt gespeichert, Pünktlich = weniger als 6 Min ([Folien](https://www.dkriesel.com/_media/blog/2019/bahnmining-36c3.pdf)). Zeigt: Daten-Community ist da, aber keine Konsumenten-App.

## Nachfrage
- **Pünktlichkeit DB 2025:** Fernverkehr betrieblich 60,1 % (2024: 62,5 %), Reisendenpünktlichkeit 65,5 %, Regionalverkehr 88,7 %. Oktober 2025 Tiefstwert 51,5 %. Quelle: [eisenbahn.de](https://eisenbahn.de/geramond-vgb/jahresbilanz-2025-puenktlichkeit-der-deutschen-bahn-sinkt-weiter_17653), [Bundestag Drs. 21/9651](https://dserver.bundestag.de/btd/21/096/2109651.pdf). Starker Anlass, aber Verspätungen sind dauerhaft Frust-Thema.
- **Fahrgäste:** rund 1,93 Mrd. Fahrgäste 2025, Höchstwert ([Konsument.de](https://www.konsument.de/trotz-verspaetungen-deutsche-bahn-feiert-neuen-fahrgastrekord/)). Entschädigung 2025 rund 156 Mio. € ([Nordbayern](https://www.nordbayern.de/wirtschaft/grosse-finanzielle-belastung-so-viel-entschadigung-zahlte-die-bahn-2025-an-reisende-1.15045078)). Pendlerzahl speziell: [unbelegt].
- **Trend Temperaturdecke:** Wiederkehrend, Peak Ende Dez./Anfang Jan. auf Social Media; Pinterest, Instagram, TikTok genannt. Keine belastbaren Suchvolumen-Zahlen gefunden (Pinterest Trends nicht abgefragt) [unbelegt]. Quelle: [Lion Brand](https://www.lionbrand.com/community/blog/all-about-temperature-blankets/), [Yahoo Life-Beitrag, zitiert in Suchergebnis].
- **Presse-Reichweite:** 2019 viral, CNN ([Link](https://www.cnn.com/2019/01/07/europe/woman-knitting-train-delay-scarf-intl-scli/index.html)), My Modern Met, Telegraph. Eine erneute Berichterstattung ab 2025/26 nicht gefunden.

## Geld
- **Gestrickter Einzelschal mit Motiv:** [Wildemasche](https://www.wildemasche.com/en/Design-scarf/) (DE): Produktion ab 1 Stück, Motiv wird eingestrickt, Garn Merino/Acryl. Preise laut Suchauszug etwa 34,90 € bis 80 € (190x25 cm Wolle/Acryl 34,90 €) [Preise nicht selbst geprüft, Anbieterangabe], Lieferzeit ca. 2–3 Wochen (Anbieterangabe).
- **Weitere Anbieter:** Fanartikel-Fabrik erst ab 30 Stück. Teamsunday ab 100 Stück. Chinesische Hersteller ab 200 Stück pro Farbe. Schalfabrik.de ab 1 Stück, aber vor allem Digitaldruck.
- **Marge:** Garn, Strickzeit bei Auftragsfertigung; Anbieter-Marge [unbelegt]. Der Preis von 49–89 € aus dem Shortlist-Entwurf liegt im Bereich von Wildemasche.
- **Zahlungsbereitschaft:** Die DB selbst zahlte 7.550 € für das Original (Einzelfall, kein Maßstab). Alternative Poster/Druck: nicht geprüft [unbelegt].

## Umsetzung
- **Fahrtdaten:** Träwelling-API (Community-Quellen): Status-Endpunkte mit Scope, Statistik-Endpunkte `/api/v1/statistics/...`, serverseitiges Caching 1–6 h. Community-Hinweis (nicht offiziell bestätigt): Träwelling entfernte am 27.09.2026 `userDetails` am Status und ändert Feldnamen in `/statistics` ([GitHub trwl_ha_integr](https://github.com/v8b-kg/trwl_ha_integr/pull/3)). API-Changelog vor Bau prüfen.
- **DB-Daten:** DB API Marketplace mit Registrierung und Kontingenten. Timetables liefert Abfahrtstafeln, keine A-nach-B-Verbindungen. Ältere Fahrplan-API (2016 Beta) Status unklar ([GitHub dbopendata](https://github.com/dbopendata/db-fahrplan-api)). bahn.expert: privates Projekt, keine Exportfunktion gefunden.
- **Manuelle Eingabe:** Machbar als Start, siehe Fahrgasthelfer/Wahrscheinlich Ankommen als Datenquelle (Suchauszug).
- **Recht:** Idee und Name stammen von Claudia Weber. Urheberrecht an der Idee nicht geschützt, Name/Marke und Bildsprache aber zu prüfen [unbelegt, keine Rechtsquelle geprüft]. DB-Marken/Farben: nicht recherchiert [unbelegt]. Fairness: Credit und ggf. Kontakt zu Weber.
- **Wachstum:** Presse-Chance durch Jahresrückblick-Timing Dezember (Trend-Peak gleich zu Beginn). Bahn-Creator-Programm: nicht geprüft [unbelegt].

## Gegenargumente
- Kleine Zielgruppe: Vielfahrer mit Interesse an Daten-Kunst, niche.
- Datenzugang: DB-API schwer zugänglich, Träwelling-Schnittstelle wechselt.
- Einzelfertigung skaliert schlecht; Strick-Anbieter ab 1 Stück hoch im Preis.
- Original bereits von DB gekauft, Marke-Konflikt möglich.

## Fazit
Die Idee hat einen klaren Vorläufer und Presse-Beleg, aber keine digitale Umsetzung gefunden, und die Rechte-/Namensfrage liegt bei Claudia Weber. Der Schal als Einzelstück ist technisch über Wildemasche machbar, die Datenbeschaffung (Träwelling/manuell) ist der eigentliche Engpass.
