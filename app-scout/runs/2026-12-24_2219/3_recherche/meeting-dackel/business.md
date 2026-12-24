# Meeting-Dackel: Geld, Technik, Recht, Wachstum (Stand 24.12.2026)

**Urteil:** Als Clip- und Browser-Test (wenige Tage) lohnend, als Einkommen von 1.000 €/Monat unwahrscheinlich. Viele Zahlen stammen aus Suchzusammenfassungen.

## 1. Geld

**Belege (SlapMac siehe Knusper-Richter-Bericht)**
- [Mac Pet](https://trustmrr.com/startup/mac-pet) (Menüleisten-Tier): 97 $ in 30 Tagen, 1.020 $ gesamt, ca. 50 Tage alt. Das ist der nächstliegende Vergleich.
- Bongo Cat: 2.000–4.050 $ netto/Monat trotz Riesenpublikum, laut Entwickler Verlust ([GameSpot](https://www.gamespot.com/articles/viral-steam-hit-bongo-cat-doesnt-actually-make-any-money/1100-6532777/), Stand 2025).
- Desktop Pet Project (Steam, 2,99 $): ca. 2.700 $ gesamt, nur [Schätzdienst](https://games-stats.com/steam/game/desktop-pet-project/).
- Ausreißer: Rusty's Retirement, 800.000 Verkäufe ([Brave New Coin](https://bravenewcoin.com/insights/theres-a-dragon-fighting-for-its-life-at-the-bottom-of-your-spreadsheet)). Das ist ein Idle-Spiel, kein Gag.
- Zahlen von itch.io-Haustier-Apps: keine gefunden.

**Kaufquote:** Für Einmalkauf im Mac-Direktvertrieb fand ich keinen Benchmark. Ein Zweithand-Wert nennt 5 Zahler je 1.000 Besucher bei Freemium ([MarketSplash](https://marketsplash.com/free-trial-conversion-statistics/), ChartMogul; anderes Segment).

**Rechnung (eigene):** 4,99 € minus 19 % USt minus Zahlungsdienstleister (ca. 0,60 €, [unbelegt]) ergibt ca. 3,55 € je Kauf, vor Einkommensteuer.

| Ziel/Monat | Käufe | Besucher bei 0,5 % | bei 1 % | bei 2 % |
|---|---|---|---|---|
| 1.000 € | 282 | 56.400 | 28.200 | 14.100 |
| 5.000 € | 1.409 | 281.800 | 140.900 | 70.500 |

Diese Besucher braucht es jeden Monat neu. Zusatzfiguren zu 2 € heben den Erlös je Käufer nur wenig [Schätzung].

**Firmenpaket/Werbegeschenk:** Preise für Software-Firmengags nicht gefunden. Vorschlag zum Testen: 49–199 € je Firma mit eigenem Logo [unbelegt]. Physischer Anhaltspunkt: ein tierförmiger Werbeartikel (kein Wackeldackel) kostet 13,42 € bei 50 und 9,28 € bei 1.000 Stück, plus Einrichtung, netto ([sense2](https://sense2.com/de/product/16660)). Eine Firma zahlt eher für einen Gegenstand auf dem Tisch als für eine App, die die IT freigeben muss [Einschätzung].

**USB-Wackeldackel:** Preis eines vergleichbaren USB-Produkts nicht gefunden. Verwandte Tischroboter: Eilik ca. 140 $, EMO ca. 279 $ ([Creative Bloq](https://creativebloq.com/features/ai-desk-pet-opinion)). Sie können weit mehr. Der passive Wackeldackel kostet wohl 10–30 € [unbelegt]. Risiken: ElektroG-Registrierung vor Verkauf (8–10 Wochen, Gebühren plus Garantie, [easybill](https://www.easybill.de/ratgeber/weee-nummer/), [IHK Köln](https://www.ihk.de/koeln/hauptnavigation/umwelt-energie-nachhaltigkeit/umwelt/anforderungen-elektrogeraete-5512132)), dazu CE, Verpackungsregister, Mindestmengen, Retouren (Vorwissen). Erst bei nachgewiesener Nachfrage, per Vorbestellung.

## 2. Technik

- **Kernproblem Tonquelle:** Mit Kopfhörern hört das Mikrofon nur den Nutzer. Der Systemton enthält nur die anderen. Für „Monolog der Kollegen macht müde“ braucht es Systemton, idealerweise beides.
- **Mac:** Core Audio Taps (ab 14.2) verlangen nur die Freigabe „Systemaudio aufnehmen“ ([recall.ai](https://www.recall.ai/blog/how-to-get-access-to-system-audio), [catap](https://github.com/sbetko/catap)). Ohne Freigabe kommt stumm Null an. ScreenCaptureKit verlangt Bildschirmaufnahme, unter Sequoia mit monatlicher Nachfrage ([MacRumors](https://www.macrumors.com/2024/08/15/macos-sequoia-screen-recording-app-permissions/)). Also Taps nehmen. „Aufnehmen“ im Dialog schreckt vermutlich gerade am Firmenrechner ab [Einschätzung].
- **Windows:** WASAPI-Loopback braucht meines Wissens keinen Dialog (Vorwissen, nicht belegt).
- **Overlay:** Tauri oder Electron für beide Systeme, der Audioabgriff bleibt je System nativ. Reines Swift ist für nur Mac einfacher (Vorwissen). Beim Teilen des ganzen Bildschirms ist der Dackel sichtbar: Ausblend-Taste einbauen.
- **Browser-Test:** Document Picture-in-Picture läuft in Chrome/Edge ab 116 und Firefox 151, nicht in Safari ([caniuse](https://caniuse.com/mdn-api_documentpictureinpicture), [Chrome](https://developer.chrome.com/docs/web-platform/document-picture-in-picture)). Mikrofon im Tab, Dackel im Mini-Fenster: nicht geprüft. Echounterdrückung abschalten und testen.
- **Signatur:** Apple 99 $/Jahr inkl. Notarisierung (Vorwissen). Microsofts günstiger Signierdienst (9,99 $/Monat) steht Einzelpersonen in der EU nicht offen ([licenseseat](https://licenseseat.com/azure-trusted-signing)). OV-Zertifikat ca. 129–510 $ ([shattered.io](https://shattered.io/code-signing-certificate-azure-artifact-signing-vs-ssl-com-digicert-sectigo-2026/), widersprüchlich). SmartScreen kann trotz Signatur anfangs warnen. Alternative: Microsoft Store (Vorwissen).
- **Aufwand [Schätzung]:** Browser 1–3 Tage; Mac allein 1–2 Wochen; Mac und Windows mit Lizenz, Installer und Clip-Export 4–6 Wochen.

## 3. Recht (keine Rechtsberatung)

- **§ 201 StGB:** Strafbar sind Aufnehmen auf Tonträger und Abhören mit Abhörgerät ([Überblick](https://www.anwalt.de/rechtstipps/heimliche-tonaufnahmen-im-job-gedaechtnisstuetze-oder-straftat-270706.html)). Zur reinen Pegelmessung fand ich nichts. Meine Einschätzung: Geringes Risiko, wenn nichts gespeichert oder übertragen wird und der Nutzer selbst am Meeting teilnimmt. Anwaltlich prüfen. Clips dürfen nie echten Meeting-Ton enthalten.
- **Arbeitgeber:** Fremdsoftware ist oft verboten. Ein Teampaket mit Statistik kann mitbestimmungspflichtig sein (§ 87 Abs. 1 Nr. 6 BetrVG, Vorwissen). Keine personenbezogene Auswertung.
- **„Wackeldackel“:** Ein Händler bezeichnet es als eingetragene Marke ([Galaxus](https://www.galaxus.ch/en/s4/product/rakso-wiggle-wiggle-automotive-interior-accessories-13128994)); Original seit 1965 von Rakso. Registerstand ungeprüft. Vor Nutzung im DPMAregister suchen. Nicht als Produktnamen verwenden, Figur selbst zeichnen, Raksos Form nicht kopieren.
- **Verbraucher:** Impressum, Datenschutzerklärung, Widerrufsverzicht bei Downloads, klare Systemanforderungen; ein Merchant of Record übernimmt die USt (Vorwissen).

## 4. Wachstum ohne Budget

1. **Clip zuerst:** 5–10 gestellte Aufnahmen (Dackel schnarcht beim Quartalsbericht), als Montage gekennzeichnet, mit Warteliste. Gebaut wird nur, wenn Leute danach fragen. Vorschlag für die Schwelle: 300 Eintragungen in zwei Wochen [Schätzung].
2. **Kanäle:** TikTok/Reels für Reichweite, LinkedIn für Firmenkäufer, danach Reddit und Product Hunt/HN. Dort ist die Aufmerksamkeit knapp: laut [Launch Index](https://launchindex.ai/day/2026-12-24) bekamen am 24.12. nur 2 von 1.190 Starts Zugkraft.
3. **Presse:** Die Homeoffice-Geschichte mit deutschem Kulturobjekt eignet sich für bunte Meldungen [Einschätzung].
4. **Nach dem Hype:** Wenig [Schätzung]. Möglich sind Figurenpakete, Weihnachtsfeier-Editionen, Lizenz für Werbekunden.

## Gründe dagegen
- Eintagsfliege; Vergleichswerte liegen weit unter dem Ziel.
- Freigabedialog und Installationsverbot treffen genau die Zielgruppe.
- Leicht kopierbar. Ein nickender Meeting-Hund war in meiner Suche nicht zu finden (kein Beweis).
- Der Witz ist nach drei Meetings erzählt, und ein zappelndes Tier kann stören.

*Nicht abrufbar, da in den Netzwerkeinstellungen dieser Sitzung nicht freigegeben: vergleich.org, gesetze-im-internet.de, developer.chrome.com.*
